# Building the PDF with yamlresume

`resume.yml` is the source, the PDF is a product. A scheduled search has its own builder: `job-hunting-loop-repo`.

```bash
bash scripts/build_resume.sh <folder with resume.yml> First-Last "Bangkok, Thailand"
```

It works in `<folder>/build`, repairs the generated file with `patch_tex.py`, prints the number of pages and names the PDF properly. If the template of yamlresume has changed, the script stops and names the place, instead of building an ugly page quietly.

**Then look at the PDF.** One page, right order, nothing cut off, text can be copied.

## Rules of the file

`npx yamlresume validate resume.yml` checks them.

| Field | Rule |
|---|---|
| `basics.summary` | At most 1024 characters |
| `basics.phone` | International form without spaces: `+66` and nine digits |
| Dates | `"Jan 2024"`, not `"2024"` |
| `education[].score` | Text in quotes: `"3.50"` |
| `skills[].level` | Novice, Beginner, Intermediate, Advanced, Expert, Master |
| `languages[].fluency` | Elementary, Limited Working, Minimum Professional, Full Professional, or Native or Bilingual, each followed by "Proficiency" |

B2 is "Minimum Professional Proficiency" here. "Full" begins at C1.

Templates: `jake` (LaTeX, plain, the one the patch knows), several `moderncv-*`, `calm` and `vscode` (HTML). `npx yamlresume templates list` shows them.

## Set-up on Windows

Node, Python and MiKTeX (`winget install MiKTeX.MiKTeX`), then allow it to fetch packages without asking: `initexmf --set-config-value="[MPM]AutoInstall=1"`. The first build may take minutes. Installing is the user's yes.

| What happens | Why |
|---|---|
| yamlresume stops after 30 seconds | Its own limit while MiKTeX loads packages. The script calls xelatex itself |
| Font "Linux Libertine" or Chinese fonts not found | Not installed; the patch switches them off |
| The build waits for ever | MiKTeX asks in a window: allow automatic installation |

Keep `resume.yml` in a **private** repository, since phone and address stand in it. Ignore `build/`.
