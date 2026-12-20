# One selected scale per growing block

[Fixed blocks and profiles](block-minimum.md) · [Scale averaging](scale-average.md) · [Date and class choices](choose-date.md) · [Formal goals](../targets.md) · [Exact pairs](../../checks/changing_blocks.py)

**Sufficient estimate.** Write $B_j$ for the fraction of $1\le n\le 2^j$ with $T^{5j}n$ odd. For arbitrarily large $J$, partition $1,\ldots,J$ into consecutive blocks $I$ of maximum length $o(\sqrt J)$. It would suffice for both official steps to show

$$
 \frac1J\sum_I |I|\min_{j\in I}B_j\le \frac12+o(1).
 \tag{G}
$$

For example, the block length may grow like $J^{1/3}$. One date per block suffices. More generally take **any** nonnegative weights of total $J$ with

$$
 D_J=\max_{t\le J}\left|\sum_{j\le t}(w_j-1)\right|=o(\sqrt J)
$$

and ask for $J^{-1}\sum_j w_j B_j\le 1/2+o(1)$. Giving the full block length to one minimizer gives (G). No upper bound on the individual weights or positive fraction of retained scales is needed.

This is a paper deduction. The upper bound remains open. We use the [scale-average inputs](scale-average.md#1-precise-statement-and-inputs), Leen's clock law for a fixed target, and the predecessor and orbit-weight theorems linked below. The extra argument rules out the extremal profile in [the fixed-block proof](block-minimum.md#5-a-weaker-requirement-than-a-fixed-weight-cap) by comparing two sets of starts which visit the same minimum along different paths.

## 1. What equality would require

The weight of any fixed initial segment of length $k$ is at most $k+D_J=o(J)$, so the bounded-basin limit in [the fixed-block proof](block-minimum.md#1-separate-the-bounded-basins) still holds. Suppose the set $E$ of unbounded starts has density $d>0$. Write $R=2^j$, $L=\log 3$, $b=\log 2$, and use that proof's corrected profiles

$$
 f_j(s)=\frac{\#\{n\le Re^s:n\in E,\ T^{5j}n\text{ odd}\}}{dRe^s}
               +O_d(j^{-1/2}) \qquad (0\le s\le L).
$$

The error is uniform. Put $a(f)=\min_s f(s)$. Take any subsequential weak limit $\rho$ of the **unweighted** empirical laws along the proposed estimates. By [the rotation and scale-average argument](block-minimum.md#3-the-profile-seen-at-a-typical-scale), $\mathbb E_\rho\bar f\ge\log_3 2$, where $\bar f$ is the circle mean. The estimate and the bounded basins give

$$
 \mathbb E_\rho a=\lim_J J^{-1}\sum_{j\le J}w_j a(f_j)
 \le\limsup_J J^{-1}\sum_{j\le J}w_j f_j(0)\le\tfrac12.
$$

The equality follows by summation by parts with error $O_d(D_J/\sqrt J)$, using $|a(f_{j+1})-a(f_j)|\ll_d j^{-1/2}$. The uniform profile correction vanishes in weighted mean because fixed initial segments have vanishing mass.

The [strict concavity argument](block-minimum.md#4-equality-would-require-selecting-a-phase-of-measure-zero) thus forces $\rho$ to be supported on rotations of the periodic extension of

$$
 F(s)=\min\{1-e^{-s}/2,\ 3e^{-s}/2\},\qquad 0\le s\le L.
$$

In particular some sequence $j\to\infty$ has $f_j\to F(\,\cdot-\theta)$ uniformly for a fixed $\theta$ by compactness. Indeed every neighborhood of a support point has positive limiting lower frequency. We rule out even one such sequence.

## 2. A limiting profile determines individual bits on a shell

On the circle of length $L$ let $U=\theta+(0,b)$. For a fixed interval $[u,v]\subset[0,L]$, subtract the two prefix counts and divide by $dR$. Along this sequence the normalized number of odd outputs among escaping starts in $(Re^u,Re^v]$ tends to

$$
 e^v F(v-\theta)-e^u F(u-\theta)=\int_u^v e^s\mathbf 1_U(s)\,ds.
$$

The endpoint errors are $o(1)$ after normalization. The identity follows by differentiating on the two smooth branches and using continuity at both corners. The corresponding count of all escaping starts tends to $e^v-e^u$ by natural density. Splitting at the corners shows that on $R<n\le3R$ all but $o(R)$ escaping starts satisfy

$$
 \mathbf 1_{\rm odd}(T^{5j}n)=\mathbf 1_U(\log(n/R)).
 \tag{1}
$$

For **every fixed** subset $A\subset E$ of natural density $d_A>0$, sample this shell in $A$ with weight $1/n$. Its total weight tends to $d_A L$ by partial summation, and the phase $\log(n/R)$ tends in law to the uniform distribution on $[0,L]$. The weight of the exceptions to (1) is at most $o(R)/R=o(1)$, so (1) still holds with probability tending to one in each such sample.

## 3. Two paths into one escaping minimum

Choose an unbounded whole-orbit minimum $r$ of positive limiting mass. Such an $r$ exists since the minimum law has total mass one and $d>0$. It is odd by minimality. If $3\mid r$, only repeated doublings can precede it, contradicting positive mass. Choose $h\ge3$ with $2^h r\equiv4\bmod 9$, possible since 2 generates the units modulo 9. Then

$$
 q=(2^h r-1)/3>r,\qquad 3\nmid q,\qquad Tq=2^{h-1}r,\qquad T^h q=r.
$$

Write $\tau$ for the first visit to $r$ and put

$$
 c(n)=\sum_{\substack{i<\tau\\T^i n\ {\rm odd}}}
             \log(1+1/(3T^i n)),\qquad
 \delta=\log(1+1/(3q)).
$$

The product of the step ratios gives the exact phase identity

$$
 \log n\equiv\log r+\tau b-c(n)\pmod L.
 \tag{2}
$$

Choose $N>q$ so the portion of $c(n)$ from vertices above $N$ is always less than $\delta/10$ on escaping paths. Indeed [SummableOrbitWeights.bounded](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FSummableOrbitWeights.lean&raw=1) bounds $\sum_x x^{-19/20}$ on any injective finite prefix by $1200003+\sum_{i\ge0}2^{-19i/20}$, [including the initial halving chain](endpoint-tests.md#a-single-low-observation-with-an-improved-cutoff). Multiply by $N^{-1/20}/3$ to bound the indicated portion. Escaping paths are injective.

For $v=r,q$ fix a common $K$ large enough that no start $\le N$ ever visits $x_v=2^K v$. Indeed each such visit leads to $r$, and must precede the first visit to $r$ since a repetition would make the orbit bounded. The finitely many starts that reach $r$ have only finitely many vertices before that visit. Set $A_v=\{n:T^i n=x_v\text{ for some }i\ge0\}$. All predecessors before $x_v$ exceed $N$, so the minimum is $r$ and

$$
 0\le c(n)<\delta/10 \quad(n\in A_r),\qquad
 \delta\le c(n)<11\delta/10 \quad(n\in A_q).
 \tag{3}
$$

Both sets have positive density. Existence follows from [Leen, *Brownian motion in Collatz orbits*, Corollary 1.3](https://doi.org/10.5281/zenodo.23269488). For positivity take an odd predecessor $z=(2^\ell x_v-1)/3$ with $\ell\ge1$ and $2^\ell x_v\equiv4\bmod9$. Then $3\nmid z$, and the ordinary predecessors of $z$ have positive lower density by [the fixed-class predecessor theorem, lines 555–585](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1). The shortcut cannot skip an odd target, so they all belong to $A_v$.

## 4. Matching the two arrival times in a logarithmic shell

Let $P_v$ be the law of $\tau$ in the $1/n$ sample from $A_v$ in §2. We claim

$$
 \|P_r-P_q\|_{\rm TV}=o(1).
 \tag{4}
$$

**One-step shifts.** Label a start by a cemetery symbol outside $A_v$, and by $\tau$ inside. At all the scales between $R$ and $6R$, neighboring starts have the same label apart from $O(R/\sqrt j)$ exceptional pairs. Indeed [adjacent coalescence](endpoint-law.md#1-couple-nearby-starts) applies at $\lfloor j/2\rfloor$, and before then all values are at least $R/2^{\lfloor j/2\rfloor}$, above both fixed targets and $r$ for large $j$. Thus merger preserves both membership and first visit time.

Doubling a start adds one to its finite label and preserves the cemetery symbol. The adjacent pair $2n-1,2n$ gives equal labels for $3n-1,n$ off the exceptional set by taking one step from both. By adjacency again, $3n-2,3n-1,3n$ all carry the label of $n$ with the same order of error. Replacing each $n$ by the pair $2n-1,2n$ or the triple $3n-2,3n-1,3n$ changes total weight $1/n$ by $O(1/n^2)$ per group.

Consequently the unnormalized label measure on $(2R,6R]$ is the one on $(R,3R]$ shifted by one, up to $O(j^{-1/2})$ in total variation. On the other hand $(3R,6R]$ has the label measure of $(R,2R]$ up to that error by tripling. Adding $(2R,3R]$ recovers the original shell. Restrict to finite labels and divide by the original shell mass in $A_v$, which tends to a positive constant. This proves $\|P_v-(+1)_*P_v\|_{\rm TV}\ll_v j^{-1/2}$.

**The common clock law.** By the same Corollary 1.3, the first visit to $x_v$ has the Gaussian clock law on $A_v$. To get $\tau$ add the constant $K$ or $K+h$. For each fixed real $t$ the set in $A_v$ where $\tau\le\mu\log n+t\sigma\sqrt{\log n}$ has natural density $d_{A_v}\Phi(t)$, by squeezing away the constant. Here $\Phi$ is the standard normal distribution function and $\mu,\sigma$ are the [clock constants](scale-average.md#1-precise-statement-and-inputs), with $\mu=2/\log(4/3)$. Partial summation on the shell, where $\log n=\log R+O(1)$, gives the same standard normal limit for $(\tau-\mu\log R)/(\sigma\sqrt{\log R})$ under both $P_v$.

Couple the two clocks by a common uniform quantile. Their difference is $o(\sqrt j)$ almost surely by continuity and strict increase of the limiting distribution function. For fixed $\epsilon>0$ convolve each law with the uniform law on $0,\ldots,\lfloor\epsilon\sqrt j\rfloor-1$. The one-step bound makes the cost $O_v(\epsilon)$ per law. The two convolved laws are $o(1)$ apart in total variation since the coupled intervals differ by a vanishing fraction of their length, bounded by one. Let $\epsilon$ decrease to zero to obtain (4).

## 5. Contradiction at the common date

By (4) we can couple the two shell samples so their clocks agree with probability $1-o(1)$, sampling the starts conditionally on the clocks. Also $\tau\le5j$ with probability $1-o(1)$ since $\mu\log2<5$. Thus their outputs at $5j$ coincide with probability tending to one.

But (2)–(3) place the phase of the $A_q$ sample between $0.9\delta$ and $1.1\delta$ **behind** that of the $A_r$ sample when the clocks agree. With probability tending to $\delta/(2L)>0$ the latter phase is between $\delta/4$ and $3\delta/4$ past the start of $U$. The former then lies outside $U$, since $1.1\delta<\min(b,L-b)$. Equation (1) gives opposite bits on this event apart from probability $o(1)$. This contradicts coincidence and excludes the limiting profile.

Therefore $d=0$. The bounded-basin limit and the upper estimate leave full density in the trivial basin, which implies convergence at every start by [the fixed-class theorem at modulus one](../targets.md#reusable-formal-points-of-entry). The open question is the upper estimate (G) itself.

**Finite control.** For $r=5$, take $h=3$ and $q=13$. The two starts $64q+21=853$ and $64q=832$ both reach 5 for the first time at step 9. Their phases in the shell $(512,1536]$ lie on opposite sides of an arc beginning at the midpoint of the starts in the original coordinate. The [integer and rational checks](../../checks/changing_blocks.py) verify the two first visits, the sign of (2) and the arc separation for 332 targets. These examples concern visits to a target. They assume neither that the target is a global minimum nor that the paths escape.
