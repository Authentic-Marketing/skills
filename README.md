# Authentic Marketing Skills

Eight Agent Skills for Claude. Five run in Claude Code as one plugin. Three are portable versions you can upload to Claude Desktop or claude.ai.

## The skills

### Claude Code plugin (`skills/`)

| Skill | What it does |
|---|---|
| `messaging-md` | Compiles a company's messaging into `MESSAGING.md`, with every fact a reference to approved claims |
| `design-md` | Turns a website into `DESIGN.md` design tokens and rationale, with optional DTCG, Tailwind and shadcn exports |
| `roberts-rules` | Robert's Rules meetings: agendas, live procedural advice and motion tracking, formal minutes |
| `session-scribe` | Rebuilds a work session from git evidence into an HTML record and a handoff prompt |
| `competitor-pulse` | A one-page HTML dashboard of competitor LinkedIn activity, from company pages and named executives |

### Claude Desktop and claude.ai (`desktop/`)

| Skill | What it does |
|---|---|
| `design-md-desktop` | `DESIGN.md` from pasted HTML and CSS, or one fetched page |
| `roberts-rules-desktop` | The same Robert's Rules procedure, started in plain language |
| `session-scribe-desktop` | A session record and handoff built from the conversation and anything you paste or attach |

## Install in Claude Code

```
/plugin marketplace add Authentic-Marketing/skills
/plugin install authentic-marketing@authentic-marketing-skills
```

Commands are then `/authentic-marketing:<skill>`, for example `/authentic-marketing:roberts-rules`.

To use the shorter `/<skill>`, skip the plugin and copy a folder from `skills/` into `~/.claude/skills/`.

## Install in Claude Desktop or claude.ai

1. In Settings > Capabilities, turn on "Code execution and file creation".
2. Zip the `<skill-name>` folder (for example `desktop/roberts-rules-desktop`) so the zip contains the folder, with SKILL.md inside it.
3. Go to claude.ai/plugins (or Customize > Skills), choose Add, then upload the zip.
4. Start a new chat. The skill turns on when your request matches it.

Menus move. If these do not match, search Claude's help center for "custom skills".

Desktop skills start when you ask in plain language.

## Requirements

- **messaging-md:** Python 3.9 or later and PyYAML (`python3 -m pip install pyyaml`).
- **design-md:** Node.js, plus the Firecrawl MCP server for crawling. You don't need Firecrawl with `--manual-paste`. `--computed-styles` and `--apply` also need a browser automation tool, such as the Playwright MCP server.
- **session-scribe:** a host with Bash, inside a git repository. Without git it works from changed files alone, a weaker record.
- **competitor-pulse:** an Apify account and the Apify connector. LinkedIn's terms may restrict collecting LinkedIn data through third-party tools, so check that your use is permitted before the first run.
- **roberts-rules and the three Desktop skills:** nothing beyond Claude.

## Using each skill

### messaging-md

Clone this repo. From its root, test the linter and copy the fictional starter folder:

```bash
python3 skills/messaging-md/tools/messaging_md_lint.py --selftest
mkdir -p clients
cp -R skills/messaging-md/assets/client-starter clients/acme
```

The self-test should end with `39 entries, 0 mismatches`. Then start Claude Code in the same directory and run:

```
/authentic-marketing:messaging-md --from-client acme
```

The draft goes to a dated folder under `outputs/messaging-md/`. For real work, replace everything in the starter folder with your client's own facts. The [annotated example](skills/messaging-md/examples/acme-rat-traps/MESSAGING.md) explains each part of the output.

**Every fact in MESSAGING.md is a reference.** `messaging-md` doesn't write a fact into the file as literal text. It writes a reference, such as `{claims.proof_claims.kitchens_served.canonical}`, that points to an approved entry in your claims file or proof ledger. The linter refuses references that are missing, banned or still awaiting approval. Client wording you have marked as protected is carried word for word.

The check for literal facts matches patterns such as numbers with units and certification names. It can miss a fact written another way, so a person still needs to review the file.

### design-md

```
/authentic-marketing:design-md https://www.example.com
/authentic-marketing:design-md --manual-paste
```

Results go to a dated folder under `outputs/design-md/`.

### roberts-rules

```
/authentic-marketing:roberts-rules agenda
/authentic-marketing:roberts-rules live
/authentic-marketing:roberts-rules minutes
```

### session-scribe

```
/authentic-marketing:session-scribe
/authentic-marketing:session-scribe daily
```

The HTML record goes to `./session-notes/`. The skill never commits or pushes.

### competitor-pulse

```
/authentic-marketing:competitor-pulse
```

Give each competitor's name and LinkedIn company page URL, plus any executives' profile URLs. The dashboard reports missing data as missing.

## Private data

Transcript runs store names and exact quotes in `MESSAGING-metadata.yaml`, and crawled URLs go to your web tool. If your project is public, add `clients/` and `outputs/` to its `.gitignore`.

## License and credit

The skills are licensed under the [Apache License 2.0](LICENSE). You can use, modify and share them for free, including commercially.

- **If you redistribute the skills or a modified version:** include the license, mark any files you changed, keep the copyright and attribution notices, and carry the attribution in the [NOTICE](NOTICE) file, which credits Authentic Marketing.
- **If you only use the skills:** no credit is required, including on paid client work. We claim no rights in the files you generate. Content taken from a website, document or transcript may still belong to someone else. Each run adds a credit line to its report and metadata file, and you can delete it.

Session Scribe is Apache 2.0 from version 1.1.0. Copies of earlier versions downloaded from our website were released under the MIT License and stay under MIT for whoever has them.

Credit is welcome. Suggested line:

```markdown
Made with skills by [Authentic Marketing](https://authenticmarketing.xyz)
```

To redistribute without the NOTICE attribution, ask about a commercial license at [jj@authenticmarketing.xyz](mailto:jj@authenticmarketing.xyz). The spec summaries adapted from Google's work ([Claude Code](skills/design-md/references/spec-reference.md), [Desktop](desktop/design-md-desktop/references/spec-reference.md)) stay under Google's Apache 2.0 terms, and a commercial license from us does not change that.

## Credits

- The knowledge block in `messaging-md` and `design-md` builds on an idea by Christopher Penn of Trust Insights ([Almost Timely News, 2025-03-02](https://www.christopherspenn.com/2025/03/almost-timely-news-%F0%9F%97%9E%EF%B8%8F-how-to-optimize-your-marketing-for-ai-2025-03-02/)).
- The positioning fields in `messaging-md` follow the classic positioning statement template popularized by Geoffrey Moore.
- `roberts-rules` summarizes Robert's Rules of Order Newly Revised and is not affiliated with or endorsed by the Robert's Rules Association.

## About the DESIGN.md format

DESIGN.md is a [Google Labs specification](https://github.com/google-labs-code/design.md). Authentic Marketing is not affiliated with or endorsed by Google.
