---
# MESSAGING.md for Acme Rat Traps, a fictional company. This is an annotated example.
# MESSAGING.md is the file agents load first for a company's messaging. It has two layers:
# this YAML block of messaging tokens, which agents load whole, and a markdown body of
# rationale below the closing line, which agents read by section.
# No fact is written in this file as literal text. Each fact is a reference: a class name
# (claims, proof, persona or icp) and a path inside curly braces. The linter resolves every
# reference against the starter folder, skills/messaging-md/assets/client-starter/, copied to
# clients/acme/: canonical-claims.yaml holds approved facts, proof-ledger.yaml holds evidence,
# client-verbatim.yaml holds protected wording, and icps/ holds audiences and personas.
# The plain-string wording was written for this example. In a real run, the skill marks
# wording that no source states as proposed, and the linter refuses a proposed field under
# clients/ until a named person ratifies it.
# Lines that start with # are explanatory notes added to this example. They change no value.
#
# Header (required). version is the MESSAGING.md spec version. client is the folder name
# under clients/. name is the company. last_verified is the date the facts were last checked.
version: "alpha"
client: acme
name: Acme Rat Traps
# One sentence on what the company is and the frame it owns. Compiled wording, taken from
# the positioning document in the starter folder.
description: Acme Rat Traps makes monitored snap traps for restaurant kitchens and owns the frame "a trap that reports".
last_verified: 2026-12-09
# Any plain string below that has no provenance of its own counts as compiled: wording the
# skill wrote from the existing client folder. A field with another origin, or one that must be
# anchored, is an envelope instead: text plus provenance, source and any anchor.
provenance_default: compiled

# Precedence (required). The load order every agent reads before drafting: which files win
# on which surface, and where facts, proof, personas and voice live.
precedence:
  # For each surface (website, everything else, bylined pieces), the files that govern
  # messaging, in order. This file comes first. On the website and other surfaces, the client's
  # positioning document comes second.
  surfaces:
    - surface: website
      authority: [clients/acme/messaging/MESSAGING.md, clients/acme/positioning/positioning.md]
    - surface: non-website
      authority: [clients/acme/messaging/MESSAGING.md, clients/acme/positioning/positioning.md]
    - surface: bylined
      authority: [clients/acme/messaging/MESSAGING.md]
  # The source files. Claims, proof and persona references resolve against the first three.
  # Voice and tone stay in the voice file and are never copied into this file.
  facts: clients/acme/canonical-claims.yaml
  proof: clients/acme/proof-ledger.yaml
  personas: clients/acme/icps/
  voice: clients/acme/brand/voice.md
  # The two sentences below are fixed text. The spec requires them word for word in every
  # MESSAGING.md, and the linter fails the file if either one changes. The first says a
  # per-page framework wins on page wording while this file wins on category, pillars,
  # vocabulary and claim references. The second keeps tone and style out of this file.
  page_framework: "MESSAGING.md is the company-level messaging source. A per-page messaging framework derives from it and wins on per-page wording; MESSAGING.md wins on category, pillar identity, vocabulary, and claim references."
  guardrails_boundary: "Guardrails in this file carry the messaging frame only: frame, altitude, lead order, and never-framings. Tone, register, and sentence-level style are voice and live in the file named under precedence.voice; this file never carries them."

# Positioning (required). The positioning statement, read for page copy, page planning and
# sales decks.
positioning:
  # one_line is an envelope whose text is a claims reference. It resolves to positioning,
  # then one_line, in canonical-claims.yaml, so the approved sentence lives in one place and
  # every agent gets it from there. source records where the reference resolves.
  one_line:
    text: "{claims.positioning.one_line}"
    provenance: compiled
    source: clients/acme/canonical-claims.yaml#positioning.one_line
  # The rest are compiled plain strings from the positioning document: the buyers, their
  # need, the category claim, what it provides, the alternatives as classes, and what it proves.
  for: Restaurant kitchens and the pest control companies that service them
  who_need: To know which trap has caught something without checking every one by hand
  is_a: A monitored snap trap
  that: Sends a phone alert the moment the trap fires
  unlike: Plain snap traps checked by hand, glue boards, and poison bait stations
  proves: Staff check the trap that caught something, not all of them

