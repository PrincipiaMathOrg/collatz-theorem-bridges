# A polynomial share of the words at each admissible length and weight

[One comparison](one-piece.md) · [Cycle goal](higher-abc.md#the-precise-consumer) · [Numerical filters](near-unit.md#comparison-with-the-formal-frontier)

**Paper deduction.** The one-piece test can dispense with pair alignment in the remainder. For **every** pair of integers

$$
 A\ge4096,\qquad k\ge3A/5,\qquad 3^k<2^A,
$$

at least $\binom{A}{k}/(4A^{17})$ distinct primitive **cyclic** binary words of length $A$ and weight $k$ have reduced rational denominator

$$
 q>A/601>\sqrt{k}/10>1.
$$

The reference count $\binom{A}{k}$ is for all **linear** binary words at that length and weight, before the other tests. This is a lower bound on the family excluded. It gives no upper bound on the number with $q=1$. The range includes every pair from [the million-counterexample structure](https://github.com/PrincipiaMathOrg/collatz-low-clocks/blob/2d8cad26beeb2b62f22a27d91456a613001bb32a/Collatz/Community/Ledger/CycleFrontierMillion.lean#L441-L489). Indeed $k\ge2966$ and $2^A>3^k$ imply $A>3k/2>4096$, and $2301A<3647k$ gives $k>3A/5$.

## 1. Arrange one long run

Set $a=\lceil16\log_2 A\rceil$, $m=A-a$, $w=k-a$. Then $a\le A/5$. To check this on $2^j\le A<2^{j+1}$, use $16(j+1)\le2^j/5$ for every $j\ge12$ by induction. Also $k<2A/3$ since $3^2>2^3$. Thus $1/2\le w/m<2/3$.

Choose an arbitrary binary remainder of length $m$ and weight $w$, excluding only those with a cyclic run of $a$ consecutive ones. Its multiplier is $\Gamma/(3/2)^a<1$, where $\Gamma=3^k/2^A$. Rotate the remainder to a cut minimizing its prefix product, as in [the cut selection proof](one-piece.md). Every suffix of this rotation has multiplier at most one. In particular its last bit is 0.

Prepend $1^a$. All suffixes of the resulting word still have multiplier at most one. A suffix reaching into the prepended run has multiplier at most $\Gamma$. The first run, which may continue into the remainder, is the unique run of at least $a$ ones. Thus the word is primitive, and its origin can be recognized from the cyclic word. Distinct cyclic classes of remainders give distinct cyclic words, since deleting the first $a$ letters there recovers the chosen rotation of the remainder.

## 2. Price the comparison

At the origin $M_0=1$. The rational comparison $-1$ shares the first $a$ bits and differs from the positive orbit. By [the one-piece inequality](one-piece.md) and the [external logarithm estimate](near-unit.md),

$$
 q\ge\frac{2^a}{1+k/[2(1-\Gamma)]}
 >\frac{A^{16}}{601 A^{15}}=\frac{A}{601}.
$$

Indeed $1/(1-\Gamma)\le1+1200A^{14}$, so the denominator is below $1+A/2+600A^{15}<601A^{15}$. Also $10\sqrt A\ge640>601$ and $k<A$.

## 3. Count the choices

A given cyclic run of $a$ prescribed ones occurs in a uniformly chosen linear remainder with probability at most $(w/m)^a$, by sampling without replacement. A union bound over its $m$ possible positions gives

$$
 m(w/m)^a\le A(2/3)^a\le A\,2^{-a/2}\le A^{-7}.
$$

At least half of the $\binom{m}{w}$ remainders are therefore available. Passing to cyclic classes loses a factor at most $m$. Finally

$$
 \frac{\binom{m}{w}}{\binom A k}=
 \prod_{j=0}^{a-1}\frac{k-j}{A-j}\ge2^{-a}>\frac{1}{2 A^{16}},
$$

since every ratio is at least $w/m$. Combining the estimates gives the claimed count. There was no prescription on the order of letters in the remainder before choosing the cut.

## 4. How many can remain above the numerical thresholds?

Take $k=\lfloor A\log_3 2\rfloor$. Infinitely many $A$ have $1-10^{-7}<\Gamma<1$, by density of the fractional parts of $A\log_3 2$. These satisfy $k\ge3A/5$ for all sufficiently large $A$. Every constructed word at such sizes has

$$
 (1-\Gamma)x_0\ge\Gamma(1-(2/3)^a),\qquad x_i\ge\Gamma x_0>10^6
$$

as in [the first-run calculation](one-piece.md). The first inequality uses the nonnegative offsets in the remainder. The second uses that each complementary suffix product is at most one.

At $k\ge680000$ the [same sum, multiplier, density and packing tests](near-unit.md#comparison-with-the-formal-frontier) hold since $1<2^A/3^k<9/8$ and the unit-gap count is at least $2k-A$. For matching, $4^s<k$ implies $s<\tfrac12\log_2 A<a-2$. Rotations at gaps 0 and 1 share at least $a-2$ unit gaps. Hence even after imposing these tests and the lower bound on rational phases, the displayed absolute number of examples survives at infinitely many sizes. Integrality fails in every one.

[Exact checks](../../checks/free_remainders.py) test the constants and replay the construction on small examples. No result here forces a similarly economical comparison at a good position of every word. A single integral word in the remaining set would evade this counting argument.
