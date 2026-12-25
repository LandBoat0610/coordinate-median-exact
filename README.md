# Coordinate-wise Median in Fixed Dimension

**Research draft for review · Not peer-reviewed · Priority not established**

For one facility and the sum of individual ℓq distances, how much can the cost of the coordinate-wise median exceed the minimum? This draft proposes an exact finite characterization of the worst-case ratio over arbitrary finite populations. It does not fix the population size or use predictions.

The proposed characterization reduces the optimization to rational values from invertible binary matrices of order at most the dimension. It is not an efficient large-dimensional algorithm. The draft also gives a construction bounding the Euclidean gap to the dimension-independent optimum from above by an exponentially decaying function.

## Files and reproducibility

- [Proof in Chinese](proof-zh.md) — statement, derivation and matching instances.
- [Verification script](verify.py) — Python 3.9+; standard library only.

Run locally:

```sh
python3 verify.py
```

Expected output: dimension, rational candidates, and floating-point Euclidean ratio.

```text
2 1/2 1.4142135623730951
3 1/3 1/2 1.4980043177028204
4 1/4 1/3 2/5 1/2 1.5275252316519468
5 1/5 1/4 2/7 1/3 3/8 2/5 3/7 4/9 1/2 1.539746860120175
```

The script enumerates row antichains: strict containment is impossible when all row weights are equal and all column weights are positive. It checks the candidate lists and recomputes the cost of the axis construction against a comparison point for dimensions 2–5. These checks do not prove the upper bound, establish novelty or verify every norm.

## What to review

1. Does the uncrossing step force the full set to occur in the reduced extremizer?
2. Does the choice of minimum support dimension justify all local perturbations?
3. Does the curvature inequality in Section 5 exclude a second row weight?
4. Is an equivalent finite-dimensional formula known, including in the literature on binary matrix games?

Corrections, related references, and counterexamples are welcome via GitHub Issues. Please specify the relevant section and, for a numerical example, the dimension, norm, reports and median convention.

## Related work

- N. Gravin and J. Jia, [Approximation Guarantees of Median Mechanism in ℝᵈ](https://doi.org/10.1145/3717823.3718156), STOC 2025. [Preprint](https://arxiv.org/abs/2502.08578).
- H. Chan, J. Lin and C. Wang, [Learning-Augmented Strategyproof Facility Location in ℝᵈ with ℓp Distances](https://arxiv.org/abs/2609.12829). The prediction-free case corresponds to zero confidence.
- J. Jia, [Strategyproof Aggregation in Euclidean Spaces: Rigidity and Median Optimality](https://arxiv.org/abs/2609.19394).

## AI involvement

AI assistants were used for problem selection, literature searches, developing the mathematical argument, drafting, code generation and preliminary checks. This is not merely language editing. No independent human validation is claimed.

## 中文说明

这是公开征求审阅的研究草稿，不是已发表论文。研究的是无预测、单设施、任意有限人数、以个体距离之和为目标的坐标中位数机制。正文见[中文证明](proof-zh.md)，建议优先复核第 3–5 节。欢迎通过 Issues 提供反例、勘误和更早文献。AI 实质参与了选题、推导、撰写和初步检查，未声称已获独立人工验证。