# Knowledge block (optional). The company's short self-description, reused unchanged
# wherever it appears. Each sentence must be exactly one claims reference with no free text.
knowledge_block:
  sentences: ["{claims.positioning.one_line}"]
  # publish is empty on purpose. The skill never fills it. A named person fills by, date and
  # record (the path of the file that holds the approval) before anything publishes the block.
  publish: { by: "", date: "", record: "" }
  # The surfaces that reuse the block: a page footer, the header of a page's markdown copy, a
  # YouTube description and press release boilerplate.
  placement: [page_footer, markdown_copy_header, youtube_description, press_boilerplate]
  provenance: compiled
  source: clients/acme/canonical-claims.yaml#positioning.one_line

# Big idea (optional). The one idea behind the messaging, with alternate lines and where each
# fits. Read for homepage heroes and keynote openers.
big_idea:
  text: The trap you never have to check
  alternate_expressions:
    - { text: Find out the moment it works, best_use: product page hero }
    - { text: No more trap rounds before service, best_use: kitchen manager email }

# Category (required). Where buyers start looking (buyer_frame) and the claim Acme makes
# (strategic_frame), both from the positioning document. Read for page planning, headlines
# and search targeting.
category:
  buyer_frame: Rat traps
  strategic_frame: Monitored traps
  # The altitude ladder: one term per rung, from headline wording down to technical detail,
  # with when to use it. An agent picks the rung that fits the surface it is writing.
  ladder:
    - { rung: headline, term: a better rat trap, use_when: first lines and page titles }
    - { rung: differentiator, term: catch alert, use_when: explaining what is new }
    - { rung: wedge, term: the catch nobody found, use_when: opening a conversation }
    - { rung: executive_frame, term: inspection readiness, use_when: owners and operators }
    - { rung: operating_model, term: check the trap that fired, use_when: describing the daily routine }
    - { rung: proof, term: monitored trap, use_when: technical detail and specifications }
  # own lists the phrases Acme claims. do_not_own lists what it refuses to claim, in line with
  # the positioning document: Acme is not an exterminator and does not sell poison.
  own: [the catch alert, the monitored snap trap]
  do_not_own: [extermination, poison bait, pest-free promises]

# Themes (optional). Company-level themes above the pillars, never a second pillar set. Read
# for decks and company narrative.
themes:
  - { id: kitchen-routine, name: A shorter kitchen routine, focus_areas: [trap rounds, opening checklist] }

# Core insight (required). The problem the company exists for, the shift in how buyers see
# it, and why it matters now. Read for homepage narrative and long-form content.
core_insight:
  gap: A snap trap works, but nobody knows it has worked until someone smells it.
  from_to:
    - { from: check every trap by hand, to: check the trap that fired, why: the alert tells you which one }
  # why_now is a NEEDS SOURCE placeholder. Nothing in the starter folder supports a timing
  # claim about inspections asking kitchens for a pest log, so the skill records what is
  # missing instead of writing an unsupported claim. When a source exists, the fact goes into
  # canonical-claims.yaml and a claims reference replaces the placeholder.
  why_now: "[NEEDS SOURCE: inspections asking kitchens for a pest log]"

# Narrative arc (optional). The story in order: what to say at each step and what to avoid.
# field_arc is the same story as one spoken paragraph. Read for homepage scroll order, decks
# and talks.
narrative_arc:
  steps:
    - { step: 1, say: A catch behind the cooler is found by smell, avoid: graphic detail }
    - { step: 2, say: The trap already did its job and nobody knew, avoid: blaming staff }
    - { step: 3, say: Acme adds an alert to the trap kitchens already trust, avoid: technology talk first }
    - { step: 4, say: Staff check one trap instead of all of them, avoid: promising zero rats }
  field_arc: Your traps work. The problem is finding out. Acme keeps the snap trap and adds an alert, so the kitchen checks the one that fired.

