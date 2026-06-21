from __future__ import annotations

from pathlib import Path

import pandas as pd

try:
    from sklearn.metrics import cohen_kappa_score
except ModuleNotFoundError:
    cohen_kappa_score = None


ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "final_evaluation_dataset.csv"
OUT_PATH = ROOT / "results" / "kappa_results.csv"


def _manual_cohen_kappa(y1: list[int], y2: list[int], weights: str | None = None) -> float:
    labels = [1, 2, 3, 4, 5]
    n = len(y1)
    observed = [[0.0 for _ in labels] for _ in labels]
    for a, b in zip(y1, y2):
        observed[a - 1][b - 1] += 1.0 / n

    row = [sum(r) for r in observed]
    col = [sum(observed[i][j] for i in range(len(labels))) for j in range(len(labels))]

    if weights == "quadratic":
        max_dist = len(labels) - 1
        numerator = 0.0
        denominator = 0.0
        for i in range(len(labels)):
            for j in range(len(labels)):
                w = ((i - j) ** 2) / (max_dist**2)
                numerator += w * observed[i][j]
                denominator += w * row[i] * col[j]
        return 1.0 - numerator / denominator

    po = sum(observed[i][i] for i in range(len(labels)))
    pe = sum(row[i] * col[i] for i in range(len(labels)))
    return (po - pe) / (1.0 - pe)


def kappa(y1: list[int], y2: list[int], weights: str | None = None) -> float:
    if cohen_kappa_score is not None:
        return float(cohen_kappa_score(y1, y2, weights=weights))
    return _manual_cohen_kappa(y1, y2, weights=weights)


def main() -> None:
    df = pd.read_csv(DATA_PATH)
    rows = []

    for method, group in df.groupby("evaluation_method", sort=True):
        human = group["human_score"].tolist()
        llm = group["llm_score"].tolist()
        rows.append(
            {
                "evaluation_method": method,
                "n_cases": len(group),
                "exact_agreement_rate": round((group["human_score"] == group["llm_score"]).mean(), 4),
                "mean_absolute_delta": round((group["human_score"] - group["llm_score"]).abs().mean(), 4),
                "cohen_kappa_unweighted": round(kappa(human, llm), 4),
                "cohen_kappa_quadratic": round(kappa(human, llm, weights="quadratic"), 4),
            }
        )

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT_PATH, index=False)
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main()
