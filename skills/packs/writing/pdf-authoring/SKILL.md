---
name: pdf-authoring
description: "Use when a PDF has to be made or finished: a report or handout as PDF, page numbers, joining, splitting, forms, Thai text."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [pdf, thai, pdfcraft, documents, publishing]
    related_skills: [artcraft-mcp-wiring, career-artifact-prep]
---

# Making and finishing PDFs

Only reading a PDF or a scan? That is no job for this skill: extract the text.

## Choose the tool first

| The document … | Make it with |
|---|---|
| is running text: report, chapter, lesson | Write Markdown and convert it (Pandoc, Typst), or LaTeX. The converter does page breaks and the table of contents |
| has fixed places: form, certificate, label | PdfCraft, placing text and pictures at positions |
| exists already and needs finishing | PdfCraft |
| will be edited by others afterwards | A word processor file, not a PDF |

**Look what is installed first:** `pandoc --version`, `typst --version`, `xelatex --version`. On Panomete's PC only LaTeX (MiKTeX) was there on 2026-12-22. Installing one of the others needs a yes. A CV has its own way: `career-artifact-prep`.

**Don't build long text page by page in PdfCraft.** It places text, but it doesn't break pages. Each later change would move everything by hand. Make the text elsewhere and use PdfCraft for the last steps: cover, page numbers, bookmarks, watermark, archive format.

PdfCraft is an MCP server. Is it missing in this profile, or doesn't it connect? → `artcraft-mcp-wiring`. Its tools by group, and the parameter names that surprise: `references/pdfcraft-tool-map.md`.

## Thai text

- Running text: a converter with a Thai font that is embedded. The safest way.
- In PdfCraft, creating a document **from plain text** refuses Thai. Adding text to a page works when `text_fonts` lists `builtin:thai`. Look before you promise it.
- **Always look at the page.** The extracted text can be right while the page shows boxes, or tone marks in the wrong place.

## Changing an existing PDF

- Work on a copy. Nothing is saved before `doc_save`; give it a new file name.
- `text_replace` changes the original text of the document. Text that was *added* belongs to another layer: `content_list`, `content_update`, `content_delete`. On that layer `text_replace` says "ok" and changes nothing.
- **Blacking out** means removing. A black box over text leaves the text in the file. Use the redaction tools, then extract the text and search for what should be gone.
- A signed PDF loses its signature when it is changed carelessly. Ask first.

## Check before handing over

- [ ] Text extracted again and compared with what was meant: nothing missing, nothing swapped
- [ ] First page, one in the middle and the last turned into pictures and **looked at**
- [ ] Number of pages is right, links and bookmarks lead somewhere
- [ ] File exists under the name you give, and its size is reasonable
- [ ] No hidden information: author, comments, earlier versions. Important before publishing
