# PdfCraft MCP tool map (v0.23.2, 217 tools)

Enumerate the live list on any machine — never trust this file over the build:

```bash
"/c/Program Files/PdfCraft/pdfcraft-cli.exe" tools > tools.json
```

It prints a JSON array of `{name, description, input_schema, read_only, command}`. Two traps when
parsing it: the output contains **raw control characters inside description strings**, so plain
`json.loads` fails — strip `[\x00-\x08\x0b\x0c\x0e-\x1f]` first; and it is large (~324 KB), so write
it to a file rather than through a shell pipe you then truncate.

`read_only: true` marks the inspection tools. `command` maps a tool to its GUI registry command.

## Groups (prefix → count)

| Group | n | What it covers |
|---|---|---|
| `doc_` | 44 | open/save/close/rename, combine, split, extract, batch, Bates, compare, optimize/reduce, flatten, revisions, print, header/footer, watermark, background, printer marks, export text/images/office, hidden-info removal, audit space, redaction audit |
| `page_` | 21 | add text/image, insert/delete/move/duplicate/replace, rotate, extract, number, set box (crop/trim/bleed/art/media), transitions, templates, enhance scan/camera |
| `accessibility_` | 19 | check (32 rules / 7 categories), autotag apply/preview, alt text, tags, role map, table-to-blocks, report, review record |
| `form_` | 16 | list/fill/reset/delete fields, add field + field table, props, tab & calculation order, actions, scripts, detect fields, merge data |
| `text_` | 14 | extract, find, replace, edit paragraph/line, paragraphs, lines, styles, fonts, font import, prepare, word count |
| `bookmark_` | 13 | add/copy/rename/delete/move/export/import, set page/style, from structure, from text styles, suggest |
| `comment_` | 10 | add/reply/edit/delete, status, mark, lock, popup, image preview |
| `measure_` | 8 | distance/perimeter/area, scale, snap, list, export |
| `js_` | 7 | run Acrobat JavaScript, document scripts, events, page context, advance clock |
| `link_` | 6 | add/edit/delete/list/open, run JavaScript action |
| `sign_` | 6 | list/verify, create digital ID, Windows certificate store, keychain (macOS), sign, trust |
| `ocr_` | 6 | recognize (page/files), words, review apply, dictionary, status |
| `object_` / `content_` | 4 + 4 | copy/paste/move **page content objects** vs the **added-content** layer (`page_add_text`/`page_add_image`) |
| `comments_` | 4 | copy/paste XFDF, hide, summarize-to-PDF |
| `attachment_` | 3 | add/edit/delete document-level attachments |
| `redact_` | 3 | mark / apply / clear |
| `image_` | 3 | list page images, hit-test, edit, save one out |
| `command_` | 3 | list/batch/run GUI registry commands |
| `pdfa_` | 2 | convert to PDF/A-2b/3b, verify compliance |
| `action_` | 2 | Action Wizard: list built-in actions, run one or a step list |
| `edit_` | 2 | undo / redo |
| singles | 1 each | `stamp_custom`, `layer_set`, `xfa_to_static`, `standards_remove_id`, `view_reading_colors`, `render_preview`, `printers`, `print_readiness` |

## Highest-value tools for agent work

- **Inspect:** `doc_inspect`, `doc_info`, `text_extract`, `text_paragraphs`, `text_styles`, `page_render`,
  `render_preview`, `object_list`, `content_list`, `doc_hidden_info` (what removing hidden data would kill)
- **Create:** `doc_create` (blank / images / text), `page_add_text`, `page_add_image`, `page_insert_blank`
- **Edit source text:** `text_replace`, `text_edit` (paragraph, keeps position/colour, reflows), `text_prepare`
  (make text inside Form XObjects editable first)
- **Edit added content:** `content_update`, `content_update` moves/resizes/retypes in one call
- **Deliver:** `doc_save` (incremental — keeps signatures valid), `doc_export_office` (docx/pptx/html/rtf/md),
  `doc_export_images`, `doc_export_text`, `doc_reduce`, `doc_optimize`
- **Standards:** `pdfa_convert` + `pdfa_verify`, `print_readiness`, `accessibility_check` + `accessibility_report`

## Parameter shapes that bite

| Tool | Required | Gotcha |
|---|---|---|
| `text_find` | `doc`, **`query`** | not `find` |
| `text_replace` | `doc`, **`find`**, `replace` | *is* `find`; no-ops on added content |
| `page_add_text` | `doc`, `page`, `text` | positioning via `at: [x,y]` + `width`, or `rect` |
| `text_edit` | `doc`, `page` + `paragraph` or `line` | paragraph numbers come from `text_paragraphs` |
| `doc_save` | `doc`, `path` for a new file | nothing reaches disk before save |

Document ids are integers from `doc_create`/`doc_open`/`doc_list`, 1-based, in creation order.
Page numbers are 1-based.

## Fonts and Thai

- `text_fonts` lists what a page may use, including `builtin:thai` (bundled Noto Sans Thai) when the
  build carries that face. `text_edit` / `content_update` accept it as `font_resource`.
- `text_font_files` discovers embeddable TTFs on disk; `text_font_import` loads one into a page after
  validating family, embedding permissions and licence. Both respect root confinement.
- `page_add_text` accepts **Western European (WinAnsi), plus Arabic, Hebrew or Thai** when the build has
  those craft-font faces. `doc_create from=text` is the narrow one: Helvetica or bundled Inter only,
  Latin/Greek/Cyrillic — it refuses Thai outright.
- Verify Thai visually. Correct extracted text does not prove correct glyphs, and Thai mark stacking
  can break while every codepoint survives.

## Why this is not a word processor

217 tools cover *editing and finishing* a PDF. Only `page_add_text` / `page_add_image` add authored
content, and they place at absolute coordinates with a wrap width — **there is no pagination,
no widow/orphan control, no auto-TOC**. Flow-driven prose belongs in a converter (pandoc/typst) or
in a real word processor; PdfCraft owns the last mile.
