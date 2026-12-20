# Which binary digits can change a Collatz invariant?

**Paper argument for review · 20 December 2026.** This is a team application of [uniform Fourier cancellation from two dilations](dilations.md). The estimate on the low bits and the reductions below use external mathematical inputs. The estimates on the remaining bits and on the entropy of the actual basin are open. No Lean build or proof of either official step is claimed.

## 1. A sufficient estimate and the exact Lean endpoint

Two extensions have separate arguments. [Low boundary](low-boundary.md) treats small influence on the high bits after discarding any $o(n)$ low bits, using a stronger translation theorem. [Noise sensitivity](noise.md) treats bounded-degree threshold tests together with arbitrary parity equations and gives a finite-clock criterion. The proof here isolates what already follows from the direct translation bound and individual Walsh coefficients.

Let $T$ halve even integers and map odd $x$ to $(3x+1)/2$. Set $N=2^n$. Let $f$ be a $\{0,1\}$-valued function with $f(Tx)=f(x)$ on positive integers. Give $f(0)$ any Boolean value. Write $p_n$ and $v_n=p_n(1-p_n)$ for the mean and variance on $0\le x<N$. Denote bitwise exclusive or by $\oplus$. Number bits from zero at the units place. Define

$$
 I_{n,i}=\Pr_{0\le x<N}[f(x)\ne f(x\oplus 2^i)],
 \qquad I_n=\sum_{0\le i<n} I_{n,i}.
$$

For $f=\mathbf1_{\mathrm{ReachesOne}}$, **it suffices to prove**

$$
 \liminf_{n\to\infty}\frac{\log\log n}{\log n}
 \sum_{\lfloor n^{1/4}\rfloor\le i<n} I_{n,i}=0. \tag{A}
$$

Here $n$ is the number of bits. The sum is the expected **number** of influential bit flips at a uniform start. The estimates are needed only along one common subsequence.

* [`AffineCriterion.reachesOneBool_both_pos_lower_density_of_not_collatz`](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1) gives positive lower densities for both labels assuming $\neg(\mathrm{NoNontrivialCycle}\land\mathrm{NoDivergentOrbit})$. The ordinary and shortcut orbits agree after grouping an odd ordinary step with the even step that follows it. The labels are shortcut-invariant, including at 1.
* Changing the sampling interval from $[1,N]$ to $[0,N)$ costs at most $1/N$. Thus failure forces $v_n\ge c>0$ for all large $n$. More generally [`PowerSignedHart.mass_of_witness`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSignedBasin.lean&raw=1) applies to an invariant predicate and its complement separately if each has a positive witness.
* Sections 2–3 show that (A) contradicts this variance bound. [`collatz_of_open_steps` and `open_steps_of_collatz`](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) identify the conjunction with the full conjecture.

A label-free construction for (A) would give, for each pair $x,x\oplus2^i$ in the sum, nonnegative clocks $a,b$ with $T^a x=T^b(x\oplus2^i)$ except for $o(N\log n/\log\log n)$ pairs along the same subsequence. Clocks can differ and depend on the pair. The two ordered pairs per bit involving zero cost at most $2n/N$ in the sum.

## 2. The low bits already cost a bounded amount

