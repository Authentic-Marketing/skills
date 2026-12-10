# Extraction Patterns: CSS/HTML to DESIGN.md Tokens

How to identify and extract design tokens from raw website HTML/CSS scraped by Firecrawl.

---

## Color Extraction

### Source 1: CSS Custom Properties (highest confidence)

Look for `:root` blocks or `[data-theme]` selectors:

```css
:root {
  --color-primary: #1E3A5F;
  --brand-blue: #0066FF;
  --text-color: #333333;
}
```

**Mapping heuristic:** Match variable names to design.md token paths:

| CSS Variable Pattern | Maps To |
|---------------------|---------|
| `--color-primary`, `--primary`, `--brand-primary` | `colors.primary` |
| `--color-secondary`, `--secondary` | `colors.secondary` |
| `--color-accent`, `--accent`, `--highlight` | `colors.accent` |
| `--bg-*`, `--background-*` | `colors.background` or `colors.surface` |
| `--text-*`, `--foreground-*` | `colors.on-surface` |
| `--error`, `--danger`, `--red` | `colors.error` |
| `--success`, `--green` | `colors.success` |
| `--warning`, `--yellow`, `--orange` | `colors.warning` |
| `--info`, `--blue` | `colors.info` |

### Source 2: Inline/Embedded Styles (medium confidence)

Look for frequently repeated color values in `style` attributes and `<style>` blocks:

```html
<div style="background-color: #0066FF">
<h1 style="color: #1a1a1a">
```

Cluster colors by frequency. The most-used background color is likely `colors.primary` or `colors.surface`. The most-used text color is likely `colors.on-surface`.

### Source 3: Tailwind/Utility Classes (high confidence)

If the site uses Tailwind, colors appear in class names:

```html
<div class="bg-blue-600 text-white">
<button class="bg-indigo-500 hover:bg-indigo-600">
```

Extract the color palette from the utility class patterns. Map the most prominent color to `primary`.

### Source 4: Google Fonts Link Tags

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">
```

Extract font families and weight ranges directly.

### Semantic Color Grouping

After extracting raw colors, organize them by function for richer agent guidance. The DESIGN.md spec uses flat keys, but naming conventions encode semantic roles:

| Functional Group | Token Names | How to Identify |
|-----------------|-------------|----------------|
| **Backgrounds** | `surface`, `background`, `surface-variant` | Applied via `background-color` on `body`, `.container`, `.card`, `.section` |
| **Text** | `on-surface`, `on-primary`, `on-secondary` | Applied via `color` on `p`, `h1`-`h6`, `span`, `label` |
| **Brand** | `primary`, `secondary`, `tertiary`, `accent` | Applied to interactive elements, headers, logos, CTAs |
| **Interactive states** | `primary-hover`, `primary-active`, `focus-ring` | Found in `:hover`, `:active`, `:focus` pseudo-class rules |
| **Semantic/status** | `error`, `success`, `warning`, `info` | Found on `.alert`, `.badge`, `.toast`, form validation elements |
| **Neutral scale** | `neutral`, `neutral-light`, `neutral-dark` | Borders, dividers, disabled states, muted text |

When extracting, also document the **contrast ratio** between each text/background pair. The linter checks WCAG AA (4.5:1 for normal text, 3:1 for large text), but documenting ratios in the rationale helps agents make informed color choices.

---

## Typography Extraction

### Font Family Detection

**Priority order:**
1. CSS custom properties: `--font-family`, `--font-heading`, `--font-body`
2. Google Fonts `<link>` tags (parse family names and weights)
3. `font-family` declarations on `body`, `h1`-`h6`, `p`, `.heading`, `.title`
4. `@font-face` declarations in `<style>` blocks

### Type Scale Detection

Extract `font-size` + `line-height` + `font-weight` from:

| Element/Selector | Maps To |
|-----------------|---------|
| `h1`, `.display`, `.hero-title` | `typography.display` or `typography.display-lg` |
| `h2`, `.heading`, `.section-title` | `typography.heading` |
| `h3`, `.subheading` | `typography.subheading` |
| `body`, `p`, `.body-text` | `typography.body` |
| `small`, `.caption`, `.meta` | `typography.caption` or `typography.label-sm` |
| `code`, `pre`, `.monospace` | `typography.code` |
| `button`, `.btn`, `.cta` | `typography.label` |

### Letter Spacing

Look for `letter-spacing` on headings (often negative for display text):
```css
h1 { letter-spacing: -0.02em; }
```

---

## Spacing Extraction

Spacing tokens rarely appear as named CSS variables on marketing sites. Extraction strategy:

### Step 1: Collect Raw Values

Gather all `padding`, `margin`, `gap`, `padding-top/right/bottom/left` values from:
- Container/wrapper elements
- Section elements
- Card/tile elements
- Button padding
- Grid gap values
- Stack spacing

### Step 2: Cluster Into Scale

Sort all collected pixel values and identify the underlying base unit:

```
Observed: 4, 8, 8, 12, 16, 16, 16, 24, 24, 32, 48, 64
Clusters: 4, 8, 12, 16, 24, 32, 48, 64
Base unit: 4px (all values divisible by 4)
Alternate: 8px (most values divisible by 8, 12px is the outlier)
```

### Step 3: Name the Scale

Map clusters to semantic names:

| Value | Token |
|-------|-------|
| 4px | `spacing.xs` |
| 8px | `spacing.sm` |
| 16px | `spacing.md` |
| 24px | `spacing.lg` |
| 32px | `spacing.xl` |
| 48px | `spacing.2xl` |
| 64px | `spacing.3xl` |

If a value falls between standard positions (e.g., 12px), include it as a named token: `spacing.sm-md: "12px"`.

### Step 4: Identify Semantic Spacing

If certain spacing values consistently appear in specific contexts, create semantic names:

```yaml
spacing:
  container-padding: "24px"    # always used on .container, .wrapper
  card-gap: "16px"             # gap between card grid items
  section-gap: "64px"          # vertical space between page sections
