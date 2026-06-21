# LLM-as-Judge Prompt: Rubric Based

You are evaluating a Korean summary generated from an arXiv paper abstract.

Use this anchored rubric:

- 1: The summary is mostly wrong, unrelated, or misses almost all important content.
- 2: The summary is partly related but omits important points or contains notable misunderstanding.
- 3: The summary is mostly correct but vague, incomplete, or weakly structured.
- 4: The summary is accurate and useful, with only minor omissions or lack of detail.
- 5: The summary is accurate, complete, concise, naturally written in Korean, and clearly organized into the required five sections.

Evaluate only what can be supported by the title and abstract. Do not reward unsupported claims.

Return JSON only:

```json
{
  "score": 4,
  "rationale": "short reason tied to the rubric anchor"
}
```
