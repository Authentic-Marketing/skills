# Input Adapters: every input shape to the element schema

One normalizer phase applies these maps in every mode. A source field with no row here is
logged as `unmapped: <source key>` in the metadata and is never dropped silently. A target
element with no source field is left absent (the extraction passes may propose it).

Values carried through an adapter keep the provenance of their input mode (`compiled` for a
client tree, `crawled` for website pages, `supplied` for a client document) and a
`source` locator of `<file>#<yaml path or heading path>`. Any literal fact inside a mapped
value is replaced by a reference or `[NEEDS SOURCE: ...]` at resolution, never carried.

---

## A. The client folder (`--from-client`)

| Source | Target |
|---|---|
| `canonical-claims.yaml` `positioning.one_line` | `positioning.one_line` as `{claims.positioning.one_line}` |
| `canonical-claims.yaml` `pillars[]` | `pillars[].name` |
| `canonical-claims.yaml` `proof_claims.*.canonical` | `pillars[].proof`, `proof_architecture.available[]` as references |
| `canonical-claims.yaml` `forbidden_framings` | `vocabulary.banned_framings` as `{claims.forbidden_framings}` |
| `proof-ledger.yaml` `entries[].id` | `pillars[].proof`, `proof_architecture.available[]` as references |
| `icps/*/personas/*.yaml` | `personas[].ref` |
| `icps/*/icp.yaml` | `segments[].icp` |
| `positioning/*.md`, or other documents CLIENT.md names | read as supplied documents (section E) |

## B. An existing messaging framework file

Frameworks differ. Map by meaning and log anything that does not fit.

| Source content | Target |
|---|---|
| positioning statement, tagline, core promise | `positioning`, `boilerplate.tagline`, `big_idea.text` |
| category | `category` |
| pillars | `pillars[]`; when the claims file names a canonical set, recorded in the drift report as a competing version and NOT merged |
| proof points | references matched to the claims file or proof ledger; unmatched go to `proof_needed` in words |
| audiences | `personas[]` by matching persona id; unmatched are logged |
| use cases, objections | `use_cases[]`, `objections[]` |
| differentiation | `contrast_classes[]`, as classes |
| editorial rules | `guardrails`, messaging frame only; voice rules are dropped and logged |
| product-level messaging, compliance mappings | logged, not carried |

## C. Website pages (`--crawl`)

Fetch the pages with whatever web tool the host provides (Firecrawl or a built-in fetch tool).
Take the homepage, about, product or solution, and pricing pages first, at most 10 pages. Save
each page as markdown with its URL, outside `clients/`, and pass the saved files to the isolated
subagent. No field map: pages are chunked by heading, `source` is `<url>#<heading path>`, and
provenance is `crawled`. A page that returns almost no text is logged as thin and skipped. A
summary the skill writes itself is `proposed`, never `crawled`.

## D. MESSAGING.md itself (re-runs and `--from-client` when a file already exists)

Identity map: every element key maps to itself. The existing file's `provenance` and
`ratified` blocks are preserved field by field; a re-run may add fields and may replace a
`proposed` field only when the new value is `supplied`, `compiled`, or `crawled`; a `ratified`
field is never replaced. Differences between the existing file and the new compile land in the
drift report as `contradiction` findings.

## E. Supplied documents (`--from-docs`)

No field map: the documents are chunked by heading and passed to the extraction passes as
text. The adapter contributes only the `source` locator (`<file>#<heading path>`) and the
document class it detected from the title and headings (positioning, brand context, offering,
customer profile, psychology, offers, research, other). Documents classed `offers` and
`research` are not passed to the passes; their paths are recorded as `gtm_annex` candidates.

## F. Transcripts (`--from-transcripts`)

No field map: see `transcript-extraction.md`. The adapter validates the manifest, numbers the
lines, and rejects (HOLD) any transcript whose manifest language is not `en`.
