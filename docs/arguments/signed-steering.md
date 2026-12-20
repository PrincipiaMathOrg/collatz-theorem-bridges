# What two opposite steering paths would have to prove

**Target** · [P-D04](https://principiamathorg.github.io/collatz-approach-rating/#record/P-D04), `AffineCriterion.collatz_of_affine_rare_orientation`. Both official steps follow.<br>
**Status** · Paper deduction and open estimate. This alternative to [the S54 clock](../../cards/paired-clock.md) uses the same pairs. It needs no first-hit-time estimate. There is a rigorous obstruction to using only large values.

## 1. Charge the sign of each change

Use $T(2n)=n$, $T(2n+1)=3n+2$, $A(t)=81t+2$ and $B(t)=9A(t)+2$. For an invariant binary label $f$ put $d(s)=f(A(s))-f(B(s))$. The value of interest is $f(n)=1$ if $n$ ever hits 1 and 0 otherwise.

In [rStation 345, theorem and proof](https://rstation.ai/problems/collatz/papers/345), fix $0<\beta<1$, write $X=2^N$ and $I_N=[X,2X)\cap\mathbb N$. Except for $O_\beta(X^{1-\eta})$ inputs in $I_N$ for some $\eta>0$, there is a path of at most $5N$ moves from $(A(t),B(t))$ to equal values. Apply $T$ simultaneously or replace just the first value $z=1+2^{14}v$ by $3z-1$, charging $s=128v\le X^\beta$. This gives a smaller witness after a disagreement. Reuse of one witness by many inputs defeats simple counting.

Two details of the proof allow a second path and a two-sided range for $s$. These are deductions from the estimates in the paper.

* Mark the second arm instead. In the steering blocks the mark has odd slope on the remaining parameter. Each of the two specified 16-bit words for its value still has probability $2^{-16}$. Their gains in the marked slope exponent are $+1,-1$. Select the sign pulling toward the other slope. The drift $-2^{-16}$ for gaps above 33, the bound on the normalized offset after a swap, and the ordinary fusion steps use neither the initial order of the slopes nor the identity of the mark. The count after the physical prefix already includes either pivot. Take the union of the two exceptional sets.
* In the physical prefix estimate (2), based on [Inselmann, Theorem 2.18](https://arxiv.org/pdf/2402.03276v3), the paper takes $\gamma=\beta/3$ and tolerance $\tau<\gamma/10$. All prefix values are at least a constant times $X^{\gamma-\tau}$, and both final prefix values are at least $X^{\gamma-2\tau}$. The later blocks use at most $LdN$ ordinary moves where $Ld<\gamma/2$. Each loses at most a factor two. Replacements only increase the value. Hence all later values exceed $X^{\gamma/4}$ for large $N$. As $s=(z-1)/128$, all charges are at least $X^\alpha$ for $\alpha=\beta/24$. The fixed-length verification paths for each replacement also stay above every fixed threshold eventually.

For each doubly covered $t$ choose two such paths. Let $a_{ts}$ and $b_{ts}$ count the uses of $s$ on the first-marked and second-marked paths. By the [two exact identities](../../cards/paired-clock.md#a-source-of-such-pairs), the label lost at a jump is $d(s)$. Ordinary steps change neither label. Telescoping to equal endpoints gives

$$
 d(t)=\sum_s a_{ts}d(s)=-\sum_s b_{ts}d(s),\qquad
 d(t)^2=-(a_t\cdot d)(b_t\cdot d).
$$

Thus only opposite signs can sustain a discrepancy. The product uses the actual pair of paths from the same $t$. Independent samples would lose the identity.

## 2. A finite comparison that would suffice

Set $J_N=\{\lfloor\alpha N\rfloor,\ldots,\lfloor\beta N\rfloor\}$. Build a finite graph by following the first $5j$ shortcut steps from $A(s),B(s)$ for **every** $s\in I_j$, $j\in J_N$. Treat every traversed edge as undirected. A common vertex at any two clocks identifies components. This choice of lengths is a concrete trial. Any other explicit family of finite shortcut paths is valid for the conditional implication.

Assign one bit $u_C$ to each component $C$. Write $z_s=u_{[A(s)]}-u_{[B(s)]}$ and

$$
 E_N(z)=\frac{1}{|J_N|}\sum_{j\in J_N}2^{-j}\sum_{s\in I_j}z_s^2,\qquad
 Q_N(z)=-2^{-N}\sum_{t\ \mathrm{doubly\ covered}} (a_t\cdot z)(b_t\cdot z).
$$

**Open comparison.** Find choices of the paths as above, for all sufficiently large $N$, and numbers $\rho_N\ge0$ tending to zero such that

$$
 Q_N(z)\le \rho_N E_N(z)
$$

for every such binary assignment. It even suffices to test assignments with $(a_t+b_t)\cdot z=0$ and $|a_t\cdot z|\le1$ for all covered $t$. Actual invariant labels always qualify. No uniform choice of the label across different $N$ is required in the test.

**Implication.** Write $D_N=2^{-N}\sum_{t\in I_N}d(t)^2$. Substitution of the true label gives

$$
 D_N\le C2^{-\eta N}+\rho_N\max_{j\in J_N}D_j.
$$

For any fixed $R>0$, eventually $j\ge\alpha N/2$, $j<N$ and $\rho_N(2/\alpha)^R\le1/2$. Choose $K$ large enough for the finitely many initial values and $C2^{-\eta N}\le K N^{-R}/2$. Induction gives $D_N\le K N^{-R}$ for positive $N$. Both slopes are odd and distinct. Choose $R$ larger than the exponent supplied by [`AffineCriterion`, lines 94–102](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1). Each oriented count is bounded by $2^N D_N$, which meets its threshold eventually. This uses the logarithmic criterion directly. S08's stronger power of $X$ is unnecessary.

**A weaker sufficient bound.** If $B$ is the exponent for this pair in the cited affine criterion, even $\limsup\rho_N<\alpha^B$ suffices for the actual label. Choose $R>B$ and $0<\delta<\alpha$ with $\limsup\rho_N<(\alpha-\delta)^R$. Use $j\ge(\alpha-\delta)N$ and a constant strictly below one in the induction. This gives $O(N^{-R})$, which eventually beats the required threshold. The vanishing version needs no numerical value of $B$.

**General tool.** For all real $u$, the stronger test is a finite quadratic-form comparison. Let $P$ be the component incidence matrix, so $z=Pu$ and $E_N(Pu)=u^\top L u$ for the weighted graph of the lower pairs. With $a,b$ the two count matrices, the test asks that

$$
 \rho_N L + 2^{-N-1}P^\top(a^\top b+b^\top a)P
$$

be positive semidefinite. [Batson, Spielman and Srivastava, Theorem 1.1](https://arxiv.org/pdf/0808.0163#page=2) permits replacing $L$ by a reweighted subgraph on at most $\lceil c(n-1)\rceil$ edges for $n$ vertices and fixed $c>1$. Its quadratic form lies between $L$ and $((\sqrt c+1)/(\sqrt c-1))^2 L$. This constant loss preserves a vanishing factor. Sparsification controls the denominator only. The missing result is the one-sided upper bound for the signed product.

## 3. A necessary use of small values

**A graph omitting the shortcut $5\to8$ at every sufficiently large level cannot pass**, even with the two extra row restrictions above. Let $g(n)$ indicate that the orbit ever hits 5. It is invariant on every shortcut edge except $5\to8$. Both colors have positive lower density. Indeed the predecessors of 5 and of 85 are disjoint since $5\to8$ and $85\to128$ subsequently enter powers of two. Both targets are odd and prime to 3, so apply [`ProgressionDensity.predecessor_progression_lower_density`, lines 552–558](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) at modulus 1. Ordinary and shortcut paths hit the same odd targets.

All upper telescoping and fixed verification paths in §1 avoid 5 eventually. Under the omission, $g$ also defines a valid lower component coloring. The same induction forces $D_N(g)=O_R(N^{-R})$ for every $R$. This contradicts [`hart_affine_bidirectionality`, lines 55–69](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1), which applies to finitely defective labels and forces each direction above a fixed inverse logarithmic threshold infinitely often. The same argument applies separately to each fixed $a=(4^r-1)/3$ with $r\ge2$, $3\nmid r$, using a distinct member as the disjoint target.

The graph in §2 can detect the difference. At $s=17536$, $j=14$, the two starts first hit 1 after 46 and 68 steps. Exactly one visits 5. Their first $5j=70$ steps put them in the same component. This finite example tests the obstruction only. A bound on the signed product over the entire band remains open.

[Integer checks](../../checks/paired_clock.py) · [Papers and queries](#4-source-trail)

## 4. Source trail

Mali's local search `lit local` with `"PowerPairedClock"` returned [the least-time argument](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-9a3717948c#n-9a3717948c) and the [lag obstruction](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-ab326e7c12#n-ab326e7c12). The query `"power-smaller"` found [the literature note on paper 345](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-99673c457d#n-99673c457d). The query `"Hart" "bidirectionality"` found P-D04 and [the formalization note](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-c607d444ff#n-c607d444ff). The sparsification result was checked separately in the primary paper.
