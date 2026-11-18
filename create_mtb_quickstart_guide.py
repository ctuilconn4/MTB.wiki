"""
Stitches the MTB GitHub wiki pages into one document.

Usage:
    python stitch_wiki.py [wiki_dir] [output_file]

    wiki_dir     - optional path to the wiki folder (default: folder containing this script)
    output_file  - optional output path (default: MTB 2.0 Quickstart Guide.pdf)

PDF output uses Microsoft Edge or Google Chrome headless print-to-PDF.
"""
import html
import base64
import mimetypes
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
from datetime import date
from pathlib import Path

DOCUMENT_TITLE = "MTB 2.0 Quickstart Guide"
DEFAULT_OUTPUT_FILE = Path(f"{DOCUMENT_TITLE}.pdf")
SCRIPT_DIR = Path(__file__).resolve().parent
COVER_GRAPHIC_FILE = SCRIPT_DIR / "MTB_workflow.svg"
ENERGINET_LOGO_FILE = SCRIPT_DIR / "Energinet_28203.png"
BROWSER_CANDIDATES = [
    "chrome",
    "google-chrome",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "msedge",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
]

# Pages stitched in this order; _Footer.md is excluded (appended once at end)
PAGE_ORDER = [
    "Home.md",
    "1.-Quickstart-Testcases-Workbook-Guide.md",
    "2.-Quickstart-PowerFactory-Guide.md",
    "3.-Quickstart-PSCAD-Guide.md",
    "4.-Quickstart-Plotter-Guide.md",
    "5.-Quickstart-Guide-Curve-Generation.md",
    "6.-Quickstart-Cursor-Metrics.md",
    "7.-Quickstart-Python-Utility-Scripts.md",
    "A.-Working-with-.psout-files.md",
    "../MTB/CHANGELOG.md",
]

FOOTER_FILE = "_Footer.md"

# Table of contents lists headings (H1), sub-headings (H2) and sub-sub-headings (H3)
TOC_MAX_LEVEL = 3

# Override the top-level heading shown in the TOC for appendix pages, whose
# on-page title already carries the letter (e.g. "A. Working with .psout files").
TOC_TITLE_OVERRIDES = {
    "A.-Working-with-.psout-files.md": "Appendix A: Working with .psout files",
    "../MTB/CHANGELOG.md": "Appendix B: Changelog",
}


def has_wiki_pages(path: Path) -> bool:
    """Return True if path looks like the MTB wiki folder."""
    return any((path / page).exists() for page in PAGE_ORDER)


def resolve_wiki_dir(candidate: Path | None) -> Path:
    """Resolve wiki_dir robustly when the script is run from repo root or from wiki/."""
    if candidate is None:
        return SCRIPT_DIR

    candidate = candidate.expanduser()
    if has_wiki_pages(candidate):
        return candidate

    if not candidate.is_absolute():
        from_script_dir = SCRIPT_DIR / candidate
        if has_wiki_pages(from_script_dir):
            return from_script_dir

    if candidate.name.lower() == "wiki" and has_wiki_pages(SCRIPT_DIR):
        return SCRIPT_DIR

    return candidate


