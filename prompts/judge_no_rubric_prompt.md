# LLM-as-Judge Prompt: No Rubric

You are evaluating the quality of a Korean summary generated for an arXiv paper.

Input:
- Paper title
- Paper abstract
- Generated Korean summary

Task:
Give one overall score from 1 to 5.

Scale:
- 1 = very poor
- 2 = poor
- 3 = acceptable
- 4 = good
- 5 = excellent

Do not use any detailed rubric. Judge the output as a normal reader would.

Return JSON only:

```json
{
  "score": 4,
  "rationale": "short reason"
}
```
