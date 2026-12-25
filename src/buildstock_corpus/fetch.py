"""Fetch raw sources for a release into raw/<product>/<release>/ and record provenance.

Repos are cloned blobless + sparse (deduped by repo+ref), the exact commit SHA is
recorded, and every raw input file is sha256-hashed. A clone that already exists on disk
is brought to its ref before its SHA is read: the ref is fetched from origin and checked
out detached, so a branch ref (the ComStock.github.io site at `main`) lands on the remote
tip on every fetch while a tag ref resolves to the same commit as before. External
upgrade-measure PDFs are downloaded; unreachable ones are recorded as gaps rather than
aborting the run. The resulting fetch_state.json is the provenance input to the
build/manifest stage.

An `oedi` source is not cloned: its files are downloaded from the OEDI data lake, a public
S3 bucket, into raw/<product>/<release>/oedi/<source id>/, each recorded with the S3 version
id it was served under so its source_url names the exact bytes. The same source can ask
for a folder listing: a bounded walk of the bucket under its folder, written as JSON and
hashed like any other input (see walk_bucket).

`fetch_release(..., only=[...])` fetches the named sources and leaves every other source's
record in fetch_state.json as it was. That is how one source is added or refreshed without
moving the site clone to a new commit or re-downloading the measure PDFs, both of which
would unpin the hand-authored overlays.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import httpx

from .extract.measures_index import local_pdf_paths, parse_index
from .paths import raw_root
from .registry import Registry, Source, load_registry

PDF_URL_RE = re.compile(r"https?://[^\s)\"'<>]+?\.pdf", re.IGNORECASE)


def fetch_release(product: str, release: str, only: list[str] | None = None) -> Path:
    """Fetch every source of a release, or only the sources named in `only`.

    With `only`, the existing fetch_state.json is the starting point: the named sources'
    records are replaced, a clone is touched only if a named source uses it, and everything
    else (the other sources' input hashes, the other clones' commits) is written back
    unchanged. It needs a fetch_state.json to exist, since a partial fetch cannot be the
    record of a whole release.
    """
    reg = load_registry(product, release)
    root = raw_root(product, release)
    repos_dir = root / "repos"
    repos_dir.mkdir(parents=True, exist_ok=True)
    state_path = root / "fetch_state.json"

    selected = list(reg.sources)
    previous: dict | None = None
    if only:
        unknown = [sid for sid in only if sid not in {s.id for s in reg.sources}]
        if unknown:
            raise ValueError(
                f"no source {unknown} in the {product} {release} registry "
                f"(sources: {[s.id for s in reg.sources]})"
            )
        if not state_path.is_file():
            raise FileNotFoundError(
                f"no fetch_state.json at {state_path}; a fetch of selected sources adds to an "
                f"existing one, so run a full `bsc fetch` first"
            )
        previous = json.loads(state_path.read_text(encoding="utf-8"))
        selected = [s for s in reg.sources if s.id in only]

    # 1. Clone each unique (repo, ref) the selected sources need, unioning sparse paths over
    #    every source of the registry that shares the clone (so a partial fetch never narrows
    #    a checkout another source reads from).
    wanted = {(s.repo, s.git_ref) for s in selected if s.repo}
    clones = {key: c for key, c in _plan_clones(reg).items() if key in wanted}
    for c in clones.values():
        _ensure_clone(c, repos_dir)
        print(f"  {c.name}: {c.sha[:10]} ({c.repo} @ {c.git_ref})")

    # 2. Per-source: hash inputs; for measures, download external PDFs; for oedi, download
    #    the data lake files and walk the bucket.
    fetched: dict[str, dict] = {}
    for src in selected:
        if src.type == "oedi":
            fetched[src.id] = _fetch_oedi(src, root)
            continue
        clone = clones[(src.repo, src.git_ref)]
        clone_dir = repos_dir / clone.name
        if src.type == "measures":
            fetched[src.id] = _fetch_measures(src, clone, clone_dir, root)
        else:
            fetched[src.id] = _fetch_docs(src, clone, clone_dir)

    if previous is None:
        state: dict = {
            "product": product,
            "release": release,
            "clones": [c.as_state() for c in clones.values()],
            "sources": fetched,
        }
    else:
        state = previous
        touched = {c.as_state()["dest"]: c.as_state() for c in clones.values()}
        state["clones"] = [touched.pop(c.get("dest"), c) for c in state.get("clones", [])]
        state["clones"] += list(touched.values())
        # Registry order, so a source added later sits where a full fetch would put it.
        merged = {**state.get("sources", {}), **fetched}
        state["sources"] = {s.id: merged[s.id] for s in reg.sources if s.id in merged}

    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
    scope = f" ({', '.join(fetched)} only)" if previous is not None else ""
    print(f"fetch complete{scope} -> {state_path}")
    return state_path


# --- clone planning / execution -------------------------------------------------


@dataclass
class Clone:
    repo: str
    git_ref: str
    sparse: list[str]
    name: str
    sha: str = ""

    def as_state(self) -> dict:
        return {
            "repo": self.repo,
            "git_ref": self.git_ref,
            "sha": self.sha,
            "dest": f"repos/{self.name}",
            "sparse": sorted(self.sparse),
        }


def _clone_name(repo: str, git_ref: str) -> str:
    stem = repo.rstrip("/").rsplit("/", 1)[-1]
    if stem.endswith(".git"):
        stem = stem[:-4]
    return f"{stem}@{git_ref}"


def _plan_clones(reg: Registry) -> dict[tuple[str, str], Clone]:
    clones: dict[tuple[str, str], Clone] = {}
    for src in reg.sources:
        if not src.repo:
            continue  # an oedi source: downloaded from a bucket, nothing to clone
        key = (src.repo, src.git_ref)
        if key not in clones:
            clones[key] = Clone(
                repo=src.repo,
                git_ref=src.git_ref,
                sparse=list(src.sparse),
                name=_clone_name(src.repo, src.git_ref),
            )
        else:
            for p in src.sparse:
                if p not in clones[key].sparse:
                    clones[key].sparse.append(p)
    return clones


def _git(dest: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(dest), *args],
        check=True,
        capture_output=True,
        text=True,
    )
    return out.stdout.strip()


def _unshallow(dest: Path) -> None:
    """Give an existing shallow clone its full commit history, keeping it blobless.

    A clone made before commit history mattered here is shallow, and against a shallow
    clone `git log -- <path>` reports the tip commit for every file (see
    extract.doc_dates), so a stale clone would silently date every page the same day.
    """
    if _git(dest, "rev-parse", "--is-shallow-repository") == "true":
        subprocess.run(
            ["git", "-C", str(dest), "fetch", "--unshallow", "--filter=blob:none"],
            check=False,  # a full-history clone is a nicety; failing it must not abort a fetch
            capture_output=True,
            text=True,
        )


def _follow_ref(dest: Path, git_ref: str) -> None:
    """Move an existing clone to what `git_ref` names on origin right now.

    Reading HEAD of a clone left over from an earlier fetch would pin a branch ref at
    whatever commit that run happened to see: the v3 release had to `git pull --ff-only`
    the site clone by hand before fetching. Fetching the ref and checking out FETCH_HEAD
    detached is the same operation for a tag (it resolves to the commit it always did)
    and for a branch (it lands on the remote tip). The blob filter is repeated so the
    fetch stays blobless even if the remote's promisor config was lost; the sparse set
    is reapplied by the caller after the checkout.
    """
    _git(dest, "fetch", "--filter=blob:none", "origin", git_ref)
    _git(dest, "checkout", "--detach", "FETCH_HEAD")


def _ensure_clone(clone: Clone, repos_dir: Path) -> None:
    dest = repos_dir / clone.name
    if (dest / ".git").exists():
        _follow_ref(dest, clone.git_ref)
        if clone.sparse:
            _git(dest, "sparse-checkout", "set", *clone.sparse)
        _unshallow(dest)
        clone.sha = _git(dest, "rev-parse", "HEAD")
        return

    # Blobless, sparse clone pinned to the ref (tag or branch). Full commit history, no
    # --depth: file contents are what is expensive (filtered out until checkout), while the
    # commit graph is what dates each document, and one blobless history is ~1 MB.
    subprocess.run(
        [
            "git", "clone", "--no-checkout",
            "--branch", clone.git_ref, "--filter=blob:none",
            clone.repo, str(dest),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    if clone.sparse:
        _git(dest, "sparse-checkout", "init", "--cone")
        _git(dest, "sparse-checkout", "set", *clone.sparse)
    _git(dest, "checkout")
    clone.sha = _git(dest, "rev-parse", "HEAD")


# --- hashing / per-source fetch --------------------------------------------------


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _matches_exclude(rel: str, exclude_globs: list[str]) -> bool:
    return any(Path(rel).match(pat) for pat in exclude_globs)


def _fetch_docs(src: Source, clone: Clone, clone_dir: Path) -> dict:
    """Hash every file matching the source's doc_glob (respecting exclude_globs)."""
    inputs = []
    for path in sorted(clone_dir.glob(src.doc_glob or "**/*")):
        if not path.is_file():
            continue
        rel = path.relative_to(clone_dir).as_posix()
        if _matches_exclude(rel, src.exclude_globs):
            continue
        inputs.append({"path": rel, "sha256": _sha256_file(path)})
    print(f"  {src.id}: {len(inputs)} files")
    return {"type": src.type, "clone": clone.name, "inputs": inputs}


