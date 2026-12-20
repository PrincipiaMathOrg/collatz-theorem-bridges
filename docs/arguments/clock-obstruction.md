# A logarithmic obstruction for chains of ordinary meetings

[Three requests](../../cards/prices.md) · [Combining local prices](minimum-prices.md) · [Integer and rational controls](../../checks/price_clocks.py)

**Paper argument for review.** A uniform limit on both the number of links and the clocks of each link cannot supply the [S56 chains](../../cards/prices.md). The obstruction survives arbitrary prices, arbitrary intermediate values and unrelated clocks on the two arms. Even the sum of the per-link clock maxima must sometimes grow at least logarithmically. This says nothing against a construction with growing clocks or growing numbers of links.

## 1. A statement for general progressions

Write $T$ for the continuing shortcut map. Fix $D=3^m$, $m\ge42$, $1\le c\le3^{11}$ an integer and $X(q)=Dq-c$. For any integer $H\ge1$, impose the **one binary condition**

$$
 X(q)\equiv -1\pmod{2^H}.
$$

There is a set of **more than half** of the $3^H$ residue classes of $q$ modulo $3^H$, all prime to 3, such that for every $q\ge6^H$ satisfying both conditions,

$$
 T^i X(q)\ne T^j X(p)\qquad
 (0<p<q,\ 0\le i,j\le H).
 \tag{1}
$$

Moreover $X(q)$ cannot meet 1 within this clock square. The proportion is conditional on the specified binary input. It is not a positive lower density claim over all $q$ as $H$ grows.

**Application.** Use $D=3^{42},c=5$. By [`PairedOrbitCover.univ_B_iterate`, lines 66–71](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FHitUniversal.lean&raw=1), $T^{63}B(q)=X(q)$ where $B(q)=2^{63}q-5$. Applying $T^{63}$ to a purported meeting preserves its two clocks on the $X$ values. A meeting with 1 becomes a meeting with a point of $\{1,2\}$.

Along any chain of meetings with clocks $(i_s,j_s)$ one obtains a meeting of the two ends with each clock at most $\sum_s\max(i_s,j_s)$. Indeed, at a common middle value extend the shorter of the two visits until its clock agrees with the longer, and iterate. Thus for each $q$ supplied by (1), any chain from $B(q)$ to an earlier $B(p)$ or 1 must satisfy

$$
 \sum_s\max(i_s,j_s)>H .
$$

One can choose such $q$ in $[6^H,2\cdot6^H)$ by the Chinese remainder theorem, so $H>\log_6(q/2)$. These requests survive $9\nmid q$. For bounded per-link clocks the number of links is unbounded. In a two-link design at least one clock must exceed $H/2$ on these inputs. This directs the search towards input-dependent chains. A lower bound on the clocks does not prove any existence assertion.

## 2. Strip the forced segment

Put $x=X(q)$ and suppose $y=X(p)<x$ satisfies a meeting as in (1). The binary condition gives

$$
 T^i x=(3/2)^i(x+1)-1 \qquad (0\le i\le H),
$$

so every such output exceeds 2. If $i>0$, the path from $x$ enters its last step at an odd value. If the last step from the $y$ path is also odd, cancel both by injectivity on odd inputs. Continue until $i=0$ or the first **reverse** step back towards $y$ is even. The case $j=0$ is impossible by $T^ix\ge x$.

The two reverse maps are $E(w)=2w$ and $O(w)=(2w-1)/3$. Use the actual reverse word from $T^i x$ to $y$. Let it have $b$ letters $O$ and $z$ letters $E$, so $j=b+z$. Apply the same word to $-1$, giving $-a$. Equivalently its positive magnitude starts at 1 and each letter acts by

$$
 A\mapsto 2A \quad\text{or}\quad A\mapsto(2A+1)/3.
$$

Thus $1\le a\le2^z$, since the second map never increases an input at least 1. Linearity of differences gives

$$
 y=2^z(2/3)^{b-i}(x+1)-a.
$$

The multiplier must be less than one. Equality requires $z=0$ and $b=i$, giving $a=1$ and $y=x$. If the multiplier exceeds one, its excess is at least $3^{-\max(b-i,0)}$. Since $3^{\max(b-i,0)}2^z\le3^j\le3^H<x$, this would give $y>x$.

