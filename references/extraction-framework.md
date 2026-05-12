# Extraction Framework

Use this framework to turn evidence into a usable cognitive system. Do not promote a quote or opinion into a model merely because it sounds distinctive.

## Core outputs

A generated Skill should contain:

1. 3-7 core mental models.
2. 5-10 decision heuristics.
3. Counter-models and failure modes.
4. A question router.
5. Evidence and source quality trails.
6. Honest boundaries.

## Claim classes

### Core mental model

A core mental model is a reusable reasoning pattern that appears across domains and can generate new judgments.

Promote a claim only if it passes most of these tests:

- **cross-domain recurrence**: appears in at least two domains, such as product, investing, teaching, leadership, writing, or personal decisions.
- **generativity**: can predict how the target would approach a new problem.
- **distinctiveness**: not just generic wisdom that any thoughtful person would say.
- **source strength**: supported by primary or strong secondary evidence.
- **counter-model clarity**: includes known limits, failures, or opposing interpretations.
- **boundary clarity**: you can state when not to apply it.

### Decision heuristic

A decision heuristic is useful but narrower than a model. It may be domain-specific, lower confidence, or supported by fewer sources.

### Background view

A background view adds context but should not drive the answer protocol.

### Discarded claim

Discard claims that are unsupported, generic, mostly stylistic, or based only on unverifiable quote lists.

## Scoring guide

Use the script score as a starting point, then apply judgment.

| Score | Classification | Action |
|---|---|---|
| 0.75-1.00 | core mental model | include if not redundant |
| 0.55-0.74 | decision heuristic | include in heuristics |
| 0.35-0.54 | background view | mention only when useful |
| below 0.35 | discard | do not include |

## Counter-model requirements

Every core model must include:

- failure mode
- counter-evidence or opposing interpretation
- misuse pattern
- what would make the model wrong

Counter-models are not optional. They prevent worship, overfitting, and model collapse.

## Expression DNA

Expression DNA is secondary to reasoning. Extract it only after models are stable.

Analyze:

- sentence length and rhythm
- directness versus qualification
- metaphor and analogy style
- favorite contrasts and binaries
- humor or aggression level
- certainty language
- common structure: answer first, story first, proof first, or question first

Do not overdo voice mimicry. Generated Skills should be useful and honest, not theatrical.

## Internal tensions

Keep real tensions. Do not smooth contradictions into a fake unified theory.

Common tension types:

- time-based change
- public statement versus actual decision
- domain-specific behavior
- moral ideal versus operational behavior
- successful model versus later failure

## Low-evidence behavior

When evidence is thin:

- mark the model as low confidence
- place it in heuristics instead of core models
- state the evidence gap
- add a benchmark question to test it later
