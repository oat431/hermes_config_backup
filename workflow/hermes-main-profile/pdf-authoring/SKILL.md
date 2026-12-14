---
name: pdf-authoring
description: Use when producing or editing PDF deliverables.
version: 1.0.0
author: OraMesLita
license: MIT
metadata:
  hermes:
    tags: [pdf, thai, pdfcraft, artcraft, mcp, documents, publishing]
    related_skills: [microsoft-office, ocr-and-documents, artcraft-mcp-wiring]
---

# PDF authoring

How to get from "the agent wrote something" to a finished PDF: choose the right producer for the
job, wire the PDF tool, handle Thai text, and verify the result is actually correct.

## When to Use

- A deliverable must be a `.pdf` (lesson handout, report, book chapter, policy document)
- Editing or finishing an existing PDF: page numbers, headers/footers, bookmarks, combining,
  PDF/A, accessibility tagging, watermark, redaction
- Any Thai-language PDF

Not for: extracting text from PDFs/scans (use `ocr-and-documents`), or Word/PPTX deliverables
(`microsoft-office`, or the DeckCraft app for slides).

## Decide the producer first

| The document is… | Produce it with |
|---|---|
| Flow-driven (long prose, chapters, lessons — text reflows across pages) | **Markdown → converter** (pandoc / typst). Let the converter own pagination, orphan/widow control and the TOC. |
| Layout-driven (fixed positions, forms, stamps, a page you must not reflow) | **PdfCraft MCP** (`page_add_text` at `[x,y]`, images, annotations) |
| An existing PDF to finish or repair | **PdfCraft MCP** — it is Acrobat-class, not a converter |

**Do not build a long flowing document by placing text boxes page by page.** `page_add_text`
takes an `at`/`width` and wraps, but it does **not** paginate: the agent has to manage overflow,
page breaks and TOC page numbers by hand, and every content edit reshuffles all of it. Author the
prose in Markdown, convert, then use the PDF editor for the last mile — cover, watermark, page
numbers, bookmarks, PDF/A, tagging.

A word processor is the one piece this stack does not replace. `page_add_text` places at absolute
coordinates with a wrap width and **does not paginate**, so it cannot author long flowing prose on
its own. The options, in the order to reach for them:

1. **Markdown → converter** (pandoc/typst) for prose that only needs to be a PDF.
2. **A word processor** when someone must *edit* flowing prose afterwards, with real pagination,
   styles and tracked changes. `microsoft-office` (python-docx) covers `.docx` if depending on
   Office is acceptable — **if it is not** (Panomete avoids MS Office by choice), a standalone
   word-processor app is the honest answer and PdfCraft's `doc_export_office` round-trips PDF →
   `.docx` if the source arrives as a PDF.
3. **PdfCraft** for the last mile in all cases: cover, page numbers, headers/footers, bookmarks,
   PDF/A, tagging, watermark.

Do not promise that a PDF editor replaces a word processor. It does not.

## Thai text — the constraint that decides your path

Latin/Greek/Cyrillic is the easy default everywhere; Thai is not. Two production paths work and
one does not:

- ❌ **Creating from raw text** (`doc_create from=text`) **refuses Thai.** It sets the copy in
  Helvetica or the bundled Inter face and exits with `neither Helvetica nor the bundled Inter face
  can draw "ส" (U+0E2A)`.
- ✅ **`page_add_text` accepts Thai** when the installed build ships the Thai craft-font face, and
  wraps it correctly. This is the working path for Thai body text.
- ✅ **`text_edit` / `content_update` with `font_resource: builtin:thai`** retypes an existing
  paragraph in the bundled Noto Sans Thai.

Check the build before promising Thai output: `text_fonts` lists `builtin:thai` only when that
face is present, and a build without it refuses the font resource.

Keep Thai body copy in a converter that embeds fonts properly (typst/pandoc with a Thai face), and
reserve the PDF editor for layout — that sidesteps the `doc_create` limitation entirely.

## Editing an existing PDF

- `text_replace` edits **source document text**. It returns `ok` and silently changes nothing on
  content that was itself added with `page_add_text` — that is "added content", edited through
  `content_update` / `content_delete` / `content_list` instead.
- Tool parameter names are **not** the CLI verbs: search is `text_find {query}` while replace is
  `text_replace {find, replace}`. Passing the wrong key fails loudly with the expected list — read
  it and retry rather than guessing again.
- Edits are undoable and stay in memory until `doc_save`. Nothing touches disk before that.

## Wire the tool (MCP)

Shape that works for a desktop-app CLI exposing itself as a stdio MCP server:

```yaml
mcp_servers:
  pdfcraft:
    command: C:/Program Files/PdfCraft/pdfcraft-cli.exe
    args:
      - mcp
      - --automation-read-root
      - F:\the\read\root
      - --automation-write-root
      - F:\pdf
    connect_timeout: 60
    timeout: 300
    lazy: true
    idle_timeout_seconds: 900
```

- **Each confined root directory must already exist** or the server closes the pipe and Hermes
  reports only `Connection closed`.
- **This CLI rejects a repeated `--automation-read-root`** (`mcp: --automation-read-root given
  twice`). Consolidate to one shared parent instead of listing several roots.
- `timeout: 300` — renders and exports legitimately run long.
- Probe the flags with one `initialize` line before wiring; the `hermes-agent` skill carries that
  recipe in its own `native-mcp` reference.

Current wiring (2026-12-06, pdfcraft-cli **0.23.2**, 217 tools): `educator`, `journey-writer`,
`book-summarizer` — read root `~/knowledge_base`, write root `F:\pdf`.
The full tool inventory and parameter gotchas are in `references/pdfcraft-tool-map.md`.

## Verify before delivering

1. **Read the text back** (`text_extract` / the CLI's `text` command) and diff it against what you
   intended. This catches wrapping that dropped or reordered characters.
2. **Render page 1 to PNG (~130 dpi) and look at it.** A successful render plus correct extracted
   text can still be tofu boxes or a broken Thai mark stack — only the pixels prove glyphs.
3. **Check the numbers**: page count, and that `doc_save` actually wrote the file you named.

Read the whole verification report rather than a truncated slice of it. Cutting the output short
can hide the answer and make a passing run look like a failure — search the full text for the
expected marker instead of asserting on the visible fragment.

## Pitfalls

- Asking the PDF tool to author long flowing prose: it has no pagination, so the layout work lands
  on the agent. Convert from Markdown instead.
- Assuming a "replace text" tool edits everything: content the agent added is a different layer.
- Wiring confined roots that do not exist yet, then debugging the protocol instead of the path.
- Copying an args list between two apps from the same vendor family — flag repeatability differs.
