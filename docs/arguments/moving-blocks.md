# A moving-target extension for long pieces with small rational fixed points

**Paper derivation, open for independent review.** This is a proposed use of Grieve and Wang's [moving gcd theorem, Theorem 3.1, p. 11 and proof pp. 16–21](https://arxiv.org/pdf/1902.09109#page=11). It can handle a number of valleys proportional to word length. It still needs a *bounded number of long pieces*.

## What the general theorem supplies

For a fixed number field and finite set $S$ containing the archimedean places, take a sequence of $S$-unit tuples of fixed dimension and heights $H=\max_i h(x_i)\to\infty$. At each tuple evaluate two coprime moving polynomials of fixed positive degrees and coefficient heights $o(H)$. Use coefficients with a normalization of small height, as in the proof below. For each $\epsilon>0$ there are two alternatives.

* The outside-$S$ logarithmic gcd is $<\epsilon H$ on an infinite subsequence.
* A finite union of proper algebraic subgroups translated by points of height $o(H)$ contains the tuples. In particular a fixed nonzero integer character has height $o(H)$ along an infinite subsequence.

Only the first alternative is possible if every fixed nonzero character has height bounded below by a positive multiple of $H$ for all sufficiently large indices. Apply the alternatives to any putative bad subsequence. The outside-$S$ gcd is then $o(H)$ on the whole sequence.

## What can be proved for the cycle denominator

Keep [the same $P,D,A,k$](fixed-r-proof.md). For **any** binary cut, including one beginning with zero, use $P=\sum_j2^{s_j}3^{k-1-j}$ where $s_j$ are the actual positions of the ones in increasing order from position zero. If the first bit is $b$, moving it to the end gives $2P'=3^bP+bD$ by composing the affine maps. Since $D$ is coprime to six the denominator $q=D/\gcd(P,D)$ is the same at every cut. Let $W$ range over a sequence of primitive cyclic binary words with $k<A<2k$, $D>0$, $A\to\infty$, and

$$
W=U_1 E_1 U_2 E_2 \cdots U_L E_L,
\qquad L\ge2\text{ fixed}.
$$

Assume $|U_i|\ge\eta A$ for some fixed $\eta>0$, $\sum_i|E_i|=o(A)$, and each $U_i$ has rational affine fixed point $C_i$ of logarithmic height $o(A)$. The $E_i$ may be arbitrary bit strings, including empty ones. Each $C_i$ may have either sign and can be zero. Height means $h(a/b)=\log\max(|a|,|b|)$ in lowest terms, with $h(0)=0$.

**Claim.** With this hypothesis,

$$
\log\big(D/\gcd(D,P)\big)\ \ge\ (1/L-o(1))A\log 2.
$$

For example $U_i$ may be an arbitrarily long power of a word $B_i$ of length $o(A)$ that itself varies. Powers preserve the rational fixed point, and $h(C(B_i))=O(|B_i|)$ from the affine formula. The family $W=(110)^{2n}(100)^n$ has $3n$ cyclic one-runs, $A=9n,\ k=5n$ and $D>0$. Its one-runs of lengths one and two form two cyclic groups with a single transition of each type, which certifies primitivity.

### Proof

**Write an affine relation with small coefficients.** For a binary segment $B$ with length $a$ and weight $s$ put $R(B)=2^a/3^s$, $G(B)=P(B)/3^s$. Its inverse affine branch is $x\mapsto R(B)x-G(B)$. For nonempty $B$ its fixed point is $C(B)=G(B)/(R(B)-1)$, which exists by unique factorization. Concatenation gives $G(BB')=G(B)+R(B)G(B')$. Define

$$
B_i^*=\frac{C_i+G(E_i)}{R(E_i)},\qquad
z_i=R(U_1 E_1\cdots U_{i-1} E_{i-1}),\qquad z_{L+1}=R(W).
$$

All $h(B_i^*)=o(A)$ since the connector lengths sum to $o(A)$. The two evaluated polynomials are

$$
F=z_{L+1}-1=D/3^k,\qquad
G=\sum_{i=1}^L (z_{i+1} B_i^* - z_i C_i)=P/3^k.
$$

The outside-$\{\infty,2,3\}$ logarithmic gcd of $F,G$ is exactly $\log\gcd(D,P)$.

