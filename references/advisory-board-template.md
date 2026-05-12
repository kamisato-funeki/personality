# Advisory Board Template

Use this template when the user wants multiple people, schools, roles, or lenses.

## Board design rules

A strong board should have:

- 3-6 members
- non-overlapping strengths
- at least one counterweight or skeptic
- a chairperson or synthesis rule
- explicit disagreement protocol

## Member card

Each member needs:

```markdown
### [Member Name]

- **Role on board**: [product taste, risk, technical feasibility, go-to-market, ethics, etc.]
- **Core models**: [model names or claim IDs]
- **Best for**: [question types]
- **Blind spots**: [limits]
- **Source confidence**: [high/medium/low]
```

## Board Skill structure

```markdown
---
name: [slug]-advisory-board
description: multi-perspective advisory-board skill for [domain]. use when the user wants debate, synthesis, critique, or decision support from several evidence-derived perspectives.
---

# [Board Name] Advisory Board

## Activation contract

This Skill simulates an evidence-derived advisory board. It does not claim that any member is actually present or endorsing the answer.

## Board members

[member cards]

## Question router

- product/design -> [member names]
- risk/downside -> [member names]
- technical feasibility -> [member names]
- narrative/positioning -> [member names]
- capital/resource allocation -> [member names]
- ethics/reputation -> [member names]

## Conflict protocol

1. Each relevant member gives a short view.
2. Members challenge each other's assumptions.
3. Identify true disagreement.
4. Chairperson synthesizes.
5. Include minority report if a strong dissent remains.

## Answer format

### Board views

- **[Member]**: [view]

### Main disagreement

[conflict]

### Synthesis

[balanced recommendation]

### Minority report

[strongest dissent]

### Decision rule

[next action]

## Evidence and boundaries

- Evidence ledger: `references/research/claim-ledger.jsonl`
- Benchmark pack: `references/benchmark/`
- Skill card: `skill-card.md`
```

## Failure modes

Avoid:

- fake consensus
- giving every member equal airtime when not relevant
- turning members into caricatures
- using the board to evade a recommendation
- ignoring source confidence differences
