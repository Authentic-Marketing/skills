# Element Catalog: what a MESSAGING.md carries, who reads it, what stays out

Every element uses the grammar in `spec-reference.md`: leaves are plain strings or provenance
envelopes, and facts are references, never literals.

`required: yes` means the linter's schema-shape check fails when the element is absent.
A client without an optional element omits it.

"Used for" names the work that reads the element.

---

## The precedence stanza (required)

Which file wins on which surface; the fact, proof, persona, and voice sources; the two fixed
sentences (page framework, guardrails boundary). Schema in `spec-reference.md` section 6.

Used for: everything, as the load order. A new client's order is proposed from CLIENT.md and marked
`proposed`.

## 1. positioning (required)

```yaml
positioning:
  one_line: <envelope or string>
  for: ...            # the buyer set
  who_need: ...       # the need
  is_a: ...           # the category claim
  that: ...           # what it provides
  unlike: ...         # the alternatives, as classes
  proves: ...         # what it demonstrates
```

Used for: page copy, page planning, sales decks.

## 2. big_idea (optional)

```yaml
big_idea:
  text: ...
  alternate_expressions: [{ text, best_use }]
```

Used for: homepage heroes, keynote openers.

## 3. category (required)

```yaml
category:
  buyer_frame: ...        # the door the buyer walks through (e.g. maintenance software)
  strategic_frame: ...    # the claim the company makes (e.g. maintenance assurance)
  ladder:                 # altitude rungs, one term each
    - { rung: headline|differentiator|wedge|executive_frame|operating_model|proof, term, use_when }
  own: [...]              # what the company owns, as phrases
  do_not_own: [...]       # what it refuses to own
```

Used for: page planning, headlines, search targeting.

## 4. themes (optional; company-altitude, distinct from pillars)

```yaml
themes:
  - { id, name, focus_areas: [...] }
```
The company theme architecture, where a client keeps one above the pillar layer. Themes are never
a competing pillar set.

Used for: decks and company-level narrative.

## 5. core_insight (required)

```yaml
core_insight:
  gap: ...                          # the structural problem the company exists for
  from_to: [{ from, to, why }]      # the shift in buyer framing
  why_now: ...
```

Used for: homepage narrative, long-form content.

## 6. narrative_arc (optional)

```yaml
narrative_arc:
  steps: [{ step, say, avoid }]
  field_arc: ...                    # the one-paragraph spoken version
```

Used for: homepage scroll order, decks, talks.

## 7. pillars (required)

```yaml
pillars:
  - id: <kebab>
    name: <envelope; client_verbatim when the client's wording is load-bearing>
    headline: ...
    white_space: ...
    why_it_resonates: ...
    focus_areas: [...]
    proof: ["{claims.<path>}", "{proof.<ATOM-ID>}"]     # references only
    proof_needed: [...]
    hooks: { cold, warm }
    personas: ["{persona.<id>}"]
```

Used for: page planning, per-page messaging, campaigns.

## 8. personas (required; reference plus routing only)

```yaml
personas:
  - ref: "{persona.<persona_id>}"
    lead_message: ...
    pillars: [<pillar ids>]
```
`owns`, `worries`, `earns_attention`, pains, and objections resolve from the persona card and
its ICP YAML at read time; they are never re-authored here.

Used for: persona targeting in any content.

## 9. use_cases (optional)

```yaml
use_cases:
  - { id, buyer_problem, value, personas: [refs], pillars: [ids] }
```

Used for: solution and use-case pages.

## 10. contrast_classes (optional)

```yaml
contrast_classes:
  - { class, they_claim, we_differ, name_on_owned_pages: true }
```
Classes, never brands, on owned pages.

Used for: comparison content, competitive pages.

## 11. objections (optional)

```yaml
objections:
  - { objection, response, proof: [refs] }
```

Used for: sales content, FAQs.

## 12. vocabulary (required)

```yaml
vocabulary:
  owned_terms: [...]
  for_humans: [...]                  # plain words that land with human readers (e.g. alert, fired)
  for_machines: [...]                # literal terms search and AI answer engines must see to match buyer questions
  favor: [...]
  avoid: [{ avoid, use_instead }]
  acronyms: [{ term, spell_out_first: true }]
  banned_framings: "{claims.forbidden_framings}"   # a reference into the claims source, never a copy
  terminology: [{ term, definition, versus }]
```

Used for: every draft, and any terminology check.

## 13. boilerplate (optional)

```yaml
boilerplate: { tagline, words_25, words_50, words_100, approved_short }
```

Used for: about blocks, press releases, profiles.

## 14. guardrails (required; messaging frame only)

```yaml
guardrails:
  always: [...]
  never: [...]
  editorial_direction: <one line>
```
Boundary: guardrails are frame, altitude, lead order, and never-framings. Tone,
register, sentence length, and any sentence-level style rule are voice and live in the file
named under `precedence.voice`; when a source section mixes both, the extraction pass splits it and drops the voice half with a logged pointer.

Used for: drafting and editorial review.

## 15. proof_architecture (optional)

```yaml
proof_architecture:
  available: ["{proof.<ATOM-ID>}", "{claims.<path>}"]
  needed: [...]                     # proof gaps, in words
  build_priority: [...]
```

Used for: evidence planning and fact checks.

## 16. keyword_clusters (optional)

```yaml
keyword_clusters:
  - { cluster, role, answer_spine }
```

Used for: search and answer-engine briefs.

## 17. segments (optional)

```yaml
segments:
  - { icp: "{icp.<icp_id>}", entry_angle, pain_variant }
```

Used for: industry pages and segment campaigns.

## 18. gtm_annex (optional pointer)

```yaml
gtm_annex: <repo path> | null
```
A pointer to the GTM material the file never carries (section "What stays out").

---

## Required set (schema-shape check reads this list)

`precedence`, `positioning`, `category`, `core_insight`, `pillars`, `personas`, `vocabulary`,
`guardrails`.

## What stays out of MESSAGING.md

These appear in the source documents and are useful to humans, but no content-producing agent
loads them, and loading them costs context for nothing. They go to the GTM annex or stay in the
source: offer architecture and funnel-stage systems; SDR sequences, talk tracks, discovery
questions, demo narratives; revenue operating model, scoring, routing, metrics, dashboards;
partner and channel messaging, analyst and PR narratives; website navigation and landing-page
frameworks; market sizing and research; control-by-control compliance mappings (those are proof
atoms, not messaging); voice and tone rules (the voice file).

## Client-verbatim spans

Any element leaf may be `client_verbatim: true` with an anchor (`spec-reference.md` 4b).
Typical: pillar names the client protects, a named contact's product paragraph,
a quoted client figure. Carried byte-for-byte, never tightened, never paraphrased, exempt from
the literal-fact scan by byte range.
