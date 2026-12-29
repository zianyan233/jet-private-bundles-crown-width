# Private bundles on incomparable menus: Another proof of transitive rationalizability and the size of a refutation

[Zenodo DOI](https://doi.org/10.5281/zenodo.25742192)

**Independent preprint · 2026-12-29** · [Yuanhongde Wang](https://orcid.org/0009-0002-0915-1481) · [Paper (PDF)](paper/main.pdf) · [LaTeX](paper/main.tex)

[Alva, author version, p. 3](https://samsonalva.com/WARP.pdf#page=3). Alternative proof of a known rationalizability result, not a first solution. For arbitrary item sets, contraction and privacy on finite menu antichains characterize transitive greatest-bundle choice. Under contraction and at most one rejection per menu, the worst minimum refutation size equals the longest adjacent-level crown half-length and reaches 2^(n-O(log n)).

[Alva 作者稿第 3 页](https://samsonalva.com/WARP.pdf#page=3)。已知理性化结论的另一证明，非首次解题。任意物品集上，拒绝项无关性与有限菜单反链私有性等价于传递关系下的唯一最优束选择。在拒绝项无关且每行至多拒一件时，最坏最短反证规模等于相邻层最长诱导冠的半长，可达 2^(n-O(log n))。

## Verification

Lean 4.36.0 and Mathlib v4.36.0, one standalone module with 12 axiom checks. Covers the equivalence, thin permutation test, and abstract crown feasibility, consistency, failure and repair. The single-orbit refinement, cardinal reduction, Gray construction, asymptotic estimate and query bound are paper proofs. Separate Python checks cover all three-item rules and base dimensions 3 through 13.

[Lean source](Key.lean) · [Reproduction log](VERIFICATION.txt). The manuscript is not an end-to-end Lean proof. This AI-assisted preprint has not been peer reviewed. The venues cited below are sources of the questions, not publication venues for this work. No priority claim is made.

## Problem sources and related work

- [Samson Alva, Journal of Economic Theory 173 (2018), 320–333, unnumbered question, author PDF p. 3](https://samsonalva.com/WARP.pdf#page=3)
- [Alva, WARP and combinatorial choice](https://doi.org/10.1016/j.jet.2017.11.007)
- [Yi-You Yang, Games and Economic Behavior 123 (2020), 120–126, Theorems 1 and 3](https://doi.org/10.1016/j.geb.2020.07.003)
- [Gonczarowski, Kominers and Shorrer, Theoretical Economics 20 (2025), 511–542, §3](https://doi.org/10.3982/TE5878)

## Reproduce

Use the pinned Lean toolchain via elan, Python 3.10+ for any finite tests, and Tectonic for the PDF.

```sh
lake update
lake exe cache get
sh verify.sh
tectonic --untrusted paper/main.tex
```

## Citation and rights

See [citation metadata](CITATION.cff) and the [license](LICENSE). Copyright © 2026 Yuanhongde Wang. All rights reserved.
