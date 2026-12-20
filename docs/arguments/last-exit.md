# How much of a height interval can live starts cover?

[Return target](../../cards/near-return.md) · [Arithmetic replay](../../checks/last_exit.py) · [Formal steps](../targets.md)

The argument combines three facts. First contacts contain the last points below any high threshold on an escaping orbit. One such point can account for only as many thresholds as its next rise. The set of possible points has a power saving in size. The first and third facts leave an **upper** estimate on the second quantity to be proved.

## 1. Projecting a last exit onto its starting value

Suppose some positive orbit is unbounded. The ordinary and shortcut maps agree on boundedness, since a skipped ordinary value has the form $3x+1$ for an observed $x$. The unbounded shortcut orbit is injective, as a repeated point would force a periodic tail. In particular it eventually stays above each fixed threshold.

Write $L=2^h$ for $h\ge21$ sufficiently large that the chosen start is below $3L/2$. For each integer $3L/2<R\le2L$ take the last point $n<R$ of this orbit. Then

$$
 n<R\le\min_{t\ge1}T^t n,\qquad
 Tn=(3n+1)/2,\qquad L\le n<2L.
$$

Indeed an even point cannot jump upwards, and $n\ge(2R-1)/3$. All these starts are odd and strictly below every later point. They are also $3\bmod4$, since $T^2 n=(3n+1)/4<n$ for $n>1$ congruent to 1 modulo 4.

