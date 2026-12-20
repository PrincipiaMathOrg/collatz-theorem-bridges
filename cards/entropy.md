# A freely chosen observation time and the largest terminal masses

**Goal** · Separate divergence, cycles and full convergence. This is related to S07, S26 and [the central-clock criteria D16–D18](https://principiamathorg.github.io/collatz-approach-rating/#record/D16).<br>
**Verdict** · The estimates below convert concentrated outputs into proof criteria. No concentration estimate strong enough to settle an open step has been established here.

Choose $n$ uniformly from $1,\ldots,N$ and a **single** time $t=t(N)$ for the entire population. Put $Y=T^t n$ and $p_y=\Pr(Y=y)$. Continue to run $T$ on $1,2$. Do not stop there. All tests below allow a sequence $N\to\infty$.

**First test.** [Give each block a choice between two shared dates](../docs/arguments/observation-times.md). Even widely separated dates work. Each block can choose whichever date passes, with no need to recover the same successful start at both dates. The paper argument uses the fact that any nontrivial shortcut cycle has fewer than half its phases even.

## Which result would suffice?

| What to prove about the finite output histogram | Consequence | Exact reason |
|---|---|---|
| $1-o(1)$ of the mass lies on any $o(\sqrt{\log N})$ integers, chosen afresh at each scale. | `NoDivergentOrbit` | Every nonperiodic integer has mass $O(1/\sqrt{\log N})$. Every unbounded path remains nonperiodic. |
| Alternatively $H(Y)=o(\log\log N)$ with Shannon entropy in nats. | `NoDivergentOrbit` | Each unbounded start contributes to an atom costing at least $\tfrac12\log\log N-O(1)$ in self-information. |
| At $N=2^j$ and $t=5j$, almost all outputs are 1 or are even and at most $j^{0.52}$. | Both steps | The [finite visit-weight bound](../docs/arguments/endpoint-tests.md#a-single-low-observation-with-an-improved-cutoff) controls low nonperiodic outputs. Every other cycle would force an omitted odd output with positive frequency. |
| $\max_y p_y\ge 1/2-o(1)$ or $\sum_y p_y^2\ge1/2-o(1)$, at any common time. | Both steps | A nontrivial cycle has length at least 3, and the mass on every fixed cycle splits evenly up to $o(1)$. A half-sized atom forces the whole mass into the basin of $\{1,2\}$. |
| At the S07 central time with $N=2^j$, $\max_y p_y\ge1/4-o(1)$ or $\sum_y p_y^2\ge1/8-o(1)$. | Both steps | Use the additional central limit law for the **first time to the minimum**. At most half of each fixed cycle's eventual basin can already be there, up to $o(1)$. |
| $\sup_{t\ge0}\max_{y>2}p_y=o(1)$, where the supremum is over the common observation time at each scale. | `NoNontrivialCycle` | A single nontrivial cycle would eventually collect positive mass at every large scale. The supremum can be replaced by $t=5j$ at $N=2^j$ using the later-clock law. |

The unrestricted-time tests do not require any estimate on the distribution of the minimum. The central time is $\lfloor 2j/(2-\log_2 3)\rfloor$, with a **different threshold**. A first hit of 1 followed by freezing would also change the statistic.

**A weaker coverage goal.** [One witness per short block](../docs/arguments/one-per-block.md) suffices, on a **changing** class modulo $Q=2^{o(j)}$. This version uses a common clock. All but a vanishing fraction of blocks of $L=o(\sqrt{j/(1+\log Q)})$ consecutive class members must each contain one start landing on the allowed list. [Digit selectors and cycle phases](../docs/arguments/phase-selectors.md) give other ways of thinning the sample.

## Where the transfer comes from

[Assani's power-bounded characterization](flow.md) asks for a finite measure controlling every iterate. Instead take the actual empirical distributions of the outputs. Average the starting scale from $N$ to $3N$ logarithmically. [Balanced adjacent coalescence](https://arxiv.org/pdf/2611.39424v1#page=49) makes this average approximately stationary with an error $O(1/\sqrt{\log N})$ in total variation. Summing the error over **disjoint** inverse images once gives a quantitative return estimate. It even works on sets of arbitrary cardinality that have no short return.

**A general version of the third test.** A moving list of $o(\sqrt{\log N})$ values suffices for **both** steps if it captures almost all outputs and its induced shortcut graph has no complete nontrivial cycle. At times $t\ge\tfrac12\log_2 N$ the list can instead be any subset of $[1,o((\log N)^{10/19})]$. Without the internal cycle check either list still suffices for divergence alone. [See the single-test proof](../docs/arguments/endpoint-tests.md#a-single-test-for-both-steps).

[Proof of the return estimate and phase law](../docs/arguments/endpoint-law.md) · [Proof of the closure criteria and the two clocks](../docs/arguments/endpoint-tests.md) · [Small replay](../checks/endpoint.py)

## What was already known

[Principia, *The integer at a given Collatz date*, Theorem 2 and §8](https://principia-math.com/api/ws/files/77bc134d987f159f7080e0c998c1c0a2#page=2) gives central moment and entropy formulas on paper, including the S07 threshold $1/8$. [Leen, Theorem 1 and Corollary 1.1](https://doi.org/10.5281/zenodo.23269488) gives the joint clock and minimum law. Our proposed deduction uses only the latter for the clock-specific limits. The scale average, the bound for sets with no short return, and the freely chosen time tests have separate proofs. We make no priority claim.

**Why pursue this.** For divergence one could compress an entire late-time output list without identifying a single eventual cycle. The arithmetic task is to give a sub-square-root support bound or an entropy bound. Knowing just that the minimum was small at some earlier time leaves the later list uncontrolled. Compare the [count of low visits](return-occupation.md), which uses time averages on each trajectory instead.
