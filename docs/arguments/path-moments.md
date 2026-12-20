# The probability that all routes fail at the same input

[Formal target and proposed test](../../cards/path-moments.md) · [Why normalization matters](column-count.md) · [Finite controls](../../checks/path_moments.py)

## 1. Project only after establishing the certificates

Consider a random vector $X$ of $M$ bits on a finite probability space. Each bit certifies some desired implication when it equals one. The indicators concern the same input and direction. Their joint law $\nu$ can be arbitrary. Any true counterexample lies in the event $X=0$.

Let $\mathcal V$ be a finite-dimensional space of functions on the cube containing the constant 1. Then

$$
 \nu(0)\le
 \min_{F\in\mathcal V,\ F(0)=1}\mathbb E_\nu F(X)^2 .
 \tag{1}
$$

The inequality holds pointwise before integration. With a feature column $\psi$ spanning the space, put $G=\mathbb E_\nu\psi(X)\psi(X)^\top$ and $u=\psi(0)$. The minimum equals $1/(u^\top G^\dagger u)$ when $u$ is in the range of $G$. Here $G^\dagger$ denotes the Moore–Penrose inverse. Indeed $u^\top v=1$ implies $1\le(v^\top Gv)(u^\top G^\dagger u)$, with equality for the rescaled $G^\dagger u$. If $u$ is outside the range, its nonzero projection into the null space can be rescaled to achieve zero cost. In particular singularity causes no problem. Signed coefficients enter only this probability calculation. They never create an implication.

