"""Build a review-only compilation from tracked Markdown, without network images."""
import argparse
import hashlib
import json
import shutil
import subprocess
import tempfile
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET


def command(*args, input_text=None, cwd=None):
    result = subprocess.run(args, input=input_text, cwd=cwd, encoding="utf-8",
                            capture_output=True)
    if result.returncode != 0:
        raise RuntimeError(f"{args[0]} failed with code {result.returncode}: {result.stderr.strip()}")
    return result.stdout


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def walk(value):
    if isinstance(value, dict):
        if "t" in value:
            yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for item in value:
            yield from walk(item)


def local_path(root, source, target):
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or parsed.query or not parsed.path:
        raise ValueError(f"Not a local resource: {source}: {target}")
    candidate = (source.parent / unquote(parsed.path)).resolve()
    if not candidate.is_relative_to(root) or not candidate.is_file():
        raise ValueError(f"Missing or outside repository: {source}: {target}")
    return candidate


def word_counts(docx):
    with zipfile.ZipFile(docx) as z:
        xml = ET.fromstring(z.read("word/document.xml"))
        ns = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
        return len([p for p in z.namelist() if p.startswith("word/media/")]), len(xml.findall(".//a:blip", ns))


def build(root, output):
    root = root.resolve()
    for tool in ("git", "pandoc", "inkscape"):
        if not shutil.which(tool):
            raise RuntimeError(f"Required tool unavailable: {tool}")
    tracked = command("git", "-C", str(root), "ls-files", "-z").split("\0")
    files = sorted(set(p for p in tracked if p.endswith(".md") and p != "LICENSE.md"))
    files = ["README.md"] + [p for p in files if p != "README.md"] + ["LICENSE.md"]
    output.mkdir(parents=True, exist_ok=True)
    edition = Path(tempfile.mkdtemp(prefix="CAI-review-", dir=output)).resolve()
    media = edition / "media"
    media.mkdir()
    blocks, images, checksums = [], Counter(), {}
    rendered = {}
    api_version = None
    for relative in files:
        source = root / relative
        if not source.is_file() or source.resolve() != source:
            raise ValueError(f"Missing or redirected source: {relative}")
        checksums[relative] = digest(source)
        data = json.loads(command("pandoc", "--from=gfm", "--to=json", "--fail-if-warnings", str(source)))
        api_version = data["pandoc-api-version"]
        prefix = "source-" + hashlib.sha256(relative.encode()).hexdigest()[:16]
        blocks.append({"t": "Header", "c": [1, [prefix, [], []], [{"t": "Str", "c": relative}]]})
        for node in walk(data["blocks"]):
            if node["t"] == "Header":
                node["c"][0] = min(6, node["c"][0] + 1)
                node["c"][1][0] = prefix + "-" + node["c"][1][0]
            if node["t"] == "Link":
                target = node["c"][-1][0]
                if target.startswith("#"):
                    node["c"][-1][0] = "#" + prefix + "-" + target[1:]
                elif not urlsplit(target).scheme and not target.startswith("//"):
                    # Preserve provenance without inventing a published URL for a candidate.
                    path, sep, anchor = target.partition("#")
                    candidate = (source.parent / unquote(path)).resolve()
                    if candidate.is_relative_to(root):
                        repo_path = candidate.relative_to(root).as_posix()
                        if repo_path in files:
                            dest = "source-" + hashlib.sha256(repo_path.encode()).hexdigest()[:16]
                            node["c"][-1][0] = "#" + dest + ("-" + anchor if sep else "")
                        else:
                            node["c"][-1][0] = "../../" + repo_path + ("#" + anchor if sep else "")
            if node["t"] != "Image":
                continue
            target = node["c"][-1][0]
            if relative == "README.md" and target.startswith("https://github.com/socorromipunto-eng/CAI-EXPERT-LAB/actions/workflows/"):
                # A live CI badge is not evidence in a static, offline edition.
                node["t"], node["c"] = "Str", "[Live CI badge omitted; see repository workflow link.]"
                continue
            asset = local_path(root, source, target)
            asset_rel = asset.relative_to(root).as_posix()
            if asset_rel not in tracked or asset.suffix.lower() != ".svg":
                raise ValueError(f"Unsupported or untracked image: {asset_rel}")
            images[asset_rel] += 1
            if asset not in rendered:
                checksums[asset_rel] = digest(asset)
                dest = media / (hashlib.sha256(asset_rel.encode()).hexdigest()[:16] + ".png")
                # Repository-controlled SVG only; reject external resource references.
                svg = ET.parse(asset)
                for elem in svg.iter():
                    for key, val in elem.attrib.items():
                        if key.rsplit("}", 1)[-1] == "href" and not val.startswith("#"):
                            raise ValueError(f"External SVG resource: {asset_rel}")
                command("inkscape", str(asset), "--export-type=png", f"--export-filename={dest}", "--export-width=1800")
                if not dest.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
                    raise ValueError(f"Invalid PNG: {asset_rel}")
                rendered[asset] = dest
            node["c"][-1][0] = rendered[asset].relative_to(edition).as_posix()
        blocks.extend(data["blocks"])
    expected_assets = {p for p in tracked if p.startswith("labs/ai/sector-mcp/diagrams/") and p.endswith(".svg")}
    if len(expected_assets) != 16 or set(images) != expected_assets or set(images.values()) != {3}:
        raise ValueError(f"Expected all 16 sector diagrams in three views each; observed {dict(images)}")
    document = {"pandoc-api-version": api_version, "meta": {
        "title": {"t": "MetaString", "c": "CAI-EXPERT-LAB — Repository review compilation"},
        "subtitle": {"t": "MetaString", "c": "Research preview; review copy, not a filing or approved release"},
        "author": {"t": "MetaString", "c": "Antonio José Socorro Marín"},
    }, "blocks": blocks}
    ast = edition / "review.json"
    ast.write_text(json.dumps(document, ensure_ascii=False), encoding="utf-8")
    docx = edition / "CAI-EXPERT-LAB-Review.docx"
    command("pandoc", "--from=json", "--to=docx", "--standalone", "--toc",
            "--toc-depth=3", "--number-sections", "--fail-if-warnings",
            str(ast), "-o", str(docx), cwd=edition)
    media_count, draw_count = word_counts(docx)
    if media_count != len(rendered) or draw_count != sum(images.values()):
        raise ValueError(f"Word media mismatch: {media_count} / {draw_count}")
    receipt = {
        "status": "REVIEW_COMPILATION_ONLY",
        "source_head": command("git", "-C", str(root), "rev-parse", "HEAD").strip(),
        "working_tree_status": command("git", "-C", str(root), "status", "--porcelain", "--untracked-files=no"),
        "markdown_sources": len(files), "source_sha256": checksums,
        "diagram_occurrences": dict(images), "embedded_media": media_count,
        "embedded_placements": draw_count, "docx_sha256": digest(docx),
        "pandoc_version": command("pandoc", "--version").splitlines()[0],
        "inkscape_version": command("inkscape", "--version").strip(),
        "limitations": "No filing, copyright determination, content validation or release approval. Mermaid blocks are source text.",
    }
    (edition / "result.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"REVIEW COMPILATION: {len(files)} Markdown sources, {media_count} images, {draw_count} placements")
    print(edition)
    return edition


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    build(args.root, args.output or args.root / "output")
