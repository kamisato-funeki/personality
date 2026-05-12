# Personality Forge

Personality Forge is a Skill for building auditable persona, topic, team, and advisory-board Skills. It turns public research or local private materials into a reusable cognitive operating system with evidence, counter-models, quality gates, and benchmark tests.

## What it creates

Personality Forge can create:

- person perspective Skills
- topic framework Skills
- team operating system Skills
- multi-person advisory-board Skills
- local-first private Skills based on user-provided materials

## Included innovations

This final version includes the requested innovation set:

1. Evidence Ledger
2. Counter-models and failure modes
3. Advisory-board multi-perspective mode
4. Benchmark pack
5. Source quality scores
6. Question router
7. Local-first private corpus mode
8. Skill Card

The excluded innovation, drift detection, is intentionally not included as a standalone feature. Existing Skills can still be updated by adding evidence and rerunning validation, but this package does not produce a dedicated drift report.

## Basic generated-Skill workflow

```bash
python3 scripts/init_target_skill.py "charlie munger" --kind person --out ./generated
python3 scripts/score_claims.py generated/charlie-munger-perspective/references/research/claim-ledger.jsonl --sources generated/charlie-munger-perspective/references/research/sources.jsonl --out generated/charlie-munger-perspective/references/research/scored-claims.jsonl
python3 scripts/render_skill_from_ledger.py generated/charlie-munger-perspective --target-name "Charlie Munger" --kind person
python3 scripts/check_skill_quality.py generated/charlie-munger-perspective/SKILL.md --kind person
python3 scripts/generate_skill_card.py generated/charlie-munger-perspective
```

## Directory map

```text
personality-forge/
├── SKILL.md
├── README.md
├── agents/openai.yaml
├── references/
│   ├── benchmark-spec.md
│   ├── evidence-ledger-spec.md
│   ├── extraction-framework.md
│   ├── local-first-protocol.md
│   ├── question-router.md
│   ├── skill-card-template.md
│   ├── source-quality-policy.md
│   ├── target-skill-template.md
│   └── advisory-board-template.md
└── scripts/
    ├── build_claim_ledger.py
    ├── check_evidence_coverage.py
    ├── check_skill_quality.py
    ├── generate_skill_card.py
    ├── init_target_skill.py
    ├── normalize_sources.py
    ├── package_target_skill.py
    ├── render_skill_from_ledger.py
    ├── run_benchmark.py
    └── score_claims.py
```

## Design principle

Do not build a character imitation. Build a testable thinking system:

- every model has evidence
- every model has counter-evidence
- every model has a failure mode
- every important source has a quality score
- every generated Skill has tests
- every generated Skill has a skill card
