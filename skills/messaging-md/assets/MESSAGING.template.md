---
# MESSAGING.md template. For a filled-in, annotated version, see examples/acme-rat-traps/MESSAGING.md in this skill's folder.
# Header (required): spec version, client folder name, company name, one-line description, date facts were checked.
version: "alpha"
client: <slug>
name: <Company>
description: <one sentence: what the company is and the frame it owns>
last_verified: <YYYY-MM-DD>
# Plain strings without their own provenance count as compiled from the client folder.
provenance_default: compiled

# precedence (required): which files win on which surface, the fact, proof, persona and voice sources, and two fixed sentences.
precedence:
  surfaces:
    - surface: website
      authority: [clients/<slug>/messaging/MESSAGING.md]
    - surface: non-website
      authority: [clients/<slug>/messaging/MESSAGING.md]
    - surface: bylined
      authority: [clients/<slug>/messaging/MESSAGING.md]
  facts: clients/<slug>/canonical-claims.yaml
  proof: clients/<slug>/proof-ledger.yaml
  personas: clients/<slug>/icps/
  voice: clients/<slug>/brand/voice.md
  page_framework: "MESSAGING.md is the company-level messaging source. A per-page messaging framework derives from it and wins on per-page wording; MESSAGING.md wins on category, pillar identity, vocabulary, and claim references."
  guardrails_boundary: "Guardrails in this file carry the messaging frame only: frame, altitude, lead order, and never-framings. Tone, register, and sentence-level style are voice and live in the file named under precedence.voice; this file never carries them."

# positioning (required): the positioning statement, with the one-line version as a claims reference.
positioning:
  one_line:
    text: <one sentence; facts as references, e.g. "{claims.positioning.one_line}">
    provenance: compiled
    source: <repo path>#<locator>
  for: <buyer set>
  who_need: <the need>
  is_a: <the category claim>
  that: <what it provides>
  unlike: <the alternative classes>
  proves: <what it demonstrates>

# knowledge_block (optional): the reusable self-description, as claims references only. A named person fills publish.
knowledge_block:
  sentences: ["{claims.positioning.one_line}"]
  publish: { by: "", date: "", record: "" }
  placement: [page_footer, markdown_copy_header, youtube_description, press_boilerplate]
  provenance: compiled
  source: <repo path>#<locator>

# big_idea (optional): the one idea behind the messaging, with alternate lines and where each fits.
big_idea:
  text: <the one idea>
  alternate_expressions:
    - { text: <line>, best_use: <where it goes> }

# category (required): the buyer's frame, the company's claim, the altitude ladder, and what it owns and refuses.
category:
  buyer_frame: <the door>
  strategic_frame: <the claim>
  ladder:
    - { rung: headline, term: <term>, use_when: <when> }
    - { rung: differentiator, term: <term>, use_when: <when> }
    - { rung: wedge, term: <term>, use_when: <when> }
    - { rung: executive_frame, term: <term>, use_when: <when> }
    - { rung: operating_model, term: <term>, use_when: <when> }
    - { rung: proof, term: <term>, use_when: <when> }
  own: [<phrase>]
  do_not_own: [<phrase>]

# themes (optional): company-level themes above the pillars, never a second pillar set.
themes:
  - { id: <kebab>, name: <name>, focus_areas: [<area>] }

# core_insight (required): the problem the company exists for, the shift in buyer framing, and why now.
core_insight:
  gap: <the structural problem>
  from_to:
    - { from: <old frame>, to: <new frame>, why: <why it matters> }
  why_now: <the timing>

# narrative_arc (optional): the story step by step, with what to avoid, plus a one-paragraph spoken version.
narrative_arc:
  steps:
    - { step: 1, say: <what to say>, avoid: <what not to do> }
  field_arc: <one spoken paragraph>

