# arxiv-tracker Reference

Repository: https://github.com/192cm/arxiv-tracker

Local reference clone: `target_project/arxiv-tracker`

## Why this project is suitable for the assignment

`arxiv-tracker` was built with Claude Code and has a repeatable generated output: Korean summaries of arXiv paper abstracts. Each output can be evaluated independently by a human and by an LLM-as-Judge, making it suitable for inter-rater agreement analysis.

## Evaluated output

The evaluated output is the summary produced by `src/summarizer.py`.

The summarizer prompt asks the model to produce five sections:

1. 핵심 기여
2. 방법론
3. 결과
4. 한계
5. 키워드

## Notes

The runtime model in the original project is Gemini, while Claude Code was the development tool used to build the project. This assignment evaluates the output quality of the project built with Claude Code, not the Claude Code API itself.