def slugify(text: str) -> str:
    """Convert a heading text to a GitHub Markdown anchor slug."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)   # remove punctuation
    text = re.sub(r"[\s_]+", "-", text)    # spaces/underscores → hyphens
    text = re.sub(r"-+", "-", text)        # collapse multiple hyphens
    return text.strip("-")


def page_name_to_anchor(page_filename: str) -> str:
    """Turn a wiki page filename into the anchor used in the stitched doc."""
    stem = Path(page_filename).stem          # e.g. "1.-Quickstart-Testcases-Workbook-Guide"
    return slugify(stem)


def build_link_map(pages: list[str]) -> dict[str, str]:
    """Map each wiki page name (stem) to its anchor in the combined doc."""
    link_map: dict[str, str] = {}
    for page in pages:
        stem = Path(page).stem
        # GitHub wiki links use the filename stem with hyphens, e.g. "Quickstart-Testcases-Workbook-Guide"
        link_map[stem.lower()] = "#" + page_name_to_anchor(page)
        link_map[page.lower()] = "#" + page_name_to_anchor(page)
        # Also map without the leading number prefix for convenience
        no_prefix = re.sub(r"^\d+\.-", "", stem)
        link_map[no_prefix.lower()] = "#" + page_name_to_anchor(page)
    return link_map


def rewrite_links(text: str, link_map: dict[str, str]) -> str:
    """Replace wiki-page links with in-document anchor links."""
    def replace_link(m: re.Match) -> str:
        label = m.group(1)
        target = m.group(2)
        target_without_anchor = target.split("#", 1)[0]
        # Normalise target: replace spaces/underscores with hyphens, lowercase
        key = re.sub(r"[\s_]+", "-", target_without_anchor).lower()
        if key in link_map:
            return f"[{label}]({link_map[key]})"
        return m.group(0)  # leave unchanged if not a known page

    return re.sub(r"\[([^\]]+)\]\(([^)#][^)]*)\)", replace_link, text)


def shift_headings(text: str, shift: int) -> str:
    """Increase all heading levels by `shift` (e.g. shift=1: # → ##)."""
    if shift <= 0:
        return text
    def bump(m: re.Match) -> str:
        return "#" * (len(m.group(1)) + shift) + m.group(2)
    return re.sub(r"^(#{1,6})( .+)$", bump, text, flags=re.MULTILINE)


def format_inline(text: str) -> str:
    """Render a small, GitHub-like subset of inline Markdown to HTML."""
    placeholders: list[str] = []

    def keep(value: str) -> str:
        placeholders.append(value)
        return f"\u0000{len(placeholders) - 1}\u0000"

    def image_repl(match: re.Match) -> str:
        alt = html.escape(match.group(1), quote=True)
        src = html.escape(match.group(2), quote=True)
        return keep(f'<img src="{src}" alt="{alt}">')

    def link_repl(match: re.Match) -> str:
        label = format_inline(match.group(1))
        href = html.escape(match.group(2), quote=True)
        return keep(f'<a href="{href}">{label}</a>')

    def code_repl(match: re.Match) -> str:
        return keep(f"<code>{html.escape(match.group(1))}</code>")

    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", image_repl, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link_repl, text)
    text = re.sub(r"`([^`]+)`", code_repl, text)
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"__([^_]+)__", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"(?<!_)_([^_]+)_(?!_)", r"<em>\1</em>", text)

    for idx, value in enumerate(placeholders):
        text = text.replace(f"\u0000{idx}\u0000", value)
    return text


def render_markdown_table(lines: list[str]) -> str:
    rows = []
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        rows.append(cells)

    html_lines = ["<table>", "<thead>", "<tr>"]
    for cell in rows[0]:
        html_lines.append(f"<th>{format_inline(cell)}</th>")
    html_lines.extend(["</tr>", "</thead>", "<tbody>"])

    for row in rows[2:]:
        html_lines.append("<tr>")
        for cell in row:
            html_lines.append(f"<td>{format_inline(cell)}</td>")
        html_lines.append("</tr>")

    html_lines.extend(["</tbody>", "</table>"])
    return "\n".join(html_lines)


