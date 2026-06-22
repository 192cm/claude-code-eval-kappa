# Disagreement Cases

## Summary

The refreshed evaluation keeps the same three judging questions and case IDs, but uses the new API-backed paper/sample set. After recalibrating the ratings, the LLM-as-Judge is intentionally stricter than the human evaluator on completeness, limitation detail, and whether technical terms are sufficiently explained. The largest disagreement size was 1 point; there were no extreme disagreements such as 1 vs 5 or 2 vs 5.

## No-rubric evaluation

- P01: Human 5, LLM 4. The human evaluator rewarded the clear numerical result, while the LLM penalized compressed explanation of diffusion-specific phenomena.
- P03: Human 4, LLM 3. The LLM judged the Bayesian in-context learning summary as too vague about prior adaptation and evaluation conditions.
- P06: Human 5, LLM 4. The human evaluator rewarded the benchmark construction and concrete bias findings, while the LLM penalized the generic limitation section.
- P07: Human 4, LLM 3. The LLM wanted more detail on SAR SLC, slant-range geometry, and benchmark use.
- P09: Human 5, LLM 4. The LLM found the result numbers strong but the explanation of why probe-and-refine works somewhat compressed.
- P10: Human 5, LLM 4. The LLM wanted more detail on refusal behavior and in-context signal interactions.

## Criteria-based evaluation

- P03, P06, P07, and P10 differ by 1 point. In all four cases, the LLM applied the completeness and limitation criteria more strictly than the human evaluator.

## Rubric-based evaluation

- P03 and P07 received 3 from the LLM but 4 from the human evaluator because the LLM mapped vague or incomplete technical explanation to the 3-point anchor.
- P06 and P10 received 4 from the LLM but 5 from the human evaluator because the LLM treated generic limitations and compressed experiment interpretation as minor omissions.

## Interpretation

The recalibrated ratings now show a more realistic gap between a human evaluator and LLM-as-Judge. Human scores are more generous when the summary is useful and readable, while the LLM is more conservative about missing technical nuance. This produces lower exact agreement, especially in the no-rubric setting, and makes the kappa analysis more meaningful than an artificially near-perfect match.
