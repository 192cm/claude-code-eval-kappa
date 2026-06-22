<div align="center">

# 📊 claude-code-eval-kappa

**LLM 요약 평가 리포지토리** — arXiv 논문 요약 결과를 사람 평가와 LLM-as-Judge 평가로 비교하고 Cohen's kappa로 일치도를 계산합니다.

<br>

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/) [![pandas](https://img.shields.io/badge/pandas-2.0%2B-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/) [![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/) [![Claude Code](https://img.shields.io/badge/Claude%20Code-project-D97706?style=flat-square)](https://www.anthropic.com/claude-code)

<br>

[기능](#기능) · [빠른-시작](#빠른-시작) · [사용법](#사용법) · [아키텍처](#아키텍처) · [평가-결과](#평가-결과) · [의존성](#의존성) · [라이선스](#라이선스)

</div>

---

## ✨ 기능

- **Human vs LLM-as-Judge 비교** — 동일한 arXiv 요약 출력에 대해 사람 점수와 LLM judge 점수를 나란히 기록합니다.
- **세 가지 평가 조건** — 기준 없는 평가, criteria 기반 평가, rubric 기반 평가를 분리해 평가 설계의 영향을 확인합니다.
- **Cohen's kappa 계산** — 일반 kappa와 quadratic weighted kappa를 함께 계산해 평가자 간 일치도를 해석합니다.
- **불일치 사례 분석** — P03, P06, P07, P10처럼 점수가 갈린 케이스를 따로 정리합니다.
- **보고서 산출물 포함** — 최종 분석은 `report/report.md`에, 계산 결과는 `results/kappa_results.csv`에 저장합니다.

---

## 🚀 빠른 시작

### Environment setup

```bash
git clone https://github.com/192cm/claude-code-eval-kappa.git
cd claude-code-eval-kappa
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

### Credentials / config

```bash
python --version
ls data prompts scripts results report
```

평가 재현에는 별도 API 키가 필요하지 않습니다. arXiv 논문 샘플, 생성 요약, 사람 평가, LLM-as-Judge 평가 결과가 `data/`에 포함되어 있습니다.

### Run

```bash
python scripts/calculate_kappa.py
```

---

## 📖 사용법

### CLI

```bash
python scripts/calculate_kappa.py
```

> 실행 결과는 터미널에 표로 출력되고 `results/kappa_results.csv`에도 다시 저장됩니다.

### Report

| 파일 | 설명 |
|------|------|
| `report/report.md` | 최종 보고서 본문 |
| `results/kappa_results.csv` | 평가 방식별 kappa 계산 결과 |
| `results/disagreement_cases.md` | 사람 평가와 LLM 평가가 달랐던 사례 분석 |

### Data files

| 파일 | 설명 |
|------|------|
| `data/papers_sample.csv` | 평가 대상 arXiv 논문 10편의 메타데이터와 abstract |
| `data/generated_outputs.csv` | arxiv-tracker가 생성한 한국어 5섹션 요약 |
| `data/human_ratings.csv` | 사람 평가 점수와 판단 근거 |
| `data/llm_judge_ratings.csv` | LLM-as-Judge 점수와 rationale |
| `data/final_evaluation_dataset.csv` | kappa 계산에 사용하는 결합 데이터 |

---

## 🏗️ 아키텍처

```
claude-code-eval-kappa/
├── data/
│   ├── papers_sample.csv            # 평가 대상 논문 목록
│   ├── generated_outputs.csv        # 생성된 한국어 요약
│   ├── human_ratings.csv            # 사람 평가 결과
│   ├── llm_judge_ratings.csv        # LLM judge 평가 결과
│   └── final_evaluation_dataset.csv # kappa 계산용 결합 데이터
├── prompts/
│   ├── judge_no_rubric_prompt.md    # 기준 없는 평가 프롬프트
│   ├── judge_criteria_prompt.md     # criteria 평가 프롬프트
│   └── judge_rubric_prompt.md       # rubric 평가 프롬프트
├── scripts/
│   └── calculate_kappa.py           # 일치도 계산 스크립트
├── results/
│   ├── kappa_results.csv            # 계산된 지표
│   └── disagreement_cases.md        # 불일치 사례 해석
├── report/
│   └── report.md                    # 제출용 최종 보고서
└── target_project/
    └── arxiv-tracker/               # 평가 대상 프로젝트 참조본
```

```
arXiv paper metadata
   │  title, abstract, matched keyword
   ▼
arxiv-tracker ──▶ generated_outputs.csv
                    │  Korean five-section summaries
                    ▼
          human_ratings.csv ──▶ final_evaluation_dataset.csv ◀── llm_judge_ratings.csv
                                      │  paired human and LLM scores
                                      ▼
                           scripts/calculate_kappa.py
                                      │  agreement metrics
                                      ▼
                  kappa_results.csv ──▶ report/report.md
```

> 핵심 구조는 평가 데이터를 CSV로 고정한 뒤, 계산 스크립트가 언제든 같은 kappa 결과를 재생성하도록 분리한 것입니다.

---

## 📊 평가 결과

| 평가 방식 | 케이스 수 | 정확 일치율 | 평균 절대 차이 | 일반 kappa | quadratic weighted kappa |
|-----------|----------:|------------:|---------------:|------------:|-------------------------:|
| `criteria` | 10 | 0.60 | 0.40 | 0.3333 | 0.5556 |
| `no_rubric` | 10 | 0.40 | 0.60 | 0.0000 | 0.3333 |
| `rubric` | 10 | 0.60 | 0.40 | 0.3333 | 0.5556 |

기준 없는 평가는 평가자별 점수 해석이 흔들려 가장 낮은 일치도를 보입니다. criteria와 rubric을 제공하면 평가자가 같은 품질 속성을 보게 되어 정확 일치율과 kappa가 상승합니다.

---

## 📦 의존성

| 패키지 | 버전 | 역할 |
|--------|------|------|
| `pandas` | `>=2.0` | CSV 로딩과 결과 테이블 생성 |
| `scikit-learn` | `>=1.3` | `cohen_kappa_score` 계산 |

`scikit-learn`이 없는 환경에서도 `scripts/calculate_kappa.py`의 수동 계산 fallback이 일반 kappa와 quadratic weighted kappa를 계산합니다.

---

## 📄 라이선스

이 저장소에는 별도 라이선스 파일이 포함되어 있지 않습니다. 과제 제출물과 포함된 참조 프로젝트의 사용 범위는 원 저작자와 수업 제출 조건을 따릅니다.