def looks_like_table_delimiter(line: str) -> bool:
    return bool(re.match(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$", line))


def simple_markdown_to_html(markdown: str) -> str:
    """Render enough Markdown for the MTB wiki without external packages."""
    lines = markdown.splitlines()
    html_lines: list[str] = []
    paragraph: list[str] = []
    in_code = False
    code_language = ""
    code_lines: list[str] = []
    list_type: str | None = None
    blockquote: list[str] = []

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            html_lines.append(f"<p>{format_inline(' '.join(paragraph))}</p>")
            paragraph = []

    def close_list() -> None:
        nonlocal list_type
        if list_type:
            html_lines.append(f"</{list_type}>")
            list_type = None

    def flush_blockquote() -> None:
        nonlocal blockquote
        if blockquote:
            alert_match = re.match(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", blockquote[0], flags=re.IGNORECASE)
            if alert_match:
                alert_type = alert_match.group(1).lower()
                alert_title = alert_type.upper()
                content = simple_markdown_to_html("\n".join(blockquote[1:]))
                html_lines.append(
                    f'<div class="alert alert-{alert_type}">\n'
                    f'<p class="alert-title">{alert_title}</p>\n'
                    f'{content}\n'
                    f'</div>'
                )
            else:
                content = simple_markdown_to_html("\n".join(blockquote))
                html_lines.append(f"<blockquote>\n{content}\n</blockquote>")
            blockquote = []

    idx = 0
    while idx < len(lines):
        line = lines[idx]

        if in_code:
            if line.startswith("```"):
                language_class = f' class="language-{html.escape(code_language)}"' if code_language else ""
                code = html.escape("\n".join(code_lines))
                html_lines.append(f"<pre><code{language_class}>{code}</code></pre>")
                in_code = False
                code_language = ""
                code_lines = []
            else:
                code_lines.append(line)
            idx += 1
            continue

        if line.startswith("```"):
            flush_paragraph()
            close_list()
            flush_blockquote()
            in_code = True
            code_language = line.strip().strip("`").strip()
            idx += 1
            continue

        if not line.strip():
            flush_paragraph()
            close_list()
            flush_blockquote()
            idx += 1
            continue

        if idx + 1 < len(lines) and "|" in line and looks_like_table_delimiter(lines[idx + 1]):
            flush_paragraph()
            close_list()
            flush_blockquote()
            table_lines = [line, lines[idx + 1]]
            idx += 2
            while idx < len(lines) and "|" in lines[idx] and lines[idx].strip():
                table_lines.append(lines[idx])
                idx += 1
            html_lines.append(render_markdown_table(table_lines))
            continue

        heading_match = re.match(r"^(#{1,6})\s+(.+)$", line)
        if heading_match:
            flush_paragraph()
            close_list()
            flush_blockquote()
            level = len(heading_match.group(1))
            title = re.sub(r"<a\s+name=\"[^\"]+\"></a>", "", heading_match.group(2)).strip()
            anchor = slugify(title)
            html_lines.append(f'<h{level} id="{anchor}">{format_inline(title)}</h{level}>')
            idx += 1
            continue

        if line.strip() == "---":
            flush_paragraph()
            close_list()
            flush_blockquote()
            html_lines.append("<hr>")
            idx += 1
            continue

        if line.lstrip().startswith(">"):
            flush_paragraph()
            close_list()
            blockquote.append(line.lstrip()[1:].lstrip())
            idx += 1
            continue

        unordered_match = re.match(r"^\s*[-*]\s+(.+)$", line)
        ordered_match = re.match(r"^\s*\d+\.\s+(.+)$", line)
        if unordered_match or ordered_match:
            flush_paragraph()
            flush_blockquote()
            wanted_list_type = "ul" if unordered_match else "ol"
            if list_type != wanted_list_type:
                close_list()
                html_lines.append(f"<{wanted_list_type}>")
                list_type = wanted_list_type
            item_text = (unordered_match or ordered_match).group(1)
            html_lines.append(f"<li>{format_inline(item_text)}</li>")
            idx += 1
            continue

        if line.lstrip().startswith("<"):
            flush_paragraph()
            close_list()
            flush_blockquote()
            html_lines.append(line)
            idx += 1
            continue

        paragraph.append(line.strip())
        idx += 1

    flush_paragraph()
    close_list()
    flush_blockquote()

    return "\n".join(html_lines)


def markdown_to_html(markdown: str) -> str:
    """Convert Markdown to HTML using Python-Markdown if present, otherwise a built-in renderer."""
    try:
        import markdown as markdown_module  # type: ignore
    except ImportError:
        return simple_markdown_to_html(markdown)

    return markdown_module.markdown(
        markdown,
        extensions=["extra", "toc", "sane_lists"],
        output_format="html5",
    )


def build_html_document(markdown: str, include_cover: bool = False, toc_html: str = "") -> str:
    body = markdown_to_html(markdown)
    cover = build_cover_page() if include_cover else ""
    body = embed_remote_images(cover + toc_html + body)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
    <title>{html.escape(DOCUMENT_TITLE)}</title>
  <style>
        @page {{ size: A4; margin: 16mm 14mm; }}
    body {{ color: #1f2933; font-family: Arial, Helvetica, sans-serif; font-size: 10.5pt; line-height: 1.45; }}
        .cover-page {{ align-items: center; background: white; display: flex; flex-direction: column; justify-content: center; min-height: 252mm; text-align: center; }}
        .cover-title {{ color: #02525e; font-size: 34pt; font-weight: 700; margin: 0 0 18mm 0; }}
        .cover-graphic {{ margin: 5mm 0 18mm 0; max-width: 100%; max-height: 165mm; object-fit: contain; }}
        .cover-logo {{ border-top: 2px solid #00847c; color: #02525e; font-size: 24pt; font-weight: 700; letter-spacing: 0.02em; margin-top: auto; padding-top: 8mm; width: 70%; }}
        .cover-logo-image {{ margin-top: auto; max-width: 170mm; }}
        .document-content {{ position: relative; }}
        .toc-page {{ page-break-after: always; }}
        .toc-page h1 {{ border-bottom: 2px solid #00847c; }}
        ul.toc-list {{ list-style: none; margin: 0; padding: 0; }}
        ul.toc-list li {{ margin: 0.3em 0; }}
        ul.toc-list li.toc-indent-0 {{ font-weight: 700; margin-top: 0.9em; }}
        ul.toc-list li.toc-indent-1 {{ margin-left: 1.5em; }}
        ul.toc-list li.toc-indent-2 {{ margin-left: 3em; font-size: 9.5pt; color: #334e52; }}
        ul.toc-list a {{ color: #1f2933; text-decoration: none; }}
    h1, h2, h3, h4, h5, h6 {{ color: #02525e; page-break-after: avoid; }}
    h1 {{ font-size: 24pt; border-bottom: 2px solid #00847c; padding-bottom: 0.2em; }}
    h2 {{ font-size: 18pt; border-bottom: 1px solid #d8d8d8; padding-bottom: 0.15em; margin-top: 1.4em; }}
    h3 {{ font-size: 14pt; margin-top: 1.2em; }}
    a {{ color: #057d7c; text-decoration: none; }}
    img {{ max-width: 100%; height: auto; }}
    table {{ border-collapse: collapse; width: 100%; margin: 1em 0; page-break-inside: auto; }}
    th {{ background: #00847c; color: white; }}
    th, td {{ border: 1px solid #c7d8d3; padding: 0.35em 0.5em; vertical-align: top; }}
    tr {{ page-break-inside: avoid; }}
    code {{ background: #eef6f4; border-radius: 3px; padding: 0.05em 0.25em; }}
    pre {{ background: #f3f6f7; border: 1px solid #d8d8d8; border-radius: 4px; padding: 0.8em; overflow-wrap: anywhere; white-space: pre-wrap; }}
    pre code {{ background: transparent; padding: 0; }}
    blockquote {{ border-left: 4px solid #00847c; margin-left: 0; padding: 0.25em 0 0.25em 1em; color: #334e52; background: #f5fbfa; }}
    .alert {{ border-left: 5px solid #00847c; margin: 1em 0; padding: 0.7em 1em; background: #f5fbfa; page-break-inside: avoid; }}
    .alert-title {{ font-weight: bold; margin: 0 0 0.35em 0; }}
    .alert-note {{ border-left-color: #057d7c; background: #f3fbfa; }}
    .alert-tip {{ border-left-color: #3cb44b; background: #f5fbf5; }}
    .alert-important {{ border-left-color: #4363d8; background: #f5f7ff; }}
    .alert-warning {{ border-left-color: #f58231; background: #fff8f1; }}
    .alert-caution {{ border-left-color: #e6194B; background: #fff5f5; }}
    hr {{ border: 0; border-top: 1px solid #d8d8d8; margin: 2em 0; page-break-after: always; }}
  </style>
</head>
<body>
<main class="document-content">
{body}
</main>
</body>
</html>
"""


def build_cover_page() -> str:
        """Build the PDF/HTML cover page."""
        logo_html = build_logo_html()
        cover_graphic_src = COVER_GRAPHIC_FILE.resolve().as_uri() if COVER_GRAPHIC_FILE.exists() else ""
        return f"""
<section class="cover-page">
    <h1 class="cover-title">{html.escape(DOCUMENT_TITLE)}</h1>
    <img class="cover-graphic" src="{cover_graphic_src}" alt="MTB workflow from testcase workbook to simulation and plotting">
  {logo_html}
</section>
"""


def build_footer_html_document() -> str:
        """Build a one-page footer overlay for stamping onto documentation pages."""
        return f"""<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <style>
        @page {{ size: A4; margin: 0; }}
        body {{ margin: 0; }}
        .footer {{ border-top: 1px solid #c7d8d3; bottom: 8mm; color: #02525e; display: flex; font-family: Arial, Helvetica, sans-serif; font-size: 8.5pt; justify-content: space-between; left: 14mm; position: absolute; right: 14mm; }}
    </style>
</head>
<body>
    <footer class="footer">
        <span>{html.escape(DOCUMENT_TITLE)}</span>
        <span>{date.today():%Y-%m-%d}</span>
    </footer>
</body>
</html>
"""


def build_logo_html() -> str:
    """Build Energinet logo HTML from the PNG file, with text fallback."""
    if ENERGINET_LOGO_FILE.exists():
        return f'<img class="cover-logo-image" src="{ENERGINET_LOGO_FILE.resolve().as_uri()}" alt="Energinet">'
    return '<div class="cover-logo">Energinet</div>'


def guess_media_type(url: str, content_type: str | None) -> str:
    """Return a media type for a downloaded image."""
    if content_type:
        media_type = content_type.split(";", 1)[0].strip()
        if media_type.startswith("image/"):
            return media_type

    guessed_type, _ = mimetypes.guess_type(url)
    return guessed_type if guessed_type and guessed_type.startswith("image/") else "image/png"


def download_as_data_uri(url: str) -> str | None:
    """Download a remote image and return it as a data URI."""
    request = urllib.request.Request(url, headers={"User-Agent": "MTB-Wiki-PDF/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = response.read()
            media_type = guess_media_type(url, response.headers.get("Content-Type"))
    except Exception as exc:
        print(f"WARNING: Could not embed image {url}: {exc}")
        return None

    encoded = base64.b64encode(data).decode("ascii")
    return f"data:{media_type};base64,{encoded}"


def embed_remote_images(html_text: str) -> str:
    """Embed remote image URLs as data URIs so they survive headless PDF printing."""
    cache: dict[str, str | None] = {}

    def replace_src(match: re.Match) -> str:
        quote = match.group(1)
        src = html.unescape(match.group(2))
        if not src.startswith(("http://", "https://")):
            return match.group(0)

        if src not in cache:
            cache[src] = download_as_data_uri(src)

        data_uri = cache[src]
        if data_uri is None:
            return match.group(0)
        return f"src={quote}{data_uri}{quote}"

    result = re.sub(r"src=([\"'])(https?://[^\"']+)\1", replace_src, html_text)
    embedded_count = sum(1 for value in cache.values() if value is not None)
    failed_count = sum(1 for value in cache.values() if value is None)
    if cache:
        print(f"Embedded {embedded_count} remote images" + (f" ({failed_count} failed)" if failed_count else ""))
    return result


def assert_pdf_images_embedded(html_text: str) -> None:
    """Fail PDF generation if remote images remain in the print HTML."""
    remote_images = re.findall(r"<img\b[^>]*\bsrc=[\"']https?://[^\"']+[\"']", html_text)
    data_images = re.findall(r"<img\b[^>]*\bsrc=[\"']data:image/", html_text)
    if remote_images:
        raise RuntimeError(
            f"PDF HTML still contains {len(remote_images)} remote image(s). "
            "Open the generated HTML file to inspect them, or run again when the image URLs are reachable."
        )
    print(f"PDF HTML contains {len(data_images)} embedded images")


def extract_toc_entries(markdown: str, max_level: int = TOC_MAX_LEVEL) -> list[tuple[int, str, str]]:
    """Return (level, title, anchor) tuples for headings up to `max_level`, skipping code fences."""
    entries: list[tuple[int, str, str]] = []
    in_code = False
    for line in markdown.splitlines():
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        match = re.match(r"^(#{1,6})\s+(.+)$", line)
        if not match or len(match.group(1)) > max_level:
            continue
        title = re.sub(r"<a\s+name=\"[^\"]+\"></a>", "", match.group(2)).strip()
        entries.append((len(match.group(1)), title, slugify(title)))
    return entries


def collect_toc_entries(wiki_dir: Path) -> list[tuple[int, str, str]]:
    """Return (indent, display_title, anchor) for every TOC entry across all pages, in document order."""
    toc_entries: list[tuple[int, str, str]] = []
    for page in PAGE_ORDER:
        path = wiki_dir / page
        if not path.exists():
            continue
        entries = extract_toc_entries(path.read_text(encoding="utf-8"))
        if not entries:
            continue
        top_level = entries[0][0]
        for level, title, anchor in entries:
            if level == top_level and page in TOC_TITLE_OVERRIDES:
                title = TOC_TITLE_OVERRIDES[page]
            # Drop markdown links/images from the displayed label to avoid nested <a> tags;
            # the anchor href (computed from the raw title) still matches the real heading id.
            display_title = re.sub(r"!?\[([^\]]*)\]\([^)]+\)", r"\1", title)
            toc_entries.append((level - top_level, display_title, anchor))
    return toc_entries


def build_table_of_contents(wiki_dir: Path) -> str:
    """Build a TOC section linking to each page's headings, sub-headings and sub-sub-headings."""
    items = [
        f'<li class="toc-indent-{indent}"><a href="#{anchor}">{format_inline(display_title)}</a></li>'
        for indent, display_title, anchor in collect_toc_entries(wiki_dir)
    ]

    return (
        '<section class="toc-page">\n'
        "<h1>Table of Contents</h1>\n"
        f'<ul class="toc-list">\n{"".join(items)}\n</ul>\n'
        "</section>\n"
    )


def build_markdown(wiki_dir: Path) -> str:
    link_map = build_link_map(PAGE_ORDER)
    sections: list[str] = []

    for page in PAGE_ORDER:
        path = wiki_dir / page
        if not path.exists():
            print(f"WARNING: {page} not found, skipping.")
            continue

        content = path.read_text(encoding="utf-8").strip()

        # The welcome page becomes the document title section; keep headings as-is.
        # All other pages get their top-level headings shifted by 1 so the
        # combined doc has a single H1 (from the welcome page) and H2+ for each guide.
        if page != "0.-Welcome-to-the-MTB.md":
            content = shift_headings(content, shift=1)

        content = rewrite_links(content, link_map)
        sections.append(content)

    body = "\n\n---\n\n".join(sections)

    # Append footer once at the end (optional)
    footer_path = wiki_dir / FOOTER_FILE
    if footer_path.exists():
        footer = footer_path.read_text(encoding="utf-8").strip()
        footer = rewrite_links(footer, link_map)
        body += f"\n\n---\n\n{footer}"

    print(f"Stitched {len(sections)} pages")
    return body


def find_browser() -> str | None:
    """Find a Chromium-based browser capable of print-to-PDF."""
    for candidate in BROWSER_CANDIDATES:
        found = shutil.which(candidate)
        if found:
            return found
        path = Path(candidate)
        if path.exists():
            return str(path)
    return None


def write_pdf(html_file: Path, output_file: Path) -> None:
    browser = find_browser()
    if browser is None:
        raise RuntimeError(
            "PDF output requires Microsoft Edge or Google Chrome. Could not find msedge.exe "
            "or chrome.exe on PATH or in the usual Program Files locations. "
            f"Use the generated HTML file instead: {html_file}"
        )

    output_file.unlink(missing_ok=True)
    # A dedicated profile stops the launch from being handed off to an already-running browser,
    # which otherwise exits with code 0 without writing the PDF.
    with tempfile.TemporaryDirectory(prefix="mtb_pdf_profile_", ignore_cleanup_errors=True) as profile_dir:
        result = subprocess.run(
            [
                browser,
                "--headless=new",
                f"--user-data-dir={profile_dir}",
                "--enable-logging=stderr",
                "--disable-gpu",
                "--disable-extensions",
                "--disable-background-networking",
                "--disable-component-update",
                "--disable-features=SmartScreenProtection,OptimizationHints,MediaRouter",
                "--no-first-run",
                "--no-default-browser-check",
                "--no-pdf-header-footer",
                "--print-to-pdf-no-header",
                "--run-all-compositor-stages-before-draw",
                "--virtual-time-budget=10000",
                f"--print-to-pdf={output_file.resolve()}",
                html_file.resolve().as_uri(),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            text=True,
            errors="replace",
        )

    if not output_file.exists() or output_file.stat().st_size == 0:
        stderr_tail = "\n".join(result.stderr.strip().splitlines()[-20:])
        raise RuntimeError(
            f"{Path(browser).name} exited without writing {output_file.name} (from {html_file.name}).\n"
            f"Browser output:\n{stderr_tail or '<none>'}"
        )


def plain_text(markdown_inline: str) -> str:
    """Render inline markdown to plain text, e.g. for PDF bookmark titles."""
    return html.unescape(re.sub(r"<[^>]+>", "", format_inline(markdown_inline))).strip()


def add_bookmarks(writer, body_reader, toc_entries: list[tuple[int, str, str]], page_offset: int) -> None:
    """Add PDF bookmarks mirroring the table of contents.

    Chrome writes a named destination for every heading id targeted by a TOC link,
    so each bookmark points to the exact heading position in the body PDF.
    """
    from pypdf.generic import Fit

    named_destinations = body_reader.named_destinations
    writer.add_outline_item("Table of Contents", page_offset, fit=Fit.fit())
    parents: list[tuple[int, object]] = []
    missing: list[str] = []
    for indent, title, anchor in toc_entries:
        destination = named_destinations.get(f"/{anchor}", named_destinations.get(anchor))
        if destination is None:
            missing.append(anchor)
            continue
        page_number = body_reader.get_destination_page_number(destination) + page_offset
        while parents and parents[-1][0] >= indent:
            parents.pop()
        item = writer.add_outline_item(
            plain_text(title),
            page_number,
            parent=parents[-1][1] if parents else None,
            fit=Fit.xyz(left=destination.left, top=destination.top),
            is_open=indent == 0,
        )
        parents.append((indent, item))
    writer.page_mode = "/UseOutlines"
    if missing:
        print(f"WARNING: No PDF destination found for {len(missing)} bookmark(s): {', '.join(missing)}")


def merge_pdfs(
    cover_pdf: Path,
    body_pdf: Path,
    footer_pdf: Path,
    output_file: Path,
    toc_entries: list[tuple[int, str, str]] | None = None,
) -> None:
    """Merge the cover with body pages after stamping the footer onto each body page.

    The body PDF is cloned as a whole document (not copied page-by-page) so that
    internal link annotations, such as the table of contents, still resolve to
    the correct destination pages. The footer is stamped before the cover pages
    are inserted so the cover itself stays footer-free. If `toc_entries` is given,
    matching PDF bookmarks are added.
    """
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError as exc:
        raise RuntimeError("PDF merging requires pypdf. Install it with: python -m pip install pypdf") from exc

    writer = PdfWriter(clone_from=str(body_pdf))
    footer_page = PdfReader(footer_pdf).pages[0]
    for page in writer.pages:
        page.merge_page(footer_page, over=True)

    cover_page_count = len(PdfReader(cover_pdf).pages)
    writer.merge(0, str(cover_pdf))

    if toc_entries:
        add_bookmarks(writer, PdfReader(body_pdf), toc_entries, cover_page_count)

    # Write next to the target first so a locked output file (e.g. open in a PDF viewer
    # or being synced by OneDrive) doesn't throw away the finished build.
    temp_output = output_file.with_name(f"{output_file.stem}_new{output_file.suffix}")
    with temp_output.open("wb") as pdf_file:
        writer.write(pdf_file)
    try:
        temp_output.replace(output_file)
    except OSError as exc:
        raise RuntimeError(
            f"Could not overwrite {output_file} ({exc}). Is it open in a PDF viewer or being synced by OneDrive?\n"
            f"The new PDF was saved as {temp_output}. Close the file and rename it, or run the script again."
        ) from exc


def stitch(wiki_dir: Path, output_file: Path) -> None:
    body = build_markdown(wiki_dir)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    if output_file.suffix.lower() == ".pdf":
        markdown_file = output_file.with_suffix(".md")
        html_file = output_file.with_suffix(".html")
        cover_html_file = output_file.with_name(f"{output_file.stem}_cover.html")
        cover_pdf_file = output_file.with_name(f"{output_file.stem}_cover.pdf")
        footer_html_file = output_file.with_name(f"{output_file.stem}_footer.html")
        footer_pdf_file = output_file.with_name(f"{output_file.stem}_footer.pdf")
        body_pdf_file = output_file.with_name(f"{output_file.stem}_body.pdf")
        toc_entries = collect_toc_entries(wiki_dir)
        toc_html = build_table_of_contents(wiki_dir)
        cover_html = build_html_document("", include_cover=True)
        html_content = build_html_document(body, include_cover=False, toc_html=toc_html)
        footer_html = build_footer_html_document()
        assert_pdf_images_embedded(cover_html)
        assert_pdf_images_embedded(html_content)
        markdown_file.write_text(body, encoding="utf-8")
        cover_html_file.write_text(cover_html, encoding="utf-8")
        html_file.write_text(html_content, encoding="utf-8")
        footer_html_file.write_text(footer_html, encoding="utf-8")
        intermediate_files = [
            markdown_file,
            html_file,
            cover_html_file,
            cover_pdf_file,
            footer_html_file,
            footer_pdf_file,
            body_pdf_file,
        ]
        try:
            write_pdf(cover_html_file, cover_pdf_file)
            write_pdf(html_file, body_pdf_file)
            write_pdf(footer_html_file, footer_pdf_file)
            merge_pdfs(cover_pdf_file, body_pdf_file, footer_pdf_file, output_file, toc_entries)
        finally:
            # Always clean up intermediates, even if PDF generation/merging failed partway.
            for temp_file in intermediate_files:
                temp_file.unlink(missing_ok=True)
        print(f"Written PDF to {output_file}")
    else:
        output_file.write_text(body, encoding="utf-8")
        print(f"Written Markdown to {output_file}")


if __name__ == "__main__":
    wiki_dir = resolve_wiki_dir(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
    output_file = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_OUTPUT_FILE
    try:
        stitch(wiki_dir, output_file)
    except subprocess.CalledProcessError as exc:
        print(f"PDF generation failed with exit code {exc.returncode}")
        sys.exit(exc.returncode)
    except RuntimeError as exc:
        print(exc)
        sys.exit(1)
