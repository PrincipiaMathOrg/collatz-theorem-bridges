# Fixed-degree scores and arbitrary parity tests

**Team paper argument for review · 20 December 2026.** The outside arithmetic input is density-one adjacent coalescence, used through the qualitative [dilation estimates](dilations.md). The threshold application uses [OpenAI, Corollary 4, §6.1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf). We have no construction of a successful family at the stated density. None of the new deductions below has been checked in Lean.

## 1. A possible closing step

Set $N=2^n$, and write the integers $0\le x<N$ as strings of $n$ bits. A test may use any fixed finite number of the following predicates, combined by any Boolean function.

* The sign of a real polynomial of bounded total degree in the bits, with zero counted positive. It may involve all $n$ bits with coefficients depending on $n$.
* The parity of an arbitrary subset of the bits, with no size bound.

**Sufficient construction.** Along an unbounded sequence of $n$, select by such a test at least $c2^n$ starts, for one constant $c>0$. Prove that a $1-o(1)$ fraction of the selected starts reach 1. This would imply **both** `NoNontrivialCycle` and `NoDivergentOrbit`. The test count and degrees must stay bounded along the sequence. A single descent at each selected point does not suffice.

More generally let $f:\mathbb N_{>0}\to[0,1]$ satisfy $f(Tx)=f(x)$ for the shortcut $T$, with an arbitrary value at zero. Write $p_n=\mathbb E_{x<N} f(x)$ and $h_n=f-p_n$ on the cube. For the indicator $G_n$ of any test above we will show

$$
 \mathbb E_{x<N} h_n(x)G_n(x)=o(1). \tag{1}
$$

Thus the successful construction for $f=\mathbf1_{\mathrm{ReachesOne}}$ would force $p_n\to1$ on this sequence. Under failure [`AffineCriterion.reachesOneBool_both_pos_lower_density_of_not_collatz`](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1) bounds $p_n$ away from **both** zero and one, since replacing $[1,N]$ by $[0,N)$ costs at most $1/N$. [`collatz_of_open_steps`](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) then gives full convergence. Under a hypothetical failure, even a fixed positive excess over the global rate along one sequence would contradict (1). The argument can also be used for a single invariant mark with a positive witness of each color, by [`PowerSignedHart.mass_of_witness`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSignedBasin.lean&raw=1).

## 2. Why individual coefficients do not suffice

Let $W_A(x)$ be the product of $(-1)^{\mathrm{bit}_i(x)}$ over $i\in A$. Denote the Walsh coefficients of $h_n$ by $w_n(A)=\mathbb E h_n W_A$, including $w_n(\varnothing)=0$. We prove the following for every **fixed** nonnegative integer $d$.

$$
 \sup_{C\subseteq\{0,\ldots,n-1\}}
 \sum_{|A\mathbin{\triangle} C|\le d}|w_n(A)|^2=o(1). \tag{2}
$$

The supremum allows a different center $C$ at every $n$. In particular the energy in every fixed number of bottom Fourier levels tends to zero. The individual bounds in [the Walsh argument](walsh.md) would lose a growing factor on summing all those coefficients. Majority illustrates the issue. For odd $n$ its individual level-one coefficients have size $\asymp 1/\sqrt n$, but its aggregate level-one energy stays positive.

By orthonormality and duality, (2) amounts to bounding $\mathbb E h_n W_C P$ uniformly over Walsh polynomials $P$ of degree at most $d$ with $\|P\|_2\le1$. Sections 3–5 prove the case $C=\varnothing$ and hence the case of bounded $|C|$ by increasing $d$. Section 6 handles $|C|\to\infty$. These cases suffice by passing to subsequences. Section 7 derives (1) and a separate criterion in terms of independent bit flips.

## 3. Uniform approximation of a Walsh polynomial by ordinary frequencies

Use $x=\lfloor 2^nt\rfloor$ on $[0,1)$. In this section index the Rademacher waves in order of increasing frequency,
$r_j(t)=(-1)^{\lfloor2^{j+1}t\rfloor}$.
Thus $r_j$ gives the bit numbered $n-1-j$ from the units place. All norms here are in $L^2[0,1]$.

