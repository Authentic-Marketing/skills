# Authentic Marketing Confidence Score: DESIGN.md Extraction Quality (Desktop)

4-dimension weighted scoring for DESIGN.md extraction quality in environments without the external `@google/design.md` linter.

The parent `design-md` skill uses 5 dimensions including `lint_compliance`. This variant drops `lint_compliance` (no Bash/Node available to run the CLI linter) and renormalizes the remaining weights to sum to 1.0.

---

## Formula

```
overall_confidence = (
  color_extraction      * 0.35 +
  typography_extraction * 0.25 +
  component_coverage    * 0.25 +
  spacing_evidence      * 0.15
)
```

Each dimension is scored 0-100. Overall is a weighted sum, capped at 100.

---

## Dimension 1: Color Extraction (weight: 0.35)

Colors are the most important and most verifiable tokens. The lint dimension's weight was largely redistributed here because color validity is the highest-signal proxy for overall quality in the absence of an external linter.

| Score | Criteria |
|-------|----------|
| 100 | primary + secondary + 3+ semantic colors (error, success, warning, info), all from explicit CSS vars |
| 85 | primary + secondary + 1-2 semantic colors |
| 70 | primary + secondary only |
| 55 | primary + one other color |
| 40 | primary color only |
| 20 | colors extracted but no clear primary identified |
| 0 | no colors extracted |

**Bonus +5:** Colors sourced from CSS custom properties (explicit, not inferred)
**Penalty -10:** Any color value that fails hex validation (do a manual regex check)

---

## Dimension 2: Typography Extraction (weight: 0.25)

| Score | Criteria |
|-------|----------|
| 100 | 5+ typography levels with complete properties (family, size, weight, lineHeight) |
| 85 | display + heading + body + label + code, all with family + size + weight |
| 70 | heading + body with complete properties |
| 55 | heading + body with family + size only (missing weight/lineHeight) |
| 40 | body only with complete properties |
| 20 | font family detected but no scale extracted |
| 0 | no typography extracted |

**Bonus +5:** Google Fonts link detected (confirms exact font family)
**Penalty -10:** Font family is a generic fallback only ("sans-serif", "serif")

---

## Dimension 3: Component Coverage (weight: 0.25)

| Score | Criteria |
|-------|----------|
| 100 | 12+ components with state variants (hover, focus, disabled) |
| 85 | 10-11 components with at least hover states |
| 70 | 8-9 components |
| 55 | 5-7 components |
| 40 | 3-4 components |
| 20 | 1-2 components |
| 0 | no components extracted |

**Bonus +10:** All components use `{token.ref}` syntax (no hardcoded values)
**Penalty -5 per component:** Component has no state variants at all

---

## Dimension 4: Spacing Evidence (weight: 0.15)

Spacing inference is the least reliable extraction. Scoring reflects confidence in the signal.

| Score | Criteria |
|-------|----------|
| 100 | Spacing scale found in explicit CSS custom properties |
| 85 | Tailwind spacing utilities detected, scale derived |
| 70 | Consistent padding/margin clusters form a clear base-unit scale (all values divisible by base) |
| 55 | Padding/margin values cluster but with outliers (>20% off-scale) |
| 40 | Spacing values collected but no clear scale pattern |
| 20 | Fewer than 5 spacing values found across all pages |
| 0 | No spacing data extracted |

---

## Confidence Levels

| Range | Level | Meaning |
|-------|-------|---------|
| 80-100 | High | Strong source evidence. Review before use. Self-validation reported clean. |
| 60-79 | Medium-High | Functional with minor gaps. Review assumptions and self-validation flags before production use. |
| 40-59 | Medium-Low | Usable but significant assumptions. Manual review recommended. Consider re-running with richer source material (paste docs/pricing page HTML). |
| 0-39 | Low | Manual review required before any use. Re-run with manual-paste mode and supply both HTML and CSS. |

