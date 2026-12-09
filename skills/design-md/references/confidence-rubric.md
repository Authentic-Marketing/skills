# Authentic Marketing Confidence Score: DESIGN.md Extraction Quality

5-dimension weighted scoring for DESIGN.md extraction quality.

---

## Formula

```
overall_confidence = (
  color_extraction      * 0.30 +
  typography_extraction * 0.20 +
  component_coverage    * 0.20 +
  spacing_evidence      * 0.15 +
  lint_compliance       * 0.15
)
```

---

## Dimension 1: Color Extraction (weight: 0.30)

Colors are the most important and most verifiable tokens.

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
**Penalty -10:** Any color value that fails hex validation

---

## Dimension 2: Typography Extraction (weight: 0.20)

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

## Dimension 3: Component Coverage (weight: 0.20)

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

## Dimension 5: Lint Compliance (weight: 0.15)

Based on the `@google/design.md lint` output after the fix loop.

| Score | Criteria |
|-------|----------|
| 100 | 0 errors, 0 warnings |
| 90 | 0 errors, 1-3 warnings |
| 80 | 0 errors, 4 or more warnings |
| 75 | 1 error remaining after fix loop |
| 60 | 2 errors remaining |
| 40 | 3-5 errors remaining |
| 20 | 6-9 errors remaining |
| 0 | 10+ errors or linter failed to run |

---

## Confidence Levels

| Range | Level | Meaning |
|-------|-------|---------|
| 80-100 | High | Strong source evidence. Review before use. |
| 60-79 | Medium-High | Functional with minor gaps. Review assumptions before production use. |
| 40-59 | Medium-Low | Usable but significant assumptions. Manual review recommended. |
| 0-39 | Low | Manual review required before any use. Consider re-running with --manual-paste. |

---

## Quality Flags

Boolean flags set during extraction. Stored in `metadata.yaml`.

| Flag | Trigger |
|------|---------|
| `missing_primary_color` | `colors.primary` not in final output |
| `no_typography_tokens` | typography section empty or missing |
| `low_component_count` | fewer than 5 components extracted |
| `spacing_fully_inferred` | no explicit CSS spacing variables found |
| `lint_errors_remain` | errors persisted after max 3 fix iterations |
| `manual_paste_mode` | extraction used manual paste instead of Firecrawl |
| `single_page_only` | only 1 page scraped (site map returned no additional URLs) |
| `no_google_fonts` | no Google Fonts link detected (font family confidence lower) |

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
  generated_by: "Extracted with design-md, an Authentic Marketing method (https://authenticmarketing.xyz)"
  extraction_date: "2026-05-06"
  target_url: "https://example.com"
  pages_analyzed:
    - url: "https://example.com/"
      type: homepage
      content_quality: 85
    - url: "https://example.com/about"
      type: about
      content_quality: 72
  extraction_mode: "firecrawl"  # or "manual-paste"
  extraction_duration: "3m 42s"

confidence_scoring:
  color_extraction: 85
  typography_extraction: 70
  component_coverage: 60
  spacing_evidence: 55
  lint_compliance: 90
  overall_confidence: 73
  confidence_level: "medium-high"

lint_history:
  - iteration: 1
    errors: 3
    warnings: 1
    fixes_applied: ["broken-token-ref", "missing-version", "wcag-contrast"]
  - iteration: 2
    errors: 0
    warnings: 1
    fixes_applied: []

quality_flags:
  missing_primary_color: false
  no_typography_tokens: false
  low_component_count: false
  spacing_fully_inferred: true
  lint_errors_remain: false
  manual_paste_mode: false
  single_page_only: false
  no_google_fonts: false

assumptions:
  - id: assume_001
    claim: "..."
    confidence: medium
    source: "..."
    verification: "..."
    impact_if_wrong: "..."
```
