"""Absolute URLs for where a document's source lives and where its publication lives.

A consumer who fetched one Markdown file over HTTPS has no clone, no manifest and no map,
so anything it needs in order to cite the file has to be written into the file (W2.1) or
be one fetch away in the manifest (W2.2). Two links do that:

  source_url       the upstream file at the commit the corpus was built from -- a GitHub
                   file URL carrying the commit hash, so it resolves to the same bytes
                   next year. For a document fetched from OSTI it is the OSTI URL. For a
                   file from the OEDI data lake it is the object's URL with the S3 version
                   id it was served under, which the bucket keeps after the file is replaced.
  publication_url  the human-readable publication a reader should be sent to: the live
                   product-site page for a site page, the file the site serves for a
                   site-served PDF, the release's reference-documentation PDF for a
                   technical-reference chapter, the OSTI URL for an OSTI report, and for a
                   data lake file the object's plain URL (for the folder listing, the data
                   lake's folder viewer).

Everything here is pure string building from facts the build already holds (the clone
record's repo and sha, the source registry's site_url / publication_url, the fetch
state's PDF URLs). Nothing is fetched; test_links_network.py is where the URLs are proven
to resolve.
"""

from __future__ import annotations

from urllib.parse import quote

_GITHUB = "https://github.com/"


def _quote_path(path: str) -> str:
    """Percent-encode a repo-relative path for use in a URL, keeping the slashes."""
    return quote(path.strip("/"), safe="/")


def repo_web_url(repo: str) -> str:
    """The browsable URL of a clone URL: strip `.git`, normalise a scheme-less owner/name."""
    repo = repo.strip().rstrip("/")
    if repo.endswith(".git"):
        repo = repo[: -len(".git")]
    if repo.startswith("git@github.com:"):
        repo = _GITHUB + repo[len("git@github.com:"):]
    elif "://" not in repo:
        repo = _GITHUB + repo.lstrip("/")
    return repo


def repo_file_url(repo: str, sha: str, path: str) -> str:
    """GitHub file URL at an exact commit: .../blob/<sha>/<path>.

    The sha, not the branch or tag name, so the link cannot move when upstream rewrites
    a tag or advances a branch.
    """
    if not sha:
        raise ValueError(f"repo_file_url: no commit sha for {repo} / {path}")
    return f"{repo_web_url(repo)}/blob/{sha}/{_quote_path(path)}"


def site_file_url(site_url: str, path: str) -> str:
    """URL of a file the site serves as-is (a PDF under assets/, an image)."""
    return f"{site_url.rstrip('/')}/{_quote_path(path)}"


def site_page_url(site_url: str, source_path: str) -> str:
    """URL of the rendered page for a Jekyll source file: docs/a/b.md -> docs/a/b.html.

    Holds for every page in the ComStock site repo because none sets its own permalink
    (to be confirmed for the ResStock site at its first build); a page that did would need
    a registry override rather than this rule.
    """
    path = source_path.strip("/")
    if path.endswith(".md"):
        path = path[: -len(".md")] + ".html"
    return site_file_url(site_url, path)


def is_absolute_https(url: str | None) -> bool:
    return isinstance(url, str) and url.startswith("https://") and len(url) > len("https://")


def canonical_url(src, urls: list[str], what: str) -> str:
    """The one URL a file linked under several spellings is recorded as.

    Each spelling is mapped through the source's `canonical_urls`; exactly one canonical
    must come out. Two spellings with no declared relation is an error, not a coin toss:
    the index page linking one OSTI report as both www.nlr.gov and docs.nlr.gov is a fact
    about upstream the registry has to state, so a reader never sees the corpus cite the
    same document two ways.
    """
    aliases = getattr(src, "canonical_urls", {}) or {}
    canon = {aliases.get(u, u) for u in urls}
    if len(canon) != 1:
        raise ValueError(
            f"{src.id}: {what} is linked under {len(canon)} URLs with no canonical declared "
            f"in the registry's canonical_urls: {sorted(canon)}"
        )
    return canon.pop()


def clone_for(src_state: dict, clones: list[dict]) -> dict | None:
    """The clone record a source's documents came out of (matched on its dest dir)."""
    dest = src_state.get("clone")
    for c in clones:
        if c.get("dest") == f"repos/{dest}" or c.get("dest") == dest:
            return c
    return None


def artifact_urls(source_path: str, src, src_state: dict, clone: dict | None) -> tuple[str, str]:
    """(source_url, publication_url) for one document of a registry source `src`.

    A PDF fetched from an external URL (an OSTI report) has that URL as both: it is where
    the bytes came from and where a reader should be sent. Everything else came out of a
    clone, so its source is the file at the clone's commit, and its publication is the
    live site page (markdown), the file the site serves (any other repo file), or, for a
    latex source, the one publication the registry names for all its chapters.
    """
    if src.type == "oedi":
        # Fetch resolved both when it downloaded the file: the version id comes from the
        # response that carried the bytes, so it cannot be rebuilt here (see fetch._fetch_oedi).
        for e in src_state.get("inputs") or []:
            if e.get("path") == source_path:
                return e["source_url"], e["publication_url"]
        raise ValueError(f"{src.id}: no fetch record for {source_path}; cannot build source_url")
    external = [e["url"] for e in src_state.get("external_pdfs", []) if e.get("path") == source_path and e.get("url")]
    if external:
        url = canonical_url(src, external, source_path)
        return url, url
    if not clone:
        raise ValueError(f"{src.id}: no clone record for {source_path}; cannot build source_url")
    source_url = repo_file_url(clone["repo"], clone.get("sha", ""), source_path)
    if src.type == "latex":
        publication_url = src.publication_url or ""
    elif source_path.endswith(".md"):
        publication_url = site_page_url(src.site_url or "", source_path)
    else:
        publication_url = site_file_url(src.site_url or "", source_path)
    return source_url, publication_url
