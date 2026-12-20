# One observed date per scale recovers a time average

[Odd-frequency criterion](../../cards/one-bit.md) · [Coupling estimates](endpoint-law.md) · [Counting controls](../../checks/scale_average.py)

**The claim.** Sample a scale $j$ uniformly from $1,\ldots,J$, then a positive integer $n$ uniformly through $2^j$. Observe just $T^{5j}n$. As $J$ grows, the law of this one output approaches, in total variation, the following mixture. Draw a whole-orbit minimum from its limiting distribution. From that minimum observe the trajectory at a uniformly chosen time from 0 to approximately $0.181J$. The formula below specifies the constant.

This is a paper deduction. It uses the adjacent merger estimate and a joint central limit theorem. There is no hypothesis that all orbits are bounded. In particular the time average on the right is finite and may depend on $J$.

## 1. Precise statement and inputs

Use the continuing shortcut map, and let $\mu_t(X)$ denote the law of $T^t n$ from a positive uniform start through $\lfloor X\rfloor$. Put $m(n)=\min_{s\ge0}T^s n$ and let $\tau(n)$ be its first attainment time. Write $p_m$ for the limiting mass of $m(n)=m$. Fix any **integers** $a,b>0$ with

$$
 \mu_0^*=\frac{2}{\log(4/3)},\qquad
 \beta=a-\mu_0^* b\log 2>0,\qquad D_J=\lfloor\beta J\rfloor .
$$

For large $J$ let

$$
 M_J=\frac1J\sum_{j=1}^J\mu_{aj}(2^{bj}),\qquad
 R_J=\sum_{m\ge1}p_m\frac1{D_J}\sum_{u=0}^{D_J-1}\delta_{T^u m}.
$$

Here $\delta_x$ means unit mass at $x$. Then

$$
 \|M_J-R_J\|_{\rm TV}\longrightarrow0 .
 \tag{1}
$$

In the example $a=5,b=1$, $\beta=5-2\log 2/\log(4/3)$ is about $0.181$. The integer ratio keeps the observed scale and time on an exact grid. The estimates use the following two inputs.

