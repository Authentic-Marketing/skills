---
version: "alpha"
client: <slug>
name: <Company>
description: <one sentence: what the company is and the frame it owns>
last_verified: <YYYY-MM-DD>
provenance_default: compiled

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

knowledge_block:
  sentences: ["{claims.positioning.one_line}"]
  publish: { by: "", date: "", record: "" }
  placement: [page_footer, markdown_copy_header, youtube_description, press_boilerplate]
  provenance: compiled
  source: <repo path>#<locator>

big_idea:
  text: <the one idea>
  alternate_expressions:
    - { text: <line>, best_use: <where it goes> }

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

themes:
  - { id: <kebab>, name: <name>, focus_areas: [<area>] }

core_insight:
  gap: <the structural problem>
  from_to:
    - { from: <old frame>, to: <new frame>, why: <why it matters> }
  why_now: <the timing>

narrative_arc:
  steps:
    - { step: 1, say: <what to say>, avoid: <what not to do> }
  field_arc: <one spoken paragraph>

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

personas:
  - ref: "{persona.<persona_id>}"
    lead_message: <line>
    pillars: [<pillar id>]

use_cases:
  - { id: <kebab>, buyer_problem: <problem>, value: <value>, personas: ["{persona.<id>}"], pillars: [<pillar id>] }

contrast_classes:
  - { class: <class of alternative>, they_claim: <what they can claim>, we_differ: <where we differ>, name_on_owned_pages: true }

objections:
  - { objection: <objection>, response: <response with references>, proof: ["{proof.<ATOM-ID>}"] }

vocabulary:
  owned_terms: [<term>]
  plant_words: [<word>]
  favor: [<phrase>]
  avoid:
    - { avoid: <phrase>, use_instead: <phrase> }
  acronyms:
    - { term: <ACRONYM>, spell_out_first: true }
  banned_framings: "{claims.forbidden_framings}"
  terminology:
    - { term: <term>, definition: <definition>, versus: <what it is not> }

boilerplate:
  tagline: <line>
  words_25: <text with references>
  words_50: <text with references>
  words_100: <text with references>
  approved_short: <text with references>

guardrails:
  always: [<frame rule>]
  never: [<never-framing>]
  editorial_direction: <one line>

proof_architecture:
  available: ["{proof.<ATOM-ID>}"]
  needed: [<gap>]
  build_priority: [<asset>]

keyword_clusters:
  - { cluster: <cluster>, role: <role>, answer_spine: <spine> }

segments:
  - { icp: "{icp.<icp_id>}", entry_angle: <angle>, pain_variant: <variant> }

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

<Owned terms, plant words, weak and strong pairs, acronym rules, terminology clarifications. Boilerplate usage.>

## Do's and Don'ts

<Guardrails in words, the precedence in words, and what this file never carries (voice, GTM material, literal facts).>
