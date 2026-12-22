# Resume scanners

Services such as ResumeWorded or Jobscan give a score. It shows whether a machine can read the page and whether it sounds like the advert. It isn't the score of an employer.

**Before uploading:** the resume contains name, phone and address and goes to a foreign company. Ask the user, or remove the contact block first.

## Order of repairs

1. **Structure:** one column, usual headings, work before education, city in the header, one page.
2. **Lines:** verb, what, how, result. At most about 20 words for the first half.
3. **Repetition:** the same word three times, or the same result in summary and work. Vary, or drop one.
4. **What is missing?**

| The scanner misses | Usually true, but not written |
|---|---|
| Teamwork | With whom, how many: "with a five-person DevOps team" |
| Communication | Documents written, decisions explained, people taught |
| Analysis | What was measured, compared, ruled out |
| Growth | Larger scope, first time leading. No promotion? Then nothing is claimed |

5. Rebuild, check the PDF, scan again.

About 400 to 470 words fill one page well. One session has moved a resume from about 50 to over 90 this way, so a low first score is no verdict.

**Stop** when the next point would need a sentence that isn't true or that a person would find odd.

## Count repeated words

```bash
python - resume.md <<'PY'
import re, sys, collections
words = re.findall(r"[a-z]{4,}", open(sys.argv[1], encoding="utf-8").read().lower())
print([(w, n) for w, n in collections.Counter(words).most_common(40) if n > 2])
PY
```
