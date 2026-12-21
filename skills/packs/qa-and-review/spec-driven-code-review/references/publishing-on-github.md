# Publishing a review on GitHub

Posting is visible to others, so ask first. One yes covers one post.

## Is it your own PR?

```bash
gh api user --jq .login
gh pr view <n> --json author --jq .author.login
```

GitHub refuses "approve" and "request changes" from the author of the PR (error 422). Panomete's agents use his account, so this is the normal case. Post a **comment** review, and write the verdict in the text:

> Verdict: changes needed. GitHub doesn't let the author's account block its own PR, so this is a comment.

Never report that a blocking review was posted when it was a comment. `reviewDecision` says nothing here either.

## Post it in one go

Use a file for the text. In `--body "line one\nline two"` the `\n` shows up as two characters, not as a new line.

```bash
gh pr review <n> --comment --body-file review.md
gh pr comment <n> --body-file note.md
```

For remarks on lines, send one review with everything in it, tied to the head commit:

```bash
gh api repos/<owner>/<repo>/pulls/<n>/reviews --method POST --input review.json
```

```json
{
  "commit_id": "<head sha>",
  "event": "COMMENT",
  "body": "Summary and verdict",
  "comments": [{"path": "internal/member/repo.go", "line": 88, "side": "RIGHT", "body": "…"}]
}
```

`line` is the line number in the new file, and it has to be inside the diff. Otherwise, put the remark in the summary.

## Read it back

- The state is what you think it is (`COMMENTED`).
- The commit is the head you reviewed.
- Every line remark arrived, in the right place, with real line breaks.

Repair a broken comment instead of posting a second one:

```bash
gh api repos/<owner>/<repo>/issues/comments/<id> --method PATCH -F body=@note.md
```

## Taking back a verdict

New evidence can overturn an approval. Post one clear correction: "This replaces my approval of <date>", the commit, how to reproduce it, what is needed, and what was fine. Don't leave two verdicts standing.
