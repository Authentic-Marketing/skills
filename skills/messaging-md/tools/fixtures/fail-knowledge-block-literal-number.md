---
version: "alpha"
client: fixture
name: Fixture Co
description: A knowledge_block sentence carrying a literal statistic; check 4 must fail it.
last_verified: 2026-09-03
provenance_default: compiled

precedence:
  surfaces:
    - surface: website
      authority: [clients/fixture/messaging/MESSAGING.md]
    - surface: non-website
      authority: [clients/fixture/messaging/MESSAGING.md]
    - surface: bylined
      authority: [clients/fixture/messaging/MESSAGING.md]
  facts: clients/fixture/canonical-claims.yaml
  proof: clients/fixture/proof-ledger.yaml
  personas: clients/fixture/icps/
  voice: clients/fixture/brand/voice.md
  page_framework: "MESSAGING.md is the company-level messaging source. A per-page messaging framework derives from it and wins on per-page wording; MESSAGING.md wins on category, pillar identity, vocabulary, and claim references."
  guardrails_boundary: "Guardrails in this file carry the messaging frame only: frame, altitude, lead order, and never-framings. Tone, register, and sentence-level style are voice and live in the file named under precedence.voice; this file never carries them."

positioning:
  one_line:
    text: "{claims.positioning.one_line}"
    provenance: compiled
    source: canonical-claims.yaml#positioning.one_line
  for: Fixture buyers in fixture organizations
  who_need: A dependable record of widget upkeep
  is_a: The widget upkeep service
  that: Provides widget schedules and service records
  unlike: Spreadsheets and paper logs
  proves: Which widgets were serviced and when

knowledge_block:
  sentences: ["Fixture Co has serviced 12,000+ widgets for fixture buyers."]
  publish: { by: "", date: "", record: "" }
  placement: [page_footer, markdown_copy_header, youtube_description, press_boilerplate]
  provenance: compiled
  source: canonical-claims.yaml#positioning.one_line

category:
  buyer_frame: Fixture testing
  strategic_frame: Widget maintenance program
  ladder:
    - { rung: headline, term: Widget care, use_when: cold audiences }
    - { rung: differentiator, term: Service records, use_when: inspection conversations }
    - { rung: wedge, term: Missed service, use_when: opening a conversation }
    - { rung: executive_frame, term: Widget upkeep, use_when: risk and compliance owners }
    - { rung: operating_model, term: Widget maintenance program, use_when: program questions }
    - { rung: proof, term: Fixture testing, use_when: technical confidence }
  own: [the widget service record]
  do_not_own: [general facilities software]

core_insight:
  gap: Widgets fail when nobody owns the schedule.
  from_to:
    - { from: fixture testing, to: widget upkeep, why: names an owner }
  why_now: Widget fleets are growing.

pillars:
  - id: fixture-pillar-one
    name:
      text: "Fixture Pillar One"
      provenance: supplied
      client_verbatim: true
      client_verbatim_id: fixture:CV-001
    headline: Every widget on a schedule
    white_space: One record per widget
    why_it_resonates: Paper logs go missing
    focus_areas: [service schedules]
    proof: ["{claims.proof_claims.fixture_finding.canonical}", "{proof.CE-001}", "{proof.CE-003}"]
    proof_needed: [a named enterprise example]
    hooks: { cold: Who serviced this widget last, warm: Open the record and check }
    personas: ["{persona.fixture-buyer}"]
  - id: fixture-pillar-two
    name:
      text: "Fixture Pillar Two"
      provenance: supplied
      client_verbatim: true
      source_artifact: tools/fixtures/sources/artifacts/fixture-verbatim-source.md
    headline: Be ready before the inspection
    white_space: One log for owned and leased widgets
    why_it_resonates: An inspector asks for records first
    focus_areas: [service records]
    proof: ["{proof.CE-001}"]
    proof_needed: [a sample service report]
    hooks: { cold: Find the last service date, warm: Start with one building }
    personas: ["{persona.fixture-buyer}"]

personas:
  - ref: "{persona.fixture-buyer}"
    lead_message: Widget upkeep starts with a schedule
    pillars: [fixture-pillar-one, fixture-pillar-two]

vocabulary:
  owned_terms: [widget upkeep]
  for_humans: [schedule, record]
  for_machines: [widget maintenance software, widget service log]
  favor: [schedule, service, record]
  avoid:
    - { avoid: smart widgets, use_instead: widget upkeep with evidence }
  acronyms:
    - { term: WMP, spell_out_first: true }
  banned_framings: "{claims.forbidden_framings}"
  terminology:
    - { term: widget upkeep, definition: a named owner for every schedule, versus: fixture testing }

guardrails:
  always: [lead with the missed service, show the record]
  never: [position as a generic fixture vendor]
  editorial_direction: Lead with the missed service, then show the record.

segments:
  - { icp: "{icp.fixture-icp}", entry_angle: widget upkeep, pain_variant: inspection dates }

gtm_annex: null
---

## Overview

Fixture Co exists because widgets fail when nobody owns the schedule. The one line is {claims.positioning.one_line}.

## Category and Altitude

Fixture testing is the door; widget upkeep is the claim. The ladder assigns one term per rung and every page stays on its rung.

## Core Insight and Narrative Arc

The gap is ownership: no one person keeps the widget schedule. The arc moves from the missed service to the record to the outcome.

## Pillars

Pillar one leads cold audiences with the missed service; proof is {proof.CE-001} and the research finding {claims.proof_claims.fixture_finding.canonical}. Pillar two carries the inspection frame.

## Personas and Segments

The fixture buyer {persona.fixture-buyer} gets pillar one first and pillar two second. The fixture segment {icp.fixture-icp} enters through upkeep.

## Competitive Frame and Objections

Contrast classes are named as classes on owned pages. Objections route to the pillar that answers them.

## Vocabulary and Boilerplate

Own widget upkeep. Say schedule and record to people, and use widget maintenance software where search and AI engines read. Spell WMP out on first use.

## Do's and Don'ts

Lead with the missed service. Never position as a generic fixture vendor. This file never carries voice rules, GTM material, or literal facts.