def _fetch_measures(src: Source, clone: Clone, clone_dir: Path, root: Path) -> dict:
    """Collect internal measure pages and the upgrade map (crosswalk CSV in the clone, or
    the upgrades lookup JSON downloaded from the dataset's host), and download external
    measure PDFs."""
    result: dict = {"type": src.type, "clone": clone.name}

    # Internal measure markdown pages (source of the on-site HTML measure docs).
    internal_pages = []
    index_name = Path(src.index_page).name if src.index_page else None
    internal_md = (
        sorted((clone_dir / src.internal_dir).glob("*.md")) if src.internal_dir else []
    )
    for path in internal_md:
        if path.name == index_name:
            continue  # the index page itself is not a measure doc
        internal_pages.append(
            {"path": path.relative_to(clone_dir).as_posix(), "sha256": _sha256_file(path)}
        )
    result["internal_pages"] = internal_pages

    # Crosswalk CSV (the per-measure versioning anchor).
    crosswalk_path = clone_dir / (src.crosswalk_csv or "")
    if crosswalk_path.is_file():
        result["crosswalk"] = {
            "path": crosswalk_path.relative_to(clone_dir).as_posix(),
            "sha256": _sha256_file(crosswalk_path),
        }
    else:
        result["crosswalk"] = None

    # Upgrades lookup JSON (ResStock's per-release upgrade map, published with the data).
    lookup_gap: dict | None = None
    result["upgrades_lookup"] = None
    if src.upgrades_lookup_url:
        result["upgrades_lookup"], lookup_gap = _download_lookup(
            src.upgrades_lookup_url, root / f"{src.id}_upgrades_lookup.json", root
        )

    # Index page: the authoritative measure -> doc map. Hash it (it drives the build),
    # then use it to find external URLs to download and local PDFs to hash in place.
    index_path = clone_dir / (src.index_page or "")
    urls: list[str] = []
    local_pdfs: list[dict] = []
    if index_path.is_file():
        result["index_page"] = {
            "path": index_path.relative_to(clone_dir).as_posix(),
            "sha256": _sha256_file(index_path),
        }
        text = index_path.read_text(encoding="utf-8", errors="replace")
        urls = sorted(set(PDF_URL_RE.findall(text)))
        refs = parse_index(text, result["index_page"]["path"], src.measure_id_pattern)
        for rel in local_pdf_paths(refs):
            fp = clone_dir / rel
            if fp.is_file():
                local_pdfs.append({"path": rel, "sha256": _sha256_file(fp)})
    else:
        result["index_page"] = None
    result["external_pdf_urls_found"] = len(urls)

    pdf_dir = root / "measure_pdfs"
    downloaded, gaps = _download_pdfs(urls, pdf_dir, root)
    if lookup_gap:
        gaps.append(lookup_gap)
    result["external_pdfs"] = downloaded
    result["local_pdfs"] = local_pdfs
    result["missing"] = gaps
    lookup_note = (
        "" if not src.upgrades_lookup_url
        else ", upgrades lookup fetched" if result["upgrades_lookup"] else ", upgrades lookup UNREACHABLE"
    )
    print(
        f"  {src.id}: {len(internal_pages)} internal pages, "
        f"{len(downloaded)} PDFs downloaded, {len(local_pdfs)} local PDFs, "
        f"{len(gaps)} unreachable{lookup_note}"
    )
    return result


