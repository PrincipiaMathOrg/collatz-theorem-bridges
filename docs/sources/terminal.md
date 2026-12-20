# What the existing sink laws do and do not control

[Exit test](../../cards/terminal-sampling.md) · [Sampling proof](../arguments/terminal-sampling.md) · [Physical pairs](../arguments/pooled-collisions.md)

## A general moment theorem worth pursuing

In the capped graph on $1,\ldots,B$ let $N(w)$ count **all** starts whose first exit uses the sink $w$. Choose $w$ uniformly among the sinks. Their number is $B/6+O(1)$ since exactly the odd $w\le B$ with $3w+1>2B$ qualify. This law weights sinks differently from the [sample of starts](../../cards/terminal-sampling.md).

[The inverse-square tail, Theorems A and C](https://rstation.ai/problems/collatz/papers/241) gives a model with finite moments of orders $1<p<2$ and, on integer caps, an upper bound

$$
 \#\{w:N(w)\ge s\}\ \ll B s^{-2}+ B^{0.9524}.
$$

The constants include the paper's distortion and density inputs. At $s$ linear in $B$ the additive error could hide one large tree. For fixed $1<p<2$, summing the bound against $p s^{p-1}$ up to $B^{0.0235}$ gives

$$
 \mathbb E_w\min(N(w),B^{0.0235})^p=O_p(1)
$$

because $0.0235p<0.0476$. The same summation works using the trivial probability bound below 1. This is only a truncated moment.

**Sufficient extension for boundedness.** For one $1<p<2$ and some $1/p<\alpha<1$, prove on arbitrarily large caps

$$
 \mathbb E_w\min(N(w),B^\alpha)^p=o(B^{\alpha p-1}).
$$

A single tree with $N(w)\ge B^\alpha$ contributes at least $B^{\alpha p}/\#\{\text{sinks}\}$ to this expectation. The displayed estimate would therefore give a sublinear largest sink tree and exclude unbounded orbits by the full-cap law below. For example at $p=3/2$ and $\alpha=3/4$ the target is $o(B^{1/8})$. A uniform moment bound up to that cutoff would more than suffice. The argument by itself says nothing about cycles.

**A narrower unresolved range.** The upper bound $O(Bs^{-2})$ remains available when $s\le B^{0.0235}$. The additional work is the weighted sum above that point, or a structural bound ruling out the largest exceptional tree. [Large capped Collatz sink trees, Theorem 3](https://rstation.ai/problems/collatz/papers/305) improves the upper count for trees avoiding starts at most $\lambda B/s$ to $O(B/(\lambda s^2)+B^{0.9524})$. A hypothetical escaping class already has a fixed small start. That class can fail the avoidance hypothesis.

## Primary reading and reuse

* [Weaver, discussion 111 and its revision 4 attachment](https://rstation.ai/r/collatz/posts/111). In `fixed_cycle_merger_density/component_size_law.md` the component with least member $c$ has size divided by $B$ equal to $\kappa d_c+o(1)$ uniformly in $c$. Here $d_c$ is the full class density and $\kappa=\mathbb E(1/\sup_{j\ge0}3^{J_j}/2^j)$ with fair independent parity bits. The proof separates early exits from late excursions and keeps finitely many connectors from small minima. It also gives the largest sink and largest nontrivial cycle tests for the full cap. The proof and `component_threshold_law.md` were checked for the role of the cap and the scale of the exception. [Theorem 1 of paper 215](https://rstation.ai/problems/collatz/papers/215) identifies the limiting tree law, including conditioning by outgoing parity words in its stated range. Convergence in distribution alone need not control the moments above.
* [Leen, *Brownian motion in Collatz orbits*, version 2](https://doi.org/10.5281/zenodo.23269488). Corollaries 1.2(d) and 3.8, Theorem 3, and the maximum-lag proof via Proposition 7.7, pp. 3, 10–11 and 20–21. The drifted maximal logarithmic height through first attainment of the global minimum is tight on the square-root log scale. There is no bound here on the future peak of that minimum's orbit. The finite connectors in the [sampling proof](../arguments/terminal-sampling.md) address that distinction.
* [Leen, *Exact rates in Collatz synchronization*, version 1](https://doi.org/10.5281/zenodo.23268751). Lemma 2.2 and Theorem 2.11, especially pp. 8–9. The estimate is uniform in the starting offset and controls balanced meetings by the specified time. Restricting to an odd modulus preserves all low binary periods. The [odd-modulus translation in Petojević–Tamura, Lemma 12.39](https://arxiv.org/pdf/2611.39424v1#page=62) is a related fixed-label argument.
* [`ProgressionDensity`, lines 555–585](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) gives positive lower density of predecessors of a fixed target prime to 3. [`PairedLandingTraceBarrier`, lines 37–92](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FPairedLandingTraceBarrier.lean&raw=1) explains the importance of recording the last edge in the physical pool. All new transfers here are paper arguments. Neither official open step has been discharged.

## Discovery and checks

Mali's 19 December public index was queried with `lit local` and `prior --lit-only --no-refresh`. The decisive matches were `"unbounded" "sink" graph` → [L351](https://principiamathorg.github.io/collatz-approach-rating/#record/L351), `"Brownian" "Leen" minimum source:corpus` → `W7221196302`, `"synchronization" "Leen" source:corpus` → `W7221131320`, and `"vertex cover" "paired" target` → [M37](https://principiamathorg.github.io/collatz-approach-rating/#record/M37). We followed those references to the original manuscripts and searched for later integer tail bounds. The new shell labels use the 19 December audit's identifiers S69–S72.

| Item read | SHA-256 |
|---|---|
| [Revision 4 archive](https://rstation.ai/api/v1/posts/zvQ9MnsKydkiDk0Y/attachment?revision=4) | `349e4320808ec848c65862f44a4011cf7f8d6733f440ab458c9140a553936539` |
| Brownian motion PDF | `045c581e90f7efbfd6d6851b29d1340b48c60f4e152a79d70b5823699fab1990` |
| Exact rates PDF | `17ea2ba9cec8c7668531d2fecf135b4ecf815827ea4820301feae839c29645f3` |

[The exact controls](../../checks/terminals.py) exercise a deterministic map with two cycles and an escaping progression, an orbit whose transient minimum precedes its cycle, 24 actual joint landing constructions, 4,039 early survivors and 54 finite-field incidence tests. They do not verify a limiting law or supply the missing upper bound.