**Note:** Without an external linter, this rubric cannot detect WCAG contrast failures, schema violations, or broken token references with the same rigor as the parent skill. The self-validation phase in `SKILL.md` covers the most important checks; flagged issues are surfaced in `metadata.yaml` rather than auto-fixed.

---

## Quality Flags

Boolean flags set during extraction. Stored in `metadata.yaml`.

| Flag | Trigger |
|------|---------|
| `missing_primary_color` | `colors.primary` not in final output |
| `no_typography_tokens` | typography section empty or missing |
| `low_component_count` | fewer than 5 components extracted |
| `spacing_fully_inferred` | no explicit CSS spacing variables found |
| `self_validation_issues_remain` | one or more in-prompt checks (schema, section order, token refs, units, contrast) failed and could not be auto-fixed |
| `manual_paste_mode` | extraction used manual paste rather than WebFetch |
| `single_page_only` | only one source (one URL or one HTML paste) was processed |
| `no_google_fonts` | no Google Fonts link detected (font family confidence lower) |
| `webfetch_thin_content` | WebFetch returned fewer than 500 characters of usable HTML |
| `external_linter_skipped` | always true for this variant; the parent skill runs `@google/design.md lint`, this skill does not |

---

## Assumption Logging

Every inferred value (not explicitly found in CSS custom properties) gets an assumption entry:

```yaml
assumptions:
  - id: assume_001
    claim: "Spacing base unit is 8px"
    confidence: medium
    source: "Clustered 23 padding/margin values; 19/23 divisible by 8"
    verification: "Inspect site CSS manually to confirm"
    impact_if_wrong: "Spacing tokens will be misaligned with actual design"
  - id: assume_002
    claim: "Primary color is #0066FF"
    confidence: high
    source: "CSS custom property --color-primary in :root block"
    verification: "Confirmed from explicit CSS variable"
    impact_if_wrong: "Low, sourced from explicit declaration"
```

Confidence levels for assumptions:
- **high:** Sourced from explicit CSS variables or Google Fonts links
- **medium:** Inferred from consistent patterns across 2+ pages
- **low:** Inferred from a single page or inconsistent signals

---

## Metadata File Format

```yaml
extraction_metadata:
  generated_by: "Extracted with design-md-desktop, an Authentic Marketing method (https://authenticmarketing.xyz)"
  extraction_date: "2026-05-12"
  target_url: "https://example.com"        # or null in manual-paste mode
  pages_analyzed:
    - url: "https://example.com/"
      type: homepage
      content_quality: 78                  # 0-100, based on HTML/CSS richness
      acquisition_method: webfetch          # or "manual-paste"
  extraction_mode: "webfetch"               # or "manual-paste"
  external_linter_run: false

confidence_scoring:
  color_extraction: 85
  typography_extraction: 70
  component_coverage: 60
  spacing_evidence: 55
  overall_confidence: 71                    # weighted: 85*0.35 + 70*0.25 + 60*0.25 + 55*0.15
  confidence_level: "medium-high"

self_validation:
  version_alpha_present: pass
  primary_color_present: pass
  token_refs_resolve: pass
  section_order_canonical: pass
  dimension_units_present: pass
  section_labels_unique: pass
  wcag_aa_contrast: warn                    # flagged but not auto-fixed in Desktop variant
  notes: "1 contrast pair below 4.5:1 (colors.on-surface on colors.surface-variant: 4.2:1). Reported, not changed. Run @google/design.md lint locally to check the ratios."

quality_flags:
  missing_primary_color: false
  no_typography_tokens: false
  low_component_count: false
  spacing_fully_inferred: true
  self_validation_issues_remain: true       # because of the contrast warn above
  manual_paste_mode: false
  single_page_only: true
  no_google_fonts: false
  webfetch_thin_content: false
  external_linter_skipped: true

assumptions:
  - id: assume_001
    claim: "..."
    confidence: medium
    source: "..."
    verification: "..."
    impact_if_wrong: "..."
```
