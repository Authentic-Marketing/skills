# DESIGN.md Spec Reference

This summary is adapted from the DESIGN.md specification, Copyright 2026 Google LLC
([google-labs-code/design.md](https://github.com/google-labs-code/design.md)), licensed under Apache 2.0,
and has been modified by Authentic Marketing. It is not an official Google document.

**Spec version:** alpha
**Tested with:** `@google/design.md` 0.4.0. Where this summary and the CLI differ, the CLI wins.

---

## File Structure

Every DESIGN.md has two layers:

```
---
[YAML frontmatter: machine-readable design tokens]
---

[Markdown body: human-readable design rationale]
```

---

## YAML Frontmatter Schema

### Required Fields

```yaml
---
version: "alpha"
name: "Company Name"
```

### Optional Top-Level Fields

```yaml
description: "One-sentence design system summary"
```

### Token Categories

#### colors (required: at least `primary`)

```yaml
colors:
  primary: "#hexvalue"
  secondary: "#hexvalue"
  tertiary: "#hexvalue"
  accent: "#hexvalue"
  neutral: "#hexvalue"
  surface: "#hexvalue"
  on-surface: "#hexvalue"
  on-primary: "#hexvalue"
  background: "#hexvalue"
  error: "#hexvalue"
  warning: "#hexvalue"
  success: "#hexvalue"
  info: "#hexvalue"
  # Material Design color roles are conventional but not enforced
  # Any named key is valid if the value is a CSS color string
```

**Value format:** Hex (`#rrggbb`, `#rgb`), `rgb()`, `rgba()`, `hsl()`, or any valid CSS color.

#### typography

```yaml
typography:
  display-lg:
    fontFamily: "Inter"
    fontSize: "48px"
    fontWeight: "700"
    lineHeight: "56px"
    letterSpacing: "-0.02em"
    fontFeature: ""       # optional
    fontVariation: ""     # optional
  heading:
    fontFamily: "Inter"
    fontSize: "32px"
    fontWeight: "600"
    lineHeight: "40px"
  body:
    fontFamily: "Inter"
    fontSize: "16px"
    fontWeight: "400"
    lineHeight: "24px"
  label-sm:
    fontFamily: "Inter"
    fontSize: "12px"
    fontWeight: "500"
    lineHeight: "16px"
  code:
    fontFamily: "JetBrains Mono"
    fontSize: "14px"
    fontWeight: "400"
    lineHeight: "20px"
```

**Typical count:** 6-15 levels (display-lg, display, heading-lg, heading, subheading, body-lg, body, body-sm, label, label-sm, code, caption, overline).

#### rounded (border radii)

```yaml
rounded:
  sm: "0.25rem"
  DEFAULT: "0.5rem"
  md: "0.75rem"
  lg: "1rem"
  xl: "1.5rem"
  full: "9999px"
```

**The `DEFAULT` key:** When a component uses `{rounded.DEFAULT}`, it gets the system default. Conventional but not required.

#### spacing

```yaml
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "40px"
  unit: "8px"
  # Named keys allowed for semantic spacing:
  container-padding: "24px"
  card-gap: "16px"
  section-gap: "64px"
```

#### elevation

```yaml
elevation:
  sm: "0 1px 2px rgba(0, 0, 0, 0.05)"
  md: "0 4px 6px rgba(0, 0, 0, 0.1)"
  lg: "0 10px 15px rgba(0, 0, 0, 0.15)"
  xl: "0 25px 50px rgba(0, 0, 0, 0.25)"
```

#### components

```yaml
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label-sm}"
    rounded: "{rounded.xl}"
    height: "48px"
    padding: "0 24px"
  button-primary-hover:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.on-primary}"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.label-sm}"
    rounded: "{rounded.xl}"
    height: "48px"
  card-default:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  input-default:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.md}"
    height: "44px"
    padding: "0 {spacing.md}"
  input-error:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
```

This example lints without errors on CLI 0.4.0. Note what is NOT here: borders, shadows, and gaps. The published linter does not recognize `borderColor`, `borderWidth`, `elevation`, `margin`, `opacity`, or `gap` as component sub-tokens, so an outline button, a card shadow, or an input focus ring cannot be encoded as component tokens. Express that intent in the markdown body and document shadows in a top-level `elevation:` block (tolerated as documentation even though components cannot reference it). Values may still reference any defined top-level token (for example `padding: "0 {spacing.md}"`), but only through the 8 recognized sub-tokens below.

**Token reference syntax:** `{path.to.token}` references another token in the same file. The linter validates these references resolve. Literal CSS values are also valid (use for one-off values like `"transparent"` or `"rgba(255,255,255,0.1)"`).

**Component naming convention:** `{component}-{variant}` for base, `{component}-{variant}-{state}` for state variants. States: hover, focus, active, disabled, error.

#### components.knowledge-block (optional)

The knowledge block idea comes from Christopher Penn of Trust Insights ([Almost Timely News, 2025-03-02](https://www.christopherspenn.com/2025/03/almost-timely-news-%F0%9F%97%9E%EF%B8%8F-how-to-optimize-your-marketing-for-ai-2025-03-02/)). DESIGN.md carries only how the block looks.


```yaml
components:
  knowledge-block:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
```

The Knowledge Block is the company's short self-description, reused unchanged wherever it
appears. DESIGN.md carries only how it looks, never its words: the text lives in the client's
MESSAGING.md `knowledge_block` (claims references with a named-human publish envelope; see
section 5a of the messaging-md spec reference). The entry uses five of
the eight recognized sub-tokens below; a border or a shadow on the block goes in body prose,
never in a sub-token. Placement belongs in the markdown body's Components section: where the
block sits (page footer, the top of a page's markdown copy, the opening of a YouTube
description, press-release boilerplate), that it renders the resolved MESSAGING.md text with no
edits, and that a page shows nothing in its place when MESSAGING.md withholds the block. The
block never names a competitor.

**Component sub-tokens (CLI 0.4.0, exactly 8):** `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width`. These are the ONLY recognized sub-tokens, per the package's `dist/linter/spec-config.yaml` (`component_sub_tokens`). Anything else (`borderColor`, `borderWidth`, `margin`, `elevation`, `opacity`, `gap`) raises a lint warning and is dropped from validation; keep border, shadow, and gap guidance in the markdown body. Verify this list against the installed `spec-config.yaml` at run time, since it is the source of truth and can change between releases.

---

## Markdown Body: Canonical Sections

Sections use `##` (H2) headings. The spec defines a canonical order:

| Order | Section | Role |
|-------|---------|------|
| 1 | Overview (or "Brand & Style") | Brand personality, emotional response, design philosophy |
| 2 | Colors | Palette strategy, when/how to use each color, rationale |
| 3 | Typography | Typeface choices, hierarchy rationale, legibility |
| 4 | Layout (or "Layout & Spacing") | Grid model, spacing strategy, responsive behavior |
| 5 | Elevation & Depth | Shadows, z-axis hierarchy, glassmorphism rules |
| 6 | Shapes | Corner radius philosophy, application rules |
| 7 | Components | Per-component usage guidance |
| 8 | Do's and Don'ts | Practical rules and guardrails for agents |

**Rules:**
- Duplicate section headings are rejected by the linter
- Unknown/extra sections are preserved without error
- Section label is flexible (e.g., "Brand & Style" for "Overview") but role/position is canonical

---

## CLI Commands

### lint

```bash
npx --yes @google/design.md@0.4.0 lint DESIGN.md
npx --yes @google/design.md@0.4.0 lint DESIGN.md --format json
```

Checks token references, contrast, section order, dimensions and structure. Run `spec --rules` for the
current rules.

### export

```bash
npx --yes @google/design.md@0.4.0 export --format json-tailwind DESIGN.md
npx --yes @google/design.md@0.4.0 export --format css-tailwind DESIGN.md
npx --yes @google/design.md@0.4.0 export --format dtcg DESIGN.md
```

Export targets:
- `json-tailwind`: Tailwind theme config (JS/JSON)
- `css-tailwind`: Tailwind CSS with `@theme` directives
- `css-vars`: CSS custom properties
- `dtcg`: W3C Design Token Community Group format (`tokens.json`)

### diff

```bash
npx --yes @google/design.md@0.4.0 diff before.md after.md
```

Token-level comparison between two DESIGN.md files.

### spec

```bash
npx --yes @google/design.md@0.4.0 spec
npx --yes @google/design.md@0.4.0 spec --rules
```

Outputs the spec for injection into agent prompts.

---

## Manual Exports (Desktop variant)

The Desktop skill does not run the `@google/design.md` CLI. If the user wants DTCG or Tailwind output, they can run the CLI themselves after the skill produces `DESIGN.md`:

```bash
npx --yes @google/design.md@0.4.0 export --format dtcg DESIGN.md > design-tokens.dtcg.json
npx --yes @google/design.md@0.4.0 export --format json-tailwind DESIGN.md > tailwind.theme.json
npx --yes @google/design.md@0.4.0 export --format css-tailwind DESIGN.md > theme.css
```

Requires Node and npm on the user's machine. Each command prints to the terminal; the `>` saves it to a file. Check the file name first, because `>` replaces an existing file.

The Desktop skill also does not run `lint` automatically. The user can verify spec compliance themselves with:

```bash
npx --yes @google/design.md@0.4.0 lint DESIGN.md
```

If the user is on a machine with Bash, Node, and npm available but is using Claude Desktop as the chat front-end, these commands can be executed manually in a terminal alongside the conversation.