**Remove every small character.** Along a putative violating subsequence take limits of the finitely many normalized prefix lengths and weights defining $z_2,\ldots,z_{L+1}$. In their integer character lattice let $\Lambda$ consist of the characters whose two limiting exponents of 2 and 3, divided by $A$, are zero. This is the kernel of a real linear map, so it is saturated. Choose an integral basis of $\Lambda$ and extend it to a basis of the lattice. Each corresponding monomial from $\Lambda$ is a rational $S$-unit of height $o(A)$ and can be absorbed into the coefficients. The other basis monomials are now independent coordinates for the polynomials. Every fixed nonzero character in those coordinates has height $\gg A$ along the sequence, since some scaled exponent has nonzero limit. The implicit constant may depend on the character. All coordinate heights are $O(A)$.

As in the [fixed-valley proof](fixed-r-proof.md), use a further fixed unimodular basis change on the remaining lattice so $z_{L+1}=c\,t^d$ with $d\ge1$ fixed, $c$ a positive rational $S$-unit of height $o(A)$. Such a nonconstant direction exists since the final exponent of 2 is $A$. All supports are now bounded independently of the index. The new coefficients still have individual heights $o(A)$.

**Check cancellation at the roots.** Modulo $F$, the expression for $G$ becomes

$$
\sum_{i=1}^{L}z_i(B_{i-1}^*-C_i),\qquad B_0^*=B_L^*.
$$

The displayed monomials are distinct even after reduction of the $t$-exponents modulo $d$. Otherwise, for two different prefixes, $z_i/z_j$ divided by an integer power of $z_{L+1}$ would have height $o(A)$. Its exponent of 2 is a difference of prefix lengths minus an integer multiple of $A$. Its magnitude is at least $\eta A$ because both complementary arcs contain a long piece.

At least one displayed coefficient is nonzero. If all vanished, each connector would carry $C_i$ to $C_{i+1}$ while $U_i$ fixes $C_i$. All $C_i$ have odd reduced denominator. The prescribed shortcut parity bits are then genuine over the 2-adic integers. In fact, starting from each endpoint, the inverse maps $y\mapsto2y$ and $y\mapsto(2y-1)/3$ force the previous parity. The orbit therefore repeats after $|U_1|$ steps and also after $A$ steps. Its binary itinerary has period $\gcd(|U_1|,A)<A$, contradicting primitivity. This is where primitivity is essential.

Thus at least one coefficient polynomial in $t$ after grouping by the other variables has a nonzero reduction modulo $c\,t^d-1$ supported on at most $L$ indices. The Fourier argument in the fixed-valley proof gives a common monic polynomial factor $H=\gcd(F,G)$ of degree at most $d(1-1/L)$. Indeed each root contributing to the gcd must annihilate this coefficient polynomial.

**Control the moving remainder.** The coefficients of $H$ have heights $o(A)$. For example every root of $c\,t^d-1$ has height $h(c)/d$, and the coefficients of $H$ are elementary symmetric functions of at most $d$ such roots. The same height bound for coefficients holds after division by $H$, by bounded-degree polynomial division following the removal of Laurent monomials. Clear Laurent supports separately without leaving coordinate factors and pass to a subsequence with constant degrees. Multiplying coefficients by common rationals of height $o(A)$ to make them primitive integers costs at most $o(A)$ in the outside-$S$ gcd. This also controls scalar content independently of projective polynomial height. If a quotient reduces to a monomial, its outside-$S$ contribution is $o(A)$ directly.

Apply Grieve–Wang to the two coprime quotients. The small-character alternative was excluded on every infinite subsequence, so the remainder contributes $o(A)$. Also $d\,h(t)=A\log 2+o(A)$ and $h(H(t))\le(\deg H)h(t)+o(A)$. Consequently

$$
\log\gcd(D,P)\le h(H(t))+o(A)
\le (1-1/L)A\log 2+o(A).
$$

Since $\log D=A\log2-O(\log A)$ by the two-logarithm estimate in the fixed-valley proof, the claim follows.

## How far this goes

Every sufficiently long sequence satisfying these hypotheses has nonintegral root. The conclusion gives a size bound on the denominator even away from the integral case. It does not give the cutoff or force such a decomposition of an arbitrary candidate. A long positive-density block of a repeated pattern and many short pieces of unrelated types are different hypotheses. The outstanding issue is how to handle unboundedly many pieces without losing the saving.

The [rotated-cut proof](rotated-cuts.md) gives an effective bound and recovers the asymptotic exponent for nearly equal pieces, even for a growing number under a height condition. The [two-cut proof](finite-cuts.md) uses only two of the fixed points when a minimum is known. The [higher abc argument](higher-abc.md) specifies a quantitative target covering every remaining primitive word.
