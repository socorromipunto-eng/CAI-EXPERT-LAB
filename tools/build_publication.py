"""Export an exact Git index snapshot as a Markdown-first review directory."""
import argparse
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

EXCLUDED = {".pdf", ".docx", ".doc", ".pptx", ".xlsx"}


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def local_path(root, source, target):
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or parsed.query or not parsed.path:
        raise ValueError(f"Not a local resource: {source}: {target}")
    candidate = (source.parent / unquote(parsed.path)).resolve()
    if not candidate.is_relative_to(root) or not candidate.is_file():
        raise ValueError(f"Missing or outside repository: {source}: {target}")
    return candidate


def build(root, output):
    root = root.resolve()
    if Path(git(root, "rev-parse", "--show-toplevel").decode().strip()).resolve() != root:
        raise ValueError("Use repository root")
    head = git(root, "rev-parse", "HEAD").decode().strip()
    staged = git(root, "ls-files", "--stage", "-z")
    # The index is authoritative: do not copy untracked or unstaged files.
    entries = []
    seen = set()
    for item in staged.split(b"\0"):
        if not item:
            continue
        header, raw = item.split(b"\t", 1)
        mode, oid, stage = header.decode("ascii").split()
        name = raw.decode("utf-8")
        path = PurePosixPath(name)
        if (stage != "0" or mode not in {"100644", "100755"} or path.is_absolute()
                or ".." in path.parts or "\\" in name
                or any(part.casefold() == ".git" or ":" in part for part in path.parts)
                or name.casefold() in seen):
            raise ValueError(f"Unsupported index entry: {name}")
        seen.add(name.casefold())
        entries.append((name, oid))
    if "readme.md" not in seen:
        raise ValueError("README.md absent from index")
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    edition = Path(tempfile.mkdtemp(prefix="CAI-markdown-", dir=output))
    source = edition / "source"
    source.mkdir()
    manifest = {}
    excluded = {}
    for relative, oid in entries:
        data = git(root, "cat-file", "blob", oid)
        if PurePosixPath(relative).suffix.casefold() in EXCLUDED:
            excluded[relative] = {"git_blob": oid, "sha256": digest(data)}
            continue
        destination = source.joinpath(*PurePosixPath(relative).parts)
        if not destination.resolve().is_relative_to(source.resolve()):
            raise ValueError(f"Path outside export: {relative}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open("xb") as f:
            f.write(data)
        manifest[relative] = {"git_blob": oid, "sha256": digest(data)}
    if staged != git(root, "ls-files", "--stage", "-z") or head != git(root, "rev-parse", "HEAD").decode().strip():
        raise RuntimeError("Index or HEAD changed; no successful receipt issued")
    for relative, evidence in manifest.items():
        if digest((source / relative).read_bytes()) != evidence["sha256"]:
            raise RuntimeError(f"Export hash mismatch: {relative}")
    md = sorted(p for p in manifest if p.endswith(".md"))
    idx = ["# CAI-EXPERT-LAB — Markdown review snapshot", "",
           "Index bytes, not unstaged working files. Research review only; HOLD.",
           "", "[Repository README](source/README.md)", "",
           f"Source HEAD: `{head}`", "", "## Markdown sources", ""]
    idx.extend(f"- [{p}](source/{p.replace(' ', '%20')})" for p in md)
    idx.extend(["", "## Historical non-Markdown publications excluded", "",
                "Retained in Git; not copied or declared canonical. Links to these files may not resolve offline."])
    idx.extend(f"- `{p}` — SHA-256 `{v['sha256']}`" for p, v in excluded.items())
    (edition / "INDEX.md").write_text("\n".join(idx) + "\n", encoding="utf-8")
    receipt = {"status": "MARKDOWN_REVIEW_ONLY", "source_head": head,
               "index_listing_sha256": digest(staged), "markdown_sources": len(md),
               "files": manifest, "historical_excluded": excluded}
    with (edition / "result.json").open("x", encoding="utf-8") as f:
        json.dump(receipt, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"MARKDOWN REVIEW: {len(md)} Markdown sources, {len(manifest)} files; {len(excluded)} legacy exclusions")
    print(edition)
    return edition


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    build(args.root, args.output or args.root / "output")
