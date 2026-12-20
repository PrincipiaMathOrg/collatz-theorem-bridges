# A short-interval test for orbit invariants

**Goal — both open steps.** [Atlas L281](https://principiamathorg.github.io/collatz-approach-rating/#record/L281) asks how often a short interval meets a failed basin. Here one can use a weaker averaged test. The decisive distinction is between a function invariant under every shortcut step and one invariant only above a cutoff.

## Formal point of entry

Put $f(n)=\mathbf1_{\{n\text{ reaches }1\}}$ on positive integers, $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Then $f(Tn)=f(n)$ for every $n$. [`reachesOneBool_both_pos_lower_density_of_not_collatz`, lines 31–55](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1) gives both colours positive lower density if either open step fails. No additional predecessor hypothesis is needed in that implication.

For $x$ uniform on $(X,2X]\cap\mathbb N$ write $\mathbb E_X$ for expectation, $d_X=\mathbb E_X f$ and $H=\lfloor\exp(\sqrt{\log X})\rfloor$. Set $A_H f(x)=H^{-1}\sum_{h=1}^H f(x+h)$.

## Two opposing estimates

* [Leen, Theorem 2.11](https://doi.org/10.5281/zenodo.23268751) bounds the probability that the fair-bit coupling of two starts with offset $h$ has survived $t$ shortcut steps by $B\sqrt{(1+\log(1+h))/t}$. Lifting balanced merger classes modulo $2^t$ gives $\mathbb E_X|A_H f-f|\ll(\log X)^{-1/4}$.
* [Matomäki and Radziwiłł, Theorem 1](https://arxiv.org/pdf/1501.04585v4) proves that for every real multiplicative $g$ with $|g|\le1$, short averages approach the long average on almost all intervals as the length tends to infinity. Its uniform tail bound gives $\mathbb E_X|A_Hg-\mathbb E_X g|\ll(\log X)^{-1/100}$ here. [Part II, Corollary 1.1](https://arxiv.org/pdf/2007.04290v1) strengthens the exceptional-set estimates and covers restrictions to suitable multiplicative sets. The multiplicativity assumption remains.

Thus the actual orbit label is locally almost constant. A multiplicative predictor instead has locally almost its global mean. The [derivation](../docs/arguments/short-interval-predictors.md) gives

$$
\sup_{g\ {\rm real\ multiplicative},\ |g|\le1}
\left|\mathbb E_X[(f-d_X)g]\right|\ll(\log X)^{-1/100}.
$$

## What would close the gap

One direct extension of the short-interval theorem would prove $\mathbb E_X|A_H f-d_X|\to0$ for exactly invariant Boolean labels. The triangle inequality would give $2d_X(1-d_X)\to0$. The two lower densities above forbid this even along one unbounded sequence of shells, by [doubling into the shell](../docs/arguments/short-interval-predictors.md#3-covariance-and-the-exact-error-threshold).

A second sufficient theorem would use the existing multiplicative theorem unchanged. For the reach-one label on some unbounded sequence of shells, seek predictors

$$
P_X=c_X+\sum_i a_{i,X}g_{i,X},\qquad
\sum_i|a_{i,X}|=o((\log X)^{1/100})
$$

with real multiplicative $|g_{i,X}|\le1$ and squared error

$$
\mathbb E_X(f-P_X)^2\le (1-c)d_X(1-d_X)+o(1)
$$

for some fixed $0<c<1$. The displayed covariance bound allows this only if the variance tends to zero. Constant outcomes already pass the test. Either extension would prove both open steps, and hence force the branch densities in [S05](first-arrival-density.md) to vanish.

**First test.** Group $X<n\le2X$ by prime divisors $p>\sqrt{2X}$. No two such primes divide a shell integer. Can exact invariance force the sum of the absolute deviations $|\sum_{X/p<m\le2X/p}(f(pm)-d_X)|$ over these primes to be at least $cX d_X(1-d_X)-o(X)$? The [explicit two-function construction](../docs/arguments/short-interval-predictors.md#a-two-function-test) shows that this lower bound alone suffices. Replacing the variance by its square root would give the relative-error predictor.

**The gap is structural.** The factorization in Lemma 12 of the first paper separates a prime $p$ from its coprime cofactor. Orbit invariance gives $f(2n)=f(n)$ and $f(2n+1)=f(3n+2)$. It supplies no comparable separation across a range of primes. Prime counts alone do not give the needed predictor. Extending the claim to every label with finitely many defects would be false, as the [counterexample](../docs/arguments/short-interval-predictors.md#why-the-cutoff-matters) shows.

[Search trail and source versions](../docs/sources/analytic.md)
