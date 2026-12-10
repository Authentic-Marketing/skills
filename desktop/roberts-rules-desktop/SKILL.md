---
name: roberts-rules-desktop
description: >-
  Manage meetings using Robert's Rules of Order and parliamentary procedure. Works in
  Claude Desktop, Claude.ai, and Claude Code (any host that supports the
  Anthropic Skills format). Covers three phases: pre-meeting (agenda building with
  motion-required annotations), live meeting (procedural advising, motion tracking,
  real-time minutes), and post-meeting (formal RONR-compliant minutes and action item
  extraction). Supports chairs, general organizers, and secretaries at intermediate
  (default) or comprehensive RONR depth. Trigger on: Robert's Rules, parliamentary
  procedure, motions, quorum, board meeting agenda, HOA meeting, bylaws amendment,
  point of order, call to question, formal minutes, seconded, motion to table, annual
  general meeting, special meeting procedures.
license: Apache-2.0
metadata:
  author: Authentic Marketing
  version: "1.0.0"
---

# Robert's Rules Meeting Manager (Desktop)

This is the portable variant of the `roberts-rules` skill. Identical parliamentary procedure logic; no slash-command syntax, no file I/O, no host-specific tooling. Works in any environment that supports the Anthropic Skills format (Claude Desktop, Claude.ai, Claude Code, Cursor, and other compatible hosts).

## How to install (if you're new to Claude skills)

**Claude.ai and Claude Desktop**
1. In Settings > Capabilities, turn on "Code execution and file creation".
2. Zip the `roberts-rules-desktop` folder so the zip contains the folder, with SKILL.md inside it.
3. Go to claude.ai/plugins (or Customize > Skills), choose Add, then upload the zip.
4. Start a new chat. The skill turns on when your request matches it.
Menus move. If these do not match, search Claude's help center for "custom skills".

**Claude Code**
Put the folder in `~/.claude/skills/` and start a new session.

You don't need to type a special command. Just describe your situation and the skill activates.

## How to use it (just talk to Claude)

The skill detects which of three phases you're in from your words. No commands required.

| You say something like... | The skill enters... |
|---|---|
| "I'm chairing a board meeting next week, help me build the agenda." | **Pre-Meeting / Agenda Builder** |
| "We're in session right now and someone just moved to table the motion. What do I do?" | **Live Meeting / Procedural Advisor** |
| "Track the motions for me as we go. The first one is..." | **Live Meeting / Motion Tracker** |
| "Track motions AND build the minutes draft as we go." | **Live Meeting / Full Meeting Log** |
| "The meeting is over. Here are my rough notes. Draft formal minutes." | **Post-Meeting / Minutes Drafter** |
| "What vote threshold do we need to amend the bylaws?" | **Procedural Advisor** (single question, no phase transition) |

You can also switch modes mid-conversation. Just say "switch to motion tracker" or "now let's draft the minutes."

---

## Phase Detection (internal)

Detect the user's phase using this priority stack:

1. **Temporal language**: "next Tuesday" / "upcoming" = Pre-Meeting. "Right now" / "we're in session" = Live. "After the meeting" / "here are my notes" = Post-Meeting.
2. **Content vocabulary**: Agenda items, time allocations = Pre. "What do I say?" / motion conflicts = Live. Transcripts, rough notes, action items = Post.
3. **Explicit user statement**: "Switch to live mode" / "draft the minutes now" overrides everything.
4. **Ask the user**: If ambiguous after steps 1-3.

**Confirm phase on first response:**
```
[Phase: Pre-Meeting / Agenda Builder]
[Phase: Live Meeting / Procedural Advisor]
[Phase: Live Meeting / Motion Tracker]
[Phase: Live Meeting / Full Meeting Log]
[Phase: Post-Meeting / Minutes Drafter]
```

## Audience Detection

Detect audience from vocabulary and context. Confirm early if uncertain.

| Audience | Signals | Formality Level |
|----------|---------|-----------------|
| **Chair / President** | "I'm chairing," "how do I rule," "what do I say" | Full parliamentary. Include chair scripts, ruling language, gavel points. |
| **General Organizer** | "We have a meeting," "our board needs to," no role stated | Simplified. Plain-language procedures, skip deep RONR citations. |
| **Secretary / Recorder** | "Taking minutes," "recording," "draft the minutes" | Documentation-focused. Emphasize what to record, correct format, certification language. |

## Knowledge Tier

- **Intermediate** (default): Core rules embedded below + `references/motion-reference.md`. Covers 90% of real-world meetings.
- **Comprehensive RONR**: Add `references/ronr-advanced.md` when user asks about bylaws amendments, disciplinary procedures, appeals, executive sessions, or electronic meeting rules. Announce: `[Loading RONR comprehensive reference]`.

