"""Build the A to Z glossary page automatically.

Every term on a module page is written as a level-3 heading with an anchor, like:

    ### Sensitivity {#sensitivity}

This hook finds those headings on every module page, takes the first sentence
under each one as the short definition, and generates glossary.md from them.
Add a term to a module page in that format and it appears in the glossary on
the next build. There is no glossary file to edit by hand.
"""

import re
from collections import defaultdict

from mkdocs.structure.files import File

TERM_RE = re.compile(r"^###\s+(.+?)\s*\{#([\w-]+)\}\s*$", re.MULTILINE)
H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
SKIP_PAGES = {"index.md", "glossary.md", "editing.md"}


def _first_sentence(block: str) -> str:
    """Return the first sentence of the first prose paragraph in block."""
    para_lines = []
    for line in block.splitlines():
        stripped = line.strip()
        if not stripped:
            if para_lines:
                break
            continue
        # Skip formulas, admonitions, tables, lists and html before the definition
        if stripped.startswith(("$$", "\\[", "!!!", "???", "|", "<", "-", "*", "```")):
            if para_lines:
                break
            continue
        para_lines.append(stripped)
    para = " ".join(para_lines)
    # Split at the first sentence end that is not inside a common abbreviation
    match = re.search(r"(?<!e\.g)(?<!i\.e)(?<!vs)(?<!\bal)\.(\s|$)", para)
    return para[: match.start() + 1] if match else para


def _sort_key(term: str) -> str:
    return re.sub(r"[^a-z0-9]", "", term.lower())


def on_files(files, config):
    entries = []
    for page in files.documentation_pages():
        if page.src_uri in SKIP_PAGES:
            continue
        text = page.content_string
        h1 = H1_RE.search(text)
        module = h1.group(1) if h1 else page.src_uri
        matches = list(TERM_RE.finditer(text))
        for i, m in enumerate(matches):
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            body = text[m.end():end]
            # Stop at the next h2 so section intros are not picked up
            body = re.split(r"^##\s", body, maxsplit=1, flags=re.MULTILINE)[0]
            entries.append(
                {
                    "term": m.group(1),
                    "anchor": m.group(2),
                    "page": page.src_uri,
                    "module": module,
                    "definition": _first_sentence(body),
                }
            )

    by_letter = defaultdict(list)
    for e in sorted(entries, key=lambda e: _sort_key(e["term"])):
        first = _sort_key(e["term"])[:1].upper() or "#"
        if first.isdigit():
            first = "#"
        by_letter[first].append(e)

    letters = sorted(by_letter, key=lambda c: (c == "#", c))
    lines = [
        "# A to Z glossary",
        "",
        f"All {len(entries)} terms on this site, in alphabetical order. "
        "Select a term to read its full entry, with a PT example and an exam tip.",
        "",
        '<div class="az-jump" markdown>',
        " ".join(f"[{'0–9' if c == '#' else c}](#letter-{'num' if c == '#' else c.lower()})" for c in letters),
        "</div>",
        "",
    ]
    for c in letters:
        slug = "num" if c == "#" else c.lower()
        label = "0–9" if c == "#" else c
        lines += [f"## {label} {{#letter-{slug}}}", ""]
        for e in by_letter[c]:
            lines.append(
                f"[**{e['term']}**]({e['page']}#{e['anchor']}): {e['definition']} "
                f"<span class=\"gloss-module\">({e['module']})</span>"
            )
            lines.append("")

    files.append(File.generated(config, "glossary.md", content="\n".join(lines)))
    return files
