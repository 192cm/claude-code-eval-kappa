# Disagreement Cases

## Summary

The largest disagreement size was 1 point. There were no extreme disagreements such as 1 vs 5 or 2 vs 5.

## No-rubric evaluation

- P01: Human 5, LLM 4. The human evaluator rewarded clear structure more strongly, while the LLM penalized abstract result evidence.
- P03: Human 4, LLM 5. The LLM gave more credit to the concise QLoRA method explanation.
- P06: Human 3, LLM 4. The LLM accepted the ReAct summary as good, while the human wanted more task-level examples.
- P09: Human 3, LLM 2. Both considered it weak, but the LLM penalized lack of detail more strictly.

## Criteria-based evaluation

- P05: Human 5, LLM 4. The LLM reduced the score because experimental result details were limited. This is a reasonable difference because the criteria explicitly include completeness.

## Rubric-based evaluation

- P02: Human 5, LLM 4. The LLM judged that result details were not enough for the 5-point anchor.
- P06: Human 4, LLM 3. The LLM applied the "vague or incomplete" anchor more strictly.
- P09: Human 3, LLM 2. The model introduction summary was correct but too shallow, so the LLM lowered it to a 2.

## Interpretation

The no-rubric setting produced the lowest unweighted kappa because the meaning of each score was ambiguous. Criteria and rubric prompts reduced ambiguity and produced higher agreement. Quadratic weighted kappa was higher in all settings because disagreements were adjacent one-point differences, not large ordinal conflicts.
