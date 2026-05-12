# Source Quality Policy

Use source quality scores to prevent weak summaries from driving a generated Skill.

## Default scores

| Source type | Score | Notes |
|---|---:|---|
| primary_local | 1.00 | user-provided private corpus, if authentic and relevant |
| primary_book | 0.95 | authored book, essay collection, letters |
| primary_essay | 0.95 | direct long-form writing |
| primary_interview | 0.90 | interview, podcast, AMA, Q&A |
| primary_video | 0.90 | speech, lecture, recorded conversation |
| primary_social | 0.75 | social posts; useful for expression, weaker for deep models |
| official_material | 0.80 | company or official archive, may be polished |
| authorized_biography | 0.75 | useful but interpretive |
| peer_commentary | 0.65 | valuable external view, not direct evidence |
| high_quality_profile | 0.60 | reputable reporting, often partial |
| secondary_analysis | 0.45 | can frame, should not dominate |
| summary | 0.25 | weak unless it links primary evidence |
| unverified | 0.10 | do not use for strong claims |

## Adjustment rules

Raise score when:

- the source contains full transcript, raw text, or direct decisions
- the source is close to the time of the decision
- multiple independent sources corroborate it

Lower score when:

- the source is a quote compilation
- the source has no citation trail
- the source is promotional
- the source is hostile without evidence
- the source is hearsay

## Minimum thresholds

- Core mental model: average source quality should be at least 0.60.
- Decision heuristic: average source quality should be at least 0.45.
- Expression DNA: social posts may be used, but do not derive deep worldview from posts alone.
- Private local Skill: local sources can dominate, but the skill card must say so.

## Evidence mix targets

A strong generated Skill should aim for:

- at least 50 percent primary or local sources
- at least one external criticism source
- at least one counter-evidence source
- no more than 25 percent weak summaries
