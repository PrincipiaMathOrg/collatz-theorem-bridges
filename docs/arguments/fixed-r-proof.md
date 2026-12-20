# When a cycle word can share almost every factor of its denominator

**Proof draft for review.** We use the number-theoretic gcd theorem [as stated by Levin and Wang, Theorem 1.12(a), p. 6](https://arxiv.org/pdf/1903.03876#page=6). The application and the treatment of exceptional subtori below are paper arguments. No Lean verification or priority claim.

**Question.** [Mali, §5](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-fa81f5b7d0#n-fa81f5b7d0) proposed a subexponential gcd for a fixed number of valleys. It holds for primitive words with **two** valleys. It fails already at **three**. A weaker estimate still saves an exponential factor for *every fixed* number of valleys. Its error has no useful uniformity when the number of valleys grows.

## The statement

A shortcut bit means $x\mapsto x/2$ for 0 and $x\mapsto(3x+1)/2$ for 1. For a word of $k$ positive gaps, take its binary encoding, one bit 1 followed by $a_i-1$ zeros per gap $a_i$. Write $A=\sum a_i$ and $s_j=\sum_{i<j}a_i$ with indices starting at zero. Put

$$
D=2^A-3^k,\qquad P=\sum_{j=0}^{k-1}2^{s_j}3^{k-1-j}.
$$

The affine return is $(3^k x+P)/2^A$. Work with $k<A<2k$ and $D>0$. A valley begins a cyclic run of ones. Let $r$ count such runs. Rotate the word to a valley before grouping its runs. This leaves $\gcd(D,P)$ unchanged since $D$ is coprime to six and consecutive odd rotations satisfy $2^{a_0}P'=3P+D$.

**Claim.** For each fixed $r\ge1$, as $A\to\infty$ through these words,

$$
\limsup \frac{\log\gcd(D,P)}{A\log2}\le 1-\frac1r,
\qquad
\liminf\frac{\log(D/\gcd(D,P))}{A\log2}\ge\frac1r .
$$

For $r=2$ and primitive words the first bound improves to zero. Here primitive means the cyclic word is not a repetition of a shorter word. The first general bound is sharp if powers are allowed. Repeating a one-valley word $r$ times gives the common factor $(2^{ra}-3^{rs})/(2^a-3^s)$, where $a,s$ are the original length and weight. One can take $a=5t$, $s=3t$.

The second bound follows from the first. [Lagarias, Lemma 2.2, pp. 10–11](https://arxiv.org/pdf/math/0512006#page=10) gives $\Delta=A\log2-k\log3\ge (\log3)/(1200A^{13.3})$ by taking $q=A,\ p=k$. Since $D=2^A(1-e^{-\Delta})$ and $1-e^{-x}\ge x/(1+x)$ for $x>0$, $\log D=A\log2-O(\log A)$.

## A counterexample to subexponential gcd for every fixed number of valleys

Take $s<a<2s$ with $2^a>3^s$, $b=a-s$, $U=1^s0^b$, $V=0^b1^s$. Use the word $UVVU$. It has cyclic one-runs of sizes $s,s,2s$ and zero-runs of sizes $2b,b,b$. The unique longest one-run certifies primitivity. It has $A=4a$, $k=4s$. Put $X=2^a$, $Y=3^s$. With the same numerator convention for binary segments, including leading zeros,

$$
P=P(U)(Y^3+X^3)+P(V)(XY^2+X^2Y),\qquad D=X^4-Y^4.
$$

Both are divisible by $X+Y>2^{A/4}$. For instance take $a=5t$, $s=3t$, $t\ge1$. This disproves any bound $C(3,\epsilon)2^{\epsilon A}$ for $\epsilon<1/4$. It leaves divisibility by the full $D$ undecided.

## The arithmetic input

For $S=\{\infty,2,3\}$ and nonzero rationals $f,g$, define

$$
N_S(f,g)=\sum_{p\notin S}\max(0,\min(v_p(f),v_p(g)))\log p.
$$

The Corvaja–Zannier and Levin gcd theorem, in the outside-$S$ form cited above, gives $N_S(f(y),g(y))<\epsilon\max_i h(y_i)$ for any fixed coprime rational polynomials $f,g$, at rational $S$-unit tuples $y$ outside a finite union of translates of proper algebraic subgroups. Here $h(a/b)=\log\max(|a|,|b|)$ for coprime integers. The theorem applies to coprime Laurent polynomials by clearing each Laurent support separately up to an $S$-unit monomial. Monomial or constant cases give $O(1)$ directly. No assumption about the origin is needed for this outside-$S$ form.

The one-variable assertion follows directly from Bézout. In higher dimension the exceptional translates matter. Dropping them would falsely rule out the factor in $UVVU$.

## Proof of the fixed-$r$ bound

**1. Work on a minimal translate.** Suppose an infinite sequence violates the proposed limsup by some fixed positive margin. Use its words, rotated to the start of a one-run, and write their consecutive blocks as $1^{l_i}0^{b_i}$ for $1\le i\le r$, all lengths positive. Define

$$
u_i=(2/3)^{l_i},\qquad v_i=2^{b_i},\qquad
z_i=\prod_{j<i}u_jv_j,\qquad R=\prod_i u_i v_i .
$$

Summing each one-run by a geometric series yields the Laurent expressions

$$
F=R-1=D/3^k,\qquad G=\sum_i z_i(1-u_i)=P/3^k.
$$

Thus $N_S(F,G)=\log\gcd(D,P)$ exactly. Take a translate $M$ of a **connected** subtorus of $\mathbb G_m^{2r}$ of minimal dimension containing infinitely many of these tuples. Such a choice exists since the full torus qualifies. Pass to those tuples, choosing one of them as translation point. Every fixed finite union of proper subtorus translates in $M$ now contains only finitely many of the retained tuples. Disconnected groups have finitely many components.

**2. The odd and even coordinates split on $M$.** For any character $u^n v^m$ constant on $M$, compare two of our tuples. Then

$$
(2/3)^{n\cdot\Delta l}2^{m\cdot\Delta b}=1
\quad\Longrightarrow\quad n\cdot\Delta l=m\cdot\Delta b=0.
$$

Therefore each of $u^n,v^m$ is constant individually on our tuples. Each must also be constant on $M$, since otherwise its level set in $M$ is a finite union of translates of smaller subtori. The equations of a torus translate are generated by its constant characters, so $M$ is a product $M_u\times M_v$. The two characters $\prod_i u_i$ and $\prod_i v_i$ both vary, since $k\to\infty$ and $A-k>(\log_2 3-1)k\to\infty$.

In coordinates on $M$ with origin the chosen tuple, write $R=c\,t^d$ with $c>0$ a rational $S$-unit, $d\ge1$, and $t$ a primitive character. Complete $t$ to a lattice basis $(t,y_2,\ldots,y_e)$ of the torus characters. These coordinates at our points are rational $S$-units, as they are Laurent monomials in the original coordinates divided by their fixed base values. Each has height $O_M(A)$. The character $t$ has a nonzero projection on each factor of the product in Step 2.

**3. Bound the possible shared polynomial factor.** Factor $F=c\,t^d-1$. Write $G$ as a Laurent polynomial in $y_2,\ldots,y_e$ with coefficient polynomials $Q(t)$ allowing negative exponents. For each fixed $y$-monomial, its $Q$ has at most $r$ terms. Indeed, for each $i$ the two contributions $z_i$ and $-z_i u_i$ can have the same $y$-monomial only if $u_i$ is constant on $M$. Otherwise its character, purely on the $u$ factor, cannot be an integer multiple of $t$. If it is constant, combine the terms into one. This proves the count even when some run lengths are bounded.

At least one coefficient $Q$ is nonzero at $t_0=c^{-1/d}>0$. Keep the $u_i$ from one tuple and vary only the $v$ variables on the positive real part of their translate until $R=1$. This is possible since their product is a nonconstant character, whose logarithm ranges over $\mathbb R$. At that point all $z_i>0$ and all $0<u_i<1$, so $G>0$.

For this $Q$, consider $Q(t_0\zeta^j)$ for $0\le j<d$, with $\zeta$ a primitive $d$th root of unity. These values are the discrete Fourier transform of a nonzero vector supported on at most $r$ indices, obtained by combining exponents modulo $d$. At least $d/r$ transform coefficients are nonzero. Indeed each squared modulus is at most $r$ times the squared norm of the input vector, while their sum is $d$ times that norm by orthogonality. Consequently a polynomial gcd $H$ of $F,G$ in the Laurent ring has

$$
\deg H\le d(1-1/r).
$$

Here $H$ can be taken in $\mathbb Q[t]$ with nonzero constant term. Over $\mathbb C$, $F$ splits into distinct factors $t-t_0\zeta^j$. A common factor requires **all** coefficient polynomials to vanish at that root.

**4. Remove $H$ before applying the gcd theorem.** Write $F=Hf$ and $G=Hg$. At all retained tuples,

$$
N_S(F,G)\le h(H(t))+N_S(f,g)
\le (\deg H)\,h(t)+O_M(1)+N_S(f,g).
$$

The first inequality follows place by place, bounding the positive part of $v_p(H(t))$ via the logarithm of its reduced numerator. Since $h(R)=A\log2$ and $R=c\,t^d$, one has $d\,h(t)=A\log2+O_M(1)$. Now $f,g$ are fixed coprime Laurent polynomials on $M$. The exceptional translates from the arithmetic input meet the retained sequence at only finitely many points by minimality. For every $\epsilon>0$ the other points therefore have $N_S(f,g)\le\epsilon O_M(A)$, hence $N_S(f,g)=o(A)$. This contradicts the fixed positive violation and proves the general bound.

## Two valleys improve to subexponential gcd for primitive words

Run the same argument for an infinite sequence violating the stronger claim with $r=2$. A common root of $F$ and all coefficient polynomials would require cancellation in every group of the four signed monomials

$$
1,\quad -u_1,\quad u_1v_1,\quad -u_1v_1u_2
$$

when grouped by their common $y$-monomial. A nonconstant pure $u$ or pure $v$ character cannot be a power of $t$. If either $u_i$ is constant, merge its two terms, with nonzero coefficient because $u_i<1$. The other $u$ must vary, so its two terms are in distinct groups. At least one singleton remains and cannot vanish.

If both $u_i$ vary, each group has at most two terms. Pairing the second with the third and the fourth with the first would require both $v_i$ constant, impossible. Indeed the second and third differ by $v_1$, and the fourth and first differ by $R/v_2$. The only possible grouping is the first with the third, the second with the fourth. At the putative common root these force $u_1v_1=u_2v_1=-1$, and $R=1$ then gives $v_2=v_1$. Both $u_1/u_2$ and $v_1/v_2$ are constant on $M$ since each has trivial $y$-part and is pure in one factor. Thus the equalities hold at the original tuples. Their words are squares, contradicting primitivity. There is no shared factor, so Step 4 gives $o(A)$ here.

## What this leaves open

For each fixed $r$ all sufficiently long such words have nonintegral positive root. The argument gives no explicit cutoff, and the term $o_r(A)$ cannot be inserted into an estimate with $r=r(A)$. Existing cycle arguments already give other bounds at fixed valley count. The added information here is quantitative control of the **reduced denominator even on nonintegral words**, the identification of a genuine exceptional factor, and the exact two-valley distinction.

The global target is a bound for all primitive candidate words, allowing arbitrary $r$. High dimension, the exceptional translates and their heights must be controlled together. Achieving such control on a fixed torus alone cannot prove the global result.
