"""Fetching an oedi source: files from the data lake, a walk of the bucket, one source at a time.

No network: an in-memory bucket answers through httpx's mock transport, so the code under
test is the real request and parsing code. What is pinned:

- a file's record carries the version id its bytes were served under, so `source_url`
  returns those bytes after the file is replaced upstream;
- the bucket walk only reports keys the bucket returned, counts honestly when it stops
  short, and walks one value of a partition, not all of them;
- `fetch_release(only=[...])` replaces the named sources' records and leaves every other
  source and every clone exactly as it was. A full fetch moves the site clone to its
  branch tip, which can invalidate overlay pins; adding a data lake source must not.
"""

from __future__ import annotations

import hashlib
import json
from urllib.parse import parse_qs, urlsplit

import httpx
import pytest

import buildstock_corpus.fetch as F
from buildstock_corpus.registry import Registry, Source

_RealClient = httpx.Client  # kept before any test swaps httpx.Client for the fake below

HOST = "https://bucket.s3.amazonaws.com"
PREFIX = "eulp/2025/rel/"
BASE = f"{HOST}/{PREFIX}"

OBJECTS = {
    f"{PREFIX}README.md": b"# Release\n",
    f"{PREFIX}data_dictionary.tsv": b"field_name\tfield_description\nbldg_id\tThe id.\n",
    f"{PREFIX}timeseries/by_state/upgrade=0/state=AK/up0-ak-grocery.csv": b"a,b\n1,2\n",
    f"{PREFIX}timeseries/by_state/upgrade=0/state=AK/up0-ak-hospital.csv": b"a,b\n3,4\n",
    f"{PREFIX}timeseries/by_state/upgrade=0/state=AL/up0-al-grocery.csv": b"a,b\n",
    f"{PREFIX}timeseries/by_state/upgrade=1/state=AK/up1-ak-grocery.csv": b"a,b\n",
    f"{PREFIX}weather/": b"",  # a folder marker, as the console leaves behind
    f"{PREFIX}weather/a.csv": b"x\n",
    f"{PREFIX}weather/b.csv": b"x\n",
    f"{PREFIX}weather/c.csv.gz": b"x\n",
}


def _listing(prefix: str, token: str | None, page: int) -> bytes:
    """What S3 answers to list-type=2 with delimiter '/': this folder's files and subfolders."""
    files, dirs = [], []
    for key in sorted(OBJECTS):
        if not key.startswith(prefix):
            continue
        rest = key[len(prefix):]
        if "/" in rest:
            d = prefix + rest.split("/", 1)[0] + "/"
            if d not in dirs:
                dirs.append(d)
        else:
            files.append(key)
    entries = [("f", k) for k in files] + [("d", d) for d in dirs]
    start = int(token or 0)
    shown, more = entries[start : start + page], start + page < len(entries)
    xml = ['<ListBucketResult xmlns="http://s3.amazonaws.com/doc/2006-03-01/">']
    xml.append(f"<IsTruncated>{'true' if more else 'false'}</IsTruncated>")
    if more:
        xml.append(f"<NextContinuationToken>{start + page}</NextContinuationToken>")
    for kind, name in shown:
        if kind == "f":
            xml.append(
                f"<Contents><Key>{name}</Key><Size>{len(OBJECTS[name])}</Size>"
                "<LastModified>2026-01-02T03:04:05.000Z</LastModified></Contents>"
            )
        else:
            xml.append(f"<CommonPrefixes><Prefix>{name}</Prefix></CommonPrefixes>")
    xml.append("</ListBucketResult>")
    return "".join(xml).encode()


def _bucket(page: int = 1000, down: tuple[str, ...] = (), versioned: bool = True):
    """An httpx client factory backed by OBJECTS; `down` names keys that answer 404."""
    calls: list[str] = []

    def handler(request: httpx.Request) -> httpx.Response:
        url = urlsplit(str(request.url))
        query = parse_qs(url.query)
        calls.append(str(request.url))
        if "list-type" in query:
            assert query["delimiter"] == ["/"]
            token = query.get("continuation-token", [None])[0]
            return httpx.Response(200, content=_listing(query["prefix"][0], token, page))
        key = url.path.lstrip("/")
        if key in down or key not in OBJECTS:
            return httpx.Response(404, content=b"<Error/>")
        headers = {"last-modified": "Fri, 02 Jan 2026 03:04:05 GMT"}
        headers["x-amz-version-id"] = f"v-{key.rsplit('/', 1)[-1]}" if versioned else "null"
        return httpx.Response(200, content=OBJECTS[key], headers=headers)

    def client(**_kwargs) -> httpx.Client:
        return _RealClient(transport=httpx.MockTransport(handler))

    return client, calls


def _by_path(node: dict) -> dict[str, dict]:
    out = {node["path"]: node}
    for child in node.get("folders") or []:
        out.update(_by_path(child))
    return out


# --- the walk -----------------------------------------------------------------------------