1. [Leen, *Exact rates in Collatz synchronization*, Lemma 2.2 and Theorem 2.11](https://doi.org/10.5281/zenodo.23268751), just for offset one, or [Petojević–Tamura, Proposition 12.13](https://arxiv.org/pdf/2611.39424v1#page=49). We use the [two comparisons at factors 2 and 3](endpoint-law.md#1-couple-nearby-starts). At time $t\ge(\log_2 X)/2$,
   $$
   \mu_{t+1}(2X)=\mu_t(X)+O((\log X)^{-1/2}),\qquad
   \mu_t(3X)=\mu_t(X)+O((\log X)^{-1/2})
   $$
   in total variation. The statement applies to every event in the output simultaneously.
2. [Leen, *Brownian motion in Collatz orbits*, Theorem 1 and Corollary 3.8](https://doi.org/10.5281/zenodo.23269488). The $p_m$ sum to one. For a fixed $m$ with $p_m>0$, conditional on $m(n)=m$ at scale $2^{bj}$,
   $$
   \frac{\tau-\mu_0^* b j\log 2}{s_b\sqrt j}\ \Longrightarrow\ \mathcal N(0,1),
   \qquad s_b=\sigma\sqrt{b\log 2},\qquad
   \sigma^2=\frac{2(\log3)^2}{(\log(4/3))^3}.
   $$
   This is the endpoint of the process in the theorem. Replacing $\log n$ by $\log(2^{bj})$ in the centering and variance is valid, since $\log(2^{bj}/n)$ is tight even after conditioning on an event of mass tending to $p_m>0$. The single excluded start 1 has negligible weight.

A central limit theorem by itself cannot replace a discrete first-arrival histogram by a Gaussian in total variation. [Leen, *Gaussian but not locally Gaussian*, Theorem A(c)](https://doi.org/10.5281/zenodo.23252397) describes a periodic factor in the histogram on the basin of 1. The next step supplies the required averaging **before** the central limit theorem is used.

## 2. Small time shifts cost little after mixing scales

Let $P$ push a measure forward under $T$. It is a contraction in total variation. Put $d=a-b\ge1$ and $\nu_j=\mu_{aj}(2^{bj})$. Iterating the doubling comparison $b$ times gives

$$
 \|\nu_{j+1}-P^d\nu_j\|_{\rm TV}\ll_{a,b} j^{-1/2}.
$$

Indeed the larger clock loses $b$ steps when $2^{b(j+1)}$ is reduced to $2^{bj}$. Reindexing the average loses only the two boundary terms, so

$$
 \|P^d M_J-M_J\|_{\rm TV}=O_{a,b}(J^{-1/2}).
 \tag{2}
$$

We also need $\|PM_J-M_J\|_{\rm TV}=o(1)$, without a rate. For any $\eta>0$ choose a fixed $h\ge1$ with $h\equiv1\bmod d$ and a nonnegative integer $k$ such that $1\le 2^h/3^k<1+\eta$. Such $h$ exist by the density of the rotation by $d\log_3 2$ modulo one. This rotation is irrational by unique factorization.

For this fixed $h,k$ apply the doubling comparison $h$ times, then the factor-three comparison $k$ times. The sample of size $(2^h/3^k)2^{bj}$ contains the original one and differs by at most an $\eta$ fraction. Thus

$$
 \|P^h\nu_j-\nu_j\|_{\rm TV}\le \eta+O_{h,k,a,b}(j^{-1/2}).
$$

All intermediate scales are fixed multiples of $2^{bj}$, and $a>b$ leaves sufficient time for the comparison for all large $j$. Average this inequality and apply (2) $(h-1)/d$ times. First let $J$ grow at fixed $h$, then send $\eta$ to zero.

Consequently, for fixed $\epsilon>0$ and $W=\lfloor\epsilon\sqrt J\rfloor$, write each shift as $vd+r$, $0\le r<d$. By (2) and the one-step estimate,

$$
 \left\|M_J-\frac1W\sum_{s=0}^{W-1}P^s M_J\right\|_{\rm TV}
 \le C_{a,b}\epsilon+o(1).
 \tag{3}
$$

The bound with a rate is used only for the multiples of $d$. This avoids multiplying an uncontrolled $o(1)$ by a growing number of shifts.

## 3. What the extra time average observes

Sample an independent integer $U$ uniformly from $0,\ldots,W-1$. The averaged law on the right of (3) is the law at time $aj+U$. Fix $m$ with $p_m>0$ and first work conditional on this minimum at each scale. With probability tending to one, $\tau\le aj$ since $\beta>0$. On this event the observed output is exactly $T^{aj-\tau+U}m$.

Use the same standard Gaussian variable $Z$ to couple each conditional $\tau$ by inverse distribution functions. Convergence to a continuous strictly increasing normal distribution gives, for almost every $Z$,

$$
 \tau=\mu_0^* b j\log 2+s_b\sqrt j\, Z+o(\sqrt j).
$$

For clarity, evaluate the quantile of the normalized discrete variable at $\Phi(Z)$. For any fixed tolerance, the limiting distribution evaluated just below and just above $Z$ brackets this quantile for all sufficiently large $j$. This proves the displayed assertion and requires no local limit estimate.

For a uniform integer shift of length $W$, changes in its origin by an integer $v$ change its law by at most $\min(1,|v|/W)$. Hence for fixed $\epsilon$ we can replace $aj-\tau$ by

$$
 b_j(Z)=\lfloor\beta j-s_b\sqrt j\, Z\rfloor
$$

with total variation cost tending to zero after averaging. Indeed, on $\delta J\le j\le J$ the error is $o(\sqrt J)$ uniformly for almost every $Z$, for any fixed $\delta>0$. Use bounded convergence and then let $\delta$ decrease to zero. Any negative date can be sent to zero in both laws at a vanishing additional cost.

## 4. Counting the smoothed dates

For fixed real $z$, the integer $b_j(z)+U$ for uniform $j$ is within $o(1)$ in total variation of the uniform law on $0,\ldots,D_J-1$. Here is a direct count. Keep first $\delta J\le j\le J$, giving each retained index weight $1/J$. On that interval the real function

$$
 g(x)=\beta x-s_b\sqrt{x}\,z
$$

has derivative $\beta+O_{\delta,z}(J^{-1/2})$ and is increasing for large $J$. At an integer $u$, count the $j$ for which $u-W+1\le g(j)<u+1$. Except near the endpoints this count is

$$
 W/\beta+O_{\delta,z}(1+W/\sqrt J).
$$

Divide by $JW$. The error summed over $O(J)$ interior sites tends to zero for fixed $\epsilon$. Only $O_{\delta,z,\epsilon}(\sqrt J)$ sites near either boundary of $[\beta\delta J,\beta J]$ need special treatment. Each has mass $O_{\delta,z}(1/J)$ by the same derivative bound. Restoring the initial indices and missing uniform portion costs at most $2\delta+o(1)$ in the sum of absolute errors. Let $\delta\downarrow0$, then integrate against the law of $Z$ using bounded convergence.

Pushing these dates forward by $u\mapsto T^u m$ cannot increase total variation. For a fixed finite set of minima, replacing each scale's minimum probabilities by $p_m$ costs $o(1)$ by convergence and Cesàro averaging. Discard the remaining minima with arbitrarily small limiting mass using $\sum_m p_m=1$. This proves that the smoothed law converges in total variation to $R_J$ for each fixed $\epsilon$. Equation (3), followed by $\epsilon\downarrow0$, proves (1).

## Limits of the statement

The theorem averages over the **scales**. It gives no assertion about the parity at one particular scale. Also $\beta>0$ is essential to this proof. At the central clock a positive fraction of the sample is still approaching its minimum. At an earlier time $j-1$ with $n$ uniform through $2^j$ the observed parity is exactly fair by the binary parity bijection. This last fact supplies no estimate at $5j$.