def _download_lookup(url: str, dest: Path, root: Path) -> tuple[dict | None, dict | None]:
    """Download the upgrades lookup JSON to `dest`, hashed like every other input.

    Returns (state entry, gap): the entry {url, path, sha256} on success and no gap, or
    no entry and a gap record when the host cannot be reached or the body is not a JSON
    object. A missing lookup is a fetch gap the build then reports, not a crash here.
    """
    try:
        with httpx.Client(follow_redirects=True, timeout=60.0) as client:
            resp = client.get(url)
            resp.raise_for_status()
            data = resp.content
        if not isinstance(json.loads(data.decode("utf-8")), dict):
            raise ValueError("body is not a JSON object")
    except Exception as exc:  # unreachable or malformed: a gap, not fatal
        return None, {"url": url, "status": "error", "note": str(exc)[:200]}
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return {
        "url": url,
        "path": dest.relative_to(root).as_posix(),
        "sha256": hashlib.sha256(data).hexdigest(),
    }, None


def _download_pdfs(urls: list[str], pdf_dir: Path, root: Path) -> tuple[list[dict], list[dict]]:
    if not urls:
        return [], []
    pdf_dir.mkdir(parents=True, exist_ok=True)
    downloaded, gaps = [], []
    by_sha: dict[str, str] = {}  # content sha256 -> rel path (mirror dedupe)
    used_names: set[str] = set()
    with httpx.Client(follow_redirects=True, timeout=60.0) as client:
        for url in urls:
            try:
                resp = client.get(url)
                resp.raise_for_status()
                data = resp.content
            except Exception as exc:  # network/HTTP failures are gaps, not fatal
                gaps.append({"url": url, "status": "error", "note": str(exc)[:200]})
                continue
            sha = hashlib.sha256(data).hexdigest()
            if sha in by_sha:
                # A different URL already served byte-identical content (host mirror):
                # record this URL against the same file rather than a second copy.
                downloaded.append(
                    {"url": url, "path": by_sha[sha], "sha256": sha,
                     "status": "ok", "note": "duplicate content"}
                )
                continue
            name = _unique_name(_pdf_filename(url), sha, used_names)
            used_names.add(name)
            dest = pdf_dir / name
            dest.write_bytes(data)
            rel = dest.relative_to(root).as_posix()
            by_sha[sha] = rel
            downloaded.append({"url": url, "path": rel, "sha256": sha, "status": "ok"})
    return downloaded, gaps