def test_walk_reports_only_what_the_bucket_returned():
    client, _ = _bucket()
    listing = F.walk_bucket(client(), BASE)
    assert listing["base_url"] == BASE
    assert listing["list_url"] == f"{HOST}/?list-type=2&delimiter=/&prefix={PREFIX}"
    nodes = _by_path(listing["tree"])
    top = nodes[""]
    assert top["files"]["count"] == 2 and top["files"]["complete"] is True
    assert top["files"]["kinds"] == {".md": 1, ".tsv": 1}
    assert [e["key"] for e in top["files"]["examples"]] == ["README.md", "data_dictionary.tsv"]
    assert top["files"]["examples"][0] == {"key": "README.md", "bytes": 10, "last_modified": "2026-01-02"}
    assert top["folder_names"] == ["timeseries", "weather"]
    # every example key is a real object
    for node in nodes.values():
        for e in (node.get("files") or {}).get("examples") or []:
            assert PREFIX + e["key"] in OBJECTS


def test_walk_follows_one_value_of_a_partition_and_counts_the_rest():
    client, calls = _bucket()
    listing = F.walk_bucket(client(), BASE)
    nodes = _by_path(listing["tree"])
    by_state = nodes["timeseries/by_state/"]
    assert by_state["partition"] == {
        "name": "upgrade", "count": 2, "complete": True,
        "first_values": ["0", "1"], "last_value": None, "walked_value": "0",
    }
    up0 = nodes["timeseries/by_state/upgrade=0/"]
    assert up0["partition"]["name"] == "state" and up0["partition"]["first_values"] == ["AK", "AL"]
    leaf = nodes["timeseries/by_state/upgrade=0/state=AK/"]
    assert leaf["files"]["count"] == 2 and leaf["files"]["kinds"] == {".csv": 2}
    # upgrade=1 and state=AL were counted, never listed
    assert "timeseries/by_state/upgrade=1/" not in nodes
    assert not [c for c in calls if "upgrade%3D1" in c or "upgrade=1" in c]
    assert listing["list_requests"] == len(calls) == 6


def test_walk_leaves_out_the_folder_marker_and_names_compressed_kinds():
    client, _ = _bucket()
    weather = _by_path(F.walk_bucket(client(), BASE)["tree"])["weather/"]
    assert weather["files"]["count"] == 3
    assert weather["files"]["kinds"] == {".csv": 2, ".csv.gz": 1}
    assert [e["key"] for e in weather["files"]["examples"]] == [
        "weather/a.csv", "weather/b.csv", "weather/c.csv.gz"]


def test_walk_that_stops_short_says_its_count_is_a_lower_bound(monkeypatch):
    monkeypatch.setattr(F, "WALK_MAX_PAGES", 1)
    client, _ = _bucket(page=2)  # the bucket hands out two entries at a time
    weather = F.walk_bucket(client(), BASE + "weather/")["tree"]
    assert weather["files"]["complete"] is False
    assert weather["files"]["count"] < 3


def test_walk_reads_every_page_within_its_limit():
    client, _ = _bucket(page=2)
    weather = _by_path(F.walk_bucket(client(), BASE)["tree"])["weather/"]
    assert weather["files"]["complete"] is True and weather["files"]["count"] == 3


def test_many_files_are_sampled_one_per_kind(monkeypatch):
    monkeypatch.setattr(F, "WALK_LIST_ALL_FILES", 2)
    client, _ = _bucket()
    weather = _by_path(F.walk_bucket(client(), BASE)["tree"])["weather/"]
    assert [e["key"] for e in weather["files"]["examples"]] == ["weather/a.csv", "weather/c.csv.gz"]


# --- one source ---------------------------------------------------------------------------

SRC = Source(
    id="oedi_release", type="oedi", status="dataset_file", base_url=BASE,
    files=["README.md", "data_dictionary.tsv"], folder_listing="folder_structure.json",
    browse_url="https://data.openei.org/s3_viewer?bucket=bucket&prefix=eulp%2F2025%2Frel%2F",
)


def test_fetch_oedi_records_the_version_the_bytes_came_from(tmp_path, monkeypatch):
    client, _ = _bucket()
    monkeypatch.setattr(F.httpx, "Client", client)
    state = F._fetch_oedi(SRC, tmp_path)
    assert (state["type"], state["clone"], state["base_url"], state["missing"]) == ("oedi", None, BASE, [])
    readme, dictionary, listing = state["inputs"]
    assert readme == {
        "path": "README.md",
        "sha256": hashlib.sha256(b"# Release\n").hexdigest(),
        "bytes": 10,
        "source_url": f"{BASE}README.md?versionId=v-README.md",
        "publication_url": f"{BASE}README.md",
        "version_id": "v-README.md",
        "last_modified": "2026-01-02",
    }
    assert dictionary["path"] == "data_dictionary.tsv"
    raw = F.oedi_raw_dir(tmp_path, "oedi_release")
    assert (raw / "README.md").read_bytes() == b"# Release\n"
    # the folder listing is a generated file with its own two links
    assert listing["path"] == "folder_structure.json" and listing["generated"] == "bucket walk"
    assert listing["source_url"] == f"{HOST}/?list-type=2&delimiter=/&prefix={PREFIX}"
    assert listing["publication_url"] == SRC.browse_url
    written = (raw / "folder_structure.json").read_bytes()
    assert listing["sha256"] == hashlib.sha256(written).hexdigest()
    assert json.loads(written)["tree"]["folder_names"] == ["timeseries", "weather"]
    assert listing["last_modified"] == json.loads(written)["listed"]