# pillars (required): the core messages, each with its name, headline, proof references, proof gaps, hooks and personas.
pillars:
  - id: <kebab>
    name:
      text: <pillar name; byte-for-byte when the client's wording is load-bearing>
      provenance: supplied
      client_verbatim: false
    headline: <line>
    white_space: <what only this company can claim here>
    why_it_resonates: <buyer reason>
    focus_areas: [<area>]
    proof: ["{claims.<path>}", "{proof.<ATOM-ID>}"]
    proof_needed: [<gap in words>]
    hooks: { cold: <line>, warm: <line> }
    personas: ["{persona.<persona_id>}"]

# personas (required): routing only, a persona reference with its lead message and pillars.
personas:
  - ref: "{persona.<persona_id>}"
    lead_message: <line>
    pillars: [<pillar id>]

# use_cases (optional): buyer problems and the value delivered, mapped to personas and pillars.
use_cases:
  - { id: <kebab>, buyer_problem: <problem>, value: <value>, personas: ["{persona.<id>}"], pillars: [<pillar id>] }

# contrast_classes (optional): alternatives as classes, never brands, and where the company differs.
contrast_classes:
  - { class: <class of alternative>, they_claim: <what they can claim>, we_differ: <where we differ>, name_on_owned_pages: true }

# objections (optional): each objection with its response and proof references.
objections:
  - { objection: <objection>, response: <response with references>, proof: ["{proof.<ATOM-ID>}"] }

# vocabulary (required): owned terms, words for humans and for machines, words to favor and avoid, acronyms, banned framings and terminology.
vocabulary:
  owned_terms: [<term>]
  for_humans: [<word people use>]
  for_machines: [<term buyers type into search or AI>]
  favor: [<phrase>]
  avoid:
    - { avoid: <phrase>, use_instead: <phrase> }
  acronyms:
    - { term: <ACRONYM>, spell_out_first: true }
  banned_framings: "{claims.forbidden_framings}"
  terminology:
    - { term: <term>, definition: <definition>, versus: <what it is not> }

# boilerplate (optional): the tagline and approved about-text at set lengths, with facts as references.
boilerplate:
  tagline: <line>
  words_25: <text with references>
  words_50: <text with references>
  words_100: <text with references>
  approved_short: <text with references>

# guardrails (required): messaging frame only, what to always lead with and what never to say. Tone lives in the voice file.
guardrails:
  always: [<frame rule>]
  never: [<never-framing>]
  editorial_direction: <one line>

# proof_architecture (optional): proof that exists as references, proof still needed, and what to build first.
proof_architecture:
  available: ["{proof.<ATOM-ID>}"]
  needed: [<gap>]
  build_priority: [<asset>]

# keyword_clusters (optional): search topics, their role, and the answer a page should give.
keyword_clusters:
  - { cluster: <cluster>, role: <role>, answer_spine: <spine> }

# segments (optional): an ICP reference with its entry angle and pain variant.
segments:
  - { icp: "{icp.<icp_id>}", entry_angle: <angle>, pain_variant: <variant> }

# gtm_annex (optional): a path to go-to-market material this file never carries, or null.
gtm_annex: null
---

## Overview

<The spirit of the company in one paragraph and why the big idea is the big idea. Facts as references.>

## Category and Altitude

<Why this frame, what the company owns, what it refuses to own, and how the altitude ladder is used across surfaces.>

## Core Insight and Narrative Arc

<The gap in words, the from-to shift, and how the arc is told. What each step must not do.>

## Pillars

<Per pillar: the rationale, when to use the cold hook and the warm hook, the proof state and the proof gap. Proof as references.>

## Personas and Segments

<Routing rationale: which pillars lead for which persona, and the segment-variant pain. Personas by reference.>

## Competitive Frame and Objections

<Contrast classes named, never brands, on owned pages. Objections and the response logic.>

## Vocabulary and Boilerplate

<Owned terms, words for humans versus machines, weak and strong pairs, acronym rules, terminology clarifications. Boilerplate usage.>

## Do's and Don'ts

<Guardrails in words, the precedence in words, and what this file never carries (voice, GTM material, literal facts).>
