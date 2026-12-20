# How few scales need good estimates?

[Adaptive comparisons](adaptive-pairs.md) · [Moment test](../../cards/path-moments.md) · [Exact finite checks](../../checks/sparse_scales.py) · [Official goals](../targets.md) · [Survivor test](../../cards/adjacent-survivors.md)

**Paper deduction.** A uniform upper bound on every late dyadic octave can be replaced by estimates on a very sparse set. This page proves two implications. Neither required upper bound for the true Collatz labels is known.

* For adjacent labels one can use isolated scales, for instance just $k=2^j$ with a square-root saving.
* For a finite menu of ordered affine comparisons it suffices to test short intervals around those scales. The pair may vary between tests. [Section 5](#5-from-a-finite-menu-to-the-adjacent-estimate) gives the exact quantifiers for this version.

Here $k$ indexes the octave $I_k=[2^k,2^{k+1})\cap\mathbb N$. Use the continuing shortcut $T$ and write $f$ for the indicator of reaching 1. All unmarked logarithms are natural.

## 1. The adjacent target

Define

$$
 A_k=2^{-k}\#\{x\in I_k:f(x)\ne f(x+1)\}.
$$

Fix $0<\alpha\le1$, $0<c<0.9$, $\epsilon>0$. For every sufficiently large integer $N$ find **one** integer $k$ with

$$
 cN^\alpha\le k\le0.9N,\qquad
 A_k\ll k^{-1/(2\alpha)}(\log k)^{-5/2-\epsilon}.
 \tag{1}
$$

This would prove **both** open steps. With $\alpha=1$ and $c=0.4$, it is enough to prove $A_k\ll k^{-1/2-\delta}$ for any fixed $\delta>0$ just at $k=2^j$. Take the largest such $k\le0.9N$. With $\alpha=1/2$ and $c=0.4$ it is enough to prove $A_k\ll k^{-1-\delta}$ just at $k=2^{2^j}$.

The [existing square-root criterion](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAdjacentSqrtSaving.lean&raw=1) uses every sufficiently late octave. Its [dilation lemma](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAdjSqrtDilation.lean&raw=1) and [chaining argument](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAdjSqrtChain.lean&raw=1) motivate the proof. The new choice is to stop when the **multiplicative part** first crosses the chosen scale. This keeps all necessary label comparisons in a bounded neighborhood of that one scale.

## 2. First crossing and its cost

Take $k$ in the range in (1), set $K=k-6$, $\lambda=2^{K-N}$ and consider integers $2^N\le x<4\cdot2^N$. Let $a_s$ count the odd inputs among the first $s$ steps. Write

$$
 \beta_s=3^{a_s}2^{-s},\qquad
 T^s x=\beta_s x+R_s,\qquad
 R_s=\frac12\sum_{i=1}^s \mathbf1_{\rm odd}(T^{i-1}x)\,\frac{\beta_s}{\beta_i}.
 \tag{2}
$$

These are exact by iterating the affine maps. At the first $s$ with $\beta_s\le\lambda$ we have $\lambda/2<\beta_s\le\lambda$ and $0\le R_s\le s/2$. The same statements hold at any positive threshold below 1.

Put $\gamma=1-(\log_2 3)/2>0$. Apart from $O(2^N N^{-8})$ inputs, this first crossing exists by $13N$ steps and satisfies

$$
 \left|s-\frac{N-K}{\gamma}\right|\ll\sqrt{N\log N},
 \qquad
 \left|a_s-\frac{N-K}{2\gamma}\right|\ll\sqrt{N\log N},
 \qquad R_s\ll\log N .
 \tag{3}
$$

**Why the estimates survive beyond the first $N$ parity bits.** Use integer levels starting at $m=N$. If $K\ge0.82m$, take the next level $m'=K$ and stop the list. Otherwise take $m'=\lceil0.90m\rceil$ and continue. For all large $N$, each drop $m-m'$ lies between $0.08m$ and $0.18m$. For the final step this uses $K\le0.9N$ initially and $K/m<0.82/0.90$ after a nonfinal step. The sum of the starting levels is at most $12.5N$.

At each level consider the first crossing of $2^{m-N}$, using time zero at $m=N$. Its value $y$ will be below $5\cdot2^m$ as long as its time is at most $13N$, by (2) and $2^K/N\to\infty$. Among integers $0\le y<5\cdot2^m$, all but $O(2^mN^{-30})$ have the following property. Every subinterval of $\ell$ of the next $m$ parity bits has odd count within $4\sqrt{\ell\log N}$ of $\ell/2$. Indeed the [parity bijection](column-count.md#1-binary-parity-and-odd-bases) gives independent fair bits under this uniform count. The exponential moment of a centered bit is $\cosh(t/2)\le e^{t^2/8}$, giving tail at most $2N^{-32}$ per subinterval by exponential Markov. There are at most $N^2$ subintervals.

The actual $y$ need not have this uniform law. For any fixed $y$ at the first crossing of $2^{m-N}$ by time $13N$, there are only $O(N^2 2^{N-m})$ possible initial $x$. For each time the factor-two slope interval determines at most one odd count, since the next candidate multiplies the slope by 3. Then (2) puts $x$ in an interval of length $O(N2^{N-m})$. Sum over the times. Thus the excluded $y$ cost only $O(2^N N^{-28})$ initial inputs at each level. This argument bounds preimages directly from the original start and avoids multiplying losses across levels.

From any retained $y$ the next $m$ steps have log-base-two slope change $-\gamma m+O(\sqrt{m\log N})$, strictly less than $-0.18m$ for large $N$ since $m\ge K\gg N^\alpha$. They therefore cross the next threshold within $m$ steps. By induction all level times are at most $13N$, with total exceptional count within the stated budget. Over the actual $u$ steps between consecutive crossings the log change is also $-(m-m')+O(1)$ by the factor-two overshoot bound. Hence

$$
 u=(m-m')/\gamma+O(\sqrt{m\log N}).
$$

The sum of $\sqrt m$ over the levels is $O(\sqrt N)$ by geometric decrease. This proves the time estimate in (3), and the slope at the last crossing gives the odd-count estimate.

Finally the last stage lasts at least $0.08m-1$ steps since no step reduces the slope by more than a factor two. For $\ell\ge H=\lceil5000\log N\rceil$, any suffix of this stage of length $\ell$ has log-base-two slope change at most $-\gamma\ell/2$ by the same subinterval estimate. Its slope ratio is at most $N^{-3}$. For an index $i$ before the last stage, $\beta_s/\beta_i\le 2^{K-m}$ by first crossing of the preceding threshold, also at most $N^{-3}$. In (2) only the last $H$ terms need the trivial bound one. This proves the remaining estimate in (3).

## 3. Comparing two nearby slopes in size

For real $1\le r<2$ and $1\le u<2$ put $F_{N,r}(u)=f(\lfloor r2^N u\rfloor)$. There exists $1\le r'<2$ depending on $N,k,r$ such that

$$
 \|F_{N,r}-F_{K,r'}\|_{L^1[1,2]}
 \ll N^{-8}+\sqrt N(\log N)^{3/2}A_k.
 \tag{4}
$$

To see this, put $p=\lfloor(N-K)/(2\gamma)\rfloor$ and choose the integer $t$ making $r'=r3^p2^{-t}/\lambda$ lie in $[1,2)$. Write $\beta_*=3^p2^{-t}$. Both $\beta_*$ and any retained $\beta_s$ lie in $[\lambda/2,2\lambda]$. Set $x=\lfloor r2^N u\rfloor$. An exceptional input in (3) has a preimage in $u$ of length at most $2^{-N}$.

We compare $f(x)=f(T^s x)$ to $f(\lfloor\beta_s x\rfloor)$ by testing adjacent labels at displacements $0,\ldots,O(\log N)$ using (3). Next connect $\beta_s$ to $\beta_*$ by multiplying or dividing by 2 or 3. Each exponent moves monotonically to its target. The path can stay inside $[\lambda/2,3\lambda]$. Indeed if the multipliers all increase the number, or all decrease it, the endpoints suffice. Otherwise read the path in the direction using factors 3 and $1/2$. While both remain, triple at or below $\lambda$ and halve above $\lambda$. Once one type runs out the rest is monotone.

For each slope $\beta$ on such a path put $v=\lfloor\beta x\rfloor$.

* Halving gives $\lfloor v/2\rfloor$. If $v$ is odd, compare with $v-1$ before using exact doubling.
* Tripling gives $3v+e$ with $e\in\{0,1,2\}$. Use $f(v)=f(2v)$ and $f(2v+1)=f(3v+2)$, testing adjacent changes at $2v,3v,3v+1$ as needed. Inverse moves use the same comparisons backwards.
* At the last slope, replacing $\lfloor\beta_*x\rfloor$ by $\lfloor r'2^K u\rfloor$ costs at most one adjacent test since $\beta_*<1$.

Every test is at a position $b\lfloor\beta x\rfloor+e$, with $b\in\{1,2,3\}$ and $|e|\ll\log N$. All such positions lie in $[2^{K-2},2^k)$ for large $N$. The number of adjacent changes on this whole interval is at most $8\cdot 2^k A_k$. Indeed a change at $v\in I_j$ with $j<k$ forces a change somewhere from $2^{k-j}v$ through $2^{k-j}(v+1)-1$ by exact doubling, and these intervals are disjoint for fixed $j$.

For a fixed test a position has $O(1/\lambda)$ possible $x$, so the cost in $u$-measure is $O(A_k)$. Count the **union of slopes** over all retained inputs. By (3) and monotonicity the exponent of 3 ranges over $O(\sqrt{N\log N})$ integers. For each one only a bounded number of exponents of 2 can keep the slope in the indicated factor-six interval. This accounts for every path, including when its length and order depend on $x$. For fixed $N,k,r$ this one union accounts for every choice, so no conditional law of an encountered slope is needed. Summing over the displacements proves (4).

## 4. From one comparison per scale to both official steps

Under (1), the right side of (4) is $O((\log N)^{-1-\epsilon})$. Starting at $N$ with $r=1$, iterate (4) until the current scale is below a fixed large $M$, retaining its new multiplier in $[1,2)$. Each scale falls by a factor at most $0.9$, so the accumulated error is $O((\log M)^{-\epsilon})$, uniformly in the starting $N$. Indeed the logarithms of the scales taken in reverse order increase at least by $\log(1/0.9)$ per step.

Thus for every $\delta>0$ there is a finite $J$ such that every sufficiently late $F_{N,1}$ is within $\delta$ in $L^1$ of a binary function constant on at most $J$ intervals. The final scale below $M$ gives such a function with $J=2^{M+2}$. In particular $A_N\to0$. Translate by $2^{-N}$ in $u$ and compare the two approximating functions, which differ only within $2^{-N}$ of their boundaries. More precisely $A_N\le2\delta+(J+1)2^{-N}$ including the endpoint cell.

Suppose an open step fails. By [the formal lower-density result, lines 31–35](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1), both colors of $f$ have positive lower density, say at least $\eta>0$ at all large cutoffs. Write $H(Y)=\sum_{1\le x\le Y} f(x)$. Since $A_N\to0$, the count of adjacent changes through $Y$ is $o(Y)$ by summing octaves. Exact invariance gives

$$
 H(2Y)=2H(Y)+o(Y),\qquad H(3Y)=3H(Y)+o(Y).
$$

For the first equality group $2v-1,2v$ and use $f(2v)=f(v)$. For the second group $3v-2,3v-1,3v$ and use $f(3v-1)=f(2v-1)$, then adjacency. These identities follow from [shortcut invariance at every positive input](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBasin.lean&raw=1).

Pass to a subsequence along which $2^{-N}H(2^N y)$ converges uniformly on compact positive intervals, using linear interpolation and the unit Lipschitz bound. The limit $G$ satisfies $G(2y)=2G(y)$ and $G(3y)=3G(y)$. Continuity and density of $2^{\mathbb Z}3^{\mathbb Z}$ in the positive reals give $G(y)=p y$ with $\eta\le p\le1-\eta$. Therefore on every subinterval of $[1,2)$ the integral of $F_{N,1}$ differs from $p$ times the length by $o(1)$ uniformly in the endpoints. Any binary function constant on at most $J$ intervals then has distance at least $\eta-o(1)$ from $F_{N,1}$ for fixed $J$. This contradicts the approximation with $\delta<\eta/2$ and proves the implication.

The [formal summability criterion](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionSummable.lean&raw=1) gives a separate exit when $\sum_k A_k<\infty$. Indeed the cumulative count through $2^i$, divided by $2^i$, is bounded by $\sum_{j\le i}2^{j-i}A_j$, summable by exchanging nonnegative sums. The sparse hypothesis (1) does not assume this summability. The proof above uses the positive lower densities directly.

### A smaller logarithmic saving also works

Only the **sum** of the errors in (4) along the decreasing scales matters. For $\alpha=1$ replace the bound in (1) by

$$
 A_k\ll k^{-1/2}(\log k)^{-5/2}(\log\log k)^{-1-\epsilon}.
$$

Each cost is $O((\log N)^{-1}(\log\log N)^{-1-\epsilon})$. These have uniformly vanishing tails by the same spacing of $\log N$ and the integral test.

For $0<\alpha<1$ it even suffices to have

$$
 A_k\ll k^{-1/(2\alpha)}(\log k)^{-3/2}(\log\log k)^{-1-\epsilon}.
$$

Put $b=(1+\alpha)/2$. If $k>N^b$, the cost is $O(N^{-(1-\alpha)/(4\alpha)})$, summable along geometrically decreasing scales. Otherwise the cost is $O((\log\log N)^{-1-\epsilon})$ and the step decreases $\log\log N$ by at least $|\log b|$, since $K=k-6\le N^b$. The subsequence of those latter steps therefore also has uniformly vanishing tails. All other arguments are unchanged.

## 5. From a finite menu to the adjacent estimate

Fix $\alpha,c$ as in (1), the [finite menu of ordered pairs](adaptive-pairs.md#1-precise-sufficient-estimate) and a positive integer $L$. There exist finite $B,C>0$ for which the following suffices.

For each sufficiently large $N$ choose one $k$ with $cN^\alpha\le k\le0.9N$. In the interval of integer scales

$$
 |i-k|\le C\log k
$$

require every contained block of $L$ consecutive scales to have **at least one** scale $i$ and **one** ordered pair $(P,Q)$ from the menu with

$$
 \#\{n\in I_i:f(P(n))=1,\ f(Q(n))=0\}\le 2^i i^{-B}.
 \tag{5}
$$

For instance, at $\alpha=1$ and $c=0.4$, one may use only intervals of radius $Cj\log 2$ around $k=2^j$. With $\alpha=1/2$ and $c=0.4$ one may center them at $k=2^{2^j}$. In either case the inspected scales have asymptotic density zero. The [moment test](../../cards/path-moments.md) at any one fixed integer order greater than $B$, with uniform constants on these tests, supplies (5). One can avoid extracting $B,C$ by treating arbitrarily large fixed choices of both.

**Transfer to a common pair.** Make the [nested-tail construction](adaptive-pairs.md#4-a-common-witness-on-consecutive-scales), including reversed copies of every pair whether or not both directions are in the menu. It produces a fixed pair $U(t)=w_0+d3^H t$, $V(t)=3U(t)-1$ and a constant $D$ with the following property. On any sufficiently late octave $I_\ell$ of $t$ such that $|\ell-k|\le C\log k-D$, the **unsigned** disagreement count for $U,V$ is $O(2^\ell k^{-B})$.

Indeed each discrepancy selects a phase $\theta$ and a block $q,\ldots,q+L-1$ as in that construction. The difference $q-\ell$ is bounded independently of the scale since $U$ is fixed. Choose $D$ large enough to put this entire block inside the test interval. Pick the successful scale $q+j$ and pair there. If the labels on $U,V$ are $(1,0)$, use the direct copy for that pair. If they are $(0,1)$, use its reversed copy. Either way the original tested order has a true-to-false disagreement at the row produced. Each copy is injective, and there are only boundedly many choices of phase, block offset, pair and sign. The bound follows by adding (5) for these choices, using $2^{q+j}\asymp2^\ell$ and $q+j\asymp k$.

**Explicit loss of scales.** The normalized slopes of $U,V$ are odd and distinct. Use [`exists_steering_guarantee`, lines 1164–1166](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionSteer.lean&raw=1) and [the exact `adj_bound`, lines 454–483](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1). Put $W=M_0 2^{L_1}$, $F=C_{\rm map}\ge1$ and write $0<\xi<1$ for the survival factor there. For $J\ge1$ and $2F^{2J}\le 2^k$ this bounds

$$
 A_k\le C_{\rm surv}\xi^J(1+2^{-k}W^J)
 +2JW^J2^{-k}
 \#\{t\in[\lfloor2^k/F^J\rfloor,\lceil2^k F^J\rceil]: f(U(t))\ne f(V(t))\}.
$$

Take $R=1+1/(2\alpha)$, $J=\lceil E\log k\rceil$ with $E>R/|\log\xi|$, and choose

$$
 C>E\log_2 F+1,\qquad B>R+E\log(WF)+1.
$$

The size condition holds eventually. Each needed octave is within $J\log_2 F+2$ of $k$, so the common-pair bound applies throughout for large $k$. Summing the dyadic lengths costs $O(2^k F^J)$. Thus $A_k\ll \xi^J+J(WF)^J k^{-B}\ll k^{-R}$, which supplies (1).

## 6. A criterion for larger gaps

Here is an explicit trade between sparsity and accuracy. Take a strictly increasing sequence of positive integers $k_j$ with $\log k_{j+1}=o(k_j)$. It suffices that

$$
 \sum_j \sqrt{k_{j+1}}(\log k_{j+1})^{3/2} A_{k_j}<\infty. \tag{6}
$$

For each large $N$ use the largest $k_j\le0.9N$. Then $N<(10/9) k_{j+1}$ and $K=k_j-6$ satisfies $K/\log N\to\infty$. This last fact suffices for §§2–3. It gives $2^K/N\to\infty$, $\sqrt{m\log N}=o(m)$ at all levels, and final stage length greater than $5000\log N$. These were the uses of $k\ge cN^\alpha$. The next comparison begins at $K<k_j$, so each selected index occurs at most once in the chain. Thus (4) sums to a tail of (6) plus $O(M^{-8})$ while the scales remain at least $M$. The starting index of that tail goes to infinity with $M$. Section 4 applies.

For example $k_{j+1}=\lfloor e^{\sqrt{k_j}}\rfloor$ starting sufficiently far out and $A_{k_j}=O(2^{-\delta k_j})$ for any $\delta>0$ suffice. In this example the tested *inputs* lie in $[2^{k_j},2^{k_j+1})$, one octave at each selected index.

For the menu version of §5 use intervals $|i-k_j|\le C\log k_{j+1}$, requiring a successful comparison on one scale per contained block of length $L$ with count at most $2^i k_{j+1}^{-B}$. In the steering proof use $J=\lceil E\log k_{j+1}\rceil$ and choose the constants by the same formulas with $R=2$. Since $J=o(k_j)$, the size condition holds, all needed dyadic indices are comparable with $k_j$, and the finite offsets are absorbed by the extra margin in $C$. The proof gives $A_{k_j}\ll k_{j+1}^{-2}$, sufficient for (6). This version asks for a stronger count on the intervals retained.

The still missing result is an upper bound such as (1) or (5) **on the actual labels**. The finite checks test the crossing identities, the placement of adjacent tests and rounding. Of the 20,480 cases, 13,159 first crossed after the initial $N$ parity bits. In the script `n` and `k` denote $N$ and $K$. These checks do not establish either upper bound. No new Lean proof is claimed.
