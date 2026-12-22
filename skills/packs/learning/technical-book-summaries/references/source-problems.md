# When the source is difficult

| Problem | Signs | Do |
|---|---|---|
| **Chapter bleed** | The extract starts with the previous chapter | Search for the real heading, read from there, fix the range |
| **Outline off by one** | The section's first page has the end of the one before | Trust the first line of the page |
| **No spaces between words** | Searching "Chapter 1" finds nothing | Search `Chapter\s?1` or the title without spaces. Read in blocks from each start |
| **All chapters in one file** | One very large text file | List the chapter starts with line numbers first |
| **A chapter is in another file** | The file named after the topic lacks it | Search the whole folder for the heading |
| **Garbled symbols** | `(cid:2)`, odd letters in formulas | Rebuild from context, check each formula, mark the ones that stay uncertain |
| **Broken tables** | Cells in the wrong order | Rebuild from the cells, then check values one by one |
| **Hyphens at line ends** | A quote is "not found" | Join `- ` and search again |
| **Scan** | No text, or merged words | Another extractor or OCR. Quote only what can be read clearly |
| **Missing chapter** | The request says 6 to 11, the file ends at 10 | Say so. Do not fill it from memory |
| **Short summary instead of the book** | Few pages, small file | Ask for the full book, or name it a summary of a summary |
| **Different edition** | Chapter titles do not match | Use the edition in the file and name it |

Reconstructing a formula from context is allowed when the surrounding text confirms it. Reconstructing a whole catalogue or chapter is not: mark it as limited.
