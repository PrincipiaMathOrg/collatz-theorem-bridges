# Uniform Fourier cancellation from two dilations

**Paper argument for review · last checked 20 December 2026.** The arithmetic input is a published preprint estimate for adjacent coalescence. The deductions below concern *every* invariant bit, including the predicate of derivability at one failed site. They impose no natural-density assumption. The remaining estimate that would prove Collatz is at the end.

[Exact proof target](../../cards/fourier.md) · [Application at the five prices](../../cards/crossing.md) · [Sampling by finite automata](regular-sampling.md)

## 1. Statement

Throughout, $T$ halves even inputs and sends odd $n$ to $(3n+1)/2$. Let $f:\mathbb N_{>0}\to[0,1]$ satisfy $f(Tn)=f(n)$. Extend it to zero by any value in $[0,1]$. Write $e(x)=\exp(2\pi i x)$,

$$
 F_N(t)=f(\lfloor Nt\rfloor),\quad
 p_N=\int_0^1 F_N(t)\,dt,\quad
 \widehat f_N(k)=\frac1N\sum_{0\le n<N} f(n)e(-kn/N).
$$

We obtain, with constants uniform in $f$,

$$
 \sup_{\xi\in\mathbb R}\left|
 \int_0^1 (F_N(t)-p_N)e(-\xi t)\,dt\right|
 \ll (\log N)^{-1/90},
 \qquad
 \max_{k\ne0\bmod N}|\widehat f_N(k)|\ll(\log N)^{-1/90}.
 \tag{1}
$$

The exponent is chosen for a simple proof. The qualitative $o(1)$ only needs density-one adjacent coalescence and irrationality. The quantitative form allows families of test functions of growing complexity.

## 2. Arithmetic inputs and where they enter