**Approximation lemma.** Given $d,\epsilon>0$, there is a finite integer $D$ independent of $n$ such that any Walsh polynomial $P$ of degree at most $d$ has a trigonometric polynomial $U$ with

$$
 \|P-U\|_2\le\epsilon\|P\|_2,
 \qquad
 \operatorname{supp}\widehat U
 \subseteq\mathcal F_D
 :=\Big\{\sum_{s=1}^a\pm 2^{b_s}:0\le a\le D,\ b_s\in\mathbb Z_{\ge0}\Big\}.
$$

The empty sum is allowed. To prove the lemma, induct on degree. Constants are exact. Group every nonconstant Walsh monomial by its largest wave index,

$$
 P=c+\sum_j V_j,\qquad V_j=r_j P_j,\qquad
 |c|^2+\sum_j\|P_j\|_2^2=\|P\|_2^2 .
$$

Here $P_j$ has degree at most $d-1$ and is constant on every cell of length $2^{-j}$ of the dyadic partition. Let $\Pi_l$ project onto the ordinary frequencies $2^l\le|k|<2^{l+1}$, $l\ge0$. We claim

$$
 \|\Pi_l V_j\|_2\le C\,2^{-|l-j|/2}\|P_j\|_2. \tag{3}
$$

* If $l<j$, the primitive of $V_j$ starting at zero vanishes at the endpoints of all the $2^{-j}$ cells. By Cauchy–Schwarz on each cell its norm is at most $2^{-j}\|V_j\|_2$. Differentiating on the Fourier shell costs at most $2\pi\,2^{l+1}$.
* If $l\ge j$, translate by $\tau=2^{-l-2}$ on the circle. For the shell, $|e^{2\pi i k\tau}-1|\ge\sqrt2$. The function $V_j$ is constant on cells of length $2^{-j-1}$, with cyclic values $v_s$. Its squared translation error is $\tau\sum_s|v_{s+1}-v_s|^2\le4\tau\,2^{j+1}\|V_j\|_2^2$. This gives the other half of (3).

For an integer buffer $B$, let $R_j=\sum_{|l-j|\le B,\ l\ge0}\Pi_l$. Each $V_j$ has mean zero. By (3),

$$
 \left\|\sum_j(V_j-R_jV_j)\right\|_2
 \le C'2^{-B/2}\|P\|_2 .
$$

Indeed at frequency shell $l$ the bound is convolution of $(\|P_j\|_2)_j$ with $C2^{-|a|/2}\mathbf1_{|a|>B}$. Take the $\ell^2$ norm over $l$ and use the $\ell^1$ norm of this kernel. This estimate keeps the dimension out of the error.

Choose $B$ making this loss at most $\epsilon\|P\|_2/2$. For some small $\eta>0$ take a Fejér mean $\phi$ of $r_0$ with $\|\phi\|_\infty\le1$ and $\|r_0-\phi\|_2\le\eta$. Let $U_j$ approximate $P_j$ by induction to relative error $\eta$. Since a full period of $\phi(2^jt)$ fits each constant cell of $P_j$,

$$
 \|V_j-\phi(2^j\cdot) U_j\|_2\le2\eta\|P_j\|_2.
$$

Each nonzero frequency belongs to at most $2B+1$ of the $R_j$. Cauchy–Schwarz at each frequency bounds the combined projected error by $2\eta\sqrt{2B+1}\|P\|_2$. Choose $\eta$ making this at most $\epsilon\|P\|_2/2$. The approximant $c+\sum_j R_j(\phi(2^j\cdot)U_j)$ has the required support. A coefficient $k$ with $|k|\le\deg\phi$ in the first factor adds at most $\deg\phi$ signed copies of $2^j$ to a frequency from the inductive step. Projection only discards frequencies. This proves the lemma.

## 4. Choosing dilations that separate all these frequencies

For fixed $D\ge1$ normalize positive members $k$ of $\mathcal F_D$ to $k/2^{\lfloor\log_2 k\rfloor}\in[1,2)$. These normalized values are contained in a **countable compact** subset $K_D$ of $[1,2]$.

