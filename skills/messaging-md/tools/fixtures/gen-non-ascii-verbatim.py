#!/usr/bin/env python3
"""Fixture generator: a client-verbatim span that holds a non-ASCII character, anchored to a
generated artifact. Check 5 must find the exact bytes. Written to a temp dir at self-test time."""
import argparse
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ARTIFACT = "tools/fixtures/sources/artifacts/fixture-verbatim-source.md"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--leg", choices=["pass"], default="pass")
    ap.add_argument("--out", required=True)
    out = pathlib.Path(ap.parse_args().out)
    out.mkdir(parents=True, exist_ok=True)
    span = "Fixture Pillar Two " + chr(0x2013) + " verbatim"
    art = out / "non-ascii-artifact.md"
    art.write_text("Artifact.\n\n" + span + "\n\nEnd.\n", encoding="utf-8")
    base = (HERE / "pass-minimal.md").read_text(encoding="utf-8")
    text = base.replace('text: "Fixture Pillar Two"', 'text: "' + span + '"')
    text = text.replace("source_artifact: " + ARTIFACT, "source_artifact: " + art.as_posix())
    dst = out / "non-ascii-pass.md"
    dst.write_text(text, encoding="utf-8")
    print(dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
