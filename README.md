# AI engineering

A technical knowledge base organized by role and increasing engineering complexity. Independent labs demonstrate design decisions, implementations and trade-offs; they are not production systems or claims of professional seniority.

[Portfolio](https://raulbarreiroz.github.io/portfolio-design-lab/) · [Engineering standard](docs/ENGINEERING_STANDARD.md)

## Explore the labs

| Level | Project | Setup |
| --- | --- | --- |
| [junior](https://github.com/raulbarreiroz/ai-engineer-roles/tree/junior) | Sentiment API — local classifier/API example | [Run instructions](https://github.com/raulbarreiroz/ai-engineer-roles/blob/junior/SETUP.md) |
| [semi-senior](https://github.com/raulbarreiroz/ai-engineer-roles/tree/semi-senior) | Legal retrieval — chunking, embeddings and local index with fallback | [Run instructions](https://github.com/raulbarreiroz/ai-engineer-roles/blob/semi-senior/SETUP.md) |
| [senior](https://github.com/raulbarreiroz/ai-engineer-roles/tree/senior) | Agent code generation — planner/executor/critic with optional LLM endpoint | [Run instructions](https://github.com/raulbarreiroz/ai-engineer-roles/blob/senior/SETUP.md) |

## Portable reference implementation

Deterministic source-grounding evaluation for structured model responses.

Run from the repository root:

```sh
python3 -m unittest discover -s lab -p "test_*.py"
```

- [Implementation](lab/grounding.py)
- [Tests](lab/test_grounding.py)

Checks source provenance and literal spans only; does not prove the claim is entailed by evidence, assess relevance, or replace human review. Synthetic policy text.

## Engineering considerations

- **junior:** No benchmark or externally validated model quality.
- **semi-senior:** Fallback returns retrieved text, not a validated generated legal answer; no relevance or faithfulness benchmark.
- **senior:** Critic string blacklist is not a sandbox. Do not run untrusted generated code; model serving is optional documentation.

[Engineering review and next improvements](docs/ENGINEERING_REVIEW.md).
