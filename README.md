# The Birch and Swinnerton-Dyer rank conjecture for abelian varieties of GL₂-type over the rationals

Julius Chandler · 21 December 2026 · Paper ([doi:10.5281/zenodo.25477760](https://doi.org/10.5281/zenodo.25477760)) · [TeX source](paper.tex) · [Build and checks](VERIFY.md)

Let $f$ be a normalised cuspidal newform of weight two, with Hecke field $K$ and modular abelian variety $A_f$. For every conjugate of $f$, the order of its primitive $L$-function at $s=1$ equals $\operatorname{rank}_{\mathbb Z} A_f(\mathbb Q)/[K:\mathbb Q]$. The statement covers every level and character, including forms with complex multiplication.

Summing over the embeddings of $K$ gives the rank conjecture for $A_f$. The newform decompositions give it for $J_0(N)$ and $J_1(N)$ at every level. For abelian varieties of GL₂-type over $\mathbb Q$ we apply Ribet’s reduction and the modularity theorem of Khare and Wintenberger, which uses Kisin’s lifting results. The paper concerns only the order of vanishing.

The proof uses three unrefereed manuscripts. OpenAI developed the method in its papers on [the Riemann hypothesis for elliptic curves and their symmetric powers](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf) and [the Birch and Swinnerton-Dyer conjecture for elliptic curves](https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf). Wenxuan Chen [extends the method to real multiplication and proves the zero theorems used here](https://hexagonmath.org/pdf/2612.04936v1).

The upper bound counts returns of Frobenius over the field cut out by the nebentypus. For the lower bound we treat each primitive twist of positive central order separately. OpenAI’s elliptic result covers rational Hecke fields.

The [five Python programs](VERIFY.md#computation) check the finite examples in Appendix A. The proofs do not depend on these computations.
