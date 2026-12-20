# Common endpoints from a sparse set of pairs

**Goal** · S63, modulus 1, gives both steps through the [two positive lower densities](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1).<br>
**Verdict** · The test tolerates missing pairs. A growing family of certified pairs is still needed. The external papers supply two proof techniques.

**First priority** · Estimate the total number of unmatched pairs across the layers, especially the distant pairs in the last layer. This count can be checked without assuming that a common endpoint reaches 1. Keep the last-layer fraction visible in the denominator.

## What would be enough

Partition $[1,N]$ into $M=2^q$ consecutive intervals of equal length $L=o(\sqrt{\log N})$, so $N=ML$. Choose one fixed representative from each interval. Give the intervals distinct $q$-bit addresses in any order. A pair is certified by two finite shortcut paths, with possibly different lengths, ending at the same integer. The fate of that integer can remain unknown.

1. For each of the first $q-1$ bit positions, list all pairs of addresses differing in that bit alone.
2. For the last position, list any fraction $\theta>0$ of those pairs. The fraction may shrink with $N$.
3. **Prove that all but $o(\theta M)$ listed pairs are certified** along an unbounded sequence of $N$.

This would prove Collatz. The unresolved quantity is the number of listed pairs without a physical contact. A vanishing fraction of the roughly $qM/2$ listed pairs is too weak in general.

A [directed version](directed-budget.md) only needs implications. It asks for a joint bound on the squared weights of the certified pairs, allowing missing incoming and outgoing weight at different vertices.

## Why that count matters

By [adjacent coalescence](../docs/arguments/dilations.md), the chosen representatives and the entire interval have basin fractions within $o(1)$ of each other. Let $p$ be the fraction of representatives that reach 1. Average the values of each listed pair, one bit layer at a time. A chain using these averages is uniform at every layer when started uniformly. If $k$ pairs lack certificates, the probability of changing label is at most $k/M$.

After the first layers each row is uniform on its address half. The final rows overlap by at least $\theta$. The [row-overlap argument, equation (3)](../docs/arguments/mixing.md) gives a disagreement probability of at least $2\theta p(1-p)$. Thus the count in step 3 would force $p(1-p)=o(1)$. The [formal lower-density theorem](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1) rules that out under failure. The same obstruction is visible in [`ProgressionDensity`, lines 484–498 and 589–606](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) at modulus 1.

**Optional S51 application** · For each fixed failed [site](crossing.md), let $p$ instead measure derivability in its one tree. It has opposite labels at 1 and $m$. [`PowerSignedHart.mass_of_witness`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSignedBasin.lean&raw=1) applies to each sign. The same count suffices with contacts replaced by legal proofs of equal labels in that tree. A different site may use different pairings. No equality may be imported from another tree.

## Two useful extensions from recent papers

[OpenAI, Theorems 1.1–1.3](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf) assert $\operatorname{rank}E(\mathbb Q)=\operatorname{ord}_{s=1}L(E,s)$ for elliptic curves over $\mathbb Q$. [Claude, Anthropic, Theorem 1.1](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/paper.pdf) constructs a bounded operator on complex $\ell^2$ without proper nonzero closed invariant subspaces. No elliptic curve is supplied by the label problem, and the shortcut operator already has the invariant span of the basis vectors at 1 and 2.

| Source and actual scope | Transfer and limitation |
|---|---|
| [OpenAI's December BSD rank paper, §12.7](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L55016-L55065) compares relative labels through a third index and controls rank by a Gram approximation. The theorem concerns elliptic curves over $\mathbb Q$. | For a general product with row laws $P_i$, form affinities $R_{ij}=\sum_z\sqrt{P_{iz}P_{jz}}$. An alternative sufficient estimate is $\mathbb E(R_{ij}-R_{ik}R_{jk})^2=o(\mathbb E R_{ij}^2)$ over independent uniform indices, with total uncertified mass $o(1)$. Omitting the denominator incorrectly accepts the identity matrix. |
| [Anthropic's Hilbert-space construction, `splitting`](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/isp-hilbert-spaces/Minimal/Tower.lean#L374-L399) controls independent orthogonal blocks by their maximum error. The existential invariant-subspace theorem has no direct application to the shortcut operator. | To compare actual and model layers, sum the maximum block operator error at each layer to get $\rho$. The overlap lower bound then uses $\theta-\rho>0$. Total uncertified mass $o(\theta-\rho)$ suffices. |

[Exact finite check](../checks/check_overlap.py) · For representatives $1,3,\ldots,15$, clocks through seven shortcuts certify all eight lower-bit pairs and three of the four top pairs. The excluded pair is $(1,9)$. No asymptotic count follows from that example.

[Full calculation and nested-clock obstruction](../docs/arguments/mixing.md) · [Source audit](../docs/sources/bsd-digital.md)
