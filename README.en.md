# Sharp recovery from noisy local gaps in arithmetic tensor geometry

[English manuscript](paper/Gaps-EN.pdf) · [中文研究稿](paper/Gaps-ZH.pdf) · [Parallel edition](paper/Gaps-Parallel.pdf) · [中文介绍](README.md) · [Reproduction guide](verification/README.md)

**How accurately can we recover singular values from noisy measurements?** As several parameters coalesce, a small change in a polynomial's coefficients can accompany a much larger displacement of its roots.

This repository gives a candidate answer to [Antoine-Auguste Le Blanc's question in `14.2(2)](https://hexagonmath.org/pdf/2612.01557v1#page=33) under bounded additive noise and fixed sampling. The manuscript has not undergone external peer review or full formal verification.

## A rank-three example

The following maximum absolute differences come from two families of normalized singular values approaching a collision. The width is one and the sampling parameters are 1 and 4. See [the data](verification/examples.csv) and Section 8.

| Perturbation $h$ | Gap difference | Size difference | Coefficient difference |
|---:|---:|---:|---:|
| $2^{-6}$ | $1.98\times10^{-7}$ | $3.87\times10^{-3}$ | $8.89\times10^{-7}$ |
| $2^{-8}$ | $3.09\times10^{-9}$ | $9.67\times10^{-4}$ | $1.39\times10^{-8}$ |

Reducing $h$ by a factor of four shrinks the gap and coefficient differences about 64-fold. The size difference falls only fourfold. This is the cube-root obstruction at rank three.

## Results and assumptions

Fix the rank $r\ge2$, width $w>0$, a single place and $r-1$ distinct positive sampling parameters. Each reading has absolute error at most $\varepsilon$. The gap is invariant under common scaling, so the targets are normalized.

1. **Complex place.** Let $x_i$ be the nonzero singular values divided by the Frobenius norm. The optimal worst-case error for the sorted $x_i$ or $x_i^2$ is $\Theta(\varepsilon^{1/r})$. The coefficients of $\prod_i(1-x_i^2z)$ and the Shannon entropy of the squares admit error $\Theta(\varepsilon)$. Theorem 1 treats arbitrary positive powers.
2. **Finite place.** Dividing by the largest size gives a discrete grid. Theorem 2 relates the sharp exponents to the initial power sums needed to separate multisets on that grid.
3. **Two-error spectral rate.** Assuming [OpenAI's planar two-error bound](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/paper.pdf), Theorem 3 identifies an asymptotic spectral cost for unit positive diagonals with the width times the Shannon entropy in bits. This cost is Lipschitz recoverable.

The inverse estimates in Theorems 1 and 2 apply directly to the explicit power-sum map. The interpretation in arithmetic tensor geometry uses [the adelic comparison theorem A.1](https://github.com/openai/math/blob/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/paper.pdf). Log sizes and reciprocal roots have no uniform vanishing error bound when entries can approach zero.

## Reproduce the example

Run from the repository root using Python 3.11 or later. Both commands use only the standard library.

```bash
python -B verification/recover.py
python -B verification/check.py
```

The first script encloses three normalized sizes in disjoint intervals using rational arithmetic. The second runs both numerical programs in a temporary directory and compares the logs and 30 data rows with the supplied results. Sections 3–7 contain the proofs.

[Reproduction and build guide](verification/README.md) · [LaTeX source](src/article.tex) · [Research notes in Chinese](REVIEW.md)

## Background and status

The exact recovery theorem appears in [Hexagon 2612.01557v1](https://hexagonmath.org/2612.01557v1). A [related rank-three analysis](https://github.com/artuskg/serious-integers-public/blob/1f50193c13e028d1ffdae13cb7a00347b337d388/attacks/wave-23/astra63_w23_intake_0259z_nongithub.md) chooses weights as a function of the target depth. This manuscript fixes the samples and studies absolute errors for the full normalized list.

OpenAI Codex assisted with the mathematics, code, writing and translation. This work has not been submitted to a journal. No priority claim is made. Corrections, counterexamples and references to related work are welcome.
