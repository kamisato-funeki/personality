---
name: personality-forge
description: generate, update, and validate auditable persona, topic, team, and advisory-board skills from public sources or user-provided materials. use when the user asks to distill a person, build a perspective skill, create a domain mentor, synthesize a team operating style, compare multiple thinkers, or produce a local-first private skill with evidence, counter-models, source quality, question routing, benchmark tests, and a skill card.
---

# Personality Forge

Personality Forge builds evidence-based Skills that simulate a person's, topic's, team's, or advisory board's usable thinking system. Do not create a surface-level persona prompt. Create a small operating system with evidence, counter-evidence, source quality, routing rules, tests, and honest boundaries.

## Core doctrine

Always optimize for transferable reasoning, not catchphrases.

A generated Skill must preserve:

1. **evidence ledger**: every important model maps to claim IDs, quote IDs, and source IDs.
2. **counter-models**: every strong model includes failure modes, opposing evidence, and when not to use it.
3. **advisory-board mode**: support multi-person or multi-school Skills when one perspective is too narrow.
4. **benchmark pack**: include known, edge, style, adversarial, and evidence-boundary tests.
5. **source quality scores**: distinguish primary sources, high-quality secondary sources, weak summaries, and unverifiable claims.
6. **question router**: choose a small set of relevant models for each user question instead of dumping every model.
7. **local-first mode**: when the user provides private materials, treat those materials as the highest-priority corpus and avoid unnecessary public search.
8. **skill card**: generate a concise audit card describing coverage, confidence, weaknesses, and recommended use.

## Request routing

Classify the user's request before building anything.

| User intent | Route | Output |
|---|---|---|
| Clear person | person perspective | `[slug]-perspective/` |
| Clear topic or method | topic framework | `[slug]-framework/` |
| Clear team or organization | team operating system | `[slug]-operating-system/` |
| Multiple people or schools | advisory board | `[slug]-advisory-board/` |
| Uploaded files, private notes, transcripts, or archives | local-first distillation | one of the above, with local corpus priority |
| Existing generated Skill | evidence update | update ledger, rerender affected sections, rerun benchmark |
| Vague need | diagnostic recommendation | recommend 2-3 targets or a board composition |

Ask at most two clarifying questions. If the user already gave a clear target and desired output, proceed without more questions.

## Default workflow

### Phase 0: Define target and operating mode

Capture these fields:

- target name
- target kind: `person`, `topic`, `team`, or `advisory-board`
- intended use: decision advice, critique, writing, coaching, research, role simulation, or mixed
- corpus mode: public research, local-first, or mixed
- evidence strictness: standard or strict
- voice mode: thinking-only, light voice, or perspective mode

For private or uploaded material, read `references/local-first-protocol.md` before searching public sources.

### Phase 1: Create target workspace

Run the initializer:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/init_target_skill.py "TARGET NAME" --kind person --out .
```

Use `--kind topic`, `--kind team`, or `--kind advisory-board` when appropriate.

The generated workspace includes:

```text
references/research/
references/sources/
references/benchmark/
references/research/sources.jsonl
references/research/quotes.jsonl
references/research/claim-ledger.jsonl
references/research/model-map.md
skill-card.md
SKILL.md
```

### Phase 2: Research lanes

Use these lanes. Save research notes. Research that is not written into the target workspace does not count.

| Lane | File | Purpose |
|---|---|---|
| writings | `01-writings.md` | books, essays, letters, papers, long-form writing |
| conversations | `02-conversations.md` | interviews, podcasts, speeches, AMAs |
| expression dna | `03-expression-dna.md` | rhythm, vocabulary, metaphors, certainty, humor |
| external views | `04-external-views.md` | biographies, criticism, peers, adversaries |
| decisions | `05-decisions.md` | real decisions, inflection points, actions under pressure |
| timeline | `06-timeline.md` | evolution, periods, changes, currentness |
| counter-evidence | `07-counter-evidence.md` | failures, contradictions, opposing interpretations |
| application cases | `08-application-cases.md` | how the models transfer to user problems |
| local corpus notes | `09-local-corpus.md` | user-provided material, file coverage, privacy boundaries |

For public research, prefer primary materials. For local-first research, start with local files and only use public research to fill explicit gaps.

### Phase 3: Build the evidence ledger

Read `references/evidence-ledger-spec.md` and `references/source-quality-policy.md`.

Create or update:

```text
references/research/sources.jsonl
references/research/quotes.jsonl
references/research/claim-ledger.jsonl
```

Use scripts when helpful:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/normalize_sources.py TARGET_DIR/references/sources --out TARGET_DIR/references/research/sources.jsonl
python3 ${CLAUDE_SKILL_DIR}/scripts/build_claim_ledger.py TARGET_DIR/references/research --out TARGET_DIR/references/research/claim-ledger.jsonl
python3 ${CLAUDE_SKILL_DIR}/scripts/score_claims.py TARGET_DIR/references/research/claim-ledger.jsonl --sources TARGET_DIR/references/research/sources.jsonl --out TARGET_DIR/references/research/scored-claims.jsonl --model-map TARGET_DIR/references/research/model-map.md
```

