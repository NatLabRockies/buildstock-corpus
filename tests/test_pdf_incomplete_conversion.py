"""A conversion docling did not finish is refused, never cached as the whole report.

docling's `convert` returns a document even when single pages failed to convert: the status
is then PARTIAL_SUCCESS and the error list names the pages, but nothing is raised. Before
this check the markdown was written and cached as complete, so a report could lose pages
with no error anywhere but the log (three ComStock measure reports did, on 2026-12-23, when
two converters ran out of memory). These tests pin the refusal and what the build then does.

docling is never imported here, and CI does not install it: the two names _convert_into
takes from it are stood in by small modules, and _get_converter by a fake whose `convert`
hands back a canned result. No model loads and no PDF is read.
"""

from __future__ import annotations

import enum
import sys
import types
from pathlib import Path

import pytest

import buildstock_corpus.extract.pdf as PDF


class ConversionStatus(str, enum.Enum):
    """docling.datamodel.base_models.ConversionStatus, member for member (docling 2.115.0)."""

    PENDING = "pending"
    STARTED = "started"
    FAILURE = "failure"
    SUCCESS = "success"
    PARTIAL_SUCCESS = "partial_success"
    SKIPPED = "skipped"


class _Component(str, enum.Enum):
    MODEL = "model"


class _Error:
    """docling's ErrorItem, as far as its fields go (2.115.0); `category` is not read."""

    def __init__(self, error_message, page_no=None, module_name="preprocess"):
        self.component_type = _Component.MODEL
        self.module_name = module_name
        self.error_message = error_message
        self.page_no = page_no


class _Document:
    tables: list = []
    pictures: list = []

    def __init__(self, markdown):
        self.markdown = markdown

    def save_as_markdown(self, path, image_mode=None, artifacts_dir=None):
        Path(path).write_text(self.markdown, encoding="utf-8")


class _Result:
    """docling's ConversionResult: a status, an error list, and a document either way."""

    def __init__(self, status, errors=(), markdown="# The whole report\n"):
        self.status = status
        self.errors = list(errors)
        self.document = _Document(markdown)


class _Converter:
    """Stands in for docling's DocumentConverter: one canned result per PDF file name."""

    def __init__(self, results):
        self.results = results
        self.calls: list[str] = []

    def convert(self, source):
        self.calls.append(Path(source).name)
        return self.results[Path(source).name]


def _spec(tmp_path, name, sha):
    path = tmp_path / name
    path.write_bytes(b"%PDF-1.7 pretend " + name.encode())
    return PDF.PdfSpec(source_path=f"measure_pdfs/{name}", abs_path=path, sha256=sha)


@pytest.fixture
def pdf(tmp_path, monkeypatch):
    """A redirected cache root, stand-ins for docling's two modules, and a fake converter."""
    root = tmp_path / "pdf_md"
    monkeypatch.setattr(PDF, "PDF_CACHE", root)
    monkeypatch.setattr(PDF, "_table_mode", "fast")
    monkeypatch.setattr(PDF, "_fingerprint", {"table_mode": "fast"})

    base_models = types.ModuleType("docling.datamodel.base_models")
    base_models.ConversionStatus = ConversionStatus
    doc_types = types.ModuleType("docling_core.types.doc")
    doc_types.ImageRefMode = enum.Enum("ImageRefMode", {"REFERENCED": "referenced"})
    monkeypatch.setitem(sys.modules, "docling.datamodel.base_models", base_models)
    monkeypatch.setitem(sys.modules, "docling_core.types.doc", doc_types)

    class Env:
        def __init__(self):
            self.root = root
            self.spec = _spec(tmp_path, "89239.pdf", "a" * 64)
            self.other = _spec(tmp_path, "89341.pdf", "b" * 64)

        def install(self, fake):
            """Make `fake` the converter _convert_into gets."""
            monkeypatch.setattr(PDF, "_get_converter", lambda: fake)
            return fake

        def converter(self, **by_stem):
            """Install a fake converter: `converter(**{"89239": result})`."""
            return self.install(
                _Converter({f"{stem}.pdf": result for stem, result in by_stem.items()})
            )

        def on_disk(self):
            """Everything under the cache root: cache dirs and staging dirs alike."""
            return sorted(p.name for p in root.iterdir()) if root.is_dir() else []

    return Env()


def test_a_clean_conversion_is_cached(pdf):
    fake = pdf.converter(**{"89239": _Result(ConversionStatus.SUCCESS)})

    d = PDF._cache_dir_for(pdf.spec)

    assert d == pdf.root / pdf.spec.sha256
    assert (d / PDF.CACHE_MD_NAME).read_text(encoding="utf-8") == "# The whole report\n"
    assert (d / PDF.CACHE_OPTS_NAME).is_file()
    assert pdf.on_disk() == [pdf.spec.sha256]  # the staging dir was renamed, not left behind

    assert PDF._cache_dir_for(pdf.spec) == d  # and the next build is a cache hit
    assert fake.calls == ["89239.pdf"]


