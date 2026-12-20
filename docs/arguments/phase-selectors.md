# Test the endpoint list on a selected part of the cube

[Full population test](endpoint-tests.md) · [Automatic sampling](regular-sampling.md) · [Small upper-bit boundary](low-boundary.md) · [Polynomial thresholds and parity](noise.md)

**Sufficient extension for both steps.** Put $N=2^n$, choose $X$ uniformly in $[0,N)$, and use the same shortcut time $t\ge n/2$ throughout that cube. Ignore zero, counting it as a failed test if selected. Take $Y=T^t X$. Along any unbounded sequence of $n$ choose a selector $G_n$ of mass $\mu_n=\Pr(G_n=1)$ bounded below by a positive constant. Any one of the following types works.

* A fixed automatic set in any one fixed base.
* A moving Boolean selector with $K_L(G_n)=o(\log n/\log\log n)$ for some $L=o(n)$, where $K_L$ is the expected number of pivotal flips among bits $L,\ldots,n-1$.
* Any Boolean combination of a bounded number of bounded-degree polynomial thresholds and arbitrary parity masks. The tests may depend on the bottom $o(n)$ bits, with the bounds on degree and count uniform.

Choose a list $D_n$ of $o(\sqrt n)$ positive integers, or any subset of $[1,R_n]$ with $R_n=o(n^{10/19})$. Require the graph of shortcut edges within this finite list to have no complete nontrivial cycle. The missing estimate is

$$
 \Pr(Y\notin D_n\mid G_n=1)=o(1).
$$

For instance use $t=5n$ and the list consisting of 1 and the even integers through $n^{13/25}$. Only the **selected** inputs must satisfy the estimate. A common observation time is essential here.

## Why cycle phases can be sampled

Fix one hypothetical cycle $C=(c_0,\ldots,c_{\ell-1})$ in forward order, with least period $\ell$. For a positive input eventually on this cycle define its phase $r$ modulo $\ell$ by $T^s x=c_{r+s}$ for all sufficiently large $s$. Let $f_r$ be its phase indicator, zero outside the basin. Set $f_r(0)=0$. It satisfies

$$
 f_r(Tx)=f_{r-1}(x),\qquad f_r(2x)=f_{r+1}(x),\qquad f_r(2^\ell x)=f_r(x).
$$

Two inputs meeting at the **same** clock have identical phase. Thus the [adjacent variation bound](dilations.md) holds for each phase. Also $f_r(3x+2)=f_{r-1}(2x+1)$, which equals $f_{r-1}(2x)=f_r(x)$ except at an adjacent change. Consequently the step functions for $f_r$ have the same $L^1$ dilation bounds with $2^\ell$ and $3$ replacing $2$ and $3$. For the first multiplier, compare each of the fixed $2^\ell$ positions to the first one by adjacent shifts.

Here are the exact adjustments giving, for every listed selector,

$$
 \mathbb E[(f_r-\mathbb E f_r)G_n]=o(1).
$$

1. In the [rotation proof](dilations.md) replace $\alpha$ by $\ell\log_3 2$. One step multiplies the scale by $2^\ell$ and divides by a bounded number of factors of 3. All comparison scales are at most $3\cdot 2^\ell$. By [Lagarias, Lemma 2.2(1)](https://arxiv.org/pdf/math/0512006v4#page=10) applied to denominator $\ell q$, the next convergent denominator is at most $1200\ell^{13.3}q^{13.3}$. The same Fourier rate follows with constants depending on $\ell$. In particular the proportional interval mean and fixed-shift hypotheses of the [automatic sampling lemma](regular-sampling.md) hold.
2. [Walsh estimate (B)](walsh.md) uses only this Fourier rate. The [low-boundary proof](low-boundary.md) therefore gives its displayed bound (1) with an $\ell$-dependent constant. For suffix resampling use [Leen, Theorem 2.11](https://doi.org/10.5281/zenodo.23268751) directly. For each offset below $2^L$ count **balanced** mergers at shortcut time $\lfloor n/2\rfloor$ on complete binary periods. Their failure probability is $O(\sqrt{(1+L)/n})$ plus the negligible endpoint error. Ordinary equal-time meetings alone need not preserve shortcut phase.
3. In [the noise proof, §§4–5](noise.md) choose dilations in the still dense group $2^{\ell\mathbb Z}3^{\mathbb Z}$. For the dense-mask argument of §6 take $J$ increasing nonnegative integers $a_i$ with $\{a_i\log_2(3)/\ell\}<1/\ell$, available by irrational rotation. Put $b_i=\lfloor a_i\log_2 3\rfloor$, so $\ell\mid b_i$ and $\lambda_i=3^{a_i}/2^{b_i}\in[1,2)$. Use the common rounding mesh $3^{1+\max_i a_i}/2^m$. Every rounded length divided by any $\lambda_j$ is a multiple of $2^{-m}$. Each cross term still has the same fixed odd multiplier $3^{a_j-a_i}>1$ for $j>i$ and nonnegative shift $b_j-b_i$. The carry estimates and threshold approximation apply unchanged. Use the balanced suffix estimate from step 2.

The phase means agree up to $o(1)$. Indeed adjacent changes allow replacing the mean of $f_r$ by its mean on the even inputs, which is the mean of $f_{r+1}$ on the first half. Proportional interval equidistribution gives the conclusion. Every phase therefore has positive lower density if $C$ exists, by the [predecessor bound for that basin](endpoint-tests.md). The period stays fixed throughout this argument.

## The contradiction

The [endpoint estimates](endpoint-tests.md) give $o(1)$ **unconditional** mass to nonperiodic outputs in $D_n$. This is also negligible in the positive-mass sample. Unbounded starts always give nonperiodic outputs. Their fully invariant indicator is sampled correctly by the same estimates above with period one. Thus their full fraction tends to zero on this subsequence, giving [boundedness by the Mazur criterion](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FMazurConsequences.lean&raw=1).

If $C$ is nontrivial, every phase has positive lower sample mass. All but $o(1)$ of the selected points have periodic outputs in $D_n$, so for every $r$ that list must contain $c_{r+t}$ eventually. There are only $\ell$ phases. This forces the entire cycle into $D_n$, a contradiction.

**Sparse variant.** For the second selector type, $\mu_n$ can tend to zero if the right side of [low-boundary (1)](low-boundary.md) and the relevant endpoint bound $|D_n|/\sqrt n$ or $R_n^{19/20}/\sqrt n$ are both $o(\mu_n)$. All preceding errors are then negligible after conditioning. For the phase comparison divide the selector covariance by $\mu_n$ and compare the unweighted means as before. The example $R_n=n^{13/25}$ allows the sparse suffix-dependent prescriptions at the end of the low-boundary argument. No such coverage estimate is proved here.