def test_unversioned_bucket_gives_the_plain_url(tmp_path, monkeypatch):
    client, _ = _bucket(versioned=False)
    monkeypatch.setattr(F.httpx, "Client", client)
    readme = F._fetch_oedi(SRC, tmp_path)["inputs"][0]
    assert readme["source_url"] == readme["publication_url"] == f"{BASE}README.md"
    assert readme["version_id"] is None


def test_a_file_that_cannot_be_fetched_is_a_recorded_gap(tmp_path, monkeypatch):
    client, _ = _bucket(down=(f"{PREFIX}data_dictionary.tsv",))
    monkeypatch.setattr(F.httpx, "Client", client)
    state = F._fetch_oedi(SRC, tmp_path)
    assert [e["path"] for e in state["inputs"]] == ["README.md", "folder_structure.json"]
    assert [g["url"] for g in state["missing"]] == [f"{BASE}data_dictionary.tsv"]
    assert not (F.oedi_raw_dir(tmp_path, "oedi_release") / "data_dictionary.tsv").exists()


# --- one source of a release ----------------------------------------------------------------

SITE = Source(
    id="github_site", type="markdown", repo="https://example.org/site.git", git_ref="main",
    doc_glob="docs/**/*.md", status="site_page", site_url="https://example.org/site",
)
PREVIOUS = {
    "product": "comstock",
    "release": "rel",
    "clones": [{"repo": SITE.repo, "git_ref": "main", "sha": "abc123", "dest": "repos/site@main"}],
    "sources": {
        "github_site": {"type": "markdown", "clone": "site@main",
                        "inputs": [{"path": "docs/faq.md", "sha256": "f" * 64}]},
    },
}


def _release(tmp_path, monkeypatch, sources):
    monkeypatch.setattr(F, "raw_root", lambda p, r: tmp_path)
    monkeypatch.setattr(
        F, "load_registry", lambda p, r: Registry(product=p, release=r, sources=sources, notes=[])
    )

    def no_clone(*_args, **_kwargs):
        raise AssertionError("a fetch of an oedi source must not touch a clone")

    monkeypatch.setattr(F, "_ensure_clone", no_clone)
    client, _ = _bucket()
    monkeypatch.setattr(F.httpx, "Client", client)


def test_fetching_one_source_leaves_the_others_and_the_clones_alone(tmp_path, monkeypatch):
    _release(tmp_path, monkeypatch, [SITE, SRC])
    (tmp_path / "fetch_state.json").write_text(json.dumps(PREVIOUS), encoding="utf-8")
    path = F.fetch_release("comstock", "rel", only=["oedi_release"])
    state = json.loads(path.read_text(encoding="utf-8"))
    assert state["clones"] == PREVIOUS["clones"]
    assert state["sources"]["github_site"] == PREVIOUS["sources"]["github_site"]
    assert list(state["sources"]) == ["github_site", "oedi_release"]  # registry order
    assert len(state["sources"]["oedi_release"]["inputs"]) == 3


def test_refetching_a_source_replaces_its_record(tmp_path, monkeypatch):
    _release(tmp_path, monkeypatch, [SRC, SITE])
    stale = {**PREVIOUS, "sources": {**PREVIOUS["sources"], "oedi_release": {"type": "oedi", "inputs": []}}}
    (tmp_path / "fetch_state.json").write_text(json.dumps(stale), encoding="utf-8")
    state = json.loads(F.fetch_release("comstock", "rel", only=["oedi_release"]).read_text(encoding="utf-8"))
    assert len(state["sources"]["oedi_release"]["inputs"]) == 3
    assert list(state["sources"]) == ["oedi_release", "github_site"]


def test_a_partial_fetch_needs_a_known_source_and_an_existing_state(tmp_path, monkeypatch):
    _release(tmp_path, monkeypatch, [SITE, SRC])
    with pytest.raises(FileNotFoundError, match="run a full `bsc fetch` first"):
        F.fetch_release("comstock", "rel", only=["oedi_release"])
    (tmp_path / "fetch_state.json").write_text(json.dumps(PREVIOUS), encoding="utf-8")
    with pytest.raises(ValueError, match="no source"):
        F.fetch_release("comstock", "rel", only=["oedi_relese"])
    assert json.loads((tmp_path / "fetch_state.json").read_text(encoding="utf-8")) == PREVIOUS