* [Petojević–Tamura, §11, Proposition 11.10 and Corollary 11.12, pp. 37–38](https://arxiv.org/pdf/2611.39424v1#page=37) give balanced coalescence for each fixed nonzero translation on a set of natural density one. For the rate use their Proposition 12.13 with translation 1. Alternatively use [Leen, Theorem 2.11 and Proposition 9.2](https://doi.org/10.5281/zenodo.23268751). For the adjacent pair, the fraction of length-$t$ binary cylinders still unmerged is $O(1/\sqrt t)$. This controls a genuine common iterate. It does not require the common value to hit 1.
* [Lagarias, Lemma 2.2, pp. 10–11](https://arxiv.org/pdf/math/0512006v4#page=10) bounds successive convergent denominators of $\alpha=\log_3 2$ by $q_{\rm next}\le1200 q^{13.3}$. This supplies a sufficiently fine finite mesh of dilations at a controlled cost.

The first input gives

$$
 \sum_{0\le n<M}|f(n+1)-f(n)|\ll M/\sqrt{\log M}.
 \tag{2}
$$

Indeed, use $t=\lfloor\tfrac12\log_2 M\rfloor$. Absorption by $t$ depends only on $n\bmod 2^t$. Count complete periods, pay at most $2^t$ for the end and one for zero. On an absorbed pair invariance gives equality. For the qualitative version just use Corollary 11.12.

## 3. Rotating the scale

Set $\delta=(\log N)^{-1/2}$. For $a=2,3$ and each fixed $C$,

$$
 \int_0^C |F_N(at)-F_N(t)|\,dt \ll_C\delta .
 \tag{3}
$$

For $a=2$, compare both choices of the last bit to $f(2n)=f(n)$. For $a=3$, compare the three choices to $f(3n+2)=f(2n+1)$, then to $f(2n)=f(n)$. Summing costs uses each adjacent difference at most a fixed number of times. The first cell costs $O(1/N)$.

Let $\lambda_j=3^{\{j\alpha\}}\in[1,3)$ for integers $j\ge0$. Then $\lambda_0=1$ and the next factor is $2$ or $2/3$. In (3) one may substitute $u=\lambda_j t$ or $u=\lambda_{j+1} t$ at bounded cost. When the factor is $2/3$, compare both functions to $F_N(2\lambda_j t)=F_N(3\lambda_{j+1}t)$. Thus

$$
 \int_0^1|F_N(\lambda_j t)-F_N(t)|dt\ll j\delta.
 \tag{4}
$$

The selected scales lie in $[1,3)$. The common comparison scale in a downward step can reach $2\lambda_j<6$, so take the variation bound on $[0,6]$. Using one very large integer multiplier in (2) would lose this control.

## 4. Low frequencies

For a continued-fraction convergent $p/q$ to $\alpha$ put

$$
 B_q(t)=q^{-1}\sum_{j<q} F_N(\lambda_j t),\quad
 A(t)=\int_0^1 F_N(3^s t)\,ds .
$$

By (4), $\|B_q-F_N\|_1\ll q\delta$ on $[0,1]$. Also, for $0<t\le1$,

$$
 A(1)-A(t)=\frac1{\log3}\int_t^1 (F_N(3u)-F_N(u))\,\frac{du}{u}.
$$

Taking absolute values and integrating first in $t$ cancels $1/u$, so $\|A-A(1)\|_1\ll\delta$.

The functions of $s$ to which we apply a Riemann sum are

$$
 H_\xi(s)=3^{-s}\int_0^{3^s} F_N(u)e(-\xi u/3^s)\,du .
$$

They are bounded by 1 and Lipschitz with constant $O(1+|\xi|)$ on $[0,1]$. This follows by subtracting the two integrals, separating the moving endpoint, prefactor and exponential. No regularity of $F_N$ is required. Since $|\alpha-p/q|<q^{-2}$, the points $\{j\alpha\}$ are within $1/q$ on the circle of a permuted $q$-grid. At most a bounded number can wrap around the endpoint, each costing at most $2/q$ after averaging. Consequently

$$
 \left|\int_0^1(B_q-A)e(-\xi t)\,dt\right|\ll(1+|\xi|)/q .
$$

Apply this also at zero to replace $A(1)$ by $p_N$. For $|\xi|\le q^{2/3}$ the centered transform is $O(q\delta+q^{-1/3})$.

## 5. High frequencies

Change variables separately in each term of the transform of $B_q$. It pairs $F_N$ on $[0,3]$ with the average of the functions

$$
 K_j(u)=\lambda_j^{-1}\mathbf1_{[0,\lambda_j]}(u)e(-\xi u/\lambda_j).
$$

The diagonal inner products are at most 1. For $i\ne j$ integration over the overlap gives

$$
 |\langle K_i,K_j\rangle|\le
 \min(1,C/(|\xi|\,|\lambda_i^{-1}-\lambda_j^{-1}|)).
$$

The perturbed grid puts $O(1)$ points in any interval of length $1/q$. The derivative of $3^{-s}$ is bounded away from zero on $[0,1]$, so this holds for the inverse scales too. For each $i$, charge the nearest interval by $O(1)$ and each distance bin $h/q$ by $O(q/(|\xi|h))$. Including the diagonal gives

$$
 \left\|q^{-1}\sum_{j<q}K_j\right\|_2^2
 \ll q^{-1}+\log(2q)/|\xi|.
$$

By Cauchy–Schwarz, (4), and the bound $O(1/|\xi|)$ for the constant term, when $|\xi|>q^{2/3}$ the centered transform is $O(q\delta+q^{-1/3}\sqrt{\log(2q)})$.

## 6. Choosing the resolution

Take the first convergent denominator at least $(\log N)^{1/28}$. It is at most $1200(\log N)^{13.3/28}$ for large $N$. Hence $q\delta\ll(\log N)^{-1/40}$ and the second term is $O((\log N)^{-1/84}\sqrt{\log\log N})$. Both are $O((\log N)^{-1/90})$. For a qualitative proof, fix a large convergent first, take $N\to\infty$ with $\delta=o(1)$ and then let $q\to\infty$.

Integrating on each cell at any nonzero integer frequency $k$ with $|k|\le N/2$ multiplies $\widehat f_N(k)$ by a phase and $\sin(\pi k/N)/(\pi k/N)$, of absolute value at least $2/\pi$. This proves (1) for the finite group. More generally an arbitrary real frequency modulo $N$ in this range gives the centered discrete estimate by the same computation.

## 7. What this would take to decide the conjecture

For $f=\mathbf1_{\rm ReachesOne}$ write $\|g\|_{A_N}=\sum_{k\bmod N}|\widehat g(k)|$. Suppose for arbitrarily large $N$ we have explicit approximants $g_N$ with

$$
 N^{-1}\sum_{n<N}|f(n)-g_N(n)|=o(1),
 \qquad \|g_N\|_{A_N}=o((\log N)^{1/90})
$$

along that sequence. Pair $f-p_N$ with $g_N$, bound the nonzero Fourier terms using (1), and pay the absolute error for replacing $g_N$ by $f$. The result is $p_N(1-p_N)=o(1)$. [Positive lower density of the basin and of any nonempty complement](../../cards/fourier.md) rules this out under failure. This proves both official steps **conditional on the approximation**.

The same reasoning requires only $o(1)$ spectral correlation cost, for example bounded norm along the subsequence if using the qualitative version of (1). On its own (1) is compatible with positive variance carried by many small coefficients. Neither (1) nor a small number of large frequencies proves a small sum of absolute Fourier coefficients. No approximation with the required guarantees is known here.