[Petojević–Tamura, Proposition 12.13 and Corollary 11.12](https://arxiv.org/pdf/2611.39424v1) give an absolute upper bound $C(L_c/\sqrt n+L_c^2/n)$ on the fraction of $n$-bit residue classes still unabsorbed for translation $c\ne0$, with $L_c=1+\log(2+|c|)$. Absorption yields an actual common iterate. Uniformity in $c$ matters here.

Restrict to starts with bit $i$ zero and take $c=2^i$. On these starts adding $c$ flips precisely that bit. Every unordered flipped pair occurs once on this half of the cube, so double the bad count on this half and bound it by twice the full bad count. Hence

$$
 I_{n,i}\ll (i+1)/\sqrt n+(i+1)^2/n+1/N,
 \qquad \sum_{0\le i<\lfloor n^{1/4}\rfloor} I_{n,i}=O(1).
$$

The first term summed through $m$ bits is $O(m^2/\sqrt n)$. Extending the same bound to $m=n$ loses the required saving. Moreover two positive flipped starts have identical first $i$ shortcut parities and their absolute separation after $i$ steps is $3^{J_i}$, with $J_i$ their common number of odd steps. Thus no equal-clock construction by time $i$ can work. Later or unequal clocks remain available.

## 3. A coefficient forced by few influential bits

For a nonempty bit set $S$, put $d=|S|$ and

$$
 W_S(x)=(-1)^{\sum_{i\in S}\mathrm{bit}_i(x)},\qquad
 w_n(S)=N^{-1}\sum_{x<N}f(x) W_S(x).
$$

The mean of $W_S$ is zero. At $x=\lfloor Nt\rfloor$, bit $i$ contributes the square wave $r(2^{n-i-1}t)$ with $r(u)=(-1)^{\lfloor 2u\rfloor}$. Replace $r$ by its order-$n$ Fejér mean. This polynomial has sup norm at most one, Fourier coefficient sum in absolute value $O(\log(2n))$ and $L^1$ error $O(\log(2n)/n)$. Indeed the nonzero coefficients of $r$ are $O(1/|k|)$, and for $|h|\le 1/2$ its $L^1$ translation error is $O(|h|)$. Integrate this against the Fejér kernel bound $O(\min(n,1/(nh^2)))$.

Integer dilations preserve the $L^1$ error. Telescope the product and apply [equation (1) of the dilation argument](dilations.md) to $f(\lfloor Nt\rfloor)-p_n$. Its uniformity in the frequency handles every moving bit position. For absolute constants,

$$
 |w_n(S)|\ll d\log(2n)/n+n^{-1/90}(C\log(2n))^d.
$$

Consequently for all large $n$,

$$
 \max_{1\le |S|\le d_0}|w_n(S)|\ll n^{-1/180},
 \qquad d_0=\left\lfloor\frac{\log n}{500\log\log n}\right\rfloor. \tag{B}
$$

**General theorem.** [Kelman, Kindler, Lifshitz, Minzer and Safra, Theorem 1.1 and §7.2](https://arxiv.org/pdf/1911.10579v2#page=3) give for every nonconstant Boolean function on the uniform cube a nonempty $S$ of size $O(\widetilde I)$ with

$$
 |w_n(S)|\ge\sqrt{v_n}\,2^{-C|S|\log(1+\widetilde I)},\qquad \widetilde I=I_n/v_n.
$$

Absolute factors in the convention for influence only change $C$. Under failure and (A), §2 gives $\widetilde I=o(\log n/\log\log n)$ on the chosen subsequence. The forced coefficient then has $d\le d_0$ eventually and size at least $n^{-o(1)}$, contradicting (B). This completes the conditional implication. Equivalently, failure would force $I_n\gg_c\log n/\log\log n$ for every sufficiently large $n$.

### What the adjacent results buy

* [CSLib Frontier's Lean version of Friedgut's junta theorem](https://github.com/cslib-community/cslib-frontier/blob/34f94b986d10aa3d7fdd0a809c6c92e529d1533b/CslibFrontier/Foundations/BooleanAnalysis/FriedgutJunta.lean#L476-L490) gives a Boolean approximant with error at most $\varepsilon$ on at most $4K^3 81^{K/\varepsilon}/(9\varepsilon^2)$ coordinates when total influence is bounded by $K$. With $v_n\ge c$ choose $\varepsilon<c/2$. The approximant has covariance at least $c-\varepsilon$ with $f$. For fixed $K$ this contradicts even qualitative vanishing of bounded-size Walsh coefficients by expanding the approximant on its finitely many moving coordinates. The [related Lean coefficient theorem](https://github.com/cslib-community/cslib-frontier/blob/34f94b986d10aa3d7fdd0a809c6c92e529d1533b/CslibFrontier/Foundations/BooleanAnalysis/LargeCoefficient.lean#L80-L87) requires sign variance at least $1/2$, stronger than the available positive lower bound. The adjustable junta error avoids that assumption.
* [OpenAI, Average Sensitivity of Polynomial Threshold Functions, Theorem 1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf) bounds $I_n$ by $8d\sqrt n$ for signs of real multilinear polynomials of degree at most $d$, $1\le d\le n$, with $\mathrm{sgn}(0)=1$. A threshold representation of the basin is missing. Even degree one allows majority on odd $n$, whose influence is $n\binom{n-1}{(n-1)/2}2^{1-n}=\Theta(\sqrt n)$. A general improvement to (A) for this class is false. A usable strengthening needs a condition specific to the invariant or a separate certificate of bit stability.
* The [independent-noise consequence of the same OpenAI theorem](noise.md) does work with a different estimate. It controls the high-degree tail of the threshold test. A separate dilation argument controls the entire bounded-degree projection of the invariant mark.
* A second control replaces $3x+1$ by $3x+5$ in the odd shortcut. Then $\mathbf1_{5\mid x}$ is invariant. No flip between distinct starts divisible by five is possible, so $I_n=2n\,\#\{0\le x<N:5\mid x\}/N$. Affine branches alone permit linear influence.

## 4. Extending the cancellation to arbitrary parity tests

The next argument allows $S$ to include even all $n$ bits. Its independent purpose is to remove the small-support condition when searching for a successful family of starts. We obtain

$$
 \max_{\varnothing\ne S\subseteq\{0,\ldots,n-1\}}|w_n(S)|
 \ll(\log\log n)^{-1/2}. \tag{C}
$$

The case $d\le d_0$ follows from (B). Suppose $d>d_0$. Take
$J=\lfloor\log\log n/(4\log 3)\rfloor$ and
$\lambda_j=3^j/2^{\lfloor j\log_2 3\rfloor}\in[1,2)$ for $0\le j<J$.
Successive ratios are $3/2$ or $3/4$. Equation (3) in [the dilation argument](dilations.md) gives

$$
 \int_0^1 |f(\lfloor N\lambda_j t\rfloor)-f(\lfloor Nt\rfloor)|\,dt\ll j/\sqrt n.
$$

Indeed compare successive scales through the common scale $3\lambda_j$, using one tripling and at most two doublings. All intermediate scales are bounded. Average over $j$ and change variables to $u=\lambda_j t$. Up to error $O(J/\sqrt n)$, the desired coefficient pairs $f(\lfloor Nu\rfloor)$ on $[0,2]$ with the average of

$$
 K_j(u)=\lambda_j^{-1}\mathbf1_{[0,\lambda_j)}(u)\, W_S(\lfloor Nu/\lambda_j\rfloor).
$$

Each $K_j$ has squared norm at most one. For $i<j$ write $\lambda_j/\lambda_i=h/2^b$ with $h=3^{j-i}$ and $b=\lfloor j\log_2 3\rfloor-\lfloor i\log_2 3\rfloor$. With $x=u/\lambda_j$ the inner product becomes

$$
 \lambda_i^{-1}\int_0^{\min(1,\lambda_i/\lambda_j)}
 W_S(\lfloor Nx\rfloor) W_S(\lfloor Nhx/2^b\rfloor)\,dx. \tag{D}
$$

Approximate the upper endpoint from below on the mesh $2^{-m}$ where $m=\lceil 2\log_2 J\rceil$. The cost is at most $2^{-m}$. On each retained mesh cell, write $x=(z+t)/N$ with the top $m$ bits of $z$ fixed, its lower $n-m$ bits independent and fair, and $t$ independently uniform on $[0,1)$. The two inputs are $z$ and $\lfloor(hz+c_0)/2^b\rfloor$, where $c_0=\lfloor ht\rfloor$ is uniform on $0,\ldots,h-1$.

### A contraction on carries

Read the free bits of $z$ from low to high. For a fair input bit $u$ and carry $c$, the next carry is $\lfloor(c+hu)/2\rfloor$ and the output bit before the shift is $u\oplus(c\bmod2)$. On vectors indexed by carries, with uniform $\ell^2$ norm, put

$$
 (Pv)(c)=\tfrac12(v(\lfloor c/2\rfloor)+v(\lfloor(c+h)/2\rfloor)),\qquad
 (Qv)(c)=\tfrac12(v(\lfloor c/2\rfloor)-v(\lfloor(c+h)/2\rfloor)),\qquad
 D_{cc}=(-1)^c .
$$

At position $r$ let $a=\mathbf1_{r\in S}$, $a'=\mathbf1_{r-b\in S}$ (zero outside the range). Averaging the signed continuation gives $D^{a'}P$ when $a=a'$ and $D^{a'}Q$ otherwise. The higher fixed bits, including the final carry bits, give a terminal vector of sup norm at most one.

The unordered child pairs form the edges $\{j,j+(h-1)/2\bmod h\}$ once each. For even $c=2k$ the first endpoint $j$ is $k$, for odd $c=2k+1$ it is $k+(h+1)/2$. This is one odd cycle because $\gcd(h,(h-1)/2)=1$. The squared norms of $Pv,Qv$ average respectively the squared half-sums and half-differences along the cycle. Thus $P^*P$ and $Q^*Q$ have eigenvalues $\cos^2(\pi k/h)$ and $\sin^2(\pi k/h)$ respectively, $0\le k<h$. In particular $P$ preserves constants and the mean, and contracts squared norm on mean-zero vectors by a factor at most $1-h^{-2}$. The same bound holds for $Q$ on all vectors.

Also $\|PDP\|^2\le 1-1/(16h^2)$. If a unit vector is at distance at least $1/4$ from constants the rightmost $P$ already loses that much squared norm. Otherwise write it as $\alpha\mathbf1+z$ with $z$ perpendicular to constants and $\|z\|<1/4$. Since the mean of $D\mathbf1$ is $1/h$, the distance of $DP(\alpha\mathbf1+z)$ from constants is at least
$\sqrt{15/16}\sqrt{1-h^{-2}}-1/4>1/4$ for $h\ge3$. The leftmost $P$ supplies the loss.

For any $r\in S$ with $1\le r\le n-m-2$, consider the three factors at $r-1,r,r+1$. Either one contains $Q$, or the middle factor is $DP$ and the block contains $PDP$ with contractions on either side. Its norm is at most $\exp(-1/(32h^2))$. Greedily taking the leftmost remaining center selects at least $(d-m-2)/3$ disjoint triples. Averaging over the initial carry and applying the terminal bound gives absolute conditional expectation at most

$$
 \exp\big(-(d-m-2)/(96h^2)\big).
$$

The retained cells have total length at most one. Since $h^2\le 9^J\le\sqrt{\log n}$ and $d>d_0$, this last bound is $O(J^{-2})$ as $n\to\infty$. Adding $2^{-m}$ gives $O(J^{-2})$ for (D). The diagonal and off-diagonal terms now give $\|J^{-1}\sum K_j\|_2^2=O(1/J)$. Cauchy–Schwarz and the error $O(J/\sqrt n)$ prove (C).

[Exact small tests](../../checks/check_walsh.py) compare integer carry sums with direct counting, check the cycle edges and test the two negative controls. They do not certify the asymptotic estimates.

## 5. A second sufficient estimate, even at high influence

Consider any moving affine subspace of the binary cube cut out by $r$ independent parity equations. Expanding its indicator gives the constant term $2^{-r}$ and $2^r-1$ nonconstant characters with coefficients $\pm 2^{-r}$. By (C), the conditional basin mean on this subspace differs from $p_n$ by $O((2^r-1)/\sqrt{\log\log n})$. Consequently **one** such subspace at each of arbitrarily large bit lengths with $2^r=o(\sqrt{\log\log n})$, on which a $1-o(1)$ fraction of starts provably reach 1, suffices for both official steps. A parity equation can involve every bit. The easy low-bit families of starts with one descent do not give this guarantee of reaching 1.

For another formulation, let $\sigma_n=(-1)^f$ on the cube, and let $H_n$ be the Shannon entropy of the probability weights $\widehat\sigma_n(S)^2$. By Parseval the nonempty masks have mass $4v_n$, and by (C) each has weight at most $C'/\log\log n$. Hence

$$
 H_n\ \ge\ 4v_n(\log\log\log n-O(1)).
$$

In particular $H_n=o(\log\log\log n)$ on a subsequence suffices. The parity of all bits has entropy zero and influence $n$, illustrating why the bounded-size analysis alone would miss this possibility.

[Paraashar and Saurabh, Theorems 4.4–4.5](https://arxiv.org/pdf/2611.06451v1#page=20) bound $H_n$ by an absolute constant times the minimum average conical junta degree of either label. Concretely an exact representation of either label as $\sum_C w_C\mathbf1_C$, with $C$ affine subspaces, $w_C\ge0$, has cost $\sum_C w_C 2^{-\operatorname{codim}C}\operatorname{codim}C$. An $o(\log\log\log n)$ cost on a subsequence suffices. For this application one can also select a single low-codimension subspace from the cover whenever its total mass is bounded below. That recovers the preceding subspace test directly. No such cover, pure subspace family or estimate (A) for the basin has been obtained here.