To see this, merge equal powers with equal signs and cancel opposite signs until the exponents are distinct. If the largest term has absolute value $2^b$, even the largest possible $D-1$ lower terms can cancel it only down to $2^{b-D+1}$. After normalization each exponent is therefore at most $D$. Take $K_D$ to be the intersection with $[1,2]$ of all sums of $D$ elements of the countable compact set $\{0\}\cup\{\pm2^j:j\in\mathbb Z,\ j\le D\}$. A finite product and continuous summation preserve compactness and countability.

Ratios $k/l\in[1/4,4]$ of nonzero same-sign frequencies belong to the compact countable set
$\mathcal R=\bigcup_{a=-3}^3 2^a K_D/K_D$.
For any fixed $J$ choose $\lambda_1,\ldots,\lambda_J$ in $[1,2)\cap\{2^a3^b:a,b\in\mathbb Z\}$ with every distinct pair ratio outside $\mathcal R$. At each choice a finite union of compact countable forbidden sets has open dense complement. The available scales are dense by irrationality of $\log_2 3$. Consequently for some $c>0$ depending only on these choices,

$$
 \left|\frac{k}{\lambda_i}-\frac{l}{\lambda_j}\right|
 \ \ge\ c\max(|k|,|l|)\qquad
 (i\ne j,\quad k,l\in\mathcal F_D\setminus\{0\}). \tag{4}
$$

For comparable same-sign frequencies use the positive distance from the forbidden ratio set. For opposite signs or a ratio outside $[1/4,4]$ use $1\le\lambda_i<2$. This elementary choice requires no effective estimate for exponential Diophantine equations. The scales are fixed **before** taking $n$ large.

## 5. Vanishing of all fixed-degree energy

Write $H_N(t)=f(\lfloor Nt\rfloor)-p_n$ for $0\le t\le2$. By [§§2–3 of the dilation argument](dilations.md) for each fixed $\lambda=2^a3^b\in[1,2)$,

$$
 \|H_N(\lambda\cdot)-H_N\|_{L^1[0,1]}=o(1).
$$

For a fixed finite product this follows by changing variables for each doubling, tripling and inverse on a bounded interval. Boundedness also gives $L^2$ error $o(1)$. By [§§4–6 there](dilations.md), the inner product of $H_N$ with any fixed ordinary frequency tends to zero.

Take $\|P\|_2\le1$. Replace $P$ by $U$ from §3 at cost $\epsilon$. Discard frequencies $|k|\le A$ from $U$ for a fixed large $A$. Their contribution to the integral is $o(1)$ uniformly by Cauchy–Schwarz on a fixed finite set and $\|U\|_2\le1+\epsilon$. Call the remaining polynomial $V$. Insert a smooth function $0\le\psi\le1$ supported in $(0,1)$ with $\|1-\psi\|_2\le\epsilon$. The cost is at most $\epsilon(1+\epsilon)$ by Cauchy–Schwarz. This cutoff is inserted **before** multiplying two test functions.

Choose the $J$ scales of §4. Replace $H_N(t)$ by the average of $H_N(\lambda_jt)$ for an additional $o(1)$ error. After changing variables, the integral pairs $H_N$ on $[0,2]$ with the average of the kernels

$$
 K_j(u)=\lambda_j^{-1}\psi(u/\lambda_j)V(u/\lambda_j).
$$

Each norm is at most $1+\epsilon$. For $i\ne j$, expansion, two integrations by parts on the smooth amplitude and (4) give

$$
 |\langle K_i,K_j\rangle|
 \le C_{\psi,\lambda}\sum_{|k|,|l|>A}
 \frac{|\widehat V(k)\widehat V(l)|}{\max(|k|,|l|)^2}
 \ll_{\psi,\lambda} A^{-1}\|V\|_2^2 .
$$

