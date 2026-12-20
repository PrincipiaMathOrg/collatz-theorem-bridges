# A return window and a quantitative gap between prices

[The actual S52 minimum](../../cards/inverse.md) · [Fixed site and formal conclusion](../../cards/crossing.md) · [Rational checks](../../checks/price_window.py)

**Extension.** With [Merle’s two-logarithm bound and the first-column exponent](growing-window.md) the equal-price window grows with the actual rejected start. The fixed-floor proof below also controls nearby, unequal prices.

**Goal.** Both official steps via S51 and S52. Find a second even position at a price low enough to contradict rejection. The following paper argument gives a window at **any** certified floor and a lower bound on the price at each individual clock. It does not supply the second observation.

The extension in [the longer window argument](growing-window.md#a-floor-free-form-for-long-segments) also gives a sign test without a floor on sufficiently long segments satisfying a height condition.

The starting point is [the project discussion of Aleksei Novgorodtsev’s return bound and its sign extension](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=6e5249e0b8c54d7dac2749861b0b3387). For the number-theoretic input see [Novgorodtsev, *Contact prefixes and arithmetic obstructions*, §4](https://doi.org/10.5281/zenodo.25342743). That paper uses Farey neighbors to exclude a multiplier crossing before first contact. Here the numerator may be shifted by two different endpoint valuations. We keep an explicit log margin on **both** sides.

## 1. What would settle the site

Fix [one rejected tuple `U s`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedGapSite.lean&raw=1), and use that tuple's tree throughout. Let $Z$ be its least stripped price. The [first column](../../cards/inverse.md#start-with-the-correct-minimum) supplies a rejected even point $x=3^h Z-1$ on the orbit starting at $2^h Z-1$. All following positions are rejected. A verified floor for this orbit is $M=2^{33}$. Indeed [`DescentTwoPow33.reachesOne_le`, lines 593–595](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FDescentTwoPow33.lean&raw=1) says every positive input up to that value reaches 1. The tree contains 1 and is shortcut invariant, so it contains every such input.

**Sufficient strengthening.** For every such failure, starting from this $x$, force **one** $0<t<301994$ with $y=T^t x$ even and

$$
 \frac{\operatorname{price}(y)}{Z}\le
 \Phi_t:=\frac{3^{\lfloor t\log_3 2\rfloor+1}}{2^t}.
 \tag{1}
$$

The right side lies between 1 and 3. For example at $t=8$ it is $729/256$. Equivalently one can aim for $e+h-b\le\lfloor t\log_3 2\rfloor$, where $e$ is the odd count on the segment and $b=v_3(y+1)$. The calculation below proves why either test contradicts the minimum. This would rule out every `U s`, hence give `Buy` or `Cross` and [both open steps](../targets.md). An earlier observation on a different incoming branch, a second description of time zero or a change of predicate does not establish (1).

At the larger floor $M=2^{40}$ the window increases to $0<t<17087915$. An actual positive buyer $q$ satisfying $2^{40}q\le m$ would supply that floor. The argument at $2^{33}$ uses no such buyer. Use a larger row only when the larger floor is proved for **every point of the segment**, endpoints included.

## 2. The error in the multiplier

Use arbitrary positive even $x$ and $y=T^t x$, $t>0$, with all states at least $M$. Write $x+1=3^s z$, $y+1=3^b u$ with $3\nmid zu$. The prices are exactly $z,u$ because the two shifted states are odd. Put $p=e+s-b$, an integer of either sign, and $x_i=T^i x$.

$$
 \log(u/z)=p\log 3-t\log 2+E,\qquad
 0<E\le\frac{t+3}{5M}. \tag{2}
$$

For the shifted product, each even input contributes $\log(1+1/(x_i+1))$ to $E$ while odd inputs give no correction. The first input is even and every even input before the endpoint is at least $2M$, since its successor is at least $M$. Thus $0<E\le(t-e)/(2M)$. The unshifted product instead gives

$$
 E=\log(1+1/y)-\log(1+1/x)
    +\sum_{\substack{i<t\\x_i\ {\rm odd}}}\log(1+1/(3x_i))
 \le (1+e/3)/M.
$$

Take two fifths of the first upper bound and three fifths of the second to obtain (2). No periodicity or distinctness of the states was assumed.

## 3. A general Farey test

Choose nonnegative integers $a,c$ and positive $B,D$ satisfying

$$
 \frac aB<\frac{\log2}{\log3}<\frac cD,\qquad Bc-aD=1.
$$

Set $W=B+D$ and

$$
 \Delta_- = B\log2-a\log3-\frac{B+3}{5M},\qquad
 \Delta_+ = c\log3-D\log2 .
$$

Require $\Delta_->0$. For $0<t<W$ exactly one of the following holds.

| Test | Consequence |
|---|---|
| $3^p<2^t$ | $\log(u/z)\le-\Delta_-$ |
| $3^p>2^t$ | $\log(u/z)>\Delta_+$ and $u/z>\Phi_t$ |

To prove this put $A=ct-Dp$, $J=at-Bp$. The determinant gives

$$
 t=BA-DJ,\qquad t\log2-p\log3=A(B\log2-a\log3)+J\Delta_+.
$$

If the fraction $p/t$ were strictly inside the two neighbors, $A\ge1$ and $J\le-1$ would give $t\ge W$. Below or at the lower neighbor we have $A\ge1,J\ge0,t+3\le A(B+3)$. Subtract the error bound (2). Above or at the upper neighbor $A\le0,J\le-1$ and $E>0$. The integer $p$ is then at least $\lfloor t\log_3 2\rfloor+1$. This proves both rows. In particular **the two prices cannot agree**.

At a global minimum only the second row is possible. It directly contradicts (1). At multiple even observations in a span shorter than $W$, **any two** log prices are separated by at least $\Delta=\min(\Delta_-,\Delta_+)$. Thus at most $1+\lfloor\log(V/U)/\Delta\rfloor$ observations can have prices in a common interval $[U,V]$ with $0<U\le V$. This last test can use many distinct observation times without preselecting a particular pair.

## 4. Certified examples

Each row is conditional on its own floor. No inequality at equality $t=W$ is asserted.

| $M$ | $a$ | $B$ | $c$ | $D$ | $W$ |
|---|---:|---:|---:|---:|---:|
| $2^{33}$ | 79,335 | 125,743 | 111,202 | 176,251 | 301,994 |
| $2^{40}$ | 190,537 | 301,994 | 10,590,737 | 16,785,921 | 17,087,915 |
| $2^{50}$ | 10,781,274 | 17,087,915 | 53,715,833 | 85,137,581 | 102,225,496 |
| $2^{71}$ | 6,586,818,670 | 10,439,860,591 | 65,470,613,321 | 103,768,467,013 | 114,208,327,604 |

For $2^{33}$ the check gives $\Delta_->1/1400000$ and $\Delta_+>1/280000$. Thus a second price at most $(1+1/280000)Z$ already contradicts minimality, uniformly in the allowed time. At $2^{40}$ the corresponding sufficient bound is $(1+1/20000000)Z$. For small integral $Z$ these tiny uniform allowances can reduce to equality. The clock-dependent bound in (1) can allow substantially larger prices.

The [rational checker](../../checks/price_window.py) encloses $\log x$ for $x=2,3$ by summing $2\sum_{i=0}^{82} v^{2i+1}/(2i+1)$, $v=(x-1)/(x+1)$. The remainder is at most $2v^{167}/(167(1-v^2))$. It then checks the determinant, the signs and the margins. It also checks 14,153 short pairs of actual even states at floor 16. In the $3x+5$ control, 76 returns to itself after five shortcuts on a cycle above 16, inside the eight-step window calculated for the original map. The shifted odd-step identity in (2) is where the additive constant matters.

**Limits.** The clock here counts shortcut steps, including all intervening halvings. Bounds on the period of a cycle can use additional hypotheses unavailable for a segment. See [Mali's floor audit](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-7abdb27147#n-7abdb27147). Neither that audit nor these numerical windows yields the required observation on an actual rejected orbit.