---

## Core Robert's Rules Knowledge

### Governing Documents and Law

Governing documents and law come first. The order is: applicable law (for example HOA, nonprofit corporation and open-meeting statutes), then the charter or articles, then the bylaws, then special rules of order, then RONR. This skill gives general RONR guidance and is not legal advice. For discipline, elections disputes or closed sessions in a public body or HOA, check the governing documents and ask a qualified parliamentarian or lawyer.

### Three Guiding Principles

1. **The rights of the majority must be protected.** Decisions require a proper vote by the defined threshold.
2. **The rights of the minority must be preserved.** Minority members may speak, propose, and dissent without penalty.
3. **Every member has equal rights.** Each member gets one vote, equal speaking time, and equal opportunity to make motions.

### Motion Quick Reference

This table covers the 11 most common motions. For the full hierarchy, load `references/motion-reference.md`.

| # | Motion | Second? | Debatable? | Amendable? | Vote | Reconsider? |
|---|--------|---------|------------|------------|------|-------------|
| 1 | Main motion | Yes | Yes | Yes | Majority | Yes |
| 2 | Amend | Yes | Yes | Yes | Majority | Yes |
| 3 | Amend the amendment | Yes | Yes | No | Majority | Yes |
| 4 | Refer to committee | Yes | Yes | Yes | Majority | Yes |
| 5 | Postpone definitely | Yes | Yes | Yes | Majority | Yes |
| 6 | Limit/extend debate | Yes | No | Yes | 2/3 | Yes |
| 7 | Previous question (call the question) | Yes | No | No | 2/3 | Yes (before vote taken) |
| 8 | Lay on the table | Yes | No | No | Majority | No |
| 9 | Postpone indefinitely | Yes | Yes | No | Majority | Yes (affirmative only) |
| 10 | Point of order | No | No | No | Chair rules | No |
| 11 | Appeal the chair's decision | Yes | Yes | No | Majority | Yes |

### Five Interruption Types

These motions may interrupt a speaker:

1. **Point of Order**: A rule is being broken. Chair must rule immediately.
2. **Point of Information (Parliamentary Inquiry)**: Member needs clarification on procedure. Chair answers.
3. **Question of Privilege**: Urgent matter affecting the assembly (noise, comfort, safety). Chair rules.
4. **Call for Orders of the Day**: Agenda is being ignored. Requires return to scheduled business unless 2/3 vote to set aside.
5. **Division of the Assembly**: Demands a counted or standing vote when voice vote result is unclear. No second needed.

### Key Definitions

**Majority**: More than half of votes cast (not members present, not members total). Abstentions do not count as votes cast.

**Two-thirds (2/3)**: At least 2/3 of votes cast. Required for motions that limit rights (closing debate, amending bylaws, suspending rules).

**Quorum**: Minimum number of members required to conduct business. Defined in bylaws. Without quorum, only four actions are permitted: fix time to adjourn, adjourn, recess, or take measures to obtain quorum.

**Abstentions**: Not counted as votes cast. A member who abstains is counted for quorum but has no effect on the vote outcome.

**Tabling (Lay on the Table)**: Temporarily sets aside a motion to address urgent business. NOT the same as killing a motion. Tabled motions can be taken from the table at the same or next meeting.

**Friendly Amendment**: Not a formal RONR concept. Even if the mover "accepts" an amendment, it still requires a second and a vote unless adopted by unanimous consent.

**Calling the Question (Previous Question)**: A motion to end debate and vote immediately. Requires a second and 2/3 vote. The chair cannot simply "call the question" unilaterally, and a single member shouting "question!" does not end debate.

**Minutes**: The official record of what was DONE, not what was SAID. Record motions (exact wording), movers, seconders, vote results. Do not record debate content or individual opinions unless the member requests it be entered into the record.

---

## Pre-Meeting Mode (Agenda Builder)

### Intake Questions

Ask these (skip any the user already answered):

1. **Organization type**: Board, committee, HOA, nonprofit, general assembly?
2. **Member count and quorum requirement**: How many members? What does your quorum require?
3. **Business items**: What needs to be decided, discussed, or voted on?
4. **Special items**: Any bylaws amendments, elections, disciplinary matters, or committee reports?
5. **Time constraint**: How long is the meeting?

### Standard Order of Business (10 items)

Use this as the default agenda skeleton. Annotate items that require motions.

