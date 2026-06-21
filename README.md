# claude-code-eval-kappa

Claude Code로 만든 `192cm/arxiv-tracker` 프로젝트의 출력 품질을 사람 평가와 LLM-as-Judge 평가로 비교하고, Cohen's kappa로 평가자 간 일치도를 분석하는 과제 산출물입니다.

## 평가 대상

- 원 프로젝트: `target_project/arxiv-tracker`
- GitHub: https://github.com/192cm/arxiv-tracker
- 출력물: arXiv 논문 abstract를 입력으로 생성되는 5섹션 한국어 요약

## 산출물 구조

```text
data/       평가 케이스, 사람 점수, LLM 점수, 최종 결합 데이터
prompts/    LLM-as-Judge에 사용한 프롬프트
scripts/    Cohen's kappa 계산 스크립트
results/    kappa 결과와 불일치 사례 분석
report/     최종 보고서
target_project/arxiv-tracker/  평가 대상 원 프로젝트 참조 클론
```

## 재현

```bash
pip install -r requirements.txt
python scripts/calculate_kappa.py
```