**Why first contact occurs.** In [Novgorodtsev's supplement](https://zenodo.org/api/records/25430695/files/Collatz_Structure_Supplement.zip/content), `Contact.lean` uses `S` for the shortcut. Its `horizon` turns survival through $26h$ into a first contact before $26h$. `TwoZeros.lean` (`twoZeros`) and `Focus.lean` (`limits`) give the window on the [card](../../cards/near-return.md). To see the pressure towards contact, while $x\ge2^{17}$ the odd step ratio is at most $(3+2^{-17})/2$. Raising to power 306 gives the bound $306q\le485 P_q$ along every live prefix. At $q=26h$ this forces $13P_q-7q>30h+5$. At the last preceding odd input the score was at most six smaller. Thus an odd contact already occurred. At the first such endpoint the overshoot is at most five. The two-zero argument gives the lower time bound, and combining the upper score with $306q\le485 P_q$ gives the upper time bound. The ordinary clock is $q+P_q$. We have not identified this clock with $q$.

Consequently $n\in C_h$ with the **same** starting value. More explicitly, a parity prefix of length $h$ fixes the unique residue of its start modulo $2^h$ and thus at most one member of the band. Choose a positive finite horizon $D_n$ per member. The integer interval

$$
 \left(n,\ \min_{1\le t\le D_n}T^t n\right]
$$

contains $R$ and has exactly $d(n)$ integers. Intervals with upper endpoint below the lower endpoint are empty. The intervals of the different last points cover all $L/2$ thresholds. In particular

$$
 L/2\le \sum_{n\in C_h} d(n). \tag{1}
$$

There is no independence assumption or requirement of equal observation times. Each summand refers to one actual orbit from its own first-contact source. A signed sum would allow unrelated downward paths to cancel the intervals of the escaping orbit, invalidating (1).

## 2. A self-contained count at the exponent on the card

It is enough that each $n\in C_h$ stays at or above $n$ for the first $h$ steps. Use $p=306/485$. The drift calculation gives $P_h\ge ph$. The two exact numerical inequalities required here are

$$
 (3\cdot 2^{17}+1)^{306}\le 2^{17\cdot306+485},
 \qquad
 485^{20\cdot485} < 2^{19\cdot485}(306^{306}179^{179})^{20}.
$$

The [integer replay](../../checks/last_exit.py) checks both. The second is precisely $H_2(p)<19/20$ in exponential form, with $H_2(x)=-x\log_2 x-(1-x)\log_2(1-x)$.

The [parity bijection](column-count.md#1-binary-parity-and-odd-bases) places one of each $h$-bit word in the interval $[L,2L)$. Under independent Bernoulli bits of parameter $p>1/2$, any word with at least $ph$ ones has mass at least $2^{-hH_2(p)}$. Their total mass is at most one. This is just a counting device. Hence

$$
 \# C_h\le L^{H_2(p)}=o(L^{19/20}).
$$

Under (R) on arbitrarily high bands, (1) would give $L/2\le O(L^{H_2(p)+1/20})=o(L)$, a contradiction. Thus [`NoDivergentOrbit`](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) follows. The estimate (R) is the open part. Even an unbounded collection of successful scales is enough. The mean is over **all** retained contacts, with no test that they are global minima.

The same argument works for a computable larger list such as all starts surviving the first $h$ steps, with the mean taken over that list. One may also choose a smaller list if one proves that it still contains every relevant last exit.

## 3. Using the stronger ballot bound

Let $\eta=H_2(\log_3 2)$. [Chuhadar, Theorem 1.2 and the three-block argument](https://doi.org/10.5281/zenodo.24915806) bounds the count of global future minima in an interval of length $H$ by $O(H^\eta/(\log H)^{3/2})$. For a **finite** first contact the theorem's global-minimum hypothesis is unavailable. Use the intermediate [`ballot_count_three_halves_bound`, lines 2406–2418](https://github.com/BuraChuhadar/collatz-natural-density/blob/fd0ff340b54d5cddfce79ce3ed072b11d92e288f/CollatzMoonshot/BallotMartingaleFutureMinima.lean#L2406-L2418) instead. It counts residues modulo $2^k$ satisfying

$$
 2^{i+1}<3^{P_i+1}\qquad(0\le i\le k).
$$

For $k\ge192$ the displayed product of the two barrier factors and the middle square-root factor in that theorem is $\gg k^{3/2}$. The proof bounds the initial survival, the middle transition and the reversed final survival separately. For the transfer to an arbitrary interval compare [the residue argument, lines 517–536](https://github.com/BuraChuhadar/collatz-natural-density/blob/fd0ff340b54d5cddfce79ce3ed072b11d92e288f/CollatzMoonshot/ShortIntervalBallotAndDivergentGaps.lean#L517-L536).

For a contact, liveness at every prefix through $h$ gives

$$
 2^i\le(3+1/L)^{P_i}
 \le3^{P_i}\exp(h/(3L))<\tfrac32\,3^{P_i}
 \qquad(0\le i\le h).
$$

So the finite residue bound applies. In **any** interval of $H$ consecutive integers with $4\le H\le L$, use $k=\lfloor\log_2 H\rfloor\le h$. Each residue occurs at most twice. After enlarging the constant for $k<192$, we obtain

$$
 \#(C_h\cap I)\ll H^\eta/(\log H)^{3/2}. \tag{2}
$$

This gives the weaker sufficient mean $o(L^{1-\eta}(\log L)^{3/2})$ by (1). It also gives a local variant. Let $A=3L/2$ and choose $H\to\infty$ with $H\le L/2$. It suffices on arbitrarily high bands to establish **both** conditions below.

* For each $n\in C_h$ with $n\le A$, some positive-time iterate is at most $A+H/2$.
* For $n\in C_h\cap(A,A+H]$, the mean of $d(n)$ is $o(H^{1-\eta}(\log H)^{3/2})$, again using denominator at least one.

Indeed the thresholds $A+H/2<R\le A+H$ could then be covered only from the latter interval. By (2) it covers $o(H)$ integers, insufficient. There is no requirement on the starts above $A+H$. For instance $H=\lfloor\sqrt L\rfloor$ works with a mean $O(H^{1/20})$ by the elementary prefix count repeated with $k=\lfloor\log_2 H\rfloor$.

## 4. Four uncontrolled starts in three bands

On arbitrarily high triples $[L,2L),[2L,4L),[4L,8L)$ allow at most **four exceptions in total**, with no return requirement for those starts. Require (R) on the other contacts in each of the three bands. A bounded number of exceptions per group is compatible with the result even if there is at least one at every height.

For every real $R\in(3L/2,8L]$ the last point below it on an escaping orbit is in these three bands. Integrate over thresholds with measure $dR/(R+1)$. A controlled interval has mass at most $d(n)/L$, so all controlled intervals together have mass $o(1)$. For an exceptional point the next step alone bounds the mass by

$$
 \log\frac{Tn+1}{n+1}=\log(3/2)
$$

when $Tn>n$. But the total mass of the target tends to $\log(16/3)>4\log(3/2)$. This is a contradiction. The calculation only charges exits on the same escaping orbit. The quantity $d(n)$ may be computed separately for every candidate without knowing that orbit.

## 5. Another formal input and a limitation

For the pointwise $O(L^{1/20})$ version one can avoid any count of finite candidate words. Along an escaping orbit [`SummableOrbitWeights.converges`](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FSummableOrbitWeights.lean&raw=1) gives $\sum_i(T^i x)^{-19/20}<\infty$. Start its application at the first odd input and restore the finite excluded prefix. Each term from $[L,2L)$ is at least $(2L)^{-19/20}$, and their total tends to zero by summability. So the orbit has $o(L^{19/20})$ points there. A uniform excess bound on those points suffices as in §1. The mean over all contacts calls for the separate count in §2 or §3.

On a periodic orbit even its minimum returns exactly, yielding excess zero. For instance the shortcut with odd rule $(3n+5)/2$ has the cycle $19,31,49,76,38$. Every point on it has zero excess within five steps. Thus the interval test for escape leaves the [cycle step](rotated-cuts.md) separate. It also does not prove the strict contraction deadlines of S66.

## Source trail

Mali's `"Novgorodtsev" "cofactor"` found [the earlier contact paper](https://doi.org/10.5281/zenodo.25342743). We followed it to [the later source-rigidity paper](https://doi.org/10.5281/zenodo.25430695) and read `Contact.horizon`, `twoZeros`, `limits`, `focused`, and the distinct `RationalCap` and `sufficient18728` statements in its supplement. The query `"last exit" "escaping" orbit` also found [L111](https://principiamathorg.github.io/collatz-approach-rating/#record/L111), on mass attracted to physical last exits. Here the sum measures the widths of threshold intervals. The query `"future minima" Collatz` found Chuhadar's paper. We checked the [map convention](https://github.com/BuraChuhadar/collatz-natural-density/blob/fd0ff340b54d5cddfce79ce3ed072b11d92e288f/CollatzMoonshot/Basic.lean#L19-L23), [future-minimum definition](https://github.com/BuraChuhadar/collatz-natural-density/blob/fd0ff340b54d5cddfce79ce3ed072b11d92e288f/CollatzMoonshot/DistinctnessCycleLawAndFutureMinimaDensity.lean#L647-L648), and the finite and interval declarations above. These are source readings, with no local rebuild or integration claimed.