# Pillars (required). The core messages every piece builds on. Acme has one. Read for page
# planning, per-page messaging and campaigns.
pillars:
  # id is a stable handle that personas and use cases point to.
  - id: a-better-rat-trap
    # name is an envelope because the wording is the client's own (provenance: supplied).
    # client_verbatim: true marks it as protected. client_verbatim_id is the anchor: it names
    # entry acme:CV-001 in client-verbatim.yaml, which stores a hash of the exact words. The
    # linter hashes text and fails the file if any character differs. source shows where the
    # client lists the wording, under protected wording in CLIENT.md. Protected text is also
    # exempt from the literal-fact scan.
    name:
      text: "A better rat trap"
      provenance: supplied
      source: clients/acme/CLIENT.md#protected-wording
      client_verbatim: true
      client_verbatim_id: acme:CV-001
    # The pillar's headline, its white space (what only Acme can claim here), why it lands
    # with buyers, and its focus areas. Compiled plain strings.
    headline: The same snap trap, with an alert when it fires
    white_space: No other trap on the kitchen floor tells you it has caught something
    why_it_resonates: Kitchen managers already trust snap traps and hate the daily rounds
    focus_areas: [catch alert, proven mechanism, fewer trap checks]
    # proof holds references only. The claims reference resolves to the approved
    # kitchens-served fact in canonical-claims.yaml. The two proof references match entries
    # ART-001 and ART-002 in proof-ledger.yaml by id. The linter accepts a proof entry only
    # when it is verified or approved. ART-002 is verified but not cite-ready, which the linter
    # allows because this file is not a published page. The humane-seal certification in the
    # claims file is gated, so it is not referenced here: the linter would refuse it.
    proof: ["{claims.proof_claims.kitchens_served.canonical}", "{proof.ART-001}", "{proof.ART-002}"]
    # Proof still missing, in words. The same gap appears under proof_architecture.
    proof_needed: [an inspector quote about pest logs]
    # A cold hook for people who do not know Acme, and a warm hook for people who do.
    hooks: { cold: When did you last check the trap behind the cooler, warm: Check the one that fired }
    # Persona references. Each resolves by persona_id to a persona file under icps/.
    personas: ["{persona.kitchen-manager}", "{persona.pest-control-operator}"]

# Personas (required). Routing only: the lead message and pillars for each persona. Pains,
# roles and objections stay in the persona files and are read from there, never rewritten here.
personas:
  - ref: "{persona.kitchen-manager}"
    lead_message: Stop checking every trap before service
    pillars: [a-better-rat-trap]
  - ref: "{persona.pest-control-operator}"
    lead_message: Visit the accounts where a trap has fired
    pillars: [a-better-rat-trap]

# Use cases (optional). A buyer problem, the value, and the personas and pillars it maps to.
# Read for solution and use-case pages.
use_cases:
  - { id: opening-checklist, buyer_problem: Trap rounds before every service, value: one alert replaces the round, personas: ["{persona.kitchen-manager}"], pillars: [a-better-rat-trap] }
  - { id: route-planning, buyer_problem: Fixed routes to accounts with nothing caught, value: visits follow alerts, personas: ["{persona.pest-control-operator}"], pillars: [a-better-rat-trap] }

# Contrast classes (optional). Alternatives named as classes, never as brands, with what each
# can claim and where Acme differs. The classes come from the alternatives in the positioning
# document. Read for comparison and competitive content.
contrast_classes:
  - { class: plain snap traps, they_claim: cheap and proven, we_differ: same mechanism plus an alert, name_on_owned_pages: true }
  - { class: poison bait stations, they_claim: no handling, we_differ: no poison near food, name_on_owned_pages: true }

# Objections (optional). Each objection with its response and proof. Read for sales content
# and FAQs. This response carries the second NEEDS SOURCE placeholder: nothing in the starter
# folder states battery life, so the figure is left out, proof stays empty, and the gap is
# listed under proof_architecture.
objections:
  - { objection: Another device to charge, response: "The app warns before the battery runs low. [NEEDS SOURCE: battery life]", proof: [] }

# Vocabulary (required). Terms Acme owns, words for people and words for machines, words to
# favor, and swaps to make. for_humans are the plain words that land with a kitchen manager
# reading the page. for_machines are the literal terms search engines and AI answer engines must
# see to match the page to the questions buyers type, even when people would say it differently. The owned terms and the avoid pairs come from the positioning document.
# Read for every draft and any terminology check.
vocabulary:
  owned_terms: [monitored trap, catch alert]
  for_humans: [alert, fired]
  for_machines: [rat trap for restaurants, monitored rat trap]
  favor: [kitchen, check, alert, catch]
  avoid:
    - { avoid: smart trap, use_instead: monitored trap }
    - { avoid: pest-free, use_instead: you know when a trap fires }
  # Acme uses no acronyms, so the list is empty.
  acronyms: []
  # banned_framings is a reference to the whole forbidden_framings list in
  # canonical-claims.yaml, so the list is kept in one place. The linter refuses a reference to
  # a single item inside a banned list.
  banned_framings: "{claims.forbidden_framings}"
  # Each term with its definition and what it is not.
  terminology:
    - { term: monitored trap, definition: a snap trap that reports when it fires, versus: a camera or motion sensor }