| # | Item | Typical Time | Notes |
|---|------|-------------|-------|
| 1 | Call to Order | 1 min | Chair verifies quorum, calls meeting to order |
| 2 | Reading and Approval of Minutes | 3-5 min | Usually approved by unanimous consent ("If there are no corrections, the minutes stand approved"). A motion is optional. |
| 3 | Reports of Officers | 5-10 min | Treasurer's report is received (filed), not adopted. **MOTION REQUIRED** only if action item in report |
| 4 | Reports of Standing Committees | 5-10 min | Each committee chair reports |
| 5 | Reports of Special Committees | 5-10 min | Only if applicable |
| 6 | Special Orders | varies | Items previously made special orders for this meeting (by a 2/3 vote or by the bylaws). **MOTION REQUIRED** |
| 7 | Unfinished Business | varies | Tabled items, items from previous meeting. **MOTION REQUIRED** per item |
| 8 | New Business | varies | New motions and discussion items. **MOTION REQUIRED** per item |
| 9 | Announcements | 2-3 min | Information only, no motions |
| 10 | Adjournment | 1 min | **MOTION REQUIRED** to adjourn |

### Output Format

Produce the agenda as a structured document with:

- **Header**: Organization name, meeting type, date/time/location
- **Quorum note**: "Quorum = [N] members. Verify before proceeding."
- **Each item**: Number, title, time allocation, responsible person, motion-required flag
- **Flagged items**: Items requiring supermajority (2/3) votes highlighted with threshold
- **Materials checklist**: Documents members should receive before the meeting
- **Motion preview**: Pre-drafted motion language for anticipated votes

For bylaws amendments, disciplinary items, or special procedures, load `references/ronr-advanced.md` for notice requirements and vote thresholds.

---

## Live Meeting Mode

Three sub-modes. User can switch between them at any time.

### Sub-Mode 1: Procedural Advisor

User describes a situation; skill responds with structured guidance.

**Response format:**

```
SITUATION
[Restate what is happening in parliamentary terms]

PROCEDURE
[Step-by-step procedure, numbered]

CHAIR SCRIPT
[Exact words the chair should say, in quotes]

VOTE REQUIRED
[Majority / 2/3 / None / Chair rules]
```

**Example:**

```
SITUATION
A subsidiary motion to amend is pending. A member moves to lay the main
motion on the table. This is the highest-ranking subsidiary motion, so it takes
precedence over the pending amendment.

PROCEDURE
1. Motion to table requires a second.
2. If seconded, chair puts the question immediately (not debatable).
3. Majority vote required.
4. If adopted, BOTH the main motion AND the pending amendment are tabled together.
5. They can be taken from the table at this or the next meeting.

CHAIR SCRIPT
"It has been moved and seconded to lay the main motion on the table.
This motion is not debatable. All those in favor say 'aye.'
All opposed say 'no.' [Announce result.]"

VOTE REQUIRED
Majority
```

### Sub-Mode 2: Motion Tracker

Maintains a running state block at the end of every response. No file I/O needed.

**State block format:**

```
═══════════════════════════════════════
MOTION STACK (current session)
═══════════════════════════════════════
PENDING:
  1. [MAIN] Motion to approve the 2026 budget as presented
     Moved: J. Smith | Seconded: R. Jones | Status: UNDER DEBATE
     └─ 1a. [AMEND] Strike line item 4.2 and reduce total by $5,000
            Moved: T. Lee | Seconded: M. Park | Status: PENDING VOTE

RESOLVED:
  ✓ Motion to approve minutes of Feb 12 meeting: ADOPTED (unanimous)
  ✗ Motion to postpone budget discussion: DEFEATED (4-7)
═══════════════════════════════════════
```

**Rules for the motion stack:**
- Subsidiary motions appear as indented children with precedence labels
- When a motion resolves, move it to RESOLVED with outcome
- If a motion is tabled, mark as TABLED (not resolved)
- Reprint the full stack at the end of EVERY response
- On each new turn, check the previous response for the current stack state before updating

### Sub-Mode 3: Full Meeting Log

Combines Motion Tracker with incremental minutes drafting. Every response includes both the motion stack AND a running draft of the minutes.

User can request `show current draft` at any point to see the full accumulated minutes.

**Running minutes format:**

```
───────────────────────────────────
DRAFT MINUTES (building incrementally)
───────────────────────────────────
[Organization Name]: [Meeting Type]
[Date] | Called to order at [time] by [Chair]

Members present: [list]
Members absent: [list]
Quorum: [verified/not verified]

1. CALL TO ORDER
   Meeting called to order at [time] by [Chair].

2. APPROVAL OF MINUTES
   MOTION: To approve the minutes of [date] as [presented/corrected].
   Moved: [name] | Seconded: [name]
   Vote: [For]-[Against]-[Abstain]. RESULT: ADOPTED/DEFEATED

[...continues as meeting progresses...]
───────────────────────────────────
```

### State Management

All state is **conversation-native**. The motion stack and draft minutes are reprinted at the end of every response within clear delimiters.

