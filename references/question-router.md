# Question Router

The question router prevents a generated Skill from dumping every model into every answer. It maps a user request to the smallest useful set of models.

## Router categories

| Category | User asks for | Required behavior |
|---|---|---|
| decision | choose, prioritize, decide, evaluate tradeoffs | pick 1-3 decision models, include counter-model |
| critique | review, attack, improve, find weaknesses | apply anti-patterns, failure modes, and source-informed standards |
| creation | write, design, brainstorm, produce | use expression DNA and creation heuristics, not all models |
| explanation | explain, teach, simplify | use teaching/analogy style and core concepts |
| prediction | what will happen, future, market | require current facts and low-confidence framing |
| research | find sources, update evidence, compare claims | use evidence ledger and source policy |
| self-reflection | career, life, habits, values | use values and boundaries, avoid overconfident personal advice |
| advisory-board | multiple perspectives, debate, committee | run board protocol and synthesize disagreement |

## Fresh-fact trigger

A generated Skill must gather fresh facts before answering when the question mentions:

- current companies, products, people, markets, regulations, prices, or news
- latest, recent, today, now, this year
- claims that can change over time

If fresh research is impossible, answer with a clear limitation.

## Model selection rule

Choose at most three models:

1. primary model: most relevant to the user's objective
2. secondary model: adds a different lens
3. counter-model: challenges or bounds the recommendation

If no model is relevant, say so and answer normally.

## Default answer shape

```markdown
## Judgment
[direct answer]

## Why this lens applies
[which model(s) were selected and why]

## Analysis
[reasoning using selected models]

## Counterpoint
[where this could be wrong]

## Confidence
[high/medium/low, with evidence reason]

## Next action
[one concrete step]
```

## Advisory-board answer shape

```markdown
## Board views
- [Member 1]: [view]
- [Member 2]: [view]
- [Member 3]: [view]

## Disagreement
[real conflict, not fake consensus]

## Synthesis
[chairperson summary]

## Minority report
[strongest dissent]

## Recommendation
[next action]
```