def test_a_partial_conversion_raises_and_caches_nothing(pdf):
    """The 2026-12-23 case: page 13 ran out of memory and the rest came back as a document."""
    partial = _Result(
        ConversionStatus.PARTIAL_SUCCESS,
        [_Error("std::bad_alloc", page_no=13)],
        markdown="# The report, short by a page\n",
    )
    pdf.converter(**{"89239": partial})

    with pytest.raises(PDF.IncompleteConversionError) as raised:
        PDF._cache_dir_for(pdf.spec)

    message = str(raised.value)
    assert "89239.pdf" in message
    assert "status partial_success" in message
    assert "page(s) 13" in message
    assert "page 13: std::bad_alloc (model/preprocess)" in message
    assert pdf.on_disk() == []  # no cache dir and no staging dir


def test_a_success_status_with_errors_raises_too(pdf):
    """An error docling recorded is not waved through because the status says success."""
    pdf.converter(**{"89239": _Result(ConversionStatus.SUCCESS, [_Error("Page failed to parse.", page_no=4)])})

    with pytest.raises(PDF.IncompleteConversionError, match=r"status success, 1 error\(s\), page\(s\) 4"):
        PDF._cache_dir_for(pdf.spec)

    assert pdf.on_disk() == []


@pytest.mark.parametrize("status", [s for s in ConversionStatus if s is not ConversionStatus.SUCCESS])
def test_any_status_but_success_raises_even_with_no_error_listed(pdf, status):
    pdf.converter(**{"89239": _Result(status)})

    with pytest.raises(PDF.IncompleteConversionError, match=f"status {status.value}, no errors listed"):
        PDF._cache_dir_for(pdf.spec)

    assert pdf.on_disk() == []


def test_the_message_lists_every_page_and_says_when_an_error_has_none(pdf):
    errors = [
        _Error("std::bad_alloc", page_no=14),
        _Error("std::bad_alloc", page_no=13),
        _Error("Pipeline stage timeout", module_name="StandardPdfPipeline"),
    ]
    pdf.converter(**{"89239": _Result(ConversionStatus.PARTIAL_SUCCESS, errors)})

    with pytest.raises(PDF.IncompleteConversionError) as raised:
        PDF._cache_dir_for(pdf.spec)

    message = str(raised.value)
    assert "3 error(s), page(s) 13, 14 --" in message
    assert "document: Pipeline stage timeout (model/StandardPdfPipeline)" in message


def test_a_long_error_list_is_cut_but_the_page_list_is_not(pdf):
    errors = [_Error("std::bad_alloc", page_no=n) for n in range(1, 31)]
    pdf.converter(**{"89239": _Result(ConversionStatus.PARTIAL_SUCCESS, errors)})

    with pytest.raises(PDF.IncompleteConversionError) as raised:
        PDF._cache_dir_for(pdf.spec)

    message = str(raised.value)
    assert "page(s) " + ", ".join(map(str, range(1, 31))) + " --" in message
    assert message.count("std::bad_alloc") == PDF._MAX_ERRORS_SHOWN
    assert message.endswith(f"and {30 - PDF._MAX_ERRORS_SHOWN} more")


def test_a_refused_pdf_is_converted_again_next_time(pdf):
    """Nothing was cached, so the next build retries instead of serving the short report."""
    pdf.converter(**{"89239": _Result(ConversionStatus.PARTIAL_SUCCESS, [_Error("std::bad_alloc", page_no=13)])})
    with pytest.raises(PDF.IncompleteConversionError):
        PDF._cache_dir_for(pdf.spec)

    pdf.converter(**{"89239": _Result(ConversionStatus.SUCCESS)})
    d = PDF._cache_dir_for(pdf.spec)

    assert (d / PDF.CACHE_MD_NAME).read_text(encoding="utf-8") == "# The whole report\n"
    assert pdf.on_disk() == [pdf.spec.sha256]


def test_the_build_drops_a_refused_pdf_and_says_which_pages(pdf):
    """What `bsc build` sees: no document for the refused PDF, a warning that names it, its
    status and its pages in full, and the other PDFs of the batch converted as usual."""
    errors = [_Error("std::bad_alloc", page_no=n) for n in range(1, 61)]  # well past 200 chars
    pdf.converter(**{
        "89239": _Result(ConversionStatus.PARTIAL_SUCCESS, errors, markdown="# Short report\n"),
        "89341": _Result(ConversionStatus.SUCCESS),
    })

    docs, warnings, _ = PDF.load_pdf_docs(
        [pdf.spec, pdf.other], "comstock", "some_release", "comstock_measures"
    )

    assert [d.source_path for d in docs] == ["measure_pdfs/89341.pdf"]
    assert len(warnings) == 1
    assert warnings[0].startswith(
        "measure_pdfs/89239.pdf: docling failed: incomplete conversion of 89239.pdf: "
        "status partial_success, 60 error(s), page(s) 1, 2, 3, "
    )
    assert "58, 59, 60 --" in warnings[0]
    assert pdf.on_disk() == [pdf.other.sha256]


def test_another_failure_keeps_its_bounded_warning(pdf):
    """Only our own refusal is passed through whole; docling's own text is still cut."""

    class Broken:
        def convert(self, source):
            raise RuntimeError("x" * 500)

    pdf.install(Broken())

    docs, warnings, _ = PDF.load_pdf_docs(
        [pdf.spec], "comstock", "some_release", "comstock_measures"
    )

    assert docs == []
    assert warnings == ["measure_pdfs/89239.pdf: docling failed: " + "x" * 200]
    assert pdf.on_disk() == []
