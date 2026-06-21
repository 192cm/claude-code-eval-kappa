# LLM-as-Judge Prompt: Criteria Based

You are evaluating a Korean summary generated from an arXiv paper abstract.

Score the output from 1 to 5 using these criteria:

1. Accuracy: The summary must not contradict the abstract.
2. Completeness: The main contribution, method, result, limitation, and keywords should be covered.
3. Helpfulness: A reader should understand quickly why the paper matters.
4. Korean fluency: The Korean should be natural and readable.
5. Format adherence: The summary should follow the five-section format.

Use the criteria together and return one final integer score from 1 to 5.

Return JSON only:

```json
{
  "score": 4,
  "rationale": "short reason mentioning the main criteria"
}
```
