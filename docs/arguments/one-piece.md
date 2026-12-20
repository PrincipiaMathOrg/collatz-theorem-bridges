# A single short comparison at one cut

**Goal** · Exclude a positive integral cycle by forcing its reduced denominator $q>1$. The [formal consumer](higher-abc.md#the-precise-consumer) asks for this throughout a family of primitive words. The argument below gives an explicit **partial exclusion** on paper. The [rotated-cut bound](rotated-cuts.md) estimates deviations around an entire decomposition. Here only one segment needs a comparison. Every bit outside the segment is allowed. The price depends on its position in the cycle.

A [count at every admissible length and weight](free-remainders.md) shows how many distinct primitive cyclic words this method excludes even without pairing the remaining bits.

## A prefix with a different starting value

Use the [binary convention](fixed-r-proof.md#the-statement). The two shortcut branches are $x/2$ and $(3x+1)/2$, with respective slopes $1/2$ and $3/2$. For a rational with odd reduced denominator use the parity of the numerator. The prescribed operations on a rational cycle are genuine shortcut steps because their inverse branches force exactly this parity.

Let a primitive cyclic word have $A$ bits, $k>0$ ones and multiplier $\Gamma=3^k/2^A<1$. At cut $i$ let $x_i>0$ be the associated rational orbit value. The reduced denominator $q$ is constant on the cycle, as proved in the [rotation argument](moving-blocks.md). Let $M_i$ be the largest product of slopes over any run of at most $A$ bits ending just before $i$, including the empty product 1. Put

$$
 X_i=\frac{kM_i}{2(1-\Gamma)}.
$$

Suppose $y=p/d$ has odd reduced denominator $d>0$ and shares the first $L$ shortcut parities of $x_i$. If $y\ne x_i$, then

$$
 q\ \ge\ \frac{2^L}{dX_i+|p|}. \tag{1}
$$

In particular $2^L>dX_i+|p|$ rules out integrality whenever distinctness holds under the integrality assumption.

**Proof.** Unroll one turn starting at $i$. The initial linear term contributes $\Gamma x_i$. Each of the $k$ odd steps adds $1/2$ times a product of subsequent slopes ending at the cut. Each product is at most $M_i$, so $x_i\le X_i$. If the common prefix has $s$ ones, then

$$
 2^L qd\big(T^L x_i-T^L y\big)=3^s qd(x_i-y).
$$

The quantity $qd(T^L x_i-T^L y)$ is integral since the true parity steps never enlarge the odd denominators. Thus $qd(x_i-y)$ is a nonzero integer divisible by $2^L$. Its magnitude is at most $q(dX_i+|p|)$, proving (1). If the exact affine offset over the full turn is available, it may replace $kM_i/2$ in this estimate.

**The favorable cut always exists.** From any origin let $P_j$ be the product along the first $j$ bits, starting with $P_0=1$. Choose $0\le i<A$ minimizing $P_i$. Each product ending at $i$ has the form $P_i/P_h$ or $\Gamma P_i/P_h$ for $0\le h<A$. Therefore $M_i=1$ at this cut. No claim is made that a comparison of useful length begins there.

## Which comparisons work?

* A negative rational or zero always differs from $x_i$. For instance $-1$ gives an arbitrary run of ones and $0$ a run of zeros. A rational whose orbit is already known to enter the shortcut loop $1,2$ also differs if $A>2$, since the primitive cycle has least period $A$.
* Take the rational affine fixed point of a nonempty proper prefix $U$. It is genuine and has odd denominator by the same inverse-branch argument. Equality with $x_i$ would give a return in $|U|<A$ steps, contrary to primitivity. More generally, any rational with eventual period less than $A$ suffices if its bits agree. In particular a prefix $U=B^m$ can use the fixed point of $B$. The bound $\log\max(|p|,d)=O(|B|)$ follows from the affine formula, even for varying $B$.
* A nonintegral $y$ suffices to rule out $q=1$ **by contradiction** when $2^L>dX_i+|p|$. Without an independent proof of $y\ne x_i$, (1) need not be a lower bound on the actual rational denominator. Indeed the comparison could be the rational cycle itself.
* If the same $L$ bits occur at a distinct cut $j$, primitivity gives $x_i\ne x_j$. Both values have denominator $q$. In this case $q(x_i-x_j)$ itself is a nonzero multiple of $2^L$, so $q\ge 2^L/\max(X_i,X_j)$. A repeated prefix alone is insufficient unless the lengths and both slope bounds pay this cost.

For $k<A<2k$ use the external [Lagarias bound, Lemma 2.2](https://arxiv.org/pdf/math/0512006v4#page=10) in the form $1/(1-\Gamma)\le 1+1200A^{14}$, as [derived here](near-unit.md). Consequently a single proper prefix $B^m$ at any cut with

$$
 |B|+\log M_i+\log A=o(m|B|)
$$

gives $\log q\ge(1-o(1))m|B|\log2$. No decomposition of the remaining letters enters the proof. The complement consists of words for which no available comparison beats the budget, including words with no long repetition near a favorable cut.

## A family with independent choices throughout the remaining pairs

For $n\ge600$ set

$$
 c=\frac{\log(4/3)}{\log(3/2)},\qquad
 a=\lfloor nc\rfloor,\qquad
 W=1^a\,B_1B_2\cdots B_n .
$$

Choose each of the first $n-2$ pairs independently from $10,01$ and set $B_{n-1}=B_n=10$. Here $2/3<c<1$ since $(4/3)^3>(3/2)^2$ and $4/3<3/2$. Also $c$ is irrational by unique factorization. The one-run at the origin has length $a$ or $a+1$. Every other one-run has length at most two. The unique long run certifies primitivity and identifies the origin under rotation. Thus the $2^{n-2}$ choices give distinct cyclic words.

We have $k=a+n$, $A=a+2n$, $k<A<2k$ and $\Gamma=(3/2)^a(3/4)^n\in(2/3,1)$. At the origin $M_0=1$. Any suffix including part of the first run has product at most $\Gamma$. A suffix contained in the remaining pairs either consists of whole pairs with product $(3/4)^j$, or begins with a single final bit of one pair. A final bit 0 contributes $1/2$. A final bit 1 has at least two whole pairs after it, giving product at most $(3/2)(3/4)^2<1$.

Taking $y=-1$ and the first $a$ bits gives

$$
 q\ge\frac{2^a}{1+k/[2(1-\Gamma)]}
 \ge\frac{2^a}{1+n(1+1200(3n)^{14})}>n .
$$

For the strict inequality $3a>2n-3$. At $n=600$ check $2^{2n-3}>[n(1+n(1+1200(3n)^{14}))]^3$. Each increment of $n$ multiplies the left side by 4 and the right by at most $(601/600)^{48}<4$. The denominator estimate holds for every choice of pairs.

**Why the high-phase case matters.** Infinitely many $n$ have $\Gamma>1-10^{-7}$ by density of the fractional parts of $nc$. Indeed $\Gamma=(3/2)^{-\{nc\}}$. The first run sends $x$ to $(3/2)^a(x+1)-1$. All subsequent affine offsets are nonnegative, giving

$$
 (1-\Gamma)x_0\ge\Gamma(1-(2/3)^a).
$$

Hence $x_0>10^6$ at these sizes. Each prefix product is at least $\Gamma$ since the complementary suffix product is at most 1. In fact $x_i\ge\Gamma x_0>10^6$ for every $i$ by the same numerical bound. These rational words cannot be rejected merely because one phase falls below the million threshold.

When $\Gamma>1-10^{-7}$ and $k\ge680000$, the [near-unit numerical filters](near-unit.md#comparison-with-the-formal-frontier) also pass. The sum ratio, first sum, packing and multiplier comparisons there use just $1<2^A/3^k<9/8$ and this lower bound on $k$. The number of unit gaps is at least $2k-A$ by summing the other gaps at cost at least two. Thus $2301A<3647k$ gives more than $955k/2301$ unit gaps. For the matching test take the rotations at gaps 0 and 1. They agree for at least $a-2$ gaps, and $4^{a-2}>2n>k$ since $a>2n/3-1$ and $n\ge600$. The integral field still fails by (1).

The [finite replay](../../checks/one_piece.py) verifies the constants, the cut choice, rational comparisons and small members of the family. The general proof uses the displayed inequalities. Neither the numerical checks nor the construction shows that every candidate contains a suitable prefix.
