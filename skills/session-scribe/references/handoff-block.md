# The handoff block

The point of the whole skill. A session record that describes the past is mildly useful; a
handoff that starts the next session correctly is the thing that pays for itself.

Write it as if the reader is a competent colleague who knows the language and the tools but
has never seen this repository and was not here today. That reader is, in practice, you in
three weeks.

## The nine sections

Every one is rendered, even when the honest content is "none". A missing section reads as an
oversight; an explicit "none" reads as a fact.

**1. Where it started.** What was asked for, in one or two sentences, plus any constraint
that shaped the work. If the ask changed mid-session, say what it changed to and when.

**2. What shipped, and where it lives.** One line per change, each naming a path. Paths are
absolute or repo-root-relative, never "the config file". If it is committed, give the short
SHA.

**3. Decisions locked, do not relitigate.** Choices that were settled, each with its
one-line reason. This section is what stops the next session from cheerfully rebuilding
something you already rejected. If nothing was settled, write "none".

**4. Key files for the next session.** Three to six paths, each with a clause saying why to
open it first. A list of paths without reasons is a list the next session ignores.

**5. Running state.** Background processes with the command that stops them, dev servers
with their ports, the current branch, any worktree, any uncommitted work and where. Anything
someone would be surprised to discover still running. If nothing is running, write "none".

**6. Verification.** The exact commands that confirm the work still functions, and what each
should print or show. Not "run the tests": the command, and the expected result. This is the
section that makes a handoff auditable rather than merely reassuring.

**7. Constraints that bind the next session.** Style rules, review requirements, things that
must not be touched, deadlines. Keep it to what actually binds; a long list here gets
skimmed and then ignored.

**8. Deferred and open.** Two lists. Deferred: decided against doing now, with the reason.
Open: genuinely undecided and needing a human. Do not merge these two, because they need
different responses.

**9. Pick up here.** One action. The single most likely next thing. If you cannot name one,
the session did not reach a clean stopping point, and saying that plainly is better than
inventing a next step.

## Rendered example

```
Session handoff: rate limiter for the public API

WHERE IT STARTED
Add rate limiting to the public API before the partner launch. Constraint: no new
infrastructure, so it had to work with the Redis instance already in the stack.

WHAT SHIPPED
- src/middleware/rate-limit.ts  token bucket, 100 req/min per key   (a91f2c4)
- src/config/limits.ts          per-tier limits, read at boot        (a91f2c4)
- test/rate-limit.test.ts       14 cases, all passing                (7de0b13)
- docs/api/rate-limits.md       public documentation, not yet linked (uncommitted)

DECISIONS LOCKED
- Token bucket, not sliding window. Bursts are normal for these clients and a sliding
  window punished them for traffic we actually want.
- Limits live in config, not the database. No admin UI is planned, and a deploy to change
  a limit is acceptable at this scale.
- 429 responses carry Retry-After. Two partners asked for it by name.

KEY FILES
- src/middleware/rate-limit.ts   the whole mechanism, about 90 lines
- src/config/limits.ts           the numbers, if you are changing behavior
- test/rate-limit.test.ts        read the test names for the edge cases already handled
- docs/api/rate-limits.md        uncommitted, needs a review pass before it goes live

RUNNING STATE
- Dev server on port 3000, started with `npm run dev`. Stop with ctrl-c in that shell.
- Local Redis in Docker: `docker stop api-redis` when done.
- Branch feat/rate-limit, 2 commits ahead of main, not pushed.

VERIFICATION
- `npm test -- rate-limit`          expect 14 passing, 0 failing
- `npm run check:limits`            fires 101 requests in a minute; expect the last one
                                    to come back 429 with a Retry-After header
- `git log --oneline main..HEAD`    expect exactly 2 commits

CONSTRAINTS
- The public docs page needs a human review before it is linked from the nav.
- Do not change the 100/min default without asking. It was agreed with the partner team.

DEFERRED AND OPEN
Deferred:
- Per-endpoint limits. Not needed until a partner complains, and none has.
- An admin UI for limits. Explicitly out of scope for launch.
Open:
- Do internal service-to-service calls get exempted, or their own tier? Needs a decision
  before the partner launch, and it changes src/config/limits.ts either way.

PICK UP HERE
Answer the internal-traffic question, then link docs/api/rate-limits.md into the API nav
and push the branch.
```

## Tests for a handoff worth having

Before you call it done, check three things:

1. Could someone start work from this without opening the session record's other tabs? If
   not, it is a summary, not a handoff.
2. Does every verification line name a command and its expected result? "Tests pass" fails
   this. `npm test -- rate-limit`, expect 14 passing, passes it.
3. Is every claim in "what shipped" backed by something in the evidence you gathered? If a
   line came from memory alone, move it to "open".
