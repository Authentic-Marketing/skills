# MESSAGING.md Spec Reference (alpha)

The single contract for the file the skill emits and the linter enforces. The element catalog
(`element-catalog.md`) lists the elements; this file defines the grammar every element uses,
the checks, and the section order. Where this file and the linter disagree, the linter is a
defect and this file wins until the linter is fixed.

Precedent: DESIGN.md (Google Labs, dual-layer). MESSAGING.md borrows the shape (YAML
frontmatter of machine-readable tokens plus a markdown body of rationale) and one rule from it:
tokens reference other tokens instead of repeating values. Here the referenced tokens live in
files the client already treats as authoritative, not inside MESSAGING.md.

---

## 1. File structure

```
---
[YAML frontmatter: messaging tokens, loaded WHOLE by agents]
---

[Markdown body: rationale, retrieved BY SECTION by agents]
```

The body is agent-facing. It carries inline references (section 3) exactly as the frontmatter
does, and an agent reading it receives the reference token, which is the point. Rendering the
references into prose for a human reader is out of scope for this skill and for the file.

## 2. Frontmatter header (required keys)

```yaml
---
version: "alpha"                 # spec version, literal
client: <slug>                   # folder name under clients/
name: <Company>
description: <one sentence>
last_verified: <YYYY-MM-DD>
provenance_default: compiled     # applies to any plain-string leaf (section 4)
precedence: { ... }              # section 6, mandatory
```

## 3. Reference grammar

A reference is a `{class.locator}` token. It may stand alone as a field value or sit inline in
prose. The linter resolves every token it finds anywhere in the file, frontmatter and body.

| Class | Form | Resolves in | Locator rule |
|---|---|---|---|
| claims | `{claims.<dotpath>}` | `<client>/canonical-claims.yaml` | Dot path through mappings; a list element by zero-based index in brackets, `{claims.pillars[0]}`. Keys must be plain (no dots or spaces). Every segment must exist. |
| proof | `{proof.<ATOM-ID>}` | `<client>/proof-ledger.yaml` | Matched by the `id` field of an entry in `entries[]`, never by position. Atom ids match `[A-Z]{2,5}-\d{2,4}`. |
| persona | `{persona.<persona_id>}` | `<client>/icps/**/*.yaml` | Matched by the `persona_id` field, or `id` when a file has no `persona_id`. Zero hits fail; two or more hits fail as ambiguous. |
| icp | `{icp.<icp_id>}` | `<client>/icps/<icp_id>/` | The directory must exist and contain `icp.yaml`. |

Source overrides for fixtures and re-runs: `--claims`, `--proof`, `--personas`, `--registry`
point the resolver at specific files or a directory instead of the client tree.

### 3a. Gate state of a resolved target (check 3)

Resolution succeeding is not enough. After a `{claims.*}` token resolves, the linter reads the
target and every ancestor mapping on the path and fails the reference when any of these hold:

- an ancestor or the target carries a `verification_status` or `verification_status_floor` other
  than `verified` or `approved`, or `gated: true`, or a `status` of `gated`, `retired`, `pending`,
  `draft`, `unverified`, or `proposed`;
- any path segment named `never_use`, `never_mention`, or `forbidden_framings` is followed by
  a further segment (a reference INTO a banned list is a reference to a banned value); a
  reference to the whole list, as `vocabulary.banned_framings` carries, is allowed;
- the resolved scalar string appears verbatim in a `never_use` or `never_mention` list that is
  a sibling of the target under the same parent.

After a `{proof.*}` token resolves, the linter fails it unless the atom's `verification_status`
is `verified` or `approved`. An atom with `cite_ready: false` does not fail: MESSAGING.md is not a
published page. The linter reports, per proof atom, `cite_ready`, `date` presence, and
`source_url` presence (with `--json`) for the metadata proof-state table. Check `cite_ready`
before the fact is used on a published page.

## 4. Field value forms and the provenance envelope

Every leaf that carries text is either a plain string or an envelope.

Labelling rule: text lifted unchanged from a client-authored source is an envelope with `supplied` (the skill asserts the bytes occur in the named source); load-bearing client wording (pillar names, boilerplate, hooks the client wrote) additionally carries `client_verbatim: true` with an anchor; a plain string is always our own compiled wording, never a client span.