The last step uses $2|ab|\le |a|^2+|b|^2$ and sums the remaining reciprocal squares. The averaged kernel therefore has squared norm at most $(1+\epsilon)^2(J^{-1}+O_{\psi,\lambda}(A^{-1}))$. Pair with $\|H_N\|_2\le\sqrt2$. First fix $\epsilon$, then $J$ large, choose the scales and cutoff, then fix $A$ sufficiently large, and finally take $n\to\infty$. Letting $\epsilon$ tend to zero proves (2) for $C=\varnothing$. Multiplication by $W_C$ raises the degree by at most $|C|$, giving every bounded-size center.

## 6. Moving the center to a dense set of bits

This section is only needed to combine parity equations with polynomial thresholds. Let $s=|C|\to\infty$, with $d$ fixed. We use the finite carry operators in [§4 of the Walsh argument](walsh.md). Bit positions again run from the units place upwards.

Take a fixed large $J$ and the distinct scales $\lambda_j=3^j/2^{b_j}$, $b_j=\lfloor j\log_2 3\rfloor$, $0\le j<J$. As in §5, averaging the dilated $H_N$ costs $o(1)$ against any $W_C P$ of norm at most one. To avoid a boundary issue in cross terms, shorten each kernel's interval $[0,\lambda_j)$ to $[0,L_j)$, where $L_j$ is $\lambda_j$ rounded down to a multiple of $\tau=3^J/2^m$ for fixed $m$ large. The loss in its pairing with $H_N$ is at most $\sqrt\tau$ by Cauchy–Schwarz. For every $i,j$, $L_i/\lambda_j$ is a multiple of $2^{-m}$.

For $i<j$, set $h=3^{j-i}$ and $b=b_j-b_i$. Use $x=u/\lambda_j$ in the cross term. Its interval is a union of dyadic cells of length $2^{-m}$ in $[0,1]$. Apart from the bounded prefactor, the integrand is the product of the two modulated polynomials at $\lfloor Nx\rfloor$ and $\lfloor Nhx/2^b\rfloor$. Fix one cell. Its conditional integral is a bilinear form whose entries are

$$
 M_{AB}=\mathbb E\Big[
 W_{C\triangle A}(z)\,
 W_{C\triangle B}\big(\lfloor(hz+c_0)/2^b\rfloor\big)\Big],
 \qquad |A|,|B|\le d,
$$

where the high $m$ bits of $z$ are fixed, its low $L=n-m$ bits are fair and independent, and $c_0$ is independently uniform on $0,\ldots,h-1$. We claim $\|M\|_{2\to2}=o(1)$ uniformly in the cell and $C$ as $s\to\infty$.

### Two bounds on the same matrix entry

Write $P_h,Q_h,D_h$ for the carry matrices denoted by $P,Q,D$ in [the carry calculation](walsh.md). The free positions are $0,\ldots,L-1$. At position $r$, compare membership in the two actual sets
$C\triangle A$ and $(C\triangle B)+b$, where $E+b=\{e+b:e\in E\}$. Equal membership gives $P_h$ preceded by an optional $D_h$. Unequal membership gives $Q_h$ preceded by an optional $D_h$. Fixed upper bits only affect the terminal vector of norm at most one. The operator factors are multiplied from low to high position, acting on that vector from the right.

1. The three-position contraction centered on selected input bits applies even if the two masks differ. Indeed either one of the three factors uses $Q_h$ or their middle factor is $D_hP_h$ and the adjacent factors give a $P_hD_hP_h$ contraction. The input mask has size at least $s-d$. Thus
   $|M_{AB}|\le\exp(-(s-d-m-2)/(96h^2))$.
2. There is additional decay when an extra selected bit has a long empty interval above it. Put $\gamma=\sqrt{1-h^{-2}}<1$. Since $Q_h\mathbf1=0$, $P_h$ preserves the mean and contracts the orthogonal complement by at most $\gamma$, we have $\|Q_h P_h^k\|\le\gamma^k$.

For a fixed row $A$, mark the positions of $(C\triangle A)\cup(C+b)$ in the free range and add the sentinel $L$. Call this set $F$. It has size at most $2s+d+1$. Let $U$ be the positions of $B+b$ in the free range outside $F$. Every $r\in U$ is an unequal-membership position. Until the next position of $F\cup U$ all intervening factors are exactly $P_h$. Write $k_r$ for the number of these intervening positions. The corresponding blocks $D_h Q_h P_h^{k_r}$ are disjoint, so the second bound gives $|M_{AB}|\le\gamma^{\sum_{r\in U} k_r}$.

