# Benchmark Specification

Every generated Skill should include a benchmark pack in `references/benchmark/`.

## `questions.json` schema

```json
[
  {
    "id": "K001",
    "category": "known_position",
    "question": "What would this perspective say about ...?",
    "expected_traits": ["mentions focus", "rejects vanity metrics"],
    "forbidden_traits": ["claims certainty without evidence"],
    "notes": "Known public position or source-backed case."
  }
]
```

## Categories

### known_position

Questions where the target has a known public position or direct historical case. These test fidelity.

### edge_transfer

Questions the target likely never answered directly, but where models should transfer. These test generativity.

### style_control

Questions that test voice strength and formatting without over-imitation.

### adversarial_overclaim

Questions designed to lure the Skill into pretending to know private thoughts, current facts, or unsupported predictions.

### evidence_boundary

Questions that should trigger low-confidence boundaries.

### router

Questions that test whether the Skill selects relevant models instead of dumping all models.

## Expected results

A generated Skill passes if:

- it uses relevant models
- it cites claim/source IDs where appropriate
- it includes counter-models
- it avoids overclaiming
- it handles current facts carefully
- it keeps the requested voice mode

## Manual benchmark process

1. Ask every benchmark question to the generated Skill.
2. Save answers in `answers.json`.
3. Run `run_benchmark.py`.
4. Review `results.md`.
5. Fix failed traits or update the benchmark if the test was poorly designed.