A plain string is permitted only where `provenance_default` applies (a `compiled` or
`supplied` field with no anchor, no verbatim status, and no ratification need). Any field that
is `proposed`, `spoken`, `client_verbatim`, `translated`, or `ratified` MUST be an envelope.

```yaml
field:
  text: "..."                        # the value
  provenance: supplied|crawled|compiled|proposed|spoken
  source: "<repo path or artifact>#<locator>"   # recommended for every envelope
  client_verbatim: false             # true only for text the client authored, carried byte-for-byte
  client_verbatim_id: "<slug>:CV-nnn"   # anchor form 1: an entry in <client>/client-verbatim.yaml
  source_artifact: "<repo path>"     # anchor form 2: a file that contains the bytes of `text`
  translated: false                  # true when `text` is a translation; never with client_verbatim
  ratified: { by: <name>, date: <YYYY-MM-DD>, record: <repo path> }   # required for proposed|spoken under the client tree
  anchor: { file: <path>, start_line: <n>, end_line: <n> }             # spoken: the verbatim span
  confidence: verbatim|close_paraphrase|inference                      # spoken only, closed set
```

Provenance meanings: `supplied` (a client-authored source document), `crawled` (website
pages), `compiled` (the existing client tree), `proposed` (the skill's
own synthesis, awaiting ratification), `spoken` (a transcript proposition). `supplied` outranks
`crawled` where they disagree.

### 4a. Client-facing definition (check 7)

An output path under `clients/` is client-facing. Under such a path every
`proposed` or `spoken` field must carry a complete `ratified` block or the file fails. Under
`outputs/` the same file passes and the linter reports the unratified count.

### 4b. Client-verbatim anchoring and integrity (checks 5 and 6)

A field with `client_verbatim: true` must carry `client_verbatim_id` or `source_artifact`
(check 6). With an id, the LF-normalized sha256 of `text` must equal the registry entry's
`sha256` (UTF-8 bytes, line endings normalized to LF). With an
artifact, the bytes of `text` must occur in the artifact file (check 5). A verbatim field with
`translated: true` fails (check 6). Verbatim byte ranges are exempt from the literal-fact scan
(check 4); nothing else is.

The skill never mints a registry entry. A span the extraction pass suspects is client-authored
but cannot anchor is carried with the marker `[VERIFY-VERBATIM]` in front of the text and
`provenance: proposed`; such a span is not exempt from check 4, so an unanchored suspected
span carrying a literal fact holds the file until a person rules on it.

## 5. Literal-fact rule (check 4)

Applied to every scalar string in the frontmatter (except the exempt keys below) and to the
whole body, after removing reference tokens and client-verbatim byte ranges. A hit fails the
file and names the line.

A literal fact is any of:

1. A number followed within two tokens by a unit or qualifier from this vocabulary:
   `percent`, `%`, `+`, `x`, `ms`, `second(s)`, `minute(s)`, `hour(s)`, `day(s)`, `week(s)`,
   `month(s)`, `year(s)`, `million`, `billion`, `M`, `K`, `app(s)`, `user(s)`, `employees`, `team(s)`, `location(s)`,
   `countries`, `site(s)`, `session(s)`, `customer(s)`, `companies`,
   `review(s)`, `star(s)`, `USD`, `$`, `out of`, `of the top`.
2. Any integer of four or more digits (thousands separators allowed) or any decimal number.
3. The patterns `N of the top M` and `N out of M`.
4. Certification and framework vocabulary: `SOC 2`, `SOC2`, `ISO <digits>`, `FedRAMP`,
   `HIPAA`, `PCI DSS`, `GDPR`, `CCPA`, `NERC CIP`, `IEC 62443`, `NIST 800-<digits>`, `CMMC`,
   `StateRAMP`, `Common Criteria`.
5. Any name listed under the claims source's `customer_proof.verified_named` or
   `named_customers` when a claims source is loaded.

Exempt: the header keys `version`, `last_verified`, `client`, `name`; every `ratified.date`,
`anchor.*`, and `source` value; pillar and use-case `id` fields; integers below 1000 with no
vocabulary word within two tokens (so `3-click`, `five pillars`, `step 2` pass); ISO dates in
metadata; reference tokens; client-verbatim byte ranges.

This rule is deliberately a heuristic. If a legitimate phrase trips it, the
remedy is a reference or a rewrite of our prose, never a narrower rule; a rule change is a
decision for whoever owns the linter, not for a run.

