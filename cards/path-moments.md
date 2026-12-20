# Can indirect comparisons certify one fixed affine pair?

[Hart and Leen](columns.md) · [Full moment calculation](../docs/arguments/path-moments.md) · [Related symmetric mixing test](mixing.md)

**Goal** · Both open steps through [`AffineCriterion.collatz_of_affine_rare_orientation`, lines 96–106](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1). This is an alternative to the power saving in S08.<br>
**Status** · The conditional reduction below is a paper argument. No construction here proves the overlap estimate for the actual Collatz paths.

**Extension.** A [second argument](../docs/arguments/adaptive-pairs.md) allows an ordered comparison from a fixed finite menu to be chosen separately on one octave in every fixed-length block. The two slopes in each normalized pair must have the same factor coprime to 6. This covers any fixed finite list of digit-column comparisons. Its uniform exponent and extra steering inputs are specified there. The basic argument below needs just one fixed pair.

**Sparse scales.** The [first-crossing argument](../docs/arguments/sparse-scales.md#5-from-a-finite-menu-to-the-adjacent-estimate) further reduces the required octaves to short runs around $k=2^j$ or $k=2^{2^j}$. The width of each run is $O(\log k)$, and the necessary moment order depends on the steering constants.

## The object to estimate

Fix two positive-slope affine forms $P,Q$ with [distinct normalizations](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1). For example take $P(n)=2n$ and $Q(n)=2n+1$, normalized to $n$ and $3n+2$. Fix the direction from $P$ to $Q$ throughout. Write $f$ for the indicator of reaching 1. At each sufficiently large $k$ take $n$ uniform on $[2^k,2^{k+1})$.

For that same $n$, make $M=k$ attempts to prove $f(P(n))\Rightarrow f(Q(n))$. Each attempt must be a **complete certificate**, for instance a chain of ordinary meetings or sound one-sided implications through intermediate columns. Give it bit $X_i(n)=1$ if the certificate is present and verified, zero otherwise. A zero carries no negative label. The attempts can overlap or use different clocks. Count their successes $L(n)=\sum_i X_i(n)$.

**A sufficient strengthening.** For one fixed positive integer $t$ greater than the Hart exponent $B$ for the pair, prove

$$
 \mathbb E_n\left[\left(
 \sum_{r=0}^t\sum_{s=0}^r(-1)^s
 \binom{L(n)}{s}\binom{k-L(n)}{r-s}
 \right)^2\right]=O(k^t).
 \tag{M}
$$

Use zero for an impossible binomial coefficient. The left side is determined by moments of $L$ through order $2t$. One can instead prove (M) for arbitrarily large fixed $t$ without extracting a numerical $B$, or use the [weighted, sparse and power-saving variants](../docs/arguments/path-moments.md). The proof needs an upper estimate **on every sufficiently late octave**.

**Reason.** On every true-to-false disagreement all attempts must be absent, so $L(n)=0$. The quantity inside the square then equals $\sum_{r=0}^t\binom{k}{r}$, of order $k^t$. Hence (M) makes the fraction of disagreements $O(k^{-t})$. Since $t>B$, this eventually beats $(\log(2^k))^{-B}$ with coefficient one, exactly the required [`RareOrientDyadic`, lines 325–327](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1).

## Why these moments

[OpenAI's BSD rank proof §12.7](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex#L55016-L55065) reconstructs pair information through paths avoiding the pair itself. Here we use such paths to build a real Gram matrix from **indicators of already justified implications**. A spectral projection alone cannot certify a directed Boolean edge.

The [Christoffel variational formula](https://arxiv.org/pdf/1701.02886v4#page=7) and the [squared polynomial bound for limited independence](https://arxiv.org/pdf/0801.0059v3#page=11) suggest testing the one evaluation at the all-zero vector. Independent fair attempts would satisfy (M). The proof above only needs the displayed scalar estimate. [The calculation](../docs/arguments/path-moments.md) gives an example with a large common correlation where the scalar estimate still works.

**Cost of an intermediate column.** [Mali's triangle inequality](../docs/arguments/path-moments.md#when-an-indirect-path-collapses) shows that a path consisting solely of orbit meetings certifies a direct meeting with the summed clock budget. Any advantage would need a new count for those meetings or a legal implication that uses more information than meeting alone.

**First obstruction.** Duplicating one fair certificate $k$ times gives correct single-bit marginals and leaves half the population uncovered. Its contribution to (M) is already of order $k^{2t}$. Even a perfect agreement of endpoints in a projected matrix would be meaningless if the supposed paths could use unproved arrows. A [fixed low-edge obstruction](../docs/arguments/path-moments.md#4-which-steps-must-see-the-actual-map) also rules out every plan based only on high-state meetings.

[Exact finite controls](../checks/path_moments.py) · [The separate first-clock obstruction](paired-clock.md)
