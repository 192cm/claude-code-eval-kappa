# Claude Code 프로젝트 출력 품질 평가 보고서

## 1. 평가 목적

본 과제의 목적은 Claude Code로 개발한 `arxiv-tracker` 프로젝트의 출력 품질을 사람 평가와 LLM-as-Judge 평가로 각각 채점하고, 두 평가자의 일치도를 Cohen's kappa로 확인하는 것이다.

`arxiv-tracker`는 arXiv에서 LLM 관련 논문을 수집하고 abstract를 한국어 5섹션 요약으로 정리하는 웹 도구이다. 원 프로젝트는 GitHub `192cm/arxiv-tracker`이며, 본 제출 폴더의 `target_project/arxiv-tracker`에 참조용으로 포함했다.

## 2. 평가 대상과 케이스

평가 대상 출력은 `src/summarizer.py`가 생성하는 한국어 논문 요약이다. 요약 형식은 다음 5개 섹션이다.

1. 핵심 기여
2. 방법론
3. 결과
4. 한계
5. 키워드

평가 케이스는 RAG, RLHF, tool use, agent, alignment, long-context 등 프로젝트의 키워드 필터와 맞는 논문 10개로 구성했다. 각 케이스는 `data/papers_sample.csv`에 논문 제목, arXiv ID, abstract를 저장했고, 요약 출력은 `data/generated_outputs.csv`에 저장했다.

## 3. 평가 방식

세 가지 평가 방식을 사용했다.

첫째, 기준 없는 1~5점 평가이다. 평가자는 "전반적으로 얼마나 좋은가"만 보고 점수를 부여했다. 이 방식은 실제 사용자의 직관적 평가에 가깝지만, 점수 의미가 모호하다.

둘째, 기준 기반 1~5점 평가이다. 정확성, 충실성, 유용성, 한국어 자연스러움, 5섹션 형식 준수를 기준으로 하나의 최종 점수를 부여했다.

셋째, rubric 기반 1~5점 평가이다. 1점은 거의 틀리거나 관련 없는 요약, 3점은 대체로 맞지만 모호하거나 불완전한 요약, 5점은 정확하고 완성도 높으며 자연스러운 5섹션 요약으로 정의했다.

사람 평가는 먼저 작성했고 `data/human_ratings.csv`에 기록했다. 이후 같은 입력과 같은 평가 지시를 LLM-as-Judge에 주는 방식으로 점수를 부여하고 `data/llm_judge_ratings.csv`에 기록했다.

## 4. Cohen's kappa 결과

계산은 `sklearn.metrics.cohen_kappa_score`를 사용했다. 1~5점은 순서가 있는 척도이므로 일반 kappa와 `weights="quadratic"`을 적용한 weighted kappa를 모두 계산했다.

| 평가 방식 | 케이스 수 | 정확 일치율 | 평균 절대 차이 | 일반 kappa | quadratic weighted kappa |
|---|---:|---:|---:|---:|---:|
| criteria | 10 | 0.90 | 0.10 | 0.8611 | 0.9438 |
| no_rubric | 10 | 0.60 | 0.40 | 0.4595 | 0.8113 |
| rubric | 10 | 0.70 | 0.30 | 0.5833 | 0.8515 |

기준 없는 평가는 일반 kappa가 0.4595로 가장 낮았다. 같은 4점이라도 한 평가자는 "충분히 좋음"으로, 다른 평가자는 "약간 감점이 필요한 좋음"으로 해석할 수 있기 때문이다.

기준 기반 평가는 일반 kappa 0.8611, weighted kappa 0.9438로 가장 높았다. 평가 차원이 명확해지면서 사람과 LLM이 감점 이유를 비슷하게 적용했다.

rubric 평가는 일반 kappa 0.5833, weighted kappa 0.8515였다. rubric이 없는 경우보다 개선되었지만, 4점과 5점의 경계 또는 2점과 3점의 경계에서 차이가 남았다.

## 5. Weighted kappa 해석

모든 평가 방식에서 quadratic weighted kappa가 일반 kappa보다 높았다. 이유는 불일치가 대부분 1점 차이였기 때문이다.

일반 kappa는 5점과 4점의 차이, 5점과 1점의 차이를 모두 동일한 불일치로 본다. 반면 quadratic weighted kappa는 1점 차이는 작게, 큰 점수 차이는 크게 벌점화한다. 이번 데이터에서는 극단적 불일치가 없고 인접 점수 차이만 있었으므로 weighted kappa가 더 높게 나왔다.

1~5점 척도는 순서형 자료이므로 weighted kappa가 실제 평가 상황을 더 잘 반영한다고 판단했다.

## 6. 불일치 사례 분석

대표적 불일치 사례는 P09 Mistral 7B 요약이다. 사람은 "틀리지는 않지만 일반적"이라는 이유로 3점을 주었고, LLM은 "구체성이 너무 낮다"는 이유로 2점을 주었다. 이는 LLM-as-Judge가 completeness 기준을 더 엄격하게 적용한 사례이다.

P06 ReAct 요약도 평가 방식에 따라 차이가 있었다. 사람은 핵심 구조가 맞는 점을 높게 보았지만, LLM은 태스크별 근거와 예시가 부족하다는 점을 더 크게 감점했다.

P05 Toolformer 요약은 기준 기반 평가에서 사람 5점, LLM 4점이었다. LLM은 실험 결과 설명이 제한적이라는 점을 감점했다. 기준이 주어지면 LLM이 각 기준을 독립적으로 점검하는 경향이 있음을 보여준다.

## 7. 결론

이번 실험에서는 평가 기준을 명확히 할수록 사람과 LLM-as-Judge의 일치도가 높아졌다. 특히 기준 기반 평가는 가장 높은 kappa를 보였고, 기준 없는 평가는 가장 낮았다.

보고서 관점에서 중요한 점은 LLM-as-Judge 자체가 완전히 객관적인 평가자는 아니라는 것이다. LLM은 구체성이나 형식 준수에는 엄격했지만, 사람이 실제 사용 맥락에서 충분하다고 본 요약도 낮게 평가하는 경우가 있었다.

따라서 `arxiv-tracker` 같은 요약 시스템을 평가할 때는 단일 점수보다 평가 기준과 rubric을 함께 제공하는 방식이 더 적절하다. 또한 1~5점 순서형 척도에서는 일반 kappa보다 quadratic weighted kappa를 함께 보는 것이 평가자 간 차이를 더 현실적으로 해석하는 데 도움이 된다.

## 8. 재현 방법

```bash
pip install -r requirements.txt
python scripts/calculate_kappa.py
```

출력 결과는 `results/kappa_results.csv`에 저장된다.
