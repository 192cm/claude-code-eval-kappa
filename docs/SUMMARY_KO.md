# arxiv-tracker 평가 과제 정리본

## 1. 이번 과제의 핵심

이번 과제는 Claude Code API를 사용하는 과제가 아닙니다.

핵심은 **Claude Code로 개발했던 본인 프로젝트를 평가 대상으로 삼고**, 그 프로젝트가 만든 출력물을 다음 두 방식으로 평가하는 것입니다.

1. 사람이 직접 평가
2. LLM-as-Judge가 평가

그 다음 두 평가 결과가 얼마나 일치하는지 `Cohen's kappa`로 계산합니다.

## 2. 평가 대상 프로젝트

평가 대상은 GitHub의 `192cm/arxiv-tracker` 저장소입니다.

이 프로젝트는 LLM 관련 arXiv 논문을 수집하고, 논문 abstract를 한국어로 요약해서 웹 UI로 보여주는 도구입니다.

이 프로젝트가 과제 주제로 적절한 이유는 다음과 같습니다.

- Claude Code로 개발한 프로젝트라는 맥락이 있습니다.
- 논문 요약이라는 반복 가능한 출력물이 있습니다.
- 10개 이상의 세부 평가 케이스를 만들기 쉽습니다.
- 사람과 LLM이 같은 출력물을 1~5점으로 평가하기 좋습니다.
- Cohen's kappa로 평가자 간 일치도를 분석하기 자연스럽습니다.

## 3. 중요한 관점 정리

`arxiv-tracker` 내부에서 Gemini API를 사용해 요약을 생성하더라도 문제 없습니다.

이번 과제에서 중요한 것은 "Claude Code API를 썼는가"가 아니라, "Claude Code로 만든 프로젝트를 평가 대상으로 삼았는가"입니다.

따라서 보고서에서는 다음과 같이 설명하면 됩니다.

> 본 과제는 Claude Code로 개발한 `arxiv-tracker` 프로젝트의 주요 출력물인 논문 한국어 요약과 논문 관련도 평가를 대상으로, 사람 평가와 LLM-as-Judge 평가의 일치도를 Cohen's kappa로 분석한다.

## 4. 이 폴더에 필요한 파일

이 저장소는 원본 `arxiv-tracker` 프로젝트 전체를 다시 개발하는 폴더라기보다, 평가 과제 제출물을 정리하는 폴더로 쓰는 것이 좋습니다.

추천 구조는 다음과 같습니다.

```text
claude-code-eval-kappa/
|-- README.md
|-- docs/
|   |-- ROADMAP.md
|   |-- SUMMARY_KO.md
|   `-- summary_ko.html
|-- requirements.txt
|-- data/
|   |-- papers_sample.csv
|   |-- generated_outputs.csv
|   |-- human_ratings.csv
|   |-- llm_judge_ratings.csv
|   `-- final_evaluation_dataset.csv
|-- prompts/
|   |-- judge_no_rubric_prompt.md
|   |-- judge_criteria_prompt.md
|   `-- judge_rubric_prompt.md
|-- scripts/
|   |-- prepare_dataset.py
|   `-- calculate_kappa.py
|-- results/
|   |-- kappa_results.csv
|   `-- disagreement_cases.md
|-- report/
|   |-- report.md
|   `-- report.pdf
`-- target_project/
    `-- arxiv-tracker-reference.md
```

## 5. 꼭 필요한 최소 파일

시간이 부족하면 아래 정도만 있어도 과제의 핵심 요건을 충족할 수 있습니다.

```text
claude-code-eval-kappa/
|-- README.md
|-- docs/
|   |-- ROADMAP.md
|   |-- SUMMARY_KO.md
|   `-- summary_ko.html
|-- requirements.txt
|-- data/
|   |-- final_evaluation_dataset.csv
|   `-- kappa_results.csv
|-- prompts/
|   |-- judge_no_rubric_prompt.md
|   `-- judge_rubric_prompt.md
|-- scripts/
|   `-- calculate_kappa.py
`-- report/
    `-- report.md
```

## 6. 평가 케이스 설계

최소 2가지 평가 방식을 사용하는 것이 좋습니다.

### 평가 A: 논문 한국어 요약 품질

입력:

- 논문 제목
- 논문 abstract
- `arxiv-tracker`가 생성한 한국어 요약

평가 대상:

- 5개 섹션으로 구성된 한국어 요약
- 섹션: 핵심 기여, 방법론, 결과, 한계, 키워드

추천 케이스 수:

- 논문 10개

### 평가 B: 논문 읽기 가치 또는 관심 적합도

입력:

- 논문 제목
- 논문 abstract
- 매칭된 키워드
- 선택적으로 요약 결과

평가 대상:

- 이 논문이 LLM, RAG, agent, alignment 등 관심사와 얼마나 관련 있는지
- 읽을 가치가 있는지

추천 케이스 수:

- 논문 10개

## 7. 평가 방식