This is a finite variant of [Lasserre and Pauwels, Theorems 3.1 and 3.3](https://arxiv.org/pdf/1701.02886v4#page=7), including the singular case. [Peled, Yadin and Yehudayoff, §§2–3, especially (3.3)](https://arxiv.org/pdf/0801.0059v3#page=11) use a squared polynomial in the extremal problem for all-one probabilities with prescribed moments. Complement the bits to ask about zero. Their relaxation makes available exact binomial moments. The Collatz application has no such input. It asks for a **one-sided quadratic estimate** on the actual distribution.

Using every function on the cube would recover $\nu(0)$ exactly, a circular test. The point here is to use a restricted family such as products of a fixed number of path indicators.

## 2. One direction of the Gram matrix suffices

Choose arbitrary reference rates $0<p_i<1$. These need not equal the empirical rates. Put

$$
 Z_i(x)=\frac{p_i-x_i}{1-p_i},\qquad
 Z_S(x)=\prod_{i\in S}Z_i(x),\qquad
 d_S=\prod_{i\in S}\frac{p_i}{1-p_i}.
$$

Let $\mathcal A$ be any family of subsets containing the empty set, and write

$$
 K=\sum_{S\in\mathcal A} Z_S,\qquad D=\sum_{S\in\mathcal A}d_S .
$$

Then $K(0)=D$. Under the **reference product law** of independent Bernoulli variables with these rates, the $Z_S$ are orthogonal with squared norms $d_S$, by independence and centering. Consequently $\mathbb E_{\rm ref} K^2=D$. Apply (1) under the **actual law**, using $K/D$. It suffices that

$$
 \mathbb E_\nu K^2\le A_k D,\qquad A_k/D\le (\log(2^k))^{-B}.
 \tag{2}
$$

This is one direction of a Gram comparison, since the left side is the sum of all entries of $\mathbb E_\nu(Z_S Z_T)_{S,T\in\mathcal A}$. A bound on every eigenvalue relative to the reference law is stronger than necessary. The signs of the cross terms matter. The number $A_k$ may grow.

**Examples of sufficient estimates.**

* With common reference $p_i=1/2$ take all sets of size at most $t$. Then $D=\sum_{r\le t}\binom Mr$. The product $\prod_i(1+z(1-2X_i))=(1-z)^L(1+z)^{M-L}$ shows that $K$ is the sum of its coefficients through degree $t$. This is [the formula on the card](../../cards/path-moments.md#the-object-to-estimate) with $M=k$. Bounding $A_k$ by any $k^{o(1)}$ still works at fixed $t>B$.
* At a common rate $p$ which may tend to zero, the same sets give $D\ge \binom Mt (p/(1-p))^t$. Thus $M p\ge k^\delta$ for a fixed $\delta>0$, $M\to\infty$ and $A_k=k^{o(1)}$ suffice whenever $\delta t>B$. The reference rate is a free parameter in (2). Large expected success counts alone are insufficient.
* With fair reference bits, $M=k$ and $t=\lfloor k/4\rfloor$, the bound $D\ge(k/t)^t\ge4^t$ shows that $A_k=2^{o(k)}$ yields a genuine power saving. This last version needs moments of growing order. It is unnecessary for the logarithmic formal exit.
* To avoid assuming independence between overlapping paths, one may omit products containing an unwanted combination of probes and recompute $D$. In [Lasserre and Slot, Definition 4.1](https://arxiv.org/pdf/2409.15965v2#page=16), a sparsified function uses a junction tree of a graphical model. Overlap of Collatz paths alone would give no conditional independence of that kind. Here arbitrary families are allowed directly by (1). The cost of sparsity appears explicitly in $D$.

For fair bits write $\chi_U=\prod_{i\in U}(1-2X_i)$. An equivalent way to test (2) uses **only the signed aggregate**

$$
 D+\sum_{S\ne T\text{ in }\mathcal A}\mathbb E_\nu\chi_{S\mathbin\triangle T}
 \le A_kD .
$$

This identifies the exact mixed estimates to seek with a parity calculation. The same set of start parameters must be used on both sides.

## 3. Shared failures and comparison with the BSD construction

If every bit is a copy of one fair bit, the atom at zero is $1/2$. Thus $\mathbb E K^2\ge D^2/2$ for every choice above. In contrast, let even $M$ bits be half copies of $Y$ and half copies of $1-Y$ with $Y$ fair. The covariance matrix has an eigenvalue $M/4$, but $L=M/2$ identically. For the fair polynomial the generating function becomes $(1-z^2)^{M/2}$, giving $K=O_t(M^{\lfloor t/2\rfloor})$ at fixed $t$. Hence (2) has bounded $A_k$ despite perfect dependencies. Both examples have exactly the same individual marginals.

The proof technique was suggested by [OpenAI's BSD rank paper, §12.7, pp. 771–772](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=771). That argument uses joint relative data, a triple consistency bound and rounding a Hermitian kernel. Here a directed path of certified implications takes the place of the indirect comparison. Projecting the raw adjacency matrix and reading Boolean entries off it would have no justification. We instead project a function evaluated at the one forbidden observation, where lack of a certificate forces a prescribed value.

Three distinctions matter when reading the sources.

* [Definition 4.35, p. 143](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=143) requires equal mean cut length on subchunks and evaluation onto each packed cut, including the dual. None of these hypotheses follows merely from grouping starts into binary columns.
* [Lemma 10.80, p. 725](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf#page=725) bounds expected squared trace and spectral deviations for specific finite words by $C/m$. The proof averages signs using its own form estimates. [`Concentration.lean`](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/C10/Match/Concentration.lean) records unnormalized means and variance bounds for laws. Reading that file alone does not establish Lemma 10.80 or (2).
* [`Coherent.cocycle`, lines 199–231](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/RADCOM/C11/Frames/Cocycle.lean#L199-L231) invokes the triangle property on joint labels. For us the replacement is ordinary transitivity on a **single** $n$. Averaged edges from different starts cannot be joined.

### When an indirect path collapses

As [Mali observed in the priority experiment](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=340d9cd40c244ed1864ac29eb579306a), meetings of actual orbits at fixed $n$ obey a triangle inequality. Define $\tau(A,B)$ as the least maximum of the two clocks of a meeting, or infinity if there is none. If $T^i A=T^j C$ and $T^\ell C=T^m B$ with $j\le\ell$, then $T^{i+\ell-j}A=T^m B$. Interchange the roles for $j>\ell$. Thus

$
 \tau(A,B)\le \tau(A,C)+\tau(C,B).
$

A path made entirely of meetings gives a direct meeting within the **sum** of its edge budgets. In particular every failure of that direct test simultaneously defeats all paths with that budget. A successful direct test does not guarantee a path through an independently prescribed intermediate vertex. An unbounded search on the [complete meeting graph](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-4df4b9f72d#n-4df4b9f72d) allowing the direct edge has exactly the same reachability as the direct relation. This rules out treating the mere presence of many intermediate vertices as independent evidence. The remaining possibilities include proving a new count for those direct meetings or using one-way implications with a proof independent of such a meeting.

## 4. Which steps must see the actual map

Consider $g(n)$ indicating a visit to 5, including the initial state. This label is invariant except at $5\to8$. It has two colors of positive lower density by the [two disjoint predecessor sets](signed-steering.md#3-a-necessary-use-of-small-values). The theorem [`hart_affine_bidirectionality`, lines 55–69](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1) applies to this finitely defective label with the same pair exponent. On infinitely many octaves its true-to-false count exceeds the permitted threshold.

Consequently, if every path only uses shortcut meetings that avoid $5\to8$, every certificate bit is also sound for $g$. On the offending octaves every $g$ disagreement forces **all** the bits to be zero. No choice of projections or product family can give (2) on all late octaves. This argument still holds with extra arrows that preserve $g$. It does not exclude a construction using enough contacts at small values or implications specific to reaching 1.

**A map control.** For $T_5$ with odd step $(3n+5)/2$, divisibility by 5 is invariant. Take positive forms $5n+5$ and $7n+15$. In the direction from the first form, the indicator of reaching 1 never starts true. The normalized slopes are distinct, yet the map has additional cycles. Thus one cannot export the final Hart implication for general forms by changing the constant. This is a control for the general theorem only. For a distinct test restricted to binary columns, [Mali's steering audit](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=79ec78b4901143aab9b0ccc673f17937) takes $8n$ and $8n+5$. Under $T_5$ their normalizations are $n$ and $9n+10$. The invariant $g(x)=\mathbf1_{5\mid x}$ agrees on both original columns for every $n$, although $g$ has a positive density of changes on adjacent integers. This latter example concerns general invariant labels. It does not identify $g$ with the basin indicator. See [Mali's comparison inventory](https://github.com/makmanalp/principia-coordinator/blob/main/docs/CONTROLS.md).

The search `"Hart" "orientation"` in Mali's index found [P-D04](https://principiamathorg.github.io/collatz-approach-rating/#record/P-D04). Queries for `"limited independence" "moments"` and `"Hart" "Krawtchouk"` did not surface a transfer. The moment sources above came from the follow-up literature search. The missing mathematical result is a bound such as (2) for the chosen actual paths.