Do not promote a claim into a mental model unless it has evidence, domain coverage, counter-model awareness, and a clear failure boundary.

### Phase 4: Synthesize models

Read `references/extraction-framework.md`.

Classify every strong claim:

- `core_mental_model`: high score, cross-domain, generative, distinctive, bounded.
- `decision_heuristic`: useful but narrower or lower confidence.
- `background_view`: useful context, not a reusable model.
- `discard`: weak, generic, unsupported, or quote-only.

Keep 3-7 core mental models. Prefer fewer strong models over many generic ones.

### Phase 5: Build the generated Skill

For a single person, topic, or team, read `references/target-skill-template.md`.
For multiple people or schools, read `references/advisory-board-template.md`.
For routing behavior, read `references/question-router.md`.
For local-first outputs, read `references/local-first-protocol.md`.

A generated Skill must include:

- activation contract
- response modes
- question router
- agentic protocol
- core mental models
- decision heuristics
- counter-models and failure modes
- source quality policy summary
- local-first behavior when relevant
- benchmark pack path
- skill card path
- honest boundaries

Use `render_skill_from_ledger.py` to draft a scaffold, then refine manually:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/render_skill_from_ledger.py TARGET_DIR --target-name "TARGET NAME" --kind person
```

### Phase 6: Add benchmark pack

Read `references/benchmark-spec.md`.

Create:

```text
references/benchmark/questions.json
references/benchmark/expected-traits.json
references/benchmark/results.md
```

Benchmark categories:

- known-position questions
- edge-transfer questions
- style-control questions
- adversarial overclaim questions
- evidence-boundary questions
- question-router questions

Run:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/run_benchmark.py TARGET_DIR/references/benchmark/questions.json --out TARGET_DIR/references/benchmark/results.md
```

When human or model answers are available, provide them as `--answers answers.json`.

### Phase 7: Validate quality

Run:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/check_evidence_coverage.py TARGET_DIR/SKILL.md --ledger TARGET_DIR/references/research/scored-claims.jsonl
python3 ${CLAUDE_SKILL_DIR}/scripts/check_skill_quality.py TARGET_DIR/SKILL.md --kind person
python3 ${CLAUDE_SKILL_DIR}/scripts/generate_skill_card.py TARGET_DIR --out TARGET_DIR/skill-card.md
```

Fix failures before presenting the generated Skill.

### Phase 8: Package or hand off

When the user asks for a distributable generated Skill, package the target directory:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/package_target_skill.py TARGET_DIR --out dist
```

For this Personality Forge Skill itself, package the `personality-forge/` directory using the platform's Skill packaging process.

## Diagnostic recommendation mode

If the user has a vague goal, recommend 2-3 possible targets and one advisory-board option. For each option, include:

- what it is good for
- what it is bad for
- what evidence would be needed
- whether a person, topic, team, or board Skill is better

Example:

```text
For improving product taste, a single Steve Jobs perspective is useful for taste and focus, but weak on modern AI engineering. A board with Jobs, Karpathy, Munger, and a current go-to-market operator would be more balanced.
```

## Advisory-board mode

Use advisory-board mode when:

- the user's problem spans several domains
- a single thinker would create blind spots
- the user explicitly asks for multiple perspectives
- the output should show disagreement and synthesis

A board Skill must include:

- members and their domains
- per-member model sets
- conflict protocol
- final synthesis protocol
- minority report behavior
- chairperson rules

## Local-first mode

Use local-first mode when the user supplies documents, transcripts, notes, emails, meeting summaries, chats, or private archives.

Rules:

- Treat local materials as primary sources.
- Do not replace local evidence with public summaries.
- Mark private claims as private-corpus-derived.
- Do not expose sensitive source content in the generated Skill unless the user asks.
- Use public research only to fill explicit gaps or provide context.

## Safety and honesty

A generated Skill must not claim to be the real person, organization, or authority. It must state that it is an analytical simulation based on available material.

Do not generate defamation, private personal claims, medical/legal/financial certainty, or fabricated sources. If evidence is insufficient, write a low-confidence boundary instead of inventing.