### 방식 1: 기준 없는 1~5점 평가

질문:

> 이 출력은 전반적으로 얼마나 좋은가?

점수:

- 1점: 매우 나쁨
- 2점: 부족함
- 3점: 보통
- 4점: 좋음
- 5점: 매우 좋음

이 방식은 평가 기준이 느슨할 때 사람과 LLM의 점수가 얼마나 달라지는지 보기 좋습니다.

### 방식 2: 기준 기반 1~5점 평가

추천 기준:

- 정확성: abstract와 내용이 맞는가
- 충실성: 중요한 내용을 빠뜨리지 않았는가
- 유용성: 사용자가 논문을 빠르게 이해하는 데 도움이 되는가
- 한국어 자연스러움: 번역투가 심하지 않은가
- 형식 준수: 정해진 섹션 형식을 지켰는가

### 방식 3: Rubric 기반 1~5점 평가

추천 rubric:

```text
1점: abstract와 다르거나 핵심 내용을 거의 놓침
2점: 일부 맞지만 중요한 누락이나 오해가 있음
3점: 대체로 맞지만 구체성, 명확성, 구조가 부족함
4점: 정확하고 유용하지만 약간의 누락이 있음
5점: 정확하고 완성도 높으며, 간결하고 자연스러운 한국어로 잘 정리됨
```

보고서에는 최소 2개 방식을 사용하면 좋습니다.

추천 조합:

- 기준 없는 1~5점 평가
- Rubric 기반 1~5점 평가

## 8. 실제 진행 순서

1. `arxiv-tracker`에서 평가할 논문 10~20개를 고릅니다.
2. 각 논문의 제목, abstract, arXiv ID를 `data/papers_sample.csv`에 저장합니다.
3. `arxiv-tracker`의 요약 결과를 `data/generated_outputs.csv`에 저장합니다.
4. 사람이 먼저 1~5점 평가를 하고 `data/human_ratings.csv`에 기록합니다.
5. 같은 입력과 같은 평가 기준을 LLM-as-Judge에게 주고 평가시킵니다.
6. LLM 평가 결과를 `data/llm_judge_ratings.csv`에 저장합니다.
7. 사람 점수와 LLM 점수를 합쳐 `data/final_evaluation_dataset.csv`를 만듭니다.
8. `scripts/calculate_kappa.py`로 Cohen's kappa를 계산합니다.
9. 결과를 `results/kappa_results.csv`에 저장합니다.
10. 불일치가 큰 사례를 `results/disagreement_cases.md`에 정리합니다.
11. 최종 보고서를 `report/report.md`에 작성합니다.

## 9. Kappa 계산에서 볼 것

`sklearn.metrics.cohen_kappa_score`를 사용합니다.

두 가지를 모두 계산하는 것이 좋습니다.

```python
cohen_kappa_score(human_scores, llm_scores)
cohen_kappa_score(human_scores, llm_scores, weights="quadratic")
```

해석:

- 일반 kappa는 모든 불일치를 비슷하게 취급합니다.
- quadratic weighted kappa는 4점과 5점처럼 가까운 차이는 작게 벌점화합니다.
- 1~5점 척도는 순서가 있는 점수이므로 `weights="quadratic"`이 더 자연스럽습니다.

보고서에서는 두 값을 비교해서 다음을 설명하면 좋습니다.

- 기준 없는 평가에서 일치도가 낮았는가?
- rubric을 제공했을 때 일치도가 높아졌는가?
- weighted kappa가 unweighted kappa보다 높게 나왔는가?
- 사람과 LLM이 다르게 본 사례는 무엇인가?

## 10. 보고서에 쓸 핵심 주장

보고서의 결론은 다음 방향으로 쓰면 좋습니다.

`arxiv-tracker`는 Claude Code로 개발한 프로젝트이며, 논문 요약과 논문 관련도 평가라는 반복 가능한 출력물을 생성하기 때문에 이번 평가 과제에 적합합니다.

사람과 LLM-as-Judge의 평가는 완전히 같지는 않지만, 명확한 rubric을 제공하면 평가 일치도가 높아질 가능성이 있습니다.

또한 1~5점 척도에서는 단순 kappa보다 quadratic weighted kappa가 더 적절합니다. 왜냐하면 1점 차이와 4점 차이를 같은 수준의 불일치로 보는 것은 부자연스럽기 때문입니다.

## 11. 최종 제출물 체크리스트

- [ ] 원본 프로젝트 설명 작성
- [ ] 평가할 논문 10~20개 선정
- [ ] 생성된 요약 결과 저장
- [ ] 사람 평가 점수 작성
- [ ] LLM-as-Judge 평가 점수 작성
- [ ] Cohen's kappa 계산
- [ ] unweighted와 quadratic weighted 결과 비교
- [ ] 불일치 사례 분석
- [ ] 최종 보고서 작성
- [ ] 프로젝트 폴더와 보고서 함께 제출
