# Large reports: a numbered set

For 60 pages or more, or when results and appendix take about half.

| File | Holds |
|---|---|
| `00_Overview.md` | What it is, headline numbers, file map, reading paths (quick, practical, results first, source order) |
| `01_…`, `02_…`, `03_…` | Method and story, in the report's own order. Headline numbers only, with a pointer to the results file |
| `04_Evaluation.md` | All formal results in one place: benchmark tables, human evaluation, case studies, appendix tests |

- Show the split as a table (file, covers, pages) before writing.
- One subfolder per report. Links inside the set resolve; from outside use the folder in the link: `[[report-name/00_Overview]]`.
- The overview links every file. Every file links the overview.
- Galleries of sample outputs shrink to how the test was done, who won how often, and two or three typical cases with pages.
- Survey sections and references: one line, or skipped and noted in the manifest.
- Run the checker once per file, against that file's part of the extract, with `--allow-links` set to the file list. Move the whole set together.