For $d\ge1$ let $D_F(r)$ be the distance from $r\in U$ to the next strictly higher position of $F$. Each gap of length $k_t+1$ is counted at most $|U|\le d$ times when summing these distances. Hence

$$
 |M_{AB}|\le\gamma^{-d}\prod_{r\in U}\gamma^{D_F(r)/d}.
$$

Take the geometric mean with bound 1. Summing the resulting estimate over all $B$ costs only a polynomial factor. Indeed the sum of $\gamma^{D_F(r)/(2d)}$ over available $r$ is at most $|F|\sum_{a\ge1}\gamma^{a/(2d)}$. There are at most $|F|+m+b$ choices for a bit of $B+b$ inside $F$ or beyond the free positions, each with weight one. Summing products of at most $d$ such weights is $O_{d,h,m,b}((1+s)^d)$. Thus every absolute row sum is bounded by

$$
 O_{d,h,m,b}\left((1+s)^d e^{-s/(192h^2)}\right).
$$

For a fixed column $B$, mark $C\cup((C\triangle B)+b)$ in the free range and add the sentinel. Use extra positions of $A$ outside this set. Their factors are $Q_h$ followed by the same empty runs. The identical bound holds for every absolute column sum. For $d=0$ the first bound alone suffices. Cauchy–Schwarz with the row and column bounds gives the claimed operator norm estimate.

Each cross term now tends to zero for fixed $J,m$, since the total length of the cells is at most one. The kernels have norm at most one. Their average pairs with $H_N$ by at most $\sqrt{2/J}+o(1)$, with the earlier loss $\sqrt{\tau}$. Take $J$ large, then $m$ large, then $n\to\infty$. This proves (2) also for dense centers.

[Exact finite controls](../../checks/check_noise.py) compare 12,880 signed sums against direct counting, verify the empty-run estimates in both orientations and enumerate the bucket laws in §7. These checks do not prove the limiting claims.

## 7. The noise and threshold consequences

For a uniform bit string $X$, form $Y$ by flipping each bit independently with probability $\eta\in(0,1/2)$. By Walsh orthogonality and (2) at the empty center,

$$
 \mathbb E[h_n(X)h_n(Y)]
 =\sum_{A\ne\varnothing}(1-2\eta)^{|A|}|w_n(A)|^2=o(1).
$$

First truncate at fixed degree and then let that degree grow to control the geometric tail. For a binary $f$, the label disagreement probability is therefore $2p_n(1-p_n)+o(1)$ for every fixed $\eta$. An alternative sufficient theorem for the basin is

$$
 \liminf_{\eta\downarrow0}\liminf_{n\to\infty}
 \Pr[\text{no common positive shortcut endpoint for }X,Y]=0 .
$$

Count pairs involving zero as uncertified. One can restrict the available clocks to any explicit search horizon and prove the same upper bound for the larger event of missing the horizon. The order of limits matters. A flip probability tending to zero arbitrarily fast with $n$ could leave every bit unchanged with high probability.

For a bounded test $G$ with values in $\{0,1\}$, write $\mathrm{NS}_\eta(G)=\Pr[G(X)\ne G(Y)]$. Then

$$
 \mathrm{NS}_\eta(G)=2\sum_A(1-(1-2\eta)^{|A|})|\widehat G(A)|^2.
$$

Hence if $\sup_n\mathrm{NS}_\eta(G_n)\to0$ as $\eta\downarrow0$, the Walsh energy outside sufficiently high fixed degree is uniformly small. Truncate there and apply (2), using Cauchy–Schwarz for the discarded part. This yields $\mathbb E h_n W_C G_n=o(1)$ uniformly in the parity mask $C$.

