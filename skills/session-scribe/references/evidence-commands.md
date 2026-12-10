# Evidence commands

The scans, with fallbacks. Run the batch in one message; these are independent reads.

## Resolving the window

| Scope | Start | End |
|---|---|---|
| session | oldest commit after the shell started, else the last commit before any uncommitted change | now |
| daily | `<date> 00:00` | `<date> 23:59:59` |
| range N | `N days ago 00:00` | now |

Git accepts human dates: `--since="2026-09-17 00:00"`, `--since="7 days ago"`,
`--since="yesterday"`. Use them rather than computing timestamps.

## Version control

```bash
# what landed
git log --oneline --no-merges --since="$START" --until="$END"

# same window, with per-file line counts and author
git log --numstat --format="COMMIT%n%H%n%an%n%aI%n%s" --no-merges --since="$START" --until="$END"

# what has not landed
git status --porcelain --untracked-files=all
git diff --stat HEAD

# where you are
git branch --show-current
git log --oneline -1
```

Reading `--numstat`: each commit block is `COMMIT`, SHA, author, ISO date, subject, then one
line per file as `added<TAB>deleted<TAB>path`. A `-` in place of a number means the file is
binary.

Renames arrive as `path/{old => new}/file`. Record both sides; a rename reported as a delete
plus an add makes the file index wrong.

## Files outside version control

```bash
# GNU find and BSD find on macOS both accept -newermt
find docs notes -type f -newermt "$START" ! -newermt "$END" -not -path "*/.*" 2>/dev/null

# fallback where -newermt is missing
find docs notes -type f -mtime -1 -not -path "*/.*" 2>/dev/null
```

Always pass `-not -path "*/.*"` or you will scan `.git` and drown.

## No git in this directory

`git rev-parse --is-inside-work-tree` returns non-zero. Then the only evidence is the
filesystem:

```bash
find . -type f -mtime -1 \
  -not -path "*/.*" \
  -not -path "*/node_modules/*" \
  -not -path "*/.venv/*" \
  -not -path "*/dist/*" 2>/dev/null | head -200
```

Say plainly in the record that there is no version control here, so the reader knows the
evidence is weaker. Timestamps tell you a file changed; they do not tell you what changed or
why.

## Things that go wrong

- **An empty log.** Usually the window is wrong, not the day. Check `git log --oneline -5`
  with no date filter before concluding nothing happened.
- **Hundreds of files.** A dependency directory slipped past `IGNORE`, or a formatter ran
  across the repo. Report the sweep as one entry rather than listing every file.
- **A commit from someone else.** On a shared branch the window catches their work too.
  Filter with `--author` or label it in the record; do not silently claim it.
- **A huge uncommitted diff.** Report the stat summary rather than reading every file. The
  record needs the shape, not the contents.

## Never read

`.env`, `.env.*`, `*.pem`, `*.key`, `id_rsa*`, `credentials*`, `*.p12`. If one changed,
record the filename and that it changed. Never the contents, never a diff, not even to
summarize it.
