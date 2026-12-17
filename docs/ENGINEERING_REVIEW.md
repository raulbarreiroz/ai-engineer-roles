# Engineering review — baseline

Static inventory of the default branch and the three level branches on 2026-12-17. The baseline default branch contained only README.md; the existing labs remain intact. This is a preliminary engineering assessment, not a security certification or execution result.

| Branch | Tracked files | Implementation evidence | Gap |
| --- | ---: | --- | --- |
| junior | 7 | Sentiment API — local classifier/API example | No benchmark or externally validated model quality. |
| semi-senior | 12 | Legal retrieval — chunking, embeddings and local index with fallback | Fallback returns retrieved text, not a validated generated legal answer; no relevance or faithfulness benchmark. |
| senior | 17 | Agent code generation — planner/executor/critic with optional LLM endpoint | Critic string blacklist is not a sandbox. Do not run untrusted generated code; model serving is optional documentation. |

## Baseline rubric (provisional, not a candidate score)

| Criterion | Earned | Maximum |
| --- | ---: | ---: |
| Technical accuracy | 14 | 25 |
| Depth and complexity | 13 | 20 |
| Runnable implementations (static evidence only) | 10 | 20 |
| Code quality | 5 | 10 |
| Documentation | 7 | 10 |
| Automated checks present | 0 | 10 |
| Presentation | 2 | 5 |
| Total | 51 | 100 |

Credit is limited to repository artifacts; no integration, external service, scale or deployment execution was verified. Zero automated-check credit means no meaningful executable test suite found in the baseline branch inventory. Scores are a subjective prioritization aid, not measured proficiency.

## Proposed iteration

Build a labeled retrieval/evaluation fixture, validate source citations and isolate execution behind an audited sandbox.

Acceptance: documented fixtures, deterministic positive and negative assertions, failure semantics, explicit environmental limitations, and independently inspectable test results. The new portable lab is an initial bounded improvement; earlier branches still require individual integration and security validation.
