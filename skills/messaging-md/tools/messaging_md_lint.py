#!/usr/bin/env python3
"""messaging_md_lint.py: the MESSAGING.md linter (eleven checks) and its self-test.

Contract: references/spec-reference.md. Where this file and the
spec disagree, the spec wins and this file is the defect.

Checks (spec section 10):
  1 schema shape            5 client-verbatim integrity    9 section order
  2 reference resolution    6 client-verbatim anchoring   10 retired
  3 gate state              7 ratification by output path 11 drift-report neutrality
  4 literal-fact scan       8 duplicate keys              12 meaning-ledger anchoring

Exit status is non-zero on any finding. --selftest runs tools/fixtures/manifest.yaml and
proves every fail entry trips the check it names (the red leg) and every pass entry passes.
Requires PyYAML. Never writes anything except in --selftest temp files.

Copyright 2026 Authentic Marketing. Licensed under the Apache License, Version 2.0.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write(
        "messaging_md_lint: PyYAML is required (python3 -m pip install pyyaml)\n"
    )
    sys.exit(2)

HERE = Path(__file__).resolve()
SKILL_DIR = HERE.parents[1]
CLIENTS_DIR = "clients"

REQUIRED_HEADER = (
    "version",
    "client",
    "name",
    "description",
    "last_verified",
    "precedence",
)
REQUIRED_ELEMENTS = (
    "precedence",
    "positioning",
    "category",
    "core_insight",
    "pillars",
    "personas",
    "vocabulary",
    "guardrails",
)
PRECEDENCE_KEYS = (
    "surfaces",
    "facts",
    "proof",
    "personas",
    "voice",
    "page_framework",
    "guardrails_boundary",
)
PAGE_FRAMEWORK_SENTENCE = (
    "MESSAGING.md is the company-level messaging source. A per-page messaging framework "
    "derives from it and wins on per-page wording; MESSAGING.md wins on category, pillar "
    "identity, vocabulary, and claim references."
)
GUARDRAILS_BOUNDARY_SENTENCE = (
    "Guardrails in this file carry the messaging frame only: frame, altitude, lead order, and "
    "never-framings. Tone, register, and sentence-level style are voice and live in the file "
    "named under precedence.voice; this file never carries them."
)
SECTION_ORDER = [
    "Overview",
    "Category and Altitude",
    "Core Insight and Narrative Arc",
    "Pillars",
    "Personas and Segments",
    "Competitive Frame and Objections",
    "Vocabulary and Boilerplate",
    "Do's and Don'ts",
]
PROVENANCE_SET = {"supplied", "crawled", "compiled", "proposed", "spoken"}
CONFIDENCE_SET = {"verbatim", "close_paraphrase", "inference"}
DRIFT_STATUS_SET = {"ratified", "legacy", "higher_altitude", "unresolved"}
DRIFT_TOP_KEYS = {"client", "date", "vocabularies", "already_resolved", "findings"}
DRIFT_FORBIDDEN = re.compile(
    r"\b(should|must adopt|replace|better|stronger|weaker|correct|wrong|recommend|prefer|best|winner)\b",
    re.I,
)
APPROVED_VALUES = {"verified", "approved"}
UNAPPROVED_VALUES = {"gated", "retired", "pending", "draft", "unverified", "proposed"}
BANNED_LIST_KEYS = {"never_use", "never_mention", "forbidden_framings"}
ATOM_ID_RE = re.compile(r"^[A-Z]{2,5}-\d{2,4}$")
LOOSE_TOKEN_RE = re.compile(r"\{\s*[A-Za-z_]+\.[^{}\n]*\}")
TOKEN_RE = re.compile(r"\{(claims|proof|persona|icp)\.([^}\s]+)\}")

# literal-fact rule (spec section 5)
_NUM = r"\d[\d,]*(?:\.\d+)?"
_UNITS = (
    r"percent|%|\+|x\b|ms\b|seconds?\b|minutes?\b|hours?\b|days?\b|weeks?\b|months?\b|years?\b|"
    r"million\b|billion\b|M\b|K\b|apps?\b|users?\b|employees\b|teams?\b|locations?\b|countries\b|sites?\b|sessions?\b|"
    r"customers?\b|companies\b|reviews?\b|stars?\b|USD\b|out of\b|of the top\b"
)
FACT_PATTERNS = (
    (
        re.compile(r"\b\d+\s+(?:of the top|out of)\s+\d+", re.I),
        "N of the top M / N out of M",
    ),
    (
        re.compile(rf"\b{_NUM}\s*-?\s*(?:[A-Za-z]+\s+)?(?:{_UNITS})", re.I),
        "number with unit or qualifier",
    ),
    (re.compile(rf"\$\s*{_NUM}"), "currency amount"),
    (
        re.compile(r"\b\d{1,3}(?:,\d{3})+\b|\b\d{4,}\b|\b\d+\.\d+\b"),
        "large integer or decimal",
    ),
    (
        re.compile(
            r"\b(SOC\s?2|ISO\s?\d+|FedRAMP|HIPAA|PCI\s?DSS|GDPR|CCPA|NERC\s?CIP|IEC\s?62443|"
            r"NIST\s?800-\d+|CMMC|StateRAMP|Common Criteria)\b"
        ),
        "certification vocabulary",
    ),
)
ISO_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
VERSION_RE = re.compile(r"\bv\d+(?:\.\d+)*\b")
EXEMPT_TOP_KEYS = {
    "version",
    "last_verified",
    "client",
    "name",
    "provenance_default",
    "precedence",
}
EXEMPT_LEAF_KEYS = {
    "provenance",
    "source",
    "client_verbatim_id",
    "source_artifact",
    "ratified",
    "anchor",
    "confidence",
    "translated",
    "client_verbatim",
    "id",
    "ref",
    "icp",
    "personas",
    "pillars",
    "record",
    "file",
    "date",
    "by",
    "element",
    "field",
    "speaker",
    "side",
    "register",
}


# ---- primitives --------------------------------------------------------------------------
class Finding:
    def __init__(self, check: int, name: str, file: str, line, detail: str):
        self.check, self.name, self.file, self.line, self.detail = (
            check,
            name,
            file,
            line,
            detail,
        )

    def as_dict(self):
        return {
            "check": self.check,
            "name": self.name,
            "file": self.file,
            "line": self.line,
            "detail": self.detail,
        }

    def __str__(self):
        loc = f"{self.file}:{self.line}" if self.line else self.file
        return f"CHECK {self.check} {self.name}: {loc}: {self.detail}"


class DuplicateAwareLoader(yaml.SafeLoader):
    """SafeLoader that records every duplicate mapping key (any depth) instead of keeping the
    last one silently. Duplicates are collected on the loader instance."""

    def __init__(self, stream):
        super().__init__(stream)
        self.duplicates: list = []

    def construct_mapping(self, node, deep=False):
        seen: dict = {}
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=deep)
            line = key_node.start_mark.line + 1
            if key in seen:
                self.duplicates.append((str(key), seen[key], line))
            else:
                seen[key] = line
        return super().construct_mapping(node, deep=deep)


def load_yaml_dup(text: str):
    loader = DuplicateAwareLoader(text)
    try:
        data = loader.get_single_data()
    finally:
        loader.dispose()
    return data, loader.duplicates


def lf(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def span_sha256(text: str) -> str:
    return hashlib.sha256(lf(text).encode("utf-8")).hexdigest()


def split_frontmatter(raw: str):
    """Return (frontmatter_text, body_text, body_start_index) or (None, raw, 0)."""
    lines = raw.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, raw, 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1 :]), i + 1
    return None, raw, 0


def walk_leaves(node, path=()):
    """Yield (path, value) for every scalar leaf."""
    if isinstance(node, dict):
        for k, v in node.items():
            yield from walk_leaves(v, path + (str(k),))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk_leaves(v, path + (f"[{i}]",))
    else:
        yield path, node


def envelopes(node, path=()):
    """Yield (path, dict) for every mapping that carries a `text` key (a provenance envelope)."""
    if isinstance(node, dict):
        if "text" in node:
            yield path, node
        for k, v in node.items():
            yield from envelopes(v, path + (str(k),))
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from envelopes(v, path + (f"[{i}]",))


def find_line(haystack_lines: list, needle: str) -> int | None:
    first = lf(str(needle)).split("\n")[0].strip()
    if not first:
        return None
    for i, line in enumerate(haystack_lines):
        if first in line:
            return i + 1
    return None


def split_locator(locator: str) -> list:
    return re.findall(r"[^.\[\]]+|\[\d+\]", locator)


def gated_value(node) -> str | None:
    """The gate marker on a mapping, or None."""
    if not isinstance(node, dict):
        return None
    if node.get("gated") is True:
        return "gated: true"
    for gk in ("verification_status_floor", "verification_status"):
        if gk in node and str(node[gk]).strip().lower() not in APPROVED_VALUES:
            return f"{gk}: {node[gk]}"
    if str(node.get("status", "")).strip().lower() in UNAPPROVED_VALUES:
        return f"status: {node['status']}"
    return None


def in_sibling_banned(parent, value) -> str | None:
    """Name of the sibling banned list that carries `value`, or None."""
    if not isinstance(parent, dict) or not isinstance(value, str):
        return None
    for bk in ("never_use", "never_mention"):
        lst = parent.get(bk)
        if isinstance(lst, list) and value.strip() in [str(x).strip() for x in lst]:
            return bk
    return None


def names_from(container) -> list:
    if isinstance(container, list):
        return [str(x) for x in container if isinstance(x, str)]
    if isinstance(container, dict):
        return [str(k) for k in container.keys()]
    return []


def resolve_source(override, base, name):
    if override:
        return override
    return base / name if base else None



def label_file(lint, label: str) -> str:
    paths = {
        "claims": lint.claims_path,
        "proof": lint.proof_path,
        "registry": lint.registry_path,
        "metadata": lint.metadata_path,
    }
    p = paths.get(label)
    return Path(p).name if p else label


def drift_finding_matches(f: dict, name: str, l1: int, l2: int) -> bool:
    return str(f.get("file", "")).endswith(name) and sorted(
        f.get("lines", []) or []
    ) == sorted([l1, l2])


def complete_ratified(env: dict) -> bool:
    rat = env.get("ratified")
    if not isinstance(rat, dict):
        return False
    return all(rat.get(k) for k in ("by", "date", "record"))


def anchor_complete(anchor) -> bool:
    if not isinstance(anchor, dict):
        return False
    ints = [isinstance(anchor.get(k), int) for k in ("start_line", "end_line")]
    return bool(anchor.get("file")) and all(ints)


# ---- the linter --------------------------------------------------------------------------
class Linter:
    def __init__(
        self,
        path: Path,
        *,
        client=None,
        output_path=None,
        claims=None,
        proof=None,
        personas=None,
        registry=None,
        metadata=None,
        drift_report=None,
        repo_root=None,
    ):
        self.path = path
        self.repo_root = repo_root = Path(repo_root or Path.cwd())
        self.client = client
        self.output_path = output_path or str(path)
        base = repo_root / CLIENTS_DIR / client if client else None
        self.claims_path = resolve_source(claims, base, "canonical-claims.yaml")
        self.proof_path = resolve_source(proof, base, "proof-ledger.yaml")
        self.personas_path = resolve_source(personas, base, "icps")
        self.registry_path = resolve_source(registry, base, "client-verbatim.yaml")
        self.metadata_path = metadata
        self.drift_path = drift_report
        self.findings: list = []
        self.proof_state: list = []
        self.unratified = {"proposed": 0, "spoken": 0}
        self.dup_keys: dict = {}
        self.source_notes: list = []
        self._names = None
        self._pidx = None

    # ---- helpers -------------------------------------------------------------------------
    def add(self, check, name, line, detail, file=None):
        self.findings.append(Finding(check, name, file or str(self.path), line, detail))

    def line_of(self, needle) -> int | None:
        return find_line(self.raw_lines, str(needle))

    def load_source(self, p, label: str):
        """Load a YAML source with the duplicate-aware loader; check 8 on duplicates."""
        if p is None or not Path(p).exists():
            return None
        data, dups = load_yaml_dup(Path(p).read_text(encoding="utf-8"))
        if dups:
            self.dup_keys[label] = dups
        for key, l1, l2 in dups:
            self.source_notes.append(
                f"NOTE source duplicate-key: {p}: {label} carries key '{key}' twice (lines {l1} and {l2}); "
                "references into it are refused; the drift report must carry this finding"
            )
        return data

    def is_dup_claims_key(self, seg: str) -> bool:
        return any(seg == d[0] for d in self.dup_keys.get("claims", []))

    # ---- run -----------------------------------------------------------------------------
    def run(self) -> list:
        raw = self.path.read_text(encoding="utf-8")
        self.raw_lines = raw.split("\n")
        fm_text, body, body_start = split_frontmatter(raw)
        if fm_text is None:
            self.add(1, "schema-shape", 1, "no YAML frontmatter delimited by --- lines")
            return self.findings
        fm = self.parse_frontmatter(fm_text)
        if fm is None:
            return self.findings
        self.fm, self.body, self.body_start = fm, body, body_start
        self.claims = self.load_source(self.claims_path, "claims")
        self.proof = self.load_source(self.proof_path, "proof")
        self.registry = self.load_source(self.registry_path, "registry")
        self.verbatim_texts = [
            e["text"]
            for _, e in envelopes(fm)
            if e.get("client_verbatim") is True and isinstance(e.get("text"), str)
        ]
        for step in (
            self.check_schema,
            self.check_references,
            self.check_literal_facts,
            self.check_verbatim,
            self.check_ratification,
            self.check_section_order,
        ):
            step()
        if self.drift_path:
            self.check_drift_report()
        if self.metadata_path:
            self.check_metadata()
        return self.findings

    def parse_frontmatter(self, fm_text: str):
        try:
            fm, dups = load_yaml_dup(fm_text)
        except yaml.YAMLError as e:
            self.add(1, "schema-shape", 1, f"frontmatter is not valid YAML: {e}")
            return None
        for key, l1, l2 in dups:
            self.add(
                8,
                "duplicate-key",
                l1 + 1,
                f"frontmatter carries key '{key}' twice (lines {l1 + 1} and {l2 + 1})",
            )
        if not isinstance(fm, dict):
            self.add(1, "schema-shape", 1, "frontmatter is not a mapping")
            return None
        return fm

    # ---- 1 schema ------------------------------------------------------------------------
    def check_schema(self):
        for k in REQUIRED_HEADER:
            if k not in self.fm:
                self.add(1, "schema-shape", 1, f"header key '{k}' missing")
        for k in REQUIRED_ELEMENTS:
            if k not in self.fm:
                self.add(1, "schema-shape", 1, f"required element '{k}' missing")
        self.check_precedence_block()
        self.check_provenance_values()

    def check_precedence_block(self):
        prec = self.fm.get("precedence")
        if prec is None:
            return
        if not isinstance(prec, dict):
            self.add(
                1,
                "schema-shape",
                self.line_of("precedence:"),
                "precedence is not a mapping",
            )
            return
        for k in PRECEDENCE_KEYS:
            if k not in prec:
                self.add(
                    1,
                    "schema-shape",
                    self.line_of("precedence:"),
                    f"precedence.{k} missing",
                )
        fixed = (
            ("page_framework", PAGE_FRAMEWORK_SENTENCE),
            ("guardrails_boundary", GUARDRAILS_BOUNDARY_SENTENCE),
        )
        for key, sentence in fixed:
            if prec.get(key) != sentence:
                self.add(
                    1,
                    "schema-shape",
                    self.line_of(key),
                    f"precedence.{key} is not the fixed sentence",
                )

    def check_provenance_values(self):
        for path, env in envelopes(self.fm):
            if not isinstance(env.get("text"), str):
                self.add(
                    1,
                    "schema-shape",
                    None,
                    f"{'.'.join(path)}: envelope text must be a string, not {type(env.get('text')).__name__} (nested envelope)",
                )
                continue
            prov = env.get("provenance")
            if prov is not None and prov not in PROVENANCE_SET:
                self.add(
                    1,
                    "schema-shape",
                    self.line_of(env.get("text", "")),
                    f"{'.'.join(path)}: provenance '{prov}' not in {sorted(PROVENANCE_SET)}",
                )

    # ---- 2 + 3 references ----------------------------------------------------------------
    def all_tokens(self):
        for i, line in enumerate(self.raw_lines):
            for m in TOKEN_RE.finditer(line):
                yield i + 1, m.group(1), m.group(2)

    def check_references(self):
        handlers = {
            "claims": self.resolve_claims,
            "proof": self.resolve_proof,
            "persona": self.resolve_persona,
            "icp": self.resolve_icp,
        }
        for line, cls, loc in self.all_tokens():
            handlers[cls](loc, line)
        for i, text in enumerate(self.raw_lines):
            for m in LOOSE_TOKEN_RE.finditer(text):
                if not TOKEN_RE.fullmatch(m.group(0)):
                    self.add(
                        2,
                        "reference-resolution",
                        i + 1,
                        f"{m.group(0)}: not a valid reference",
                    )

    def resolve_claims(self, locator: str, line: int):
        tok = f"{{claims.{locator}}}"
        if self.claims is None:
            self.add(
                2,
                "reference-resolution",
                line,
                f"{tok}: claims source absent ({self.claims_path}); absent means HOLD",
            )
            return
        segs = split_locator(locator)
        node, parent = self.claims, None
        for seg in segs:
            step = self.claims_step(node, seg, seg == segs[-1])
            if step[0] is not None:
                self.add(step[0], step[1], line, f"{tok}: {step[2]}")
                return
            parent, node = node, step[3]
        if node is None or isinstance(node, dict):
            self.add(
                2,
                "reference-resolution",
                line,
                f"{tok}: resolves to a group or an empty value, not a fact",
            )
            return
        bk = in_sibling_banned(parent, node)
        if bk:
            self.add(
                3,
                "gate-state",
                line,
                f"{tok}: resolved value appears in sibling '{bk}' list",
            )

    def claims_step(self, node, seg: str, is_last: bool):
        """One path segment. Returns (check, name, detail, None) on a finding, else (None, None, None, child)."""
        if seg.startswith("["):
            idx = int(seg[1:-1])
            if not isinstance(node, list) or idx >= len(node):
                return 2, "reference-resolution", f"index {seg} does not resolve", None
            return None, None, None, node[idx]
        if self.is_dup_claims_key(seg):
            return (
                8,
                "duplicate-key",
                f"refused, key '{seg}' is duplicated in the claims source (both blocks must be merged by hand before any reference into it resolves)",
                None,
            )
        if not isinstance(node, dict) or seg not in node:
            return 2, "reference-resolution", f"segment '{seg}' does not resolve", None
        if seg in BANNED_LIST_KEYS and not is_last:
            return (
                3,
                "gate-state",
                f"path enters banned list '{seg}' (a whole-list pointer is allowed; an element of it is not)",
                None,
            )
        child = node[seg]
        gate = gated_value(child)
        if gate:
            return 3, "gate-state", f"target or ancestor '{seg}' carries {gate}", None
        return None, None, None, child

    def resolve_proof(self, atom: str, line: int):
        tok = f"{{proof.{atom}}}"
        if not ATOM_ID_RE.match(atom):
            self.add(
                2,
                "reference-resolution",
                line,
                f"{tok}: not an atom id ([A-Z]{{2,5}}-digits)",
            )
            return
        if self.proof is None:
            self.add(
                2,
                "reference-resolution",
                line,
                f"{tok}: proof source absent ({self.proof_path}); absent means HOLD",
            )
            return
        hit = self.proof_entry(atom)
        if hit is None:
            self.add(2, "reference-resolution", line, f"{tok}: no entry with id {atom}")
            return
        vs = str(hit.get("verification_status", "")).strip().lower()
        if vs not in APPROVED_VALUES:
            self.add(
                3,
                "gate-state",
                line,
                f"{tok}: verification_status is {vs or 'missing'}",
            )
            return
        self.proof_state.append(
            {
                "atom": atom,
                "cite_ready": bool(hit.get("cite_ready", False)),
                "has_date": bool(hit.get("date")),
                "has_source_url": bool(hit.get("source_url")),
            }
        )

    def proof_entry(self, atom: str):
        entries = self.proof.get("entries") if isinstance(self.proof, dict) else None
        for e in entries or []:
            if isinstance(e, dict) and str(e.get("id")) == atom:
                return e
        return None

    def persona_index(self) -> dict:
        if self._pidx is not None:
            return self._pidx
        idx: dict = {}
        root = Path(self.personas_path) if self.personas_path else None
        files = list(root.rglob("*.yaml")) if root and root.exists() else []
        for p in files:
            pid = self.persona_id_of(p)
            if pid:
                idx.setdefault(pid, []).append(str(p))
        self._pidx = idx
        return idx

    @staticmethod
    def persona_id_of(p: Path):
        try:
            data = yaml.safe_load(p.read_text(encoding="utf-8"))
        except yaml.YAMLError:
            return None
        if not isinstance(data, dict):
            return None
        # `persona_id` first, then `id`. pass-persona-id-key proves the fallback works and
        # fail-persona-missing-id proves an unknown id still fails.
        for key in ("persona_id", "id"):
            if data.get(key):
                return str(data[key])
        return None

    def resolve_persona(self, loc: str, line: int):
        tok = f"{{persona.{loc}}}"
        if not self.personas_path or not Path(self.personas_path).exists():
            self.add(
                2,
                "reference-resolution",
                line,
                f"{tok}: persona source absent ({self.personas_path}); absent means HOLD",
            )
            return
        hits = self.persona_index().get(loc, [])
        if not hits:
            self.add(
                2,
                "reference-resolution",
                line,
                f"{tok}: no file with persona_id or id {loc}",
            )
        elif len(hits) > 1:
            self.add(
                2,
                "reference-resolution",
                line,
                f"{tok}: ambiguous, {len(hits)} files carry persona_id or id {loc}",
            )

    def resolve_icp(self, loc: str, line: int):
        d = Path(self.personas_path) / loc if self.personas_path else None
        if d is None or not (d / "icp.yaml").exists():
            self.add(
                2,
                "reference-resolution",
                line,
                f"{{icp.{loc}}}: no icps/{loc}/icp.yaml",
            )

    # ---- 4 literal facts -----------------------------------------------------------------
    def verified_names(self) -> list:
        if self._names is not None:
            return self._names
        names: list = []
        if isinstance(self.claims, dict):
            cp = self.claims.get("customer_proof")
            names += (
                names_from(cp.get("verified_named")) if isinstance(cp, dict) else []
            )
            names += names_from(self.claims.get("named_customers"))
        self._names = [n for n in names if len(n) > 3]
        return self._names

    def scan_fact(self, s: str) -> str | None:
        s2 = VERSION_RE.sub(" ", ISO_DATE_RE.sub(" ", TOKEN_RE.sub(" ", s)))
        for rx, why in FACT_PATTERNS:
            m = rx.search(s2)
            if m:
                return f"{why}: '{m.group(0).strip()}'"
        for nm in self.verified_names():
            if re.search(r"\b" + re.escape(nm) + r"\b", s2):
                return f"named customer: '{nm}'"
        return None

    def leaf_is_exempt(self, path: tuple, val) -> bool:
        if not isinstance(val, str) or not path:
            return True
        if path[0] in EXEMPT_TOP_KEYS or path[-1] in EXEMPT_LEAF_KEYS:
            return True
        # path[0] is a top-level element name, never an id list: spec section 5 exempts pillar and
        # use-case id fields, not the whole top-level pillars and personas blocks.
        parents = [p for p in path[1:-1] if not p.startswith("[")]
        if any(p in EXEMPT_LEAF_KEYS for p in parents) and path[-1] != "text":
            return True
        return val in self.verbatim_texts

    def check_literal_facts(self):
        for path, val in walk_leaves(self.fm):
            if self.leaf_is_exempt(path, val):
                continue
            hit = self.scan_fact(val)
            if hit:
                self.add(
                    4,
                    "literal-fact",
                    self.line_of(val),
                    f"frontmatter {'.'.join(path)}: {hit}",
                )
        body = lf("\n".join(self.raw_lines[self.body_start :]))
        spans = [lf(t) for t in self.verbatim_texts if t.strip()]
        for t in sorted(spans, key=len, reverse=True):
            body = body.replace(t, re.sub(r"[^\n]", " ", t))
        for n, text in enumerate(body.split("\n"), self.body_start + 1):
            hit = self.scan_fact(text)
            if hit:
                self.add(4, "literal-fact", n, f"body: {hit}")

    # ---- 5 + 6 client verbatim -----------------------------------------------------------
    def registry_entries(self) -> dict:
        out: dict = {}
        entries = (
            self.registry.get("entries", []) if isinstance(self.registry, dict) else []
        )
        for e in entries or []:
            if isinstance(e, dict) and e.get("id"):
                out[str(e["id"])] = e
        return out

    def check_verbatim(self):
        reg = self.registry_entries()
        for path, env in envelopes(self.fm):
            if env.get("client_verbatim") is True:
                self.check_verbatim_env(".".join(path), env, reg)

    def check_verbatim_env(self, label: str, env: dict, reg: dict):
        text = env.get("text", "")
        line = self.line_of(text)
        cvid, art = env.get("client_verbatim_id"), env.get("source_artifact")
        if env.get("translated") is True:
            self.add(
                6,
                "verbatim-anchoring",
                line,
                f"{label}: client_verbatim with translated: true",
            )
        if not cvid and not art:
            self.add(
                6,
                "verbatim-anchoring",
                line,
                f"{label}: client_verbatim without client_verbatim_id or source_artifact",
            )
            return
        if cvid:
            self.check_registry_anchor(label, line, text, str(cvid), reg)
        if art:
            self.check_artifact_anchor(label, line, text, str(art))

    def check_registry_anchor(self, label, line, text, cvid, reg):
        entry = reg.get(cvid)
        if entry is None:
            self.add(
                5,
                "verbatim-integrity",
                line,
                f"{label}: id {cvid} not in registry ({self.registry_path})",
            )
        elif span_sha256(text) != str(entry.get("sha256", "")).strip():
            self.add(
                5,
                "verbatim-integrity",
                line,
                f"{label}: sha256 of text does not match registry entry {cvid}",
            )

    def check_artifact_anchor(self, label, line, text, art):
        ap = Path(art) if Path(art).is_absolute() else self.repo_root / art
        if not ap.exists():
            self.add(
                5,
                "verbatim-integrity",
                line,
                f"{label}: source_artifact {art} not found",
            )
        elif lf(text) not in lf(ap.read_text(encoding="utf-8", errors="ignore")):
            self.add(
                5,
                "verbatim-integrity",
                line,
                f"{label}: text not found byte-for-byte in {art}",
            )

    # ---- 7 ratification ------------------------------------------------------------------
    def is_client_facing(self) -> bool:
        root = self.repo_root.resolve()
        p = Path(self.output_path)
        full = (p if p.is_absolute() else root / p).resolve()
        try:
            rel = full.relative_to(root)
        except ValueError:
            return False
        return rel.as_posix().startswith(CLIENTS_DIR + "/")

    def check_ratification(self):
        facing = self.is_client_facing()
        for path, env in envelopes(self.fm):
            prov = env.get("provenance")
            if prov not in ("proposed", "spoken") or complete_ratified(env):
                continue
            self.unratified[prov] += 1
            if facing:
                self.add(
                    7,
                    "ratification-by-path",
                    self.line_of(env.get("text", "")),
                    f"{'.'.join(path)}: provenance {prov} without a complete ratified block under a client-facing output path ({self.output_path})",
                )

    # ---- 9 section order -----------------------------------------------------------------
    def body_headings(self) -> list:
        heads = []
        for i in range(self.body_start, len(self.raw_lines)):
            m = re.match(r"^##\s+(.+?)\s*$", self.raw_lines[i])
            if m:
                heads.append((m.group(1), i + 1))
        return heads

    def check_section_order(self):
        heads = self.body_headings()
        names = [h for h, _ in heads]
        first_line = heads[0][1] if heads else self.body_start + 1
        for s in SECTION_ORDER:
            self.check_section_presence(s, names, heads)
        canon = [h for h in names if h in SECTION_ORDER]
        expected = [s for s in SECTION_ORDER if s in canon]
        if canon != expected:
            self.add(9, "section-order", first_line, f"sections out of order: {canon}")

    def check_section_presence(self, s: str, names: list, heads: list):
        count = names.count(s)
        if count > 1:
            line = next(l for h, l in heads if h == s)
            self.add(9, "section-order", line, f"section '{s}' duplicated")
        elif count == 0:
            self.add(9, "section-order", self.body_start + 1, f"section '{s}' missing")

    # ---- 11 drift report -----------------------------------------------------------------
    def check_drift_report(self):
        p = self.drift_path
        data = self.load_source(p, "drift-report")
        if not isinstance(data, dict):
            self.add(
                11,
                "drift-neutrality",
                None,
                "drift report is not a mapping",
                file=str(p),
            )
            return
        extra = set(data.keys()) - DRIFT_TOP_KEYS
        if extra:
            self.add(
                11,
                "drift-neutrality",
                None,
                f"drift report carries disallowed top-level keys {sorted(extra)} (a verdict field)",
                file=str(p),
            )
        for i, v in enumerate(data.get("vocabularies", []) or []):
            if isinstance(v, dict):
                self.check_drift_vocab(i, v, str(p))
        for i, f in enumerate(data.get("findings", []) or []):
            self.check_drift_finding(i, f, str(p))
        self.check_drift_carries_duplicates(data, str(p))

    def check_drift_carries_duplicates(self, data: dict, file: str):
        """Every duplicate key the loader found in a source must appear as a duplicate_key finding."""
        found = [
            f
            for f in (data.get("findings", []) or [])
            if isinstance(f, dict) and f.get("kind") == "duplicate_key"
        ]
        for label, dups in self.dup_keys.items():
            if label == "drift-report":
                continue
            for key, l1, l2 in dups:
                if not any(
                    drift_finding_matches(f, label_file(self, label), l1, l2)
                    for f in found
                ):
                    self.add(
                        11,
                        "drift-neutrality",
                        None,
                        f"drift report lacks the duplicate_key finding for source {label} key '{key}' lines {l1} and {l2}",
                        file=file,
                    )

    def check_drift_vocab(self, i: int, v: dict, file: str):
        st = v.get("status")
        if st not in DRIFT_STATUS_SET:
            self.add(
                11,
                "drift-neutrality",
                None,
                f"vocabularies[{i}]: status '{st}' not in {sorted(DRIFT_STATUS_SET)}",
                file=file,
            )
        elif st != "unresolved" and not v.get("ruling_source"):
            self.add(
                11,
                "drift-neutrality",
                None,
                f"vocabularies[{i}]: status {st} without ruling_source",
                file=file,
            )
        for k, val in v.items():
            m = DRIFT_FORBIDDEN.search(val) if isinstance(val, str) else None
            if m:
                self.add(
                    11,
                    "drift-neutrality",
                    None,
                    f"vocabularies[{i}].{k}: prescriptive or comparative language '{m.group(0)}'",
                    file=file,
                )

    def check_drift_finding(self, i: int, f, file: str):
        detail = f.get("detail") if isinstance(f, dict) else None
        m = DRIFT_FORBIDDEN.search(detail) if isinstance(detail, str) else None
        if m:
            self.add(
                11,
                "drift-neutrality",
                None,
                f"findings[{i}].detail: prescriptive or comparative language '{m.group(0)}'",
                file=file,
            )

    # ---- 12 metadata ledger --------------------------------------------------------------
    def check_metadata(self):
        p = self.metadata_path
        data = self.load_source(p, "metadata")
        if not isinstance(data, dict):
            self.add(
                12, "ledger-anchoring", None, "metadata is not a mapping", file=str(p)
            )
            return
        for i, e in enumerate(data.get("spoken_ledger", []) or []):
            self.check_ledger_entry(i, e, str(p))

    def check_ledger_entry(self, i: int, e, file: str):
        if not isinstance(e, dict):
            self.add(
                12,
                "ledger-anchoring",
                None,
                f"spoken_ledger[{i}] is not a mapping",
                file=file,
            )
            return
        if not anchor_complete(e.get("anchor")):
            self.add(
                12,
                "ledger-anchoring",
                None,
                f"spoken_ledger[{i}]: proposition without a complete anchor",
                file=file,
            )
        if e.get("confidence") not in CONFIDENCE_SET:
            self.add(
                12,
                "ledger-anchoring",
                None,
                f"spoken_ledger[{i}]: confidence '{e.get('confidence')}' not in {sorted(CONFIDENCE_SET)}",
                file=file,
            )


# ---- self-test ---------------------------------------------------------------------------
def fixture_target(entry: dict, fixtures_dir: Path, tmpdir: Path):
    """Resolve the file a manifest entry lints; generator entries build it in tmpdir."""
    if not entry.get("generator"):
        return fixtures_dir / entry["file"], None
    gen = fixtures_dir / entry["generator"]
    out = subprocess.run(
        [
            sys.executable,
            str(gen),
            "--leg",
            entry.get("leg", "fail"),
            "--out",
            str(tmpdir),
        ],
        capture_output=True,
        text=True,
    )
    if out.returncode != 0:
        return None, out.stderr.strip()[:200]
    return Path(out.stdout.strip()), None


def lint_for_entry(target: Path, args: dict, fixtures_dir: Path) -> Linter:
    src = fixtures_dir / "sources"

    def pick(key, default=None):
        return (fixtures_dir / args[key]) if args.get(key) else default

    return Linter(
        target,
        client=None,
        output_path=args.get("output_path"),
        claims=pick("claims", src / "canonical-claims.yaml"),
        proof=pick("proof", src / "proof-ledger.yaml"),
        personas=pick("personas", src / "icps"),
        registry=pick("registry", src / "client-verbatim.yaml"),
        metadata=pick("metadata"),
        drift_report=pick("drift_report"),
        repo_root=SKILL_DIR,
    )


def entry_ok(entry: dict, findings: list) -> bool:
    checks_hit = {f.check for f in findings}
    if entry["expect"] == "pass":
        return not findings
    want = entry.get("check")
    return bool(findings) and (want is None or want in checks_hit)


def run_manifest(manifest: Path) -> int:
    fixtures_dir = manifest.parent
    spec = yaml.safe_load(manifest.read_text(encoding="utf-8"))
    bad = 0
    entries = spec.get("entries", [])
    with tempfile.TemporaryDirectory(prefix="messaging-md-selftest-") as tmp:
        for entry in entries:
            bad += run_manifest_entry(entry, fixtures_dir, Path(tmp))
    print(f"selftest: {len(entries)} entries, {bad} mismatches")
    return 1 if bad else 0


def run_manifest_entry(entry: dict, fixtures_dir: Path, tmpdir: Path) -> int:
    name = entry["name"]
    target, err = fixture_target(entry, fixtures_dir, tmpdir)
    if target is None:
        print(f"{name:42s} GENERATOR FAILED {err}")
        return 1
    findings = lint_for_entry(target, dict(entry.get("args", {})), fixtures_dir).run()
    ok = entry_ok(entry, findings)
    hit = sorted({f.check for f in findings})
    print(
        f"{name:42s} {'OK' if ok else 'MISMATCH':9s} expect={entry['expect']} check={entry.get('check')} hit={hit}"
    )
    if ok:
        return 0
    for f in findings:
        print(f"    {f}")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description="MESSAGING.md linter (eleven checks)")
    ap.add_argument("file", nargs="?", help="MESSAGING.md to lint")
    ap.add_argument("--client", help="folder name under <root>/clients/")
    ap.add_argument("--root", help="project root (default: the working directory)")
    ap.add_argument("--output-path")
    for opt in (
        "--claims",
        "--proof",
        "--personas",
        "--registry",
        "--metadata",
        "--drift-report",
    ):
        ap.add_argument(opt)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return run_manifest(SKILL_DIR / "tools" / "fixtures" / "manifest.yaml")
    if not a.file:
        ap.error("a MESSAGING.md path is required unless --selftest")
    lint = Linter(
        Path(a.file),
        client=a.client,
        output_path=a.output_path,
        claims=opt_path(a.claims),
        proof=opt_path(a.proof),
        personas=opt_path(a.personas),
        registry=opt_path(a.registry),
        metadata=opt_path(a.metadata),
        drift_report=opt_path(a.drift_report),
        repo_root=opt_path(a.root),
    )
    try:
        findings = lint.run()
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as e:
        sys.stderr.write(f"messaging_md_lint: cannot read an input: {e}\n")
        return 2
    report(a.json, lint, findings)
    return 1 if findings else 0


def opt_path(v):
    return Path(v) if v else None


def report(as_json: bool, lint: Linter, findings: list) -> None:
    if as_json:
        print(
            json.dumps(
                {
                    "findings": [f.as_dict() for f in findings],
                    "proof_state": lint.proof_state,
                    "source_notes": lint.source_notes,
                    "unratified": lint.unratified,
                    "client_facing": lint.is_client_facing(),
                },
                indent=2,
            )
        )
        return
    for n in lint.source_notes:
        print(n)
    for f in findings:
        print(f)
    print(
        f"messaging_md_lint: {len(findings)} finding(s); unratified proposed={lint.unratified['proposed']} "
        f"spoken={lint.unratified['spoken']}; proof atoms recorded={len(lint.proof_state)}; "
        f"client_facing={lint.is_client_facing()}"
    )


if __name__ == "__main__":
    sys.exit(main())