```

**Confidence flag:** Mark all inferred spacing as `# ASSUME: inferred from padding/margin clusters`

---

## Border Radius Extraction

### Collection

Gather `border-radius` values from:
- Buttons (often the most distinctive radius)
- Cards/panels
- Input fields
- Avatars/badges (often `50%` or `9999px`)
- Modals/dialogs
- Tags/chips

### Scale Construction

```
Observed: 4px, 8px, 8px, 12px, 16px, 50%, 9999px
Scale:
  sm: "4px"
  DEFAULT: "8px"
  md: "12px"
  lg: "16px"
  full: "9999px"
```

The `50%` or `9999px` values map to `rounded.full` (pill shape).

---

## Elevation Extraction

### Box Shadow Collection

```css
box-shadow: 0 1px 3px rgba(0,0,0,0.1), 0 1px 2px rgba(0,0,0,0.06);
box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1);
box-shadow: 0 25px 50px -12px rgba(0,0,0,0.25);
```

### Scale Mapping

Order by vertical offset (y-value) from smallest to largest:

| Y-offset Range | Token |
|----------------|-------|
| 0-2px | `elevation.sm` |
| 3-6px | `elevation.md` |
| 7-15px | `elevation.lg` |
| 16px+ | `elevation.xl` |

Store the full `box-shadow` value string as the token value.

### Glassmorphism Detection

If the site uses glassmorphism, look for:
```css
backdrop-filter: blur(10px);
background: rgba(255, 255, 255, 0.1);
border: 1px solid rgba(255, 255, 255, 0.2);
```

Note these in the elevation section and create appropriate component tokens.

---

## Component Detection

### DOM Patterns to Search

| Component | Selectors/Patterns |
|-----------|-------------------|
| Button | `button`, `[role="button"]`, `a.btn`, `a.cta`, `[class*="btn"]`, `[class*="button"]` |
| Input | `input[type="text"]`, `input[type="email"]`, `textarea`, `[class*="input"]`, `[class*="field"]` |
| Card | `[class*="card"]`, `[class*="panel"]`, `[class*="tile"]`, `article` (in grid context) |
| Badge/Tag | `[class*="badge"]`, `[class*="tag"]`, `[class*="chip"]`, `[class*="label"]` (non-form) |
| Alert | `[class*="alert"]`, `[class*="toast"]`, `[class*="notification"]`, `[role="alert"]` |
| Navigation | `nav`, `header nav`, `[class*="navbar"]`, `[class*="nav-"]` |
| Table | `table`, `[class*="table"]`, `[role="grid"]` |
| Modal | `[class*="modal"]`, `[class*="dialog"]`, `[role="dialog"]` |
| Select | `select`, `[class*="dropdown"]`, `[class*="select"]`, `[role="listbox"]` |
| Checkbox | `input[type="checkbox"]`, `[role="checkbox"]`, `[class*="toggle"]`, `[class*="switch"]` |
| Avatar | `[class*="avatar"]`, `img` inside user/profile contexts |
| Tooltip | `[class*="tooltip"]`, `[role="tooltip"]` |

### State Variant Extraction

For each detected component, look for:

**Hover states:** CSS `:hover` rules or `hover:` utility classes
**Focus states:** CSS `:focus`, `:focus-visible` rules
**Active states:** CSS `:active` rules
**Disabled states:** `[disabled]`, `.disabled`, `[aria-disabled="true"]` styles
**Error states:** `.error`, `.invalid`, `[aria-invalid="true"]` styles

### Component Property Extraction

For each component instance found:
1. Get `background-color` or `background` value
2. Get `color` (text color)
3. Get `border` properties (color, width, style)
4. Get `border-radius`
5. Get `padding` (convert shorthand to individual values if needed)
6. Get `height`/`min-height`
7. Get `font-family`, `font-size`, `font-weight`
8. Get `box-shadow`
9. Get `opacity`

**Cross-reference to tokens:** After collecting raw values, map each property to the closest token using `{token.ref}` syntax. If the value exactly matches a defined token, use the reference. If it's close but not exact, use the literal value and note the deviation.

### Minimum Component Count

Target 8-15 components. Prioritize by:
1. Components that appear on 2+ scraped pages (high confidence)
2. Components with visible state variants (hover styles detected)
3. Components with distinctive styling (not just browser defaults)

If fewer than 5 distinct components are detectable, set quality flag `low_component_count: true`.

---

## Fallback: Manual Paste Mode

When Firecrawl fails (blocked, timeout, thin content):

1. Ask the user to paste HTML source from the browser's View Source
2. Ask for the site's main CSS file URL (often linked in `<head>`)
3. Accept pasted CSS content directly
4. Run the same extraction logic on the pasted content
5. Note in metadata that extraction was manual (lower confidence for completeness)