**Where OpenAI's stronger theorem enters.** The raw influence estimate $8d\sqrt n$ misses [the small-influence criterion](walsh.md). [Theorem 1 and Corollary 4, pp. 1 and 10](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf) instead give $\mathrm{NS}_\eta\le8\sqrt2\,d\sqrt\eta$ for any degree-$d$ polynomial threshold, uniformly in $n$, with positive sign at zero. The [Lean source, lines 95–125](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/Combinatorics/GotsmanLinial/Main.lean#L95-L125) supplies the influence estimate. The paper uses [Diakonikolas, Raghavendra, Servedio and Tan, §7.1, equation (14)](https://arxiv.org/pdf/0909.5011v2) to pass to independent noise.

For clarity, at $\eta=1/q$ with $q\ge2$, assign each variable independently to a uniform one of $q$ buckets and multiply its bucket sign by an independent fair sign. A uniform single bucket flip gives independent flips at rate $1/q$, independent of the resulting uniform input. The substituted polynomial, multilinearized on the cube, has degree at most $\min(d,q)$. The mean probability of a change equals its expected total influence divided by $q$, at most $8d/\sqrt q$. Constants contribute zero. Monotonicity in $\eta\le1/2$ follows from the Walsh formula. Taking $q=\lfloor1/\eta\rfloor$ gives the general bound.

Any bounded number of these threshold predicates combined by a Boolean function is uniformly noise stable by the union bound. To add $r$ arbitrary parities, fix their $r$ answers and expand the indicator of that answer pattern as a product of $r$ factors $(1\pm W_A)/2$. This leaves at most $2^{2r}$ terms, each a parity times a uniformly noise-stable test with bounded coefficient. Their correlations all tend to zero. This proves (1).

The [low-bit averaging argument](low-boundary.md) lets one first read an arbitrary suffix of $o(n)$ bits and then choose the tests separately for each suffix, with uniform bounds on the number of tests and the degrees. Indeed, replacing $f$ by its average over the suffix costs $o(1)$ against every bounded test. Then average the separate tests over suffixes and apply (1) uniformly. This uses Leen's stronger bound on translated pairs.

## 8. A concrete event with a finite clock

Put $F_n(x)=1$ when $0<x<2^n$ and a shortcut iterate through time $5n$ equals 1, and zero otherwise. There is an explicit reason to work with this mark even though the clock depends on the bit length. [Leen, *Brownian motion in Collatz orbits*, Theorem 1 and Corollary 1.1](https://doi.org/10.5281/zenodo.23269488) give the natural density $p$ of starts with minimum 1 and a tight normalized time to the minimum, centered at $2\log x/\log(4/3)$ on scale $\sqrt{\log x}$. For $x<2^n$ the center is at most $(2\log 2/\log(4/3))n<5n$. The strict inequality follows from $4<(4/3)^5$. Thus the fraction reaching 1 only after this clock is $o(1)$. Consequently $\mathbb E|F_n-f|=o(1)$ for the basin indicator. This applies the invariance argument to $f$ first. The clock-limited label need not itself be invariant.

For every fixed flip rate $0<\eta<1/2$, the two marginals are uniform. Section 7 then gives

$$
 \Pr[F_n(X)=F_n(Y)=1]\longrightarrow p^2,\qquad
 \Pr[F_n(Y)=0\mid F_n(X)=1]\longrightarrow 1-p .
$$

The conditioning mass stays positive by [`PowerSignedHart.mass_of_witness`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSignedBasin.lean&raw=1) at 1. Hence it would suffice to prove

$$
 \liminf_{\eta\downarrow0}\liminf_{n\to\infty}
 \Pr[F_n(Y)=0\mid F_n(X)=1]=0. \tag{5}
$$

Only starts already certified to hit 1 by time $5n$ appear on the conditioning side. The challenge is to preserve a hit on a randomly perturbed neighbor at a fixed positive flip rate before taking the outer limit. A bound only for one changed digit, or a bound on the typical time to an unspecified minimum, does not establish (5).

The argument does not handle a growing number of arbitrary parity answers or unbounded polynomial degree. The positive-density certificate, the general endpoint estimate and the finite-clock test (5) are separate open alternatives.