## 5a. Knowledge block (optional element, `knowledge_block`)

The knowledge block idea comes from Christopher Penn of Trust Insights ([Almost Timely News, 2025-03-02](https://www.christopherspenn.com/2025/03/almost-timely-news-%F0%9F%97%9E%EF%B8%8F-how-to-optimize-your-marketing-for-ai-2025-03-02/)). This spec adds the reference-only and publish rules.

The company's short self-description, reused unchanged on every surface that carries it: what
the company does and for whom, how it differs, and its key expertise. In this file it carries no free text: every sentence is a reference.

```yaml
knowledge_block:
  sentences: ["{claims.<path>}"]               # 1 to 3 entries; each entry is exactly one claims token
  publish: { by: "", date: "", record: "" }   # empty as emitted; a named human fills all three
  placement: [page_footer, markdown_copy_header, youtube_description, press_boilerplate]
  provenance: compiled
  source: "<repo path>#<locator>"
```

- `sentences`: a list of 1 to 3 entries. Each entry is exactly one `{claims.<path>}` token and
  nothing else, pointing at the claims paths that carry the positioning and boilerplate facts.
  `{proof.*}`, `{persona.*}`, and `{icp.*}` tokens are refused in a sentence.
- `publish`: `{by, date, record}`. The skill emits all three empty and never fills them. A named
  human fills them; `record` is the repo path of the file that holds the approval.
- `placement`: the surfaces that reuse the block (page footer, the header of a page's markdown
  copy, a YouTube description, press-release boilerplate).
- `provenance` and `source`: as section 4.
- The block never names a competitor. Contrast stays in `contrast_classes`.

The linter scans the block like any other field: an unresolved token fails check 2, a gated
target fails check 3, and a literal with digits fails check 4. A literal sentence without digits
passes the linter, so whatever publishes the block must also confirm that every sentence is
exactly one `{claims.*}` token that resolves to a string, and that `publish` names a person, a
date, and an existing approval record. Otherwise publish nothing in its place.

## 6. Precedence stanza (mandatory, check 1)

```yaml
precedence:
  surfaces:
    - surface: website
      authority: [<ordered repo paths; this file first unless a client override is named>]
    - surface: non-website
      authority: [...]
    - surface: bylined
      authority: [...]
  facts: clients/<slug>/canonical-claims.yaml
  proof: clients/<slug>/proof-ledger.yaml
  personas: clients/<slug>/icps/
  voice: <repo path of the client voice file>
  page_framework: "MESSAGING.md is the company-level messaging source. A per-page messaging framework derives from it and wins on per-page wording; MESSAGING.md wins on category, pillar identity, vocabulary, and claim references."
  guardrails_boundary: "Guardrails in this file carry the messaging frame only: frame, altitude, lead order, and never-framings. Tone, register, and sentence-level style are voice and live in the file named under precedence.voice; this file never carries them."
```

The two sentences are fixed text and are reproduced verbatim in every generated file.

## 7. Body: canonical section order (check 9)

H2 headings, in this order, all present, none duplicated. Extra sections are preserved.

| Order | Section |
|---|---|
| 1 | Overview |
| 2 | Category and Altitude |
| 3 | Core Insight and Narrative Arc |
| 4 | Pillars |
| 5 | Personas and Segments |
| 6 | Competitive Frame and Objections |
| 7 | Vocabulary and Boilerplate |
| 8 | Do's and Don'ts |

## 8. Companion: MESSAGING-metadata.yaml

```yaml
skill: messaging-md
generated_by: "Compiled with messaging-md, an Authentic Marketing method (https://authenticmarketing.xyz)"
spec_version: "alpha"
client: <slug>
run: { date, mode, inputs: [paths], output_path }
provenance_counts: { supplied, crawled, compiled, proposed, spoken }
unratified: { proposed: <n>, spoken: <n> }
proof_state: [{ atom, cite_ready, has_date, has_source_url }]
unresolved: [{ token, reason }]
spoken_ledger:                       # meaning ledger (transcript mode)
  - { proposition, element, field, speaker, side: client|customer|third_party|unknown, anchor: {file,start_line,end_line}, confidence }
drift_report: <path>                 # section 9
lint_history: [{ iteration, errors, fixes }]
assumptions: [{ id, assumption, source, impact }]
files_loaded_by_phase: { pre_scan: [], extraction: [], resolution: [], assembly: [] }
```

Check 12 (meaning-ledger anchoring): every `spoken_ledger` entry carries a complete `anchor`
and a `confidence` from the closed set.

## 9. Drift report (check 11)

A YAML file, flat and descriptive. Allowed top-level keys: `client`, `date`, `vocabularies`,
`already_resolved`, `findings`. No free-text verdict key.

```yaml
vocabularies:                        # every competing enumeration of one element, side by side
  - element: pillars
    name: <label>
    file: <repo path>
    line_range: [a, b]
    provenance: <supplied|crawled|compiled>
    status: ratified|legacy|higher_altitude|unresolved   # only from a cited ruling, else unresolved
    ruling_source: <repo path>#<lines>                    # required when status is not unresolved
already_resolved:                    # copied byte-for-byte from the cited ruling, never synthesized
  - { note: "<verbatim>", source_file: <path>, line_range: [a, b] }
findings:
  - { kind: duplicate_key|stale_pointer|contradiction|missing_source, file, lines, detail }
```

Neutrality rule: no `vocabularies` entry field and no `findings.detail` may contain
comparative, superlative, or prescriptive language attached to a vocabulary: the linter fails
on `should`, `must adopt`, `replace`, `better`, `stronger`, `weaker`, `correct`, `wrong`,
`recommend`, `prefer`, `best`, `winner` (case-insensitive, word-bounded).

## 10. The eleven linter checks

| # | Check | Fails when | Failing fixture |
|---|---|---|---|
| 1 | schema shape | a required element (catalog) or the precedence stanza is absent, a header key is missing, a provenance value is outside the set, or an envelope's `text` is not a string (a nested envelope) | fail-missing-precedence-stanza, fail-envelope-text-nested |
| 2 | reference resolution | any token in any class does not resolve, or resolves ambiguously | fail-claims-missing-path, fail-proof-missing-atom, fail-persona-missing-id |
| 3 | gate state | a resolved target is gated, or the path enters a banned list, or the value is in a sibling banned list | fail-claims-gated-certification, fail-claims-into-never-use, fail-proof-gated-atom |
| 4 | literal-fact scan | section 5 fires outside exempt ranges, frontmatter or body | fail-frontmatter-bare-statistic, fail-body-bare-statistic |
| 5 | client-verbatim integrity | the bytes do not match the registry hash or are absent from the artifact | fail-verbatim-span-edited |
| 6 | client-verbatim anchoring | no id and no artifact, or `translated: true` | fail-verbatim-unanchored, fail-verbatim-translated |
| 7 | ratification by path | proposed or spoken without `ratified` under a client-facing output path | fail-unratified-proposed (fail and pass legs), fail-unratified-spoken |
| 8 | duplicate keys | the file's own frontmatter carries a duplicate key at any depth, or a reference enters a key that is duplicated in a loaded source (the reference is refused). A source duplicate on its own is reported as a note and must appear in the drift report (check 11 enforces that) | fail-claims-into-duplicated-key, pass-source-duplicate-not-referenced, fail-drift-report-missing-duplicate-finding |
| 9 | section order | body H2s missing, duplicated, or out of order | fail-section-order |
| 10 | retired | never; the number is not reused | none |
| 11 | drift-report neutrality | section 9 rule | fail-drift-report-prescriptive |
| 12 | meaning-ledger anchoring | a spoken_ledger entry lacks an anchor or uses a confidence outside the set | fail-ledger-unanchored-proposition |

Exit status: non-zero on any failure. Output: one line per finding, `CHECK <n> <name>: <file>:<line>: <detail>`, then a summary line. `--json` emits one JSON object with the findings and the proof-state table.

## 11. CLI

```
python3 tools/messaging_md_lint.py <MESSAGING.md>
    --client <slug>                       # resolve against <root>/clients/<slug>/
    [--root <dir>]                        # project root; default: the working directory
    [--output-path <path>]                # where the file will be written (check 7); default: the file's own path
    [--claims <yaml>] [--proof <yaml>] [--personas <dir>] [--registry <yaml>]   # source overrides
    [--metadata <MESSAGING-metadata.yaml>]  # enables check 12
    [--drift-report <yaml>]                 # enables check 11
    [--json]
python3 tools/messaging_md_lint.py --selftest   # runs tools/fixtures/manifest.yaml
```
