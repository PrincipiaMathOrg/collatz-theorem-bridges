# Why multiplicative predictors cannot beat the mean

This argument supports the [short-interval card](../../cards/short-interval-mixing.md). All external estimates are paper inputs. Write $X$ for a positive integer, $\mathbb E_X$ for the mean over $X<n\le2X$, $d_X=\mathbb E_X f$, $V_X=d_X(1-d_X)$. Assume $f$ is Boolean and $f(n)=f(Tn)$ for every $n>R_0$, with $R_0$ fixed. We use $T(n)=n/2$ on even inputs and $(3n+1)/2$ on odd ones. Write $L=\log X$, $H=\lfloor e^{\sqrt L}\rfloor$ and $A_H g(n)=H^{-1}\sum_{h=1}^H g(n+h)$.

## 1. Freezing the orbit label

Take $t=\lfloor(\log_2 X)/2\rfloor$. If the pair $n,n+h$ merges by time $t$ with equal numbers of odd inputs, its labels agree for large $X$. All visited inputs up to $t$ are at least $X/2^t>R_0$. The event of balanced merger by $t$ is constant in $n$ modulo $2^t$. Complete periods give the fair-bit probability, with an error at most $2^t/X$ on this shell. By [Leen, Theorem 2.11](https://doi.org/10.5281/zenodo.23268751),

$$
\mathbb E_X|f(n+h)-f(n)|
\le B\sqrt{(1+\log(1+h))/t}+2^t/X
\ll L^{-1/4}\quad(1\le h\le H).
$$

This is an average over starts for each offset. No simultaneous merger of the entire interval is assumed.

## 2. Averaging a multiplicative function

For any real multiplicative $g$ with $|g|\le1$, [Matomäki–Radziwiłł, Theorem 1, pp. 1–2](https://arxiv.org/pdf/1501.04585v4) bounds the proportion for which $|A_Hg-\mathbb E_Xg|$ exceeds $u+C'\log\log H/\log H+O(1/H)$ by

$$
\ll u^{-2}\left((\log H)^{1/3}H^{-u/25}+L^{-1/50}\right)
\quad (u>0).
$$

The $O(1/H)$ allows the endpoint conventions. Integrate the tail from $u_0=L^{-1/100}$ to $2$, using the bound $1$ below $u_0$. The first term contributes $O((\log H)^{1/3}H^{-u_0/25}/u_0)$ and the second $O(L^{-1/50}/u_0)$. Including the offset gives

$$
\mathbb E_X|A_Hg-\mathbb E_Xg|\ll L^{-1/100}
$$

uniformly in $g$, even if $g$ changes with $X$. [Part II, Corollary 1.1](https://arxiv.org/pdf/2007.04290v1) also gives, on the full integers, exceptional cardinality $O(XH^{-u^\kappa})$ for some fixed $\kappa>0$, $0<u<1/1000$ and $2\le H\le X$. Its proof in §11 still uses multiplicative structure. We use the explicit first-paper tail to display a simple coefficient budget.

## 3. Covariance and the exact error threshold

For $h\le H$, shifting *both* factors in $\mathbb E_X[(f-d_X)g]$ by $h$ changes the answer by at most $2H/X$. Replacing the shifted $f$ by the original one costs $O(L^{-1/4})$ by §1. Averaging over $h$ and subtracting the constant $\mathbb E_Xg$ gives

$$
|\mathbb E_X[(f-d_X)g]|
\le \mathbb E_X|A_Hg-\mathbb E_Xg|+O(L^{-1/4}+H/X)
\ll L^{-1/100}.
$$

Thus any finite real linear combination $P_X=c_X+\sum_i a_{i,X}g_{i,X}$ of these functions with $\sum_i|a_{i,X}|=o(L^{1/100})$ satisfies

$$
\mathbb E_X(f-P_X)^2
=V_X+\mathbb E_X(P_X-d_X)^2-2\mathbb E_X[(f-d_X)P_X]
\ge V_X-o(1).
$$

A general approximation theorem achieving $\le(1-c)V_X+o(1)$ for fixed $c>0$ along an unbounded sequence of shells for the **exactly invariant** reach-one label would therefore imply $V_X\to0$. A function already constant passes with $P_X=d_X$.

For the reach-one label this contradicts the [two positive lower densities under failure](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1). Here is why **one subsequence** suffices. If a colour has lower count at least $\delta X$ for all large $X$, choose fixed $r$ with $2^{-r}<\delta/2$. More than $\delta X/2$ starts of that colour lie in $(X/2^r,X]$. Double each until it first lies in $(X,2X]$. Doubling preserves the colour, and the map has multiplicity at most $r$. Thus every sufficiently late shell has that colour in proportion at least $\delta/(2r)$. Apply this to each colour. No density-existence theorem is needed.

## A two-function test

For primes $\sqrt{2X}<p\le2X$ write

$$
b_p=\sum_{X/p<m\le2X/p}(f(pm)-d_X),\qquad
D_X=X^{-1}\sum_p |b_p|.
$$

Define completely multiplicative $g_1,g_0$ by giving all other primes weight $1$, and the displayed primes weights $\operatorname{sgn}(b_p)$ and $0$, respectively. Inside the shell at most one displayed prime divides $n$ and it has exponent one. Hence $G=g_1-g_0$ on this shell takes values in $[-1,1]$, vanishes on inputs with no such factor and satisfies

$$
\mathbb E_X[(f-d_X)G]=D_X,\qquad
\mathbb E_X(f-d_X-D_XG)^2\le V_X-D_X^2.
$$

Consequently $D_X\ge c\sqrt{V_X}-o(1)$ for some fixed $0<c<1$ would supply the desired predictor with coefficient mass at most two. Even the weaker $D_X\ge cV_X-o(1)$ would force $V_X\to0$ directly by §3. The search can focus on the latter inequality. A candidate must explain why copying along the exact orbit creates a bias on these prime multiples. The [uniform progression estimate of Petojević and Tamura, Theorem 12.40](https://arxiv.org/pdf/2611.39424v1) controls **small** moduli up to $X^{\kappa(\epsilon)}$ for its specified exponent, nowhere near the required primes above $\sqrt{2X}$.

## Why the cutoff matters

The label $f_5(n)=\mathbf1_{\{\exists i:T^in=5\}}$ is invariant above $5$. Both colours have positive lower density under [Lau, Theorem 1.3 and Remark 1.4](https://hexagonmath.org/pdf/2610.00249v2), applied to $5$ and $85$. Their predecessor sets are disjoint. The two shortcut orbits begin $5,8,4,2,1$ and $85,128,64,32,16,8,4,2,1$, so neither visits the other start. Any orbit visiting both would contradict that fact. Thus §§1–3 would disprove a relative improvement claimed for **every** label with finitely many defects. An attempted proof must use the absence of even a single exceptional input, or another property specific to the reach-one label.
