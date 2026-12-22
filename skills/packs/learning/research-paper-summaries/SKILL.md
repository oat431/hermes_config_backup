---
name: research-paper-summaries
description: "Use when a research paper, preprint or technical report becomes a study note. Plain-language body first, exact numbers and quotes in an appendix, everything checked against the PDF."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [papers, research, summary, obsidian, verification]
    related_skills: [technical-book-summaries, narrative-book-summaries]
---

# Research Paper Summaries

One paper, one note, written in one go. The body teaches the paper to someone who has not read it. The appendix holds the exact numbers for someone who needs them.

## Shape

| Source | Output |
|---|---|
| Up to about 45 pages with one story | One file |
| 60 pages or more, or half of it results and appendix | A numbered set in a subfolder: `references/large-report-splits.md` |
| In between | Show both options, let the user choose |

Answer "can this be one note?" from the PDF itself: page count, main body, references, appendix. Never from the abstract.

The first time, ask once for destination, depth (brief about 1,000 words, study note 1,800 to 3,500, deep 5,000 or more) and one file or a set. After that follow the habit. Default place: `VAULTS_ROOT/oralita_md/daily-paper/`, lower-case names with hyphens.

No delegation, not even for a set. One voice.

## 1. Inspect

```python
import pymupdf
doc = pymupdf.open(pdf_path)
print(doc.page_count, doc.get_toc()[:40])
print(doc[0].get_text()[:1200])   # title, version stamp, abstract
```

- Not installed here? Look for another Python on the machine that has it before installing anything. Name scratch scripts with a prefix: a file called `inspect.py` breaks the import.
- Sample the first, a middle and the last page: is there real text?
- Section starts come from the page text. The outline can be one page off.
- **Version:** cite the one in the PDF (`arXiv:<id>vN`) and summarise that one.
- **Pages:** compare printed and PDF numbers. If they differ, work out the offset, state it in the note and cite printed pages.

## 2. Extract

Outside the vault, one file for the main body and one for the useful appendix sections:

```python
with open(out, "w", encoding="utf-8") as f:
    for i in range(start - 1, end):
        f.write(f"\n\n===== [PDF p. {i+1}] =====\n\n")
        f.write(doc[i].get_text())
```

Table cells come out in the wrong order. Rebuild each table on purpose and check its values later.

## 3. Write

Copy `templates/paper-study-note.md`.

**Body, 1,200 to 2,000 words, plain sentences:** what this is, through one everyday comparison; the two to four ideas that matter, each as a sentence and not a formula; results in one line each; the most memorable episode, told as a story; why the reader should care.

**`# Appendix: The Dense Details`:** paper map, formulas with their constants, full tables, setup, the paper's own limitations, takeaways, three or four exact quotes as `> "…" (p. N)`.

- The user cannot learn from a note that is dense everywhere. The split is required.
- Quotes are exact and have a page. Everything else is own words.
- My additions carry `(synthesis)`; facts from outside the paper carry `(external)`.
- No em-dashes in own prose, titles or link lists. A quote keeps its punctuation.
- Report what the paper claims, on its data. "Beats" becomes "scored higher on X in their test".
- Related work, references and boilerplate appendix get a page range, not a summary.

## 4. Verify, then move

Draft outside the vault, check, fix, copy, compare hashes.

```bash
python scripts/verify_paper_note.py --note "<draft>" --source "<extract>" --numbers "0.52,89.8" --scan-all
```

Options: `--quotes`, `--allow-links`, `--ocr-tolerant` for scans. It checks quotes, numbers, dashes, frontmatter, fences and links.

**A miss means "look by hand", not "delete it".** Usual causes:

| Miss | Look for |
|---|---|
| Quote crosses a page or a figure caption | Both halves, with only the caption or page line between |
| Word split at a line end | The joined form, and the spaced form |
| Number with separators | `50,000`, `50 000`, `50000`, "5 million" |
| Maths letters and signs | Unicode italics, `×`, `≈`, the real minus sign |
| Scan | Merged words, ligatures. Choose another quote if it stays unreadable |

A quote that cannot be found is not used.

Venue or year missing from a scan: complete it from the publisher's or an index page, and mark it as checked outside the paper.

## Links

- Another vault does not resolve as a link: write its path as code.
- Link two papers only when the relation is specific, both ways, with the reason. No "more papers in this folder" lists.

## Done when

- [ ] Every quote and every load-bearing number was found in the source
- [ ] The body reads without the appendix
- [ ] The report gives real counts: words, quotes, numbers, hash, and what was left out