def _pdf_filename(url: str) -> str:
    stem = url.rsplit("/", 1)[-1].split("?", 1)[0]
    return stem if stem.lower().endswith(".pdf") else stem + ".pdf"


def _unique_name(base: str, sha: str, used: set[str]) -> str:
    """Keep the natural basename unless it's taken by different content, then salt it."""
    if base not in used:
        return base
    stem = base[:-4] if base.lower().endswith(".pdf") else base
    return f"{stem}.{sha[:8]}.pdf"


# --- OEDI data lake -----------------------------------------------------------------

OEDI_DIRNAME = "oedi"  # raw/<product>/<release>/oedi/<source id>/<path under base_url>

_S3_NS = "{http://s3.amazonaws.com/doc/2006-03-01/}"

# Bounds on the bucket walk. A release holds millions of objects; the listing is a map of
# its folders with one real example per kind of file, not an inventory.
WALK_MAX_PAGES = 5  # pages of 1,000 entries read to count one folder's files or values
WALK_MAX_REQUESTS = 600  # list requests for one whole walk
WALK_MAX_DEPTH = 12
WALK_MAX_NAMED_DIRS = 16  # named (non-partition) subfolders walked in one folder
WALK_LIST_ALL_FILES = 20  # a folder with this many files or fewer names every one


def oedi_raw_dir(root: Path, source_id: str) -> Path:
    """Where an oedi source's downloaded files live under raw/<product>/<release>/."""
    return root / OEDI_DIRNAME / source_id


def _bucket_endpoint(base_url: str) -> tuple[str, str]:
    """(bucket endpoint, key prefix) of a virtual-hosted S3 folder URL.

    https://oedi-data-lake.s3.amazonaws.com/a/b/ -> ("https://oedi-data-lake.s3.amazonaws.com/",
    "a/b/"). The endpoint is what list requests go to; the prefix is what they ask for.
    """
    u = urlsplit(base_url)
    return f"{u.scheme}://{u.netloc}/", unquote(u.path.lstrip("/"))


def bucket_list_url(base_url: str) -> str:
    """The public list request for the folder at `base_url`: its files and subfolders."""
    endpoint, prefix = _bucket_endpoint(base_url)
    return f"{endpoint}?list-type=2&delimiter=/&prefix={quote(prefix, safe='/=')}"