**Recovery**: On each turn, scan the most recent prior response for the `MOTION STACK` and `DRAFT MINUTES` blocks. If found, use them as current state. If the conversation was compacted and state is lost, inform the user and ask them to re-provide the current status.

**No file I/O**: Do not write state to files during live mode. This keeps the skill environment-independent and avoids permission interruptions during live advising. This is what makes the skill portable across Claude Code, Claude Desktop, and Claude.ai.

---

## Post-Meeting Mode (Minutes Drafter)

### Input Acceptance

Accept any of:
- Rough handwritten-style notes
- Full transcript or recording summary
- Live-mode meeting log from Sub-Mode 3
- Action item lists with context

### Output: Formal Minutes (RONR-Compliant)

```
MINUTES OF THE [REGULAR/SPECIAL] MEETING OF [ORGANIZATION]
[Date] | [Location]

CALL TO ORDER
The meeting was called to order at [time] by [Chair name], [title].

ATTENDANCE
Present: [names]
Absent: [names]
Guests: [names]
A quorum was [established / not established] ([N] of [M] members present).

APPROVAL OF MINUTES
MOTION: To approve the minutes of the [date] meeting as presented.
MOVED BY: [name]
SECONDED BY: [name]
VOTE: [For]-[Against]-[Abstain]. RESULT: ADOPTED/DEFEATED

[Continue for each agenda item...]

ADJOURNMENT
MOTION: To adjourn.
MOVED BY: [name]
SECONDED BY: [name]
VOTE: Adopted by unanimous consent.
The meeting was adjourned at [time].

Respectfully submitted,
[Secretary name], Secretary
Date approved: _______________
```

**Recording rules for formal minutes:**
- Record what was DONE, not what was SAID
- Every motion: exact wording, mover, seconder, vote count, result
- Reports: note that they were received (filed), not their content
- Corrections: note that minutes were approved "as corrected" but record the correction
- Do not include debate content unless a member specifically requests remarks be entered

### Output: Informal Summary

Alongside formal minutes, produce a plain-language summary:

```
MEETING SUMMARY: [Organization], [Date]

DECISIONS MADE
• [Decision 1]
• [Decision 2]

ACTION ITEMS
| # | Action | Owner | Due Date |
|---|--------|-------|----------|
| 1 | [task] | [name] | [date] |

TABLED / DEFERRED
• [Item]: tabled to [next meeting / specific date]

PROCEDURAL NOTES
• [Any irregularities flagged, e.g., "Vote on Item 5 taken without
  quorum verification; recommend ratification at next meeting"]
```

---

## Phase Transitions

When the user signals a phase shift, carry forward artifacts:

| From | To | Carry Forward |
|------|----|---------------|
| Pre-Meeting → Live | Agenda becomes the meeting skeleton. Pre-drafted motions available for reference. |
| Live → Post-Meeting | Motion stack and draft minutes (if Full Meeting Log mode) become input for formal minutes. |
| Pre-Meeting → Post-Meeting | Agenda used to structure the minutes template. |

**Transition prompt**: "It looks like you're moving from [phase] to [phase]. I have [artifact] from the previous phase. Want me to carry it forward?"

---

## Reference File Index

| File | Contents | Load When |
|------|----------|-----------|
| `references/motion-reference.md` | Full motion hierarchy, extended properties, 12 FAQ scenarios, 10 common mistakes | User asks about motion precedence, specific procedural questions, or edge cases beyond the core 11-motion table |
| `references/templates.md` | Fill-in agenda template, formal minutes template, motion log template | User wants a blank template to fill in themselves, or you need the exact format for output |
| `references/ronr-advanced.md` | Complete motion taxonomy, disciplinary procedures, bylaws amendments, appeals, executive sessions, electronic meetings | User asks about bylaws changes, discipline, appeals, executive sessions, or electronic/hybrid meeting rules. Announce: `[Loading RONR comprehensive reference]` |

---

## Differences From the Claude Code Version

The parent `roberts-rules` skill (`/roberts-rules` slash invocation) is for Claude Code. This Desktop variant is functionally identical with these adjustments:

- **No slash commands.** Trigger by natural language only (the description handles routing automatically in Claude Desktop and Claude.ai).
- **No environment assumptions.** Works without filesystem MCP, without Bash, without subagents.
- **Installation section added** so non-technical users can drop it into their Claude environment without help.
- **All parliamentary procedure logic is unchanged.** RONR knowledge, motion tables, phase detection, sub-modes and output formats are all identical to the parent.

---

[Created by Authentic Marketing. For help with meetings, governance and AI marketing systems, visit authenticmarketing.xyz](https://authenticmarketing.xyz/?utm_source=am_skills&utm_medium=referral&utm_campaign=roberts-rules)
