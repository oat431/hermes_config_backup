# Wiki Source Extraction (MediaWiki API)

Recipe for pulling plot/character text from Wikipedia and fandom wikis when no book text is available. Works with plain `urllib` inside `execute_code`; no external extraction service needed. If the environment's URL-extraction tool is backed by a search-only provider, this recipe still fetches pages directly.

## Endpoints and fallback ladder

For a wiki at `HOST` (e.g. `en.wikipedia.org`, `divergent.fandom.com`):

1. **`/api.php?action=parse&prop=text&page=TITLE&format=json&redirects=1`** (Wikipedia also serves this at `/w/api.php`). Returns rendered HTML of the content area. Primary route for both wikis.
2. **Wikipedia REST:** `https://en.wikipedia.org/api/rest_v1/page/html/TITLE` (underscores for spaces).
3. **Wikitext:** `/api.php?action=query&prop=revisions&rvprop=content&rvslots=main&titles=TITLE&format=json&redirects=1`. Last resort; raw markup.

Notes:

- `prop=extracts` (TextExtracts) is often disabled on Fandom: the API returns a found page with an empty extract and no error. Always validate extract size after fetching and fall back to `action=parse` rather than assuming the page is empty.
- Send a real `User-Agent` header; some wikis answer anonymous/default agents with errors.
- Use `list=search&srsearch=QUERY` to find the real page title before concluding a page is missing.

## HTML to text (stdlib only)

```python
import re, html as htmlmod

def html2text(s):
    s = re.sub(r'(?is)<(script|style|noscript)[^>]*>.*?</\1>', ' ', s)
    s = re.sub(r'(?i)<br\s*/?>', '\n', s)
    s = re.sub(r'(?i)</(p|div|li|h[1-6]|tr|section|dd|dt)>', '\n', s)
    s = re.sub(r'(?i)<li[^>]*>', '- ', s)
    s = re.sub(r'(?i)<h([1-6])[^>]*>', lambda m: '\n' + '#'*int(m.group(1)) + ' ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = htmlmod.unescape(s)
    s = re.sub(r'[ \t]{2,}', ' ', s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()
```

## Hygiene rules

- Write each extract to its own file in the run's scratch dir, prefixed with a `<!-- source: URL -->` header. Never print full extracts to the console; print only length, heading list, and plot-section size.
- **Measure plot depth before writing:** locate the `Plot`/`Synopsis` heading and the distance to the next same-level heading. A short plot section means supplement with character-page biographies, which fandom wikis usually carry in more detail than book plot pages.
- **Tab-hub pages:** fandom character pages may be `<tabview>` hubs whose extract is a few hundred characters. The content lives on `Page/Overview` and `Page/Synopsis` subpages; fetch those as separate `action=parse` calls and concatenate.
- Cross-check conflicting facts between the two wikis in the notes' favor: Wikipedia for structure and chronology, fandom for scene detail and character arcs. Record unresolved conflicts in the run report instead of silently picking one.