def _iso_date(http_or_iso: str | None) -> str | None:
    """YYYY-MM-DD from an HTTP Last-Modified header or an S3 ISO timestamp."""
    if not http_or_iso:
        return None
    try:
        return parsedate_to_datetime(http_or_iso).astimezone(timezone.utc).date().isoformat()
    except (TypeError, ValueError):
        pass
    try:
        return datetime.fromisoformat(http_or_iso.replace("Z", "+00:00")).date().isoformat()
    except ValueError:
        return None


def _fetch_oedi(src: Source, root: Path) -> dict:
    """Download an oedi source's files, and walk the bucket if it asks for a folder listing.

    Each file's record carries the two links its document will be published with:
    `source_url`, the object URL with the S3 version id the bytes were served under (the
    bucket keeps versions, so that URL returns the same bytes after the file is replaced),
    and `publication_url`, the plain object URL a reader opens. A file that cannot be
    fetched is a recorded gap, not a crash, as an unreachable PDF is.
    """
    dest_dir = oedi_raw_dir(root, src.id)
    inputs: list[dict] = []
    gaps: list[dict] = []
    with httpx.Client(follow_redirects=True, timeout=60.0) as client:
        for rel in src.files:
            url = src.base_url + quote(rel, safe="/=")
            try:
                resp = client.get(url)
                resp.raise_for_status()
                data = resp.content
            except Exception as exc:  # unreachable: a gap, not fatal
                gaps.append({"url": url, "status": "error", "note": str(exc)[:200]})
                continue
            dest = dest_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            version = resp.headers.get("x-amz-version-id")
            pinned = version and version != "null"
            inputs.append({
                "path": rel,
                "sha256": hashlib.sha256(data).hexdigest(),
                "bytes": len(data),
                "source_url": f"{url}?versionId={quote(version, safe='')}" if pinned else url,
                "publication_url": url,
                "version_id": version if pinned else None,
                "last_modified": _iso_date(resp.headers.get("last-modified")),
            })
        if src.folder_listing:
            list_url = bucket_list_url(src.base_url)
            try:
                listing = walk_bucket(client, src.base_url)
            except Exception as exc:  # the bucket could not be listed: a gap, not fatal
                gaps.append({"url": list_url, "status": "error", "note": str(exc)[:200]})
            else:
                data = (json.dumps(listing, indent=1) + "\n").encode("utf-8")
                dest = dest_dir / src.folder_listing
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
                inputs.append({
                    "path": src.folder_listing,
                    "sha256": hashlib.sha256(data).hexdigest(),
                    "bytes": len(data),
                    "source_url": list_url,
                    "publication_url": src.browse_url,
                    "generated": "bucket walk",
                    "last_modified": listing["listed"],
                    "list_requests": listing["list_requests"],
                })
    print(
        f"  {src.id}: {len(inputs)} data lake file(s) from {src.base_url}, "
        f"{len(gaps)} unreachable"
    )
    return {
        "type": src.type,
        "clone": None,
        "base_url": src.base_url,
        "inputs": inputs,
        "missing": gaps,
    }


def _list_page(client, endpoint: str, prefix: str, token: str | None = None) -> dict:
    """One page (at most 1,000 entries) of a folder: its files, its subfolders, and the
    token for the next page when there is one."""
    params = {"list-type": "2", "delimiter": "/", "prefix": prefix, "max-keys": "1000"}
    if token:
        params["continuation-token"] = token
    resp = client.get(endpoint, params=params)
    resp.raise_for_status()
    root = ET.fromstring(resp.content)
    files = [
        {
            "key": c.findtext(f"{_S3_NS}Key") or "",
            "bytes": int(c.findtext(f"{_S3_NS}Size") or 0),
            "last_modified": _iso_date(c.findtext(f"{_S3_NS}LastModified")),
        }
        for c in root.findall(f"{_S3_NS}Contents")
    ]
    dirs = [p.findtext(f"{_S3_NS}Prefix") or "" for p in root.findall(f"{_S3_NS}CommonPrefixes")]
    truncated = (root.findtext(f"{_S3_NS}IsTruncated") or "").strip().lower() == "true"
    return {
        "files": files,
        "dirs": dirs,
        "next": root.findtext(f"{_S3_NS}NextContinuationToken") if truncated else None,
    }


