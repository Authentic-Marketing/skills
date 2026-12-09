# Messaging and Design Skills, by Authentic Marketing

Two Agent Skills that turn a company's messaging and visual identity into two files AI agents can load: `MESSAGING.md` and `DESIGN.md`.

| Skill | What you give it | What you get |
|---|---|---|
| `messaging-md` | A client folder of approved facts, plus any documents, website or transcripts that hold the messaging | `MESSAGING.md`, a metadata file, and a report of where your sources disagree |
| `design-md` | A website URL, or pasted HTML and CSS | `DESIGN.md` with design tokens, components and rationale, plus a metadata file. Optional DTCG, Tailwind and shadcn theme exports |

## Install in Claude Code

```
/plugin marketplace add Authentic-Marketing/skills
/plugin install messaging-and-design-skills@authentic-marketing-skills
```

The commands are then `/messaging-and-design-skills:messaging-md` and `/messaging-and-design-skills:design-md`.

To use the shorter `/messaging-md` and `/design-md`, skip the plugin and copy either folder under `skills/` into `~/.claude/skills/`.

## Requirements

- **messaging-md:** Python 3.9 or later and PyYAML (`python3 -m pip install pyyaml`).
- **design-md:** Node.js, plus the Firecrawl MCP server for crawling. You don't need Firecrawl with `--manual-paste`. `--computed-styles` and `--apply` also need a browser automation tool, such as the Playwright MCP server.

## First run

The examples use the plugin commands. If you copied the folders, use the short names.

### messaging-md

Clone this repo. From its root, test the linter and copy the fictional starter folder:

```bash
python3 skills/messaging-md/tools/messaging_md_lint.py --selftest
mkdir -p clients
cp -R skills/messaging-md/assets/client-starter clients/acme
```

The self-test should end with `39 entries, 0 mismatches`. Then start Claude Code in the same directory and run:

```
/messaging-and-design-skills:messaging-md --from-client acme
```

The draft goes to a dated folder under `outputs/messaging-md/`. For real work, replace everything in the starter folder with your client's own facts.

### design-md

Give it a URL:

```
/messaging-and-design-skills:design-md https://www.example.com
```

Or paste the page source yourself:

```
/messaging-and-design-skills:design-md --manual-paste
```

Results go to a dated folder under `outputs/design-md/`.

## Every fact in MESSAGING.md is a reference

`messaging-md` doesn't write a fact into the file as literal text. It writes a reference, such as `{claims.proof_claims.kitchens_served.canonical}`, that points to an approved entry in your claims file or proof ledger. The linter refuses references that are missing, banned or still awaiting approval. Client wording you have marked as protected is carried word for word.

The check for literal facts matches patterns such as numbers with units and certification names. It can miss a fact written another way, so a person still needs to review the file.

## Private data

Transcript runs store names and exact quotes in `MESSAGING-metadata.yaml`, and crawled URLs go to your web tool. If your project is public, add `clients/` and `outputs/` to its `.gitignore`.

## License and credit

The skills are licensed under the [Apache License 2.0](LICENSE). You can use, modify and share them for free, including commercially.

- **If you redistribute the skills or a modified version:** include the license, mark any files you changed, keep the copyright and attribution notices, and carry the attribution in the [NOTICE](NOTICE) file, which credits Authentic Marketing.
- **If you only use the skills:** no credit is required, including on paid client work. We claim no rights in the files you generate. Content taken from a website, document or transcript may still belong to someone else. Each run adds a credit line to its report and metadata file, and you can delete it.

Credit is welcome. Suggested line:

```markdown
Made with skills by [Authentic Marketing](https://authenticmarketing.xyz)
```

To redistribute without the NOTICE attribution, ask about a commercial license at [jj@authenticmarketing.xyz](mailto:jj@authenticmarketing.xyz). The [spec summary adapted from Google's work](skills/design-md/references/spec-reference.md) stays under Google's Apache 2.0 terms, and a commercial license from us does not change that.

## About the DESIGN.md format

DESIGN.md is a [Google Labs specification](https://github.com/google-labs-code/design.md). Authentic Marketing is not affiliated with or endorsed by Google.
