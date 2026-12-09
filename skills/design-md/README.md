# design-md

`design-md` turns a website into `DESIGN.md`, a file that gives AI coding agents a site's visual identity. The top of the file holds design tokens: colors, typography, spacing, corner radii, shadows and components with their states. Below that, a written rationale explains how to use them. The format follows the DESIGN.md specification from Google Labs, and the skill checks each file with Google's `@google/design.md` linter.

The skill reads the site through the Firecrawl MCP server, or from HTML and CSS you paste in. It can also export the tokens to DTCG, Tailwind or a shadcn theme, and apply an extracted DESIGN.md to an existing HTML page as a theme swap.

## What is in this folder

- `SKILL.md`: the instructions the agent follows.
- `references/spec-reference.md`: a summary of the DESIGN.md specification, adapted from Google's.
- `references/extraction-patterns.md`: the CSS and HTML patterns used for each token type.
- `references/synthesis-prompts.md`: the prompts for the token, component and rationale passes.
- `references/confidence-rubric.md`: how the confidence score in `metadata.yaml` is calculated.

## How to run it

```
/design-md https://www.example.com
/design-md https://www.example.com --export dtcg,tailwind
/design-md --manual-paste
/design-md --apply ./site/index.html --design <path to DESIGN.md>
```

If you installed the plugin, the command is `/messaging-and-design-skills:design-md`. Each run writes `DESIGN.md` and `metadata.yaml`, plus any exports, to a dated folder under `outputs/design-md/`. Pass `--out` to write somewhere else.

For install, requirements and license, see the [repository README](../../README.md).