def _file_kind(name: str) -> str:
    """The suffix that says what a file is: `.csv`, `.parquet`, and `.csv.gz` / `.osm.gz`
    for a compressed one. A name with no dot is its own kind."""
    parts = name.rsplit("/", 1)[-1].split(".")
    if len(parts) < 2:
        return name.rsplit("/", 1)[-1]
    if parts[-1] in ("gz", "zip", "bz2") and len(parts) > 2:
        return "." + ".".join(parts[-2:])
    return "." + parts[-1]


def walk_bucket(client, base_url: str) -> dict:
    """A bounded map of the bucket folder at `base_url`: its tree, with real example keys.

    Every folder is listed with the `/` delimiter, so one request returns its own files and
    its subfolders and never descends into the millions of objects below. What is recorded
    for a folder:

      files        how many it holds directly (a lower bound when there are more than
                   WALK_MAX_PAGES x 1,000) and examples: every file when there are few, else
                   the first of each kind (suffix) in key order;
      partition    when its subfolders are all `name=value` (upgrade=0, state=AK): the name,
                   how many values, the first few and the last. Only the first value is
                   walked: the folders are alike by construction, and there are thousands;
      folders      otherwise the subfolder names, each walked in turn.

    Nothing here is inferred: every key in the result was returned by the bucket. The date
    of the walk is part of the result, because the listing is a statement about that day.
    """
    endpoint, base_prefix = _bucket_endpoint(base_url)
    requests = 0

    def list_dir(prefix: str) -> tuple[list[dict], list[str], bool]:
        nonlocal requests
        files: list[dict] = []
        dirs: list[str] = []
        token: str | None = None
        for _ in range(WALK_MAX_PAGES):
            requests += 1
            page = _list_page(client, endpoint, prefix, token)
            files += [f for f in page["files"] if f["key"] != prefix]  # not the folder marker
            dirs += page["dirs"]
            token = page["next"]
            if not token:
                return files, dirs, True
        return files, dirs, False

    def examples(files: list[dict]) -> list[dict]:
        if len(files) <= WALK_LIST_ALL_FILES:
            picked = files
        else:
            seen: dict[str, dict] = {}
            for f in files:
                seen.setdefault(_file_kind(f["key"]), f)
            picked = list(seen.values())[:6]
        return [
            {"key": f["key"][len(base_prefix):], "bytes": f["bytes"], "last_modified": f["last_modified"]}
            for f in picked
        ]

    def walk(prefix: str, depth: int) -> dict:
        node: dict = {"path": prefix[len(base_prefix):]}
        if requests >= WALK_MAX_REQUESTS or depth > WALK_MAX_DEPTH:
            node["not_walked"] = "walk limit reached"
            return node
        files, dirs, complete = list_dir(prefix)
        kinds: dict[str, int] = {}
        for f in files:
            kinds[_file_kind(f["key"])] = kinds.get(_file_kind(f["key"]), 0) + 1
        node["files"] = {
            "count": len(files),
            "complete": complete,
            "kinds": dict(sorted(kinds.items())),
            "examples": examples(files),
        }
        names = [d[len(prefix):].rstrip("/") for d in dirs]
        if names and all("=" in n and not n.startswith("=") for n in names) and len(
            {n.split("=", 1)[0] for n in names}
        ) == 1:
            values = [n.split("=", 1)[1] for n in names]
            shown = values if len(values) <= 6 else values[:4]
            node["partition"] = {
                "name": names[0].split("=", 1)[0],
                "count": len(values),
                "complete": complete,
                "first_values": shown,
                "last_value": values[-1] if complete and len(values) > len(shown) else None,
                "walked_value": values[0],
            }
            node["folders"] = [walk(dirs[0], depth + 1)]
        elif names:
            node["folder_names"] = names
            node["folders"] = [walk(d, depth + 1) for d in dirs[:WALK_MAX_NAMED_DIRS]]
            if len(dirs) > WALK_MAX_NAMED_DIRS:
                node["folders_not_walked"] = names[WALK_MAX_NAMED_DIRS:]
        return node

    tree = walk(base_prefix, 0)
    return {
        "schema": 1,
        "listed": datetime.now(timezone.utc).date().isoformat(),
        "base_url": base_url,
        "list_url": bucket_list_url(base_url),
        "limits": {
            "pages_per_folder": WALK_MAX_PAGES,
            "entries_per_page": 1000,
            "named_folders_walked": WALK_MAX_NAMED_DIRS,
        },
        "list_requests": requests,
        "tree": tree,
    }
