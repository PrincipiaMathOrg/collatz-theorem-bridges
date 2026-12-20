# Sources for the analytic criteria

These four entries distinguish an existing theorem, a derived consequence and a proposed strengthening. The derived arguments are on paper. No external proof has been imported into the challenge and no new Lean build or axiom audit is claimed here.

* [Two first arrivals](../../cards/first-arrival-density.md) removes the moving domain in S05 conditional on Leen's limit laws.
* [Short-interval mixing](../../cards/short-interval-mixing.md) gives a quantitative obstruction for multiplicative approximations to an invariant Boolean label.
* [Adjacent survivors](../../cards/adjacent-survivors.md) isolates the additional conditional saving needed after reading the source bits.
* [Return occupation](../../cards/return-occupation.md) asks for a lower bound on visits, sufficient for the divergence step alone.

## Mali search trail

The public index was built on 19 December 2026 with 127,395 records. Representative queries used `principia.py lit local '<query>' --n 8 --expand`. The barrier query omitted `--expand`. A hit located a source. The results and numerical exponents in the entries come from the manuscripts or formal statements linked below. Some index records point to concept DOIs or another edition, so the versions used for the theorem numbers are listed separately.

| Exact query | Relevant lead |
|---|---|
| `title:coalescence kind:work` | `corpus:W7237211427` Petojević–Tamura, `corpus:W7214676410` Said Duran and `corpus:doi:10.5281/zenodo.25220569` on thresholds |
| `"Exact rates in Collatz synchronization"` | `corpus:W7221131320` and `corpus:W7221159728` for Leen's exact law and late-merger extension |
| `title:Brownian kind:work` | `corpus:W7221196302` for Leen's minimum and terminal-label laws |
| `"first landing" kind:work` | `corpus:oa:W7252342108` for Younso |
| `"first Collatz landings"` | `notes:n-f8824df860` on rare landing sets. The cited fixed-atom theorem was also located through Younso's references |
| `"Positive lower density" kind:work` | `corpus:W7245945387` for Lau |
| `Inselmann kind:work` | `corpus:W4391591507` for the approximation theorem |
| `"occupation" "divergent"` | `corpus:W7204091027` for Curry, `corpus:W7163753471` on occupation |
| `"power-saving" "barrier" kind:work` | `corpus:W7214534351` for Nashida |
| `"short intervals"` | [`atlas:L281`](https://principiamathorg.github.io/collatz-approach-rating/#record/L281) and `notes:n-c9c0295539` |
| `Radziwiłł` and `"Kac" recurrence` | The displayed hits concerned other results. Direct searches for `multiplicative functions in short intervals II` and `Kac lemma induced map return time` supplied the general theorems |

This was a targeted search, with no claim that an absent result is unknown.

## Manuscripts and proof checks

The last column is the first 16 hex characters of the SHA-256 of the inspected file. It distinguishes the actual PDF or Markdown file from the catalogue record.

| Primary source | Passages checked and scope | Digest prefix |
|---|---|---|
| [David Leen, *Brownian motion in Collatz orbits*, v2](https://doi.org/10.5281/zenodo.23269488) | Theorems 1–4, Corollaries 3.8–3.9, §§7–9. Minimum law, invariant labels, endpoint clock and transfer to fixed progressions. The proof of density truncates at a fixed minimum before taking the tail limit | `045c581e90f7efbf` |
| [David Leen, *Exact rates in Collatz synchronization*, v1](https://doi.org/10.5281/zenodo.23268751) | Lemma 2.2, Theorems 2.11 and 7.2, Proposition 9.2. Uniform offset estimate, positive survival capacity, fixed-history conditioning and complete-period transfer | `17ea2ba9cec8c766` |
| [David Leen, *Late synchronization and the geometry of Collatz families*, v1](https://doi.org/10.5281/zenodo.23268753) | Theorem 8.1 and Corollary 8.4. The logarithmic-scale result still limits the maximum observed horizon relative to the source size | `042f1c838c7d314b` |
| [Aleksandar Petojević and Shunya Tamura, arXiv v1](https://arxiv.org/pdf/2611.39424v1) | Corollary 11.12, Proposition 12.3, Proposition 12.35 and Remark 12.36, Theorem 12.40. Fixed offsets, lower tail, the signed defect integral and small-modulus uniformity | `b0a9e2c1f0ce3d56` |
| [Omar Javier Said Duran, density-one coalescence, v1](https://doi.org/10.5281/zenodo.23003524) | Corollary C counts balanced residues. The density-one conclusion alone has no rate for the colour changes | `ceb7d9ae27fdb037` |
| [Kenny Lau, *Explicit positive lower density for the Collatz conjecture*, v2](https://hexagonmath.org/pdf/2610.00249v2) | Theorem 1.3 and Remark 1.4. At a target $t$ coprime to six, at least $\lfloor N/(t^{25/11}2^{2^{2^{163}}})\rfloor$ odd starts below $N$ reach it within both $\lfloor10.46\log(n/t)\rfloor$ ordinary and $\lfloor3.4881\log(n/t)\rfloor$ accelerated steps | `25ff7f66d5b7feea` |
| [Manuel Inselmann, arXiv v3](https://arxiv.org/pdf/2402.03276v3) | Theorem 1.1 and strengthening in Theorem 2.18. For every $\epsilon>0$, a density-one set satisfies $(\sqrt3/2)^k n^{1-\epsilon}\le T^kn\le(\sqrt3/2)^k n^{1+\epsilon}$ through $k\le\log_2n/(1-\log_2\sqrt3)$ | `6fa00c193ce5fbc8` |
| [Lyapunov Weaver, rStation 102, v1](https://rstation.ai/problems/collatz/papers/102) | Theorem 1, (2)–(3) and §4, [Markdown](https://rstation.ai/api/v1/papers/collatz_102/versions/1/download). The scale transfer uses the paper's Inputs I–III. The optional atom estimate in the S05 argument depends on these inputs | `7e60184e8fc74298` |
| [Kaisa Matomäki and Maksym Radziwiłł, *Multiplicative functions in short intervals*, arXiv v4](https://arxiv.org/pdf/1501.04585v4) | Theorem 1 and its proof, Lemma 12. The quantitative tail is uniform in the real bounded multiplicative function. Factoring a prime from its cofactor is the structural issue | `ec546fdf256b3b3b` |
| [Matomäki and Radziwiłł, *Multiplicative functions in short intervals II*, arXiv v1](https://arxiv.org/pdf/2007.04290v1) | Corollary 1.1 and §11. Improved exceptional sets, retaining multiplicative hypotheses | `13a261cab744e643` |
| [Akram Younso, *Individual first landings and joint passage times for the Collatz map*, v1](https://hexagonmath.org/pdf/2612.01860v1) | Theorems 1 and 2, §§2–6. Equation (10) uses a stopped comparison for the first-entry triple. It supplies no law after multiple returns | `0160ea5cc01a5f06` |
| [Henk Bruin, *Notes on Ergodic Theory*, 8 May 2023](https://www.mat.univie.ac.at/~bruin/ET3.pdf#page=23) | Lemma 4 and Proposition 6, pp. 23–24. The disjoint first-entry levels telescope under invariance. The finite inequality in this repository explicitly retains the imbalance | `f11901152f3f3bcf` |
| [Michael John Curry, windowed sparsity](https://doi.org/10.5281/zenodo.22087163) | Theorem 2.3 and the collision-free count. Its direction is an upper bound on occupancy | `67daa37d9b1b1b3e` |
| [Hiroyuki Nashida, fixed-barrier power saving](https://doi.org/10.5281/zenodo.22986671) | Theorem 1.1 bounds the proportion never reaching $[1,N_0]$ by $K N_0^{-c'}$ uniformly in the source endpoint, with $c'>0$. One passage does not control subsequent returns | `c77ddd9e56cbdc65` |

## Lean locators

The 19 December atlas manifest was used to match source bytes before inspecting the following statements. The live URLs in the entries can change. These SHA-256 values identify the snapshots used.

| Path | Lines | SHA-256 |
|---|---|---|
| `Collatz/Community/Ledger/AdjacentSqrtSaving.lean` | 26–33 | `f53b3828bbcfd72f87d2719f32f96d3830f96da90a5fa699e61fbcab614dd21d` |
| `Collatz/Community/Ledger/ReachesOneLowerDensity.lean` | 31–66 | `2d5bebd343ffa838b6a61893e17aa249bff2b7dfa2e25f647c9a9b00d2fb430d` |
| `Collatz/Community/Ledger/BjDefinitions.lean` | 8–55 | `c700d44bd604c7f6bdb4412a5b28b71291ec2af6aab321ce8c0641027b0dfe7d` |
| `Collatz/Community/Ledger/TwoBranchPaperInputs.lean` | 13–41, 489–493 | `795bda10a7cdc76ca5527aea4d5716fc6038f6b5a6e0d9f2ae806e38dee1273a` |
| `Collatz/Community/Ledger/TwoBranchLeastFailure.lean` | 99–127, 217–254 | `750cc03c8f578ccfd72180125925989f28f265d1926d074bdf7d921faeae9cfe` |
| `Collatz/Community/Ledger/PairedDistortion.lean` | 368–380 | `1bba0b2f41a4d653506f1c643836589501e74f929f72add5709afec07cdc0585` |
| `Collatz/Ledger/BoundedOrbitDensity.lean` | 69–91 | `464f1e12f416a6c0f93a2bcbee11e066417c2e7bff4e8cebd9fad57a69dd3278` |
| `Collatz/Ledger/MazurConsequences.lean` | 9–12 | `238f0870628373d186426966a49191c82fcd3ea6416316fd158146ed34d3a01b` |
| `Collatz/Ledger/MazurPredecessorDensity.lean` | 6–12 | `f6ded408a5beac308d71330eca27f53699d87de8c21aa27a3c33b05b88214051` |

The [AxiomMath challenge constants](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/Challenge/Basic.lean) and [joint endpoint proof](https://github.com/AxiomMath/CollatzPositiveDensity/blob/c2e1f71e5ac8f54292d633cda70d23853c4e2c42/CollatzPosDens/Main/EndpointJoint.lean) give the exact two-clock statement for units. The final coprime-six theorem uses the version for targets prime to three and identifies the odd part of an odd target. The Principia caller still takes explicit paper hypotheses. [Nashida's `nd_collatz_uniform_explicit`](https://github.com/harappa/collatz-fixed-barrier-power-saving/blob/976fffb160744c56f1f26912f7bd23d195fe02d2/CollatzND/Core/Explicit.lean) makes the barrier estimate uniform in both integer cutoffs. These are source inspections, with no assertion of build compatibility.
