# One finite automaton, in any base

**Goal** · Both steps via S63, using the earlier [atlas record D46](https://principiamathorg.github.io/collatz-approach-rating/#record/D46) as a starting point.<br>
**Verdict** · The source results give intersection, rigidity or conditional criteria. The new implication below needs a predictor or a certified sample of actual successes.

## What changed in the search

| Source | Exact part that transfers | Remaining difference |
|---|---|---|
| [Kolpakov, single-progression criterion, p. 1](https://principia-math.com/api/ws/files/1ea115491ae65f149c11b94d898f8d1c#page=1) | Algebraicity of the **actual** reach-one generating series on one fixed positive progression over $\mathbb F_2$ or $\mathbb F_3$ would imply convergence. | Producing an algebraic series of lower bounds leaves the error to control. |
| [Kolpakov, robust criterion, pp. 3–4](https://principia-math.com/api/ws/files/a09453c8f016ac1b713660edbeb65f6c#page=3) | A fixed predictor automatic in base 2 or 3 with $o(X^{21/25})$ errors on one fixed positive progression suffices. | The argument transfers automaticity to the other base modulo density-zero changes, then uses rigidity and a quantitative lower bound. |
| [Konieczny, Theorem B, p. 3](https://arxiv.org/pdf/2209.09588#page=3) | One genuinely automatic base and asymptotic automaticity in a multiplicatively independent base give a sequence periodic up to a density-zero error. | This requires both base hypotheses. |
| [Wren, Theorem A(a)](https://rstation.ai/problems/collatz/papers/66/v2) and [the density dichotomy, Theorem 1](https://rstation.ai/problems/collatz/papers/75) | In every base a positive upper density automatic set contains a basin point. Outside powers of two an infinite eventually forward-invariant automatic set has positive lower density. | One basin point is weaker than a relative count. An arbitrary digit sample need have no forward invariance. |

## A sufficient extension with one base and a subsequence

Fix **any** base $b\ge2$ and $A,D>0$. Let $a(t)=\mathbf1_{\mathrm{ReachesOne}}(A+Dt)$. It suffices to construct either

1. one fixed $b$-automatic binary predictor with $o(N)$ errors on $0\le t<N$ along some sequence $N\to\infty$, or
2. one fixed $b$-automatic selector taking at least $\delta N$ indices there for fixed $\delta>0$, with $o(N)$ selected starts failing to reach 1 along that sequence.

The second asks for no information on unselected inputs. A proof that all but the allowed exceptions have finite paths to a verified base set suffices.

**Argument.** The [finite-chain sampling lemma](../docs/arguments/regular-sampling.md) gives $\mathbb E_N[(a-p_N)s]=o(1)$ for every fixed automatic $s$, with $p_N=\mathbb E_N a$. For binary prediction the error is at least $\min(p_N,1-p_N)+o(1)$. For selection the conditional success fraction is $p_N+o(1)$. Both signs have positive lower density whenever a failure exists, by [`ProgressionDensity.bad_progression_lower_density` and `basin_progression_lower_density`, lines 484–498](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1). Either construction contradicts that. The direct formal endpoint for a fixed class is `progression_class_iff_collatz`, lines 589–606.

**Why look for a selector?** The invariant labels vary little under a fixed shift. Averaging over trailing digits reduces a finite automaton to a finite Markov chain. Its cyclic subclasses retain leading-digit dependence. Proportional interval equidistribution removes that dependence. This route avoids any second-base requirement. Its assumptions apply to the true basin, not automatically to labels such as “arrived within the digit length.”

**Boundary.** A growing automaton can encode the answers by lookup. The powers of two give a fixed automatic set of density zero where every member succeeds. Neither observation supplies the required estimate. For other tradeoffs see [many columns and a stronger error rate](columns.md) and [changing sparse samples](fourier.md).
