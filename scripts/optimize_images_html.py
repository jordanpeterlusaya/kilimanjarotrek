#!/usr/bin/env python3
"""Inject AVIF/WebP srcset into <picture> blocks that only have a raw <img>."""
from __future__ import annotations
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESP = ROOT / "images" / "resp"

# width ladders by basename
HERO_WIDTHS = [480, 800, 1200, 1600, 1920]
MAP_WIDTHS = [480, 800, 1024]
DEFAULT_WIDTHS = [480, 800, 1000]

IMG_RE = re.compile(
    r"(<picture>\s*)(?:(?:<source\b[^>]*>\s*)*)(<img\b([^>]*?)\bsrc=[\"']([^\"']+)[\"']([^>]*)>)(\s*</picture>)",
    re.I | re.S,
)

def widths_for(base: str) -> list[int]:
    if base == "hero-video-poster":
        return HERO_WIDTHS
    if base == "lemosho-map":
        return MAP_WIDTHS
    return DEFAULT_WIDTHS

def available(base: str, widths: list[int], ext: str) -> list[int]:
    out = []
    for w in widths:
        if (RESP / f"{base}-{w}.{ext}").exists():
            out.append(w)
    return out

def default_sizes(src: str, attrs: str) -> str:
    # package cards / grid photos
    if "pkg-card" in attrs or "pkg-detail" in attrs:
        return "(max-width: 799px) 100vw, (max-width: 1199px) 50vw, 33vw"
    if "page-hero" in attrs or "hero__poster" in attrs:
        return "100vw"
    if "lemosho-map" in src or "map-frame" in attrs:
        return "(max-width: 899px) 100vw, min(560px, 48vw)"
    if "intro-photo" in attrs or "photo-frame" in attrs:
        return "(max-width: 899px) 100vw, (max-width: 1200px) 48vw, 560px"
    return "(max-width: 799px) 100vw, (max-width: 1200px) 50vw, 560px"

def build_sources(src: str, prefix: str, sizes: str) -> str | None:
    name = Path(src).name
    m = re.match(r"(.+)\.(jpe?g|png)$", name, re.I)
    if not m:
        return None
    base = m.group(1)
    widths = widths_for(base)
    avif_w = available(base, widths, "avif")
    webp_w = available(base, widths, "webp")
    if not avif_w and not webp_w:
        return None
    parts = []
    if avif_w:
        srcset = ", ".join(f"{prefix}images/resp/{base}-{w}.avif {w}w" for w in avif_w)
        parts.append(f'<source type="image/avif" srcset="{srcset}" sizes="{sizes}">')
    if webp_w:
        srcset = ", ".join(f"{prefix}images/resp/{base}-{w}.webp {w}w" for w in webp_w)
        parts.append(f'<source type="image/webp" srcset="{srcset}" sizes="{sizes}">')
    return "\n      ".join(parts)

def rewrite_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    # path prefix for images relative to this html file
    depth = len(path.relative_to(ROOT).parts) - 1
    prefix = "../" * depth if depth else ""

    changed = False

    def repl(match: re.Match) -> str:
        nonlocal changed
        open_pic, img_tag, pre, src, post, close = match.groups()
        # Skip if sources already present in original match group - the regex already stripped sources
        # Rebuild always from available resp files so we refresh incomplete pictures
        # Infer sizes from surrounding context: look a bit before in full text is hard; use class on img
        sizes = default_sizes(src, pre + " " + post)
        # better sizes for homepage hero poster
        if "hero__poster" in pre + post or "hero-video-poster" in src:
            sizes = "100vw"
        sources = build_sources(src, prefix, sizes)
        if not sources:
            return match.group(0)
        # Ensure width/height/decoding present when missing is out of scope; keep img as-is
        new = f"{open_pic}{sources}\n      {img_tag}{close}"
        if new != match.group(0):
            changed = True
        return new

    # First strip existing source tags inside picture so we can rewrite cleanly
    def strip_and_rebuild(m: re.Match) -> str:
        inner = m.group(1)
        # extract img
        img_m = re.search(r"<img\b[^>]*>", inner, re.I)
        if not img_m:
            return m.group(0)
        img = img_m.group(0)
        src_m = re.search(r"src=[\"']([^\"']+)[\"']", img, re.I)
        if not src_m:
            return m.group(0)
        src = src_m.group(1)
        sizes = default_sizes(src, img)
        if "hero__poster" in img or "hero-video-poster" in src:
            sizes = "100vw"
        # map sizes for lemosho
        if "lemosho-map" in src:
            sizes = "(max-width: 899px) 100vw, (max-width: 1200px) 48vw, 560px"
        # journey feature splits already use specific sizes in kilimanjaro - keep a good default
        if "journey-" in src or "snow-ridge" in src or "scree-porters" in src or "aerial-crater" in src or "crater-sun" in src or "glacier-shadow" in src or "summit-path" in src or "savanna-peaks" in src:
            sizes = "(max-width: 899px) 100vw, (max-width: 1200px) 48vw, 560px"
        if "page-hero" in path.name or True:
            # page heroes are full bleed
            pass
        sources = build_sources(src, prefix, sizes)
        if not sources:
            return m.group(0)
        rebuilt = f"<picture>\n      {sources}\n      {img}\n    </picture>"
        return rebuilt

    new_text = re.sub(r"<picture>(.*?)</picture>", strip_and_rebuild, text, flags=re.I | re.S)
    if new_text != text:
        path.write_text(new_text, encoding="utf-8")
        return True
    return False

def main():
    files = list(ROOT.rglob("*.html"))
    n = 0
    for f in files:
        if rewrite_file(f):
            print("updated", f.relative_to(ROOT))
            n += 1
    print(f"done, {n} files")

if __name__ == "__main__":
    main()