# Boilerplate (optional). Approved text for about blocks, press releases and profiles.
boilerplate:
  # The tagline is the same protected wording as the pillar name, anchored to the same
  # registry entry, acme:CV-001.
  tagline:
    text: "A better rat trap"
    provenance: supplied
    client_verbatim: true
    client_verbatim_id: acme:CV-001
  # approved_short is a claims reference to the one-line positioning.
  approved_short: "{claims.positioning.one_line}"

# Guardrails (required). Messaging frame only: what to always lead with and what never to
# say, from the positioning document. Tone and style belong to the voice file. Read for
# drafting and editorial review.
guardrails:
  always: [lead with the catch nobody found, keep the snap trap at the center]
  never: [promise a kitchen free of rats, present Acme as an exterminator]
  editorial_direction: Lead with the catch nobody found, then show the alert.

# Proof architecture (optional). The evidence that exists, as proof references; the evidence
# still needed, including the battery-life gap behind a placeholder; and what to build first.
# Read for evidence planning and fact checks.
proof_architecture:
  available: ["{proof.ART-001}", "{proof.ART-002}"]
  needed: [an inspector quote about pest logs, battery life test results]
  build_priority: [a kitchen manager case study]

# Keyword clusters (optional). Search topics, their role, and the answer a page should give.
# Read for search and answer-engine briefs.
keyword_clusters:
  - { cluster: rat trap for restaurants, role: buyer search, answer_spine: what a monitored trap is and why kitchens use it }

# Segments (optional). The entry angle and pain variant for each audience. The icp reference
# resolves to the folder icps/restaurants/, which must contain icp.yaml. Read for industry
# pages and segment campaigns.
segments:
  - { icp: "{icp.restaurants}", entry_angle: inspection readiness, pain_variant: daily trap rounds before service }

# GTM annex (optional). A path to sales and go-to-market material, which this file never
# carries. null means there is none.
gtm_annex: null
---

## Overview
<!-- The company in one paragraph and the idea behind it. The positioning sentence appears as a claims reference, exactly as in the frontmatter. -->

Acme Rat Traps keeps the snap trap kitchens already trust and adds an alert when it fires. The one line is {claims.positioning.one_line}

## Category and Altitude
<!-- Why this category frame, what Acme owns and refuses to own, and how pages use the altitude ladder. -->

Buyers search for rat traps, so pages open there. Acme's own frame is the monitored trap. Each page stays on one rung of the ladder: headlines say "a better rat trap", detail pages say "monitored trap".

## Core Insight and Narrative Arc
<!-- The gap in words, the shift in how buyers see it, and the order in which the story is told. -->

The trap already works; finding out is the problem. The arc moves from the catch found by smell, to the trap that did its job, to the alert, to the shorter routine.

## Pillars
<!-- Why each pillar leads, its proof as references, and the state of that proof, including what to check before a fact appears on a published page. -->

A better rat trap leads every audience. Its proof is {proof.ART-001} for reach and {proof.ART-002} for time saved. Check that {proof.ART-002} is cite-ready before it appears on a published page.

## Personas and Segments
<!-- Which message leads for which persona and segment. Personas and segments appear as references to the icps folder. -->

The kitchen manager {persona.kitchen-manager} hears about the routine. The pest control operator {persona.pest-control-operator} hears about routes. Restaurants {icp.restaurants} enter through inspection readiness.

## Competitive Frame and Objections
<!-- How to talk about alternatives (as classes, never brands) and how to answer each objection, including any that still lack proof. -->

Name classes, never brands: plain snap traps and poison bait stations. The charging objection is answered by battery life, which still needs proof.

## Vocabulary and Boilerplate
<!-- Which words to use and which to avoid, and how the boilerplate is used. Protected client wording is carried exactly. -->

Say monitored trap and catch alert. Write alert and fired for people, and make sure rat trap for restaurants appears where search and AI engines read. Never say smart trap or pest-free. The tagline is the client's own wording and is carried exactly.

## Do's and Don'ts
<!-- The guardrails in plain words, and what this file never carries: voice rules, go-to-market material and literal facts. -->

Lead with the catch nobody found. Never promise a kitchen free of rats. This file never carries voice rules, GTM material, or literal facts.
