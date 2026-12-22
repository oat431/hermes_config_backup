# "Is the code clean?"

Judge against Panomete's own notes, and read them first: `VAULTS_ROOT/swe-knowledge/computing-foundation-note/Clean Code Simplify/` (01 naming and functions, 02 smells and refactoring, 03 comments and documentation).

## The rules, short

- **Names** say what it is for, and can be searched. No `data`, `temp`, `flag`.
- **Functions** do one thing at one level, in under 20 lines.
- **At most three parameters.** More become a struct. No boolean parameter: it means two functions.
- **Duplication** is worth removing at the third copy.
- **Nothing speculative, nothing dead.** Magic numbers get a name.
- **Comments** say why.
- **Refactor** with green tests before and after, in its own commit.

## What a Go audit usually finds

| Finding | Fix |
|---|---|
| Middleware stores claims that nothing reads | Remove it. Search for the accessor first |
| The same `strings.ToLower(strings.TrimSpace(…))` in three places | `domain.NormalizeEmail` |
| `Update(ctx, id, name, email)` | `Update(ctx, id, UpdateUser{…})`, with pointers for "not sent" |
| `Issue(ctx, sub, email, ttl)` | The lifetime belongs to the token manager |
| `main` with 150 lines | Helpers: connect, indexes, serve, shut down. Main only calls them |
| Find and update both read back and decode | One helper |

## Finding candidates

```bash
# functions over 20 lines
find cmd internal -name '*.go' ! -name '*_test.go' -print0 | xargs -0 awk '
  /^func /   { name = $0; start = FNR }
  /^}/ && name { if (FNR - start > 20) printf "%d\t%s: %s\n", FNR - start, FILENAME, name; name = "" }
' | sort -rn

# four or more parameters (rough: counts commas up to the first closing bracket)
grep -rnE '^func (\([^)]*\) )?[A-Za-z0-9_]+\(([^),]*,){3,}' cmd internal --include='*.go' | grep -v _test
```

A hit is a place to look, not a finding.

## Leave these alone

- Wiring in `main` and a step-by-step shutdown.
- An adapter of 20 to 30 lines that only translates driver errors.
- The `switch` that maps errors to status codes.
- Constructors that take their dependencies.
- `ctx` doesn't count as a parameter.
