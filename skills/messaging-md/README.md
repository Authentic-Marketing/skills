# messaging-md

`messaging-md` compiles a company's messaging into one file, `MESSAGING.md`, that AI agents load before they write. It reads documents, an existing client folder, a website or interview transcripts. Every fact in the output is a reference to an approved claims file or proof ledger, and the bundled linter refuses any reference that is missing, banned or not yet approved. Where your sources disagree, the skill lists each version side by side in a drift report and leaves the choice to you.

To see the output, start with the [annotated example](examples/acme-rat-traps/MESSAGING.md). Its comments explain each element, each reference and each placeholder.

## What is in this folder

- `SKILL.md`: the instructions the agent follows.
- `examples/acme-rat-traps/MESSAGING.md`: an annotated example for a fictional company.
- `assets/MESSAGING.template.md`: the empty template the skill fills.
- `assets/client-starter/`: a fictional client folder with approved facts, evidence, protected wording, personas and a voice file. Copy it to start.
- `references/`: the spec, the element catalog, input adapters, extraction prompts and transcript rules.
- `tools/messaging_md_lint.py`: the linter, with its test fixtures in `tools/fixtures/`.

## How to run it

From the repository root, test the linter and copy the starter folder:

```bash
python3 skills/messaging-md/tools/messaging_md_lint.py --selftest
mkdir -p clients
cp -R skills/messaging-md/assets/client-starter clients/acme
```

```
/messaging-md --from-client acme
/messaging-md --from-docs <dir> --client acme
/messaging-md --crawl <url> --client acme
/messaging-md --lint <MESSAGING.md> --client acme
```

The self-test should end with `0 mismatches`. If you installed the plugin, the command is `/messaging-and-design-skills:messaging-md`. Drafts go to a dated folder under `outputs/messaging-md/`.

For install, requirements and license, see the [repository README](../../README.md).
