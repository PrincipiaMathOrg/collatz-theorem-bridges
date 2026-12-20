# Can one local recurrence replace full modularity?

**Goal** · S14, both official steps via [`collatz_of_unitOneTripling_oneOddStep`, lines 1211–1217](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FEvenTriplingReduction.lean&raw=1).<br>
**Priority** · Lower than the [digital sampling tests](boolean.md). There is a finite criterion and a sharp obstruction to fitting it. No mechanism producing the required recurrence for the actual mark is known here.

## The exact coefficient

Let $I(x)$ indicate that $x$ never reaches 1 under the shortcut map. The [Jacobi charge note](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=explainers&note=n-8d38d895d4#n-8d38d895d4) and [one-page derivation](https://principia-math.com/api/ws/files/1a6c07cf1eaf5839b91d4a3dc7219b6a) take the projection of $(U_4-1)C_1$ to degrees $3\bmod36$. Write $H(r)$ for its coefficient at degree $3r$. It vanishes outside $r\equiv1\bmod12$. On this class the four-square identity gives

$$
 H(r)=24\sigma_1(3r)\big(I(3r)-I(r)\big).
$$

Here $\sigma_1$ is the sum of positive divisors. Indeed the charge difference gives $I(3r)-I(3r+1)$ and $T^2(r)=(3r+1)/4$ on this class. Thus $I(3r+1)=I(r)$. Vanishing for every such $r$ gives precisely the Lean tripling premise, since complements preserve equivalence. The residue restriction is dictated by that premise.

## What survives from OpenAI's BSD proof

[The December 19 rank paper, page 1](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/paper.pdf) uses good-prime Euler factors $(1-a_p X+p X^2)^{-1}$. Its [Lean `atlas_coeff`, lines 30–49](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/BSD/WeakBSD.lean#L30-L49) passes from matching local polynomials to agreement of all coefficients via a recurrence. Theorem 1.1 concerns ranks of elliptic curves over $\mathbb Q$. It supplies no elliptic curve or local factors for $H$.

In fact **no single rescaled elliptic coefficient sequence can equal $H$ even on a tail**. Suppose $H(n)=\lambda\mathbf1_{b\mid n}a_{n/b}(E)$ for all sufficiently large $n$, where $b\ge1$, $\lambda\ne0$, and the expression is zero off multiples of $b$. At good primes $a_{p^2}=a_p^2-p\ne0$ by integrality. If $b\not\equiv1\bmod12$, then $H(bp^2)=0$ for large $p>3$, a contradiction. Otherwise take arbitrarily large good $p\not\equiv1\bmod12$. Such primes exist since $12M-1$ must have a prime factor outside the class $1\bmod12$, and $M$ can contain any finite exclusions. Now $H(bp)=0$ forces $a_p=0$, hence $|H(bp^2)|=|\lambda|p$. This contradicts the lower bound $72bp^2$ for every nonzero such coefficient.

The useful general principle is to retain **one local recurrence**, dropping the curve, normalized first coefficient and global Euler product. At a good prime, the even subsequence of a local factor has recurrence polynomial $Z^2-(a_p^2-2p)Z+p^2$ by squaring the two-step transfer matrix. For $p>3$ it has no root of unity. A nonreal unit root would force its conjugate and product 1. A root $1$ would require $a_p^2=(p+1)^2$, impossible since the point at infinity and at most two points per affine first coordinate give $1\le\#E(\mathbb F_p)\le2p+1$. A root $-1$ would require $a_p^2=-(p-1)^2$.

## Exact sufficient strengthening

For **each** $r\equiv1\bmod12$ choose a prime $p>3$, order $d\ge1$, and polynomial $P(Z)=\sum_{j=0}^d c_j Z^j$ over $\mathbb C$. They may depend on $r$. Require $c_0c_d\ne0$ and no root of unity $\zeta$ for which **both** $P(\zeta)=0$ and $P(p^2\zeta)=0$. Put

$$
 D=\binom{d+2}{3}+3d,\qquad H_k=H(rp^{2k}).
$$

It suffices that

$$
 \sum_{j=0}^d c_j H_{k+j}=0\qquad(0\le k<D-d).
$$

This uses only the first $D$ values at each $r$. For $d=2$ it asks for eight overlapping relations on ten entries. A direct proof of the original comparison would also suffice. There is no general reason these finite exact relations should hold for orbit labels. In particular the ternary identity in the charge note involves several operators and does not furnish this recurrence at $p>3$.

## Why the finite criterion suffices

Write $r=p^a t$ with $p\nmid t$. Because $p^2\equiv1\bmod12$, the entire sequence remains in the required class. Multiplicativity of $\sigma_1$ gives

$$
 H_k=C(AQ^k-1)\delta_k,\quad
 C=\frac{24\sigma_1(3t)}{p-1},\quad A=p^{a+1},\quad Q=p^2,\qquad
 \delta_k\in\{-1,0,1\}.
$$

1. **Extend only the model.** From the first $d$ terms extend the recurrence indefinitely, writing the result as $u$. It agrees with $H$ through index $D-1$. Only this prefix is assumed. Let $L$ be forward shift. The span $V$ of all shifts of $u$ has dimension at most $d$. Products of three elements of $V$ span a shift-invariant space of dimension at most $\binom{d+2}{3}$ by expanding in a basis. The three spaces $V$, $Q^k V$ and $Q^{2k} V$ are also shift-invariant and each has dimension at most $d$.
2. **Retain the finite alphabet.** The sequence $u_k^3-C^2(AQ^k-1)^2u_k$ lies in the sum of those four spaces. It vanishes at the first $D$ entries. Cayley–Hamilton for shift on a space of dimension at most $D$ gives a monic recurrence of order at most $D$, so this residual vanishes forever. Hence $u_k=C(AQ^k-1)e_k$ with $e_k\in\{-1,0,1\}$ for all $k$. We make no claim that these artificial future symbols are orbit observations.
3. **Separate the two rates.** Since $P(L)u=0$, we get $AQ^k(P(QL)e)_k=(P(L)e)_k$. The right side is bounded, and $(P(QL)e)_k$ takes only finitely many values. It must vanish eventually, and then so must $(P(L)e)_k$. The finite alphabet and the leading coefficient $c_d\ne0$ make the tail periodic, since its last $d$ symbols determine the next one.
4. **Exclude the surviving periodic modes.** A nonzero periodic tail has a nonzero Fourier component $\zeta^k$ for some root of unity $\zeta$. The two recurrences would give $P(\zeta)=P(Q\zeta)=0$, excluded by hypothesis. Therefore $u$ is eventually zero. Because $c_0\ne0$ one can run the recurrence backwards, obtaining $H_0=u_0=0$ as required.

**Negative controls.** The constant symbol $e_k=1$ survives $P=(Z-1)(Z-Q)$, and $e_k=(-1)^k$ survives $(Z+1)(Z+Q)$. Omitting the nonzero constant term allows a single initial spike followed by zeros. The finite criterion actually forces the entire fitted prefix to vanish. Its value depends on deriving a recurrence structurally, independently of the desired label equalities. Fitting a recurrence to already verified successful starts supplies no such derivation.

[Exact small tests](../checks/check_prime_square.py) · [Source audit](../docs/sources/bsd-digital.md)