Consequently $d=b-i>0$, $2^{d+z}<3^d$ and $z<3d/5$ since $3^5<2^8$.

## 3. A small collection of initial reverse paths

Stop immediately after the $i$th letter $O$, taking the empty prefix for $i=0$. Let $z_0$ be its number of letters $E$. Throughout this prefix the reverse orbit of $-1$ consists of negative **integers**. Indeed, after $k\le i$ odd and $e$ even reverse steps the difference from the actual integer path is $2^{e+k-i}3^{i-k}(x+1)$, an integer by the binary input condition.

For fixed $z_0$ there are at most $2^{z_0}$ possible prefixes **across all $i$**. Their negative endpoints have magnitudes in $[1,2^{z_0}]$. A nonempty prefix starts with $E$ and cannot return to $-1$. Every valid integer inverse word is recovered by iterating the deterministic signed shortcut from its endpoint to its first hit of $-1$. The empty prefix accounts for endpoint $-1$ itself. This counting step avoids multiplying the estimate by the clock horizon.

There remain $d$ odd reverse steps. In particular $A=3^d a$ is an integer with $A\le3^d2^z$. Substituting $x=Dq-c$ and $y=Dp-c$ gives

$$
 D3^d p=D2^{d+z}q+N,\qquad
 N=c3^d+(1-c)2^{d+z}-A.
 \tag{2}
$$

We need $D\mid N$. For $1\le d\le30$ we have $z\le17$, and $|N|\le(c+2^{17})3^{30}<3^{42}$. So $N=0$ would force $3\mid q$, which we exclude. For larger $d$, whenever $D\mid N$, a fixed word in (2) allows only **one** class of $q$ modulo $3^d$, since $2^{d+z}$ is invertible there. As $d\le H$, this costs a fraction $3^{-d}$ among all ternary residues.

## 4. Count the next 30 odd steps by their offsets

For $d>30$ split the rest of the word just after 30 more $O$ letters. Let the two new parts have $z_1,z_2$ even letters, respectively. Fix the initial prefix of §3 and the entire final part. Let the initial magnitude be $a_0$. After the middle part the magnitude is

$$
 \frac{2^{30+z_1}a_0+B}{3^{30}},
 \qquad 0\le B<3^{30}2^{z_1}.
$$

The offset $B$ is integral by composition. For its bound start the positive-magnitude maps at 0. Each of the 30 additions of $1/3$ is multiplied by at most $2^{z_1}$ times $(2/3)^r$ where $r$ is the number of later odd letters. Sum the geometric progression.

Distinct middle words give distinct offsets. On rationals with odd denominator a reverse $E$ step has even numerator and a reverse $O$ step has odd numerator, even after reduction. Thus the signed forward itinerary recovers the word from its endpoint. In the final numerator $A$ the coefficient of $B$ is $2^{d-30+z_2}$. Hence (2) determines $B$ modulo $D$. There are at most $1+2^{z_1}$ possible middle words, using $D\ge3^{42}$.

The final part has at most $\binom{d-30+z_2}{z_2}$ choices. By a union bound, the fraction excluded among **all** ternary residues by $d>30$ is at most

$$
 \sum_{d>30}3^{-d}
 \sum_{z_0+z_1+z_2<3d/5}
 2^{z_0}(1+2^{z_1})\binom{d-30+z_2}{z_2}.
$$

Put $r=3/8$. In the inner sum insert the upper factor $r^{z_0+z_1+z_2-3d/5}\ge1$ and sum all three indices from 0 to infinity. Since $1+2^{z_1}\le2\cdot2^{z_1}$, the bound is at most

$$
 \frac{2(1-r)^{29}}{(1-2r)^2}
 \sum_{d>30}\left(\frac{r^{-3/5}}{3(1-r)}\right)^d
 <32(5/8)^{29}(100/3)<1/500 .
$$

The ratio is below $97/100$ by raising to the fifth power. Removing also the $1/3$ of residues divisible by 3 leaves more than half, proving (1).

[Finite checks](../../checks/price_clocks.py) exercise the bounds, the exact slope and offset identities and the lifting argument. The universal conclusion uses the proof above. The argument introduces no extra hypothesis about Collatz or random parity.
