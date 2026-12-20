# A finite return inequality for a nonstationary entrance law

This paper argument develops the [return-occupation criterion](../../cards/return-occupation.md). The weighted inequality below is elementary and valid for any deterministic map on a countable space. The open part is constructing sufficiently small weights for the actual Collatz entrance law.

## First passage and the numerical exponents

Take $X=2^j$, $k=\lfloor(\log_2 j)/2\rfloor$, $R=2^k$, $B=\lfloor\sqrt R\rfloor$, $A=[1,R)\cap\mathbb N$, $L=\lceil j^{49/100}\rceil$. Start uniformly on the positive integers through $X$. Use shortcut steps and continue through $1$.

[Younso, Theorem 1, p. 1](https://hexagonmath.org/pdf/2612.01860v1) gives, with $D=\log(X/B)$, $\lambda=\log 2-\frac12\log3$, and $K_t$ the number of odd inputs before time $t$,

$$
\left|t_0-\frac D\lambda\right|
+\left|K_{t_0}-\frac D{2\lambda}\right|
\le C_c(\sqrt{Du}+u)
$$

outside probability at most $C_c e^{-u}$, including misses in the exception. Here $t_0$ is the first time at most $B$, $0<c<1-H_2(\log_3 2)$, and $1\le u\le c\log B$ with binary entropy $H_2$ in bits. Take $u=c\log B$ for large $j$. Then $D/\lambda=(4.818841679\ldots+o(1))j$ and $t_0<5j$ except with probability $o(1)$. From any such landing, every $i\ge0$ with $(3/2)^i(B+1)\le R$ guarantees $T^{t_0+i}x<R$.

The upper exponent on visits for injective orbits in the formal [moment bound](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FPairedDistortion.lean&raw=1) is $\tfrac12\log_2(125/64)<0.49$, equivalently $125^{50}<2^{49}64^{50}$. [Curry, Theorem 2.3](https://doi.org/10.5281/zenodo.22087163) gives a related upper bound for collision-free sets in every interval of length $Y$, of order $Y^{0.9653844\ldots}\log(2Y)$ at the stated optimum. This improves the sparsity side on paper. It leaves the required **lower** bound on repeated visits open.

## The entrance law

Let $t_{i+1}$ be the next visit to $A$ after $t_i$, and set missing times to infinity. The following subprobability on $A$ records the actual states at the first $L$ counted visits, with no renormalization for a missed visit,

$$
\mu(y)=\frac1L\sum_{0\le i<L}
\Pr(t_0<5j,\ t_i<6j,\ T^{t_i}x=y).
$$

Write $r_A(y)=\inf\{s\ge1:T^s y\in A\}$. By the definition of $\Delta_i$ on the card,

$$
\mathbb E\!\left[\mathbf1_{\{t_0<5j\}}\sum_{i<L}\Delta_i\right]
=L\sum_{y\in A}\mu(y)\min(j,r_A(y)).
$$

It suffices to make the sum on the right before multiplication by $L$ equal to $o(j^{0.51})$. Then the probability of an early start with accumulated truncated duration at least $j$ tends to zero. On the complementary early event, induction gives $t_i<6j$ through the $L$th return. No single increment could be truncated at $j$.

## A general weighted inequality

For any finite nonnegative measure $q$ with $q|_A=\mu$, put $D_A=A^c$ and

$$
e(q)=\sum_{z\in D_A}[(T_*q)(z)-q(z)]_+,\qquad
(T_*q)(z)=\sum_{Ty=z}q(y).
$$

For every integer $j\ge1$,

$$
\sum_{y\in A}\mu(y)\min(j,r_A(y))
\le\mu(A)+q(D_A)+(j-1)e(q).
$$

**Proof.** Put $F(z)=\min(j-1,\inf\{s\ge0:T^s z\in A\})$. This bounded function vanishes on $A$, and $F(z)-F(Tz)\le1$ outside it. For $y\in A$, $\min(j,r_A(y))=1+F(Ty)$. Sum this identity and use

$$
\sum_{y\in A}q(y)F(Ty)
=\sum_z F(z)((T_*q)(z)-q(z))
+\sum_{z\in D_A}q(z)(F(z)-F(Tz)).
$$

The two terms are at most $(j-1)e(q)$ and $q(D_A)$. This proves the inequality.

The best bound over $q$ is exact. For each $y$ with return time at most $j$, add mass $\mu(y)$ at each intermediate point of the excursion before return, counting repetitions. Those added paths balance their incoming and outgoing masses off $A$. For each later or missing return add nothing off $A$, leaving only the first outgoing edge as excess. The cost of a short excursion is its length, and that of a late excursion is $j$. This explains why simply introducing free weights does not solve the problem.

## A concrete search for weights

For the Collatz shortcut the incoming mass is

$$
(T_*q)(z)=q(2z)+\mathbf1_{\{z\equiv2\pmod3\}}q((2z-1)/3),
$$

where the second term is evaluated only in its indicated class. Seek weights along unbounded $j$ with

$$
q(D_A)=o(j^{0.51}),\qquad e(q)=o(j^{-0.49}).
$$

Only odd $y\in A$ with $3y+1\ge2R$ can contribute directly across the boundary. The first check on a proposed construction is its incoming mass at these outputs and the next inverse levels. A pure decreasing power $q(z)=Cz^{-s}$ above the cutoff, $s>0$, fails the stronger pointwise condition $(T_*q)(z)\le q(z)$ at every $z\equiv2\bmod3$ with $(2z-1)/3\ge R$ and $C>0$. That predecessor alone is heavier than $z$. The actual target allows a small total excess, so this observation only rules out a proof by pointwise domination with those weights.

A return-tail exponent of $1/2$ is convenient. More generally if a bound $C(1+u)^{-\beta}$ for the averaged tails holds with $0<\beta<1$ at $k=\lfloor\theta\log_2 j\rfloor$ and $L=\lceil j^\xi\rceil$, it suffices that $\theta\log_2(125/64)<\xi<\beta$. The moment bound then excludes injective trajectories with $L$ visits, and $L\sum_{u<j}(1+u)^{-\beta}=o(j)$. The tail bound must hold for the same cutoff and number of visits.
