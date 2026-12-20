# A return window that grows with the actual start

[Fixed-floor proof](price-window.md) · [First-column minimum](../../cards/inverse.md) · [Checks](../../checks/price_window.py) · [Formal conclusion](../../cards/crossing.md)

**Paper deduction for S52.** The [fixed-floor test](price-window.md) by itself cannot work uniformly by searching only a fixed number of steps as the first exponent grows. A bound on two logarithms and the **earliest** occurrence of the least price extend the available time. The missing step is still to force a later observation on one trajectory. No new Lean proof is claimed.

## 1. An exact target

Keep all hypotheses of the [five-price failure `U s`](../../cards/crossing.md#what-has-to-close). Write $Z$ for the minimum stripped price of a rejected positive input. Use the [actual first column](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedLogFirst.lean&raw=1) to choose the least positive rejected value of the form $2^h Z-1$. Here $h\ge2$ and $\gcd(Z,6)=1$. Starting from this value, take the first $h$ odd steps, obtaining the rejected even point

$$
 x=3^h Z-1,\qquad H=\log_2(x+1).
$$

For any $t>0$ with $y=T^t x$ even, write $y+1=3^b u$ with $3\nmid u$. Put $Y=\log_2(y+1)$. Use $e$ odd departures and $f=t-e$ even departures from $x$ up to $y$. Put $p=e+h-b$, $\theta=\log_3 2$ and $\Phi_t=3^{\lfloor\theta t\rfloor+1}/2^t$. The whole segment lies above $2^{33}$ by [the original floor argument](price-window.md#1-what-would-settle-the-site).

It would suffice, **for every such failure**, to force any one of these observations.

| Condition on the later time | Target upper bound |
|---|---|
| $t<301994$ or $f+t/800\le H$ | $u\le\Phi_t Z$, equivalently $p\le\lfloor\theta t\rfloor$ under this condition |
| $t\le 2.70((1-\theta)H+\theta Y)$ | $u\le\Phi_t Z$ |
| $t\le 2.70H$ | $u\le Z$ |
| $t<17087915$ if the larger floor $2^{40}$ holds | $u\le\Phi_t Z$ |

If the endpoint is still unknown, the second row also works with $Y$ replaced by $\log_2(m+1)$, since every rejected endpoint is at least $m$. In particular the third row permits $t\le4.27h$ for **every** initial exponent, with no extra buyer hypothesis. The price bound of that row is different from the first two. This is an extension of [the return question](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=6e5249e0b8c54d7dac2749861b0b3387). It uses the least exponent as well as the least price. Showing only that $u\ge Z$, or producing another incoming branch at time zero, cannot meet any of these targets.

## 2. A sharper error when few steps are even

For $0\le i<f$ write $j_i$ for the number of odd inputs **before** the even departure numbered $i$, counting the even departures from zero. The shifted update multiplies $x+1$ by $3/2$ at odd inputs and replaces it by $((x+1)+1)/2$ at even inputs. Iterating gives

$$
 2^t(y+1)=3^e(x+1)+C,\qquad
 \frac{C}{3^e}=\sum_{i=0}^{f-1} 2^i(2/3)^{j_i}\le 2^f-1.
$$

The first departure is even, so $C>0$. Thus the log error from [equation (2)](price-window.md#2-the-error-in-the-multiplier) also satisfies

$$
 E=\log(u/Z)-p\log3+t\log2
   =\log\left(1+\frac{C}{3^e(x+1)}\right)<2^{f-H}. \tag{3}
$$

This bound is independent of the number of odd steps between successive halvings.

## 3. From the log error to the sign

For $t<301994$ use the fixed-floor proof. Now suppose $t\ge301994$ and $f+t/800\le H$. We show

$$
 p\le\lfloor\theta t\rfloor
 \quad\Longrightarrow\quad
 t\log2-p\log3>2^{-t/800}. \tag{4}
$$

Here are the two inputs from Eric Merle's [`Logs23` development](https://github.com/ericmerle3789/one-obstruction-three-faces-lean/tree/cd92689908fabd161d06ffdb04b43bb83a5894e0/logs23/Logs23), using the hosted Principia port.

* If $p\le0$, the left side is at least $t\log2$. For $0<p<2^{334}$ use [`MerleFiniteBridge`, lines 42–58 and 259–267](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FMerleFiniteBridge.lean&raw=1). The integer `qBr'` exceeds $2^{334}$. Apply `bridge_gap_thm` at $k=p,L=t$ and then `bridge_value_thm`. The absolute linear form is at least $10^{-101}>2^{-336}>2^{-t/800}$. Its sign is positive because no positive power of 2 equals a power of 3.
* If $p\ge2^{334}$, the [definition `two_log_lower` and `two_log_lower_thm`, lines 18–23 and 216 onward](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FMerleTwoLogBound.lean&raw=1) give the lower bound $\exp(-10^{12}\nu^5)$ with $\nu=1+\lfloor\log_2 p\rfloor$. Here $\nu\ge335$ and $1600\cdot10^{12}\nu^5\le2^{\nu-1}\le p<t$. Verify the first inequality at 335 and use $(336/335)^5<2$ for every subsequent step. Since $\log2>1/2$, this gives (4).

By (3) and (4), this lower branch forces $u<Z$. On the other branch $3^p>2^t$ and $E>0$ give $u>\Phi_t Z$. Both alternatives establish the first test in §1. The final test is already the fixed-floor result.

### A version using just the two heights

The second test applies even to unequal prices and avoids counting odd steps. The shifted product gives $Y-H=e\log_2 3-t+E/\log2$. Therefore

$$
 f+t/800-H=(1-\theta+1/800)t+E/\log3-((1-\theta)H+\theta Y).
$$

Since $E\le(t+3)/(5\cdot2^{33})\le4t/(5\cdot2^{33})$ and $\log2-0.6309\log3>4/(5\cdot2^{33})$, the sum of the first two terms on the right is less than $0.37035t$. As $2.70\cdot0.37035<1$, the second test implies $f+t/800<H$. The argument uses only the floor and the two even endpoints of a single segment. It gives the sign test at any such pair, without asserting that the first price is minimal.

### A floor-free form for long segments

In fact for $t\ge301994$ the two-height sign test holds on **every** positive segment between even endpoints satisfying the displayed height condition. No rejected-site hypothesis or lower floor is needed for this statement. Write $S=(1-\theta)H+\theta Y$. Use the sharper form of (3) before taking the logarithm, and substitute $f-H=(1-\theta)t-S+E/\log3$. This gives

$$
 (1-\theta)E
 \le \exp((1-\theta)E)-\exp(-\theta E)
 <2^{(1-\theta)t-S}.
$$

For $t\le2.70S$, use $\theta<2/3$ and $\theta-17/27>1/800+1/20000$ to get $E<3\cdot 2^{-t/800-t/20000}<2^{-t/800}$. Thus (4) again proves the sign test. At shorter times the original floor is retained in §1.

## 4. Earliest occurrence lengthens the equal-price window

A rejected $y$ has $u\ge Z$. Suppose $u=Z$. The point $2^b Z-1$ is positive, because its $b$-th iterate is $y>0$. Its label is rejected by invariance. Therefore $b\ge h$ by [`FirstColumn.physical`, lines 85–95](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedLogFirst.lean&raw=1). In particular $p\le e$. This use of the exponent fails if $x$ is an arbitrary location of the same price.

Since the prices agree, $t\log2-p\log3=E>0$. The fixed-floor estimate gives

$$
 \log2-(p/t)\log3\le\frac{t+3}{5\cdot2^{33}t}
 \le\frac{4}{5\cdot2^{33}}<\log2-0.6309\log3.
$$

Thus $e\ge p>0.6309t$ and $f<0.3691t$. If $t\le2.70 H$ then

$$
 f+t/800 < (0.3691+1/800)\,2.70H = 0.999945H < H.
$$

By §3 the lower branch would force $u<Z$, a contradiction. This proves the third row. Finally $2.70\log_2 3>4.27$, so $2.70H>4.27h$. The [rational checker](../../checks/price_window.py) verifies these numerical comparisons and the exact offset identity. The large-exponent theorem is used as stated in the source. It was not recompiled here.

### Any two occurrences of one price

The intermediate calculation also works with a signed difference of exponents. Suppose $x+1=3^s z$, $y+1=3^b z$ for a common price $z$, with the whole segment above $2^{33}$. Here $s$ may be greater than $b$, and $z$ need not be minimal. The sign calculation in §§2–3 uses neither minimality nor the order of the exponents. Substitute $s,z$ for $h,Z$. Equality of prices forces $t\ge301994$ and

$$
 \log_2(x+1)< f+t/800
 =t-p-(b-s)+t/800 < 0.37035t-(b-s).
$$

Consequently

$$
 t>2.70\bigl(\log_2 z+(\log_2 3-1)s+b\bigr).
$$

For the global price $z=Z$, each of $s,b$ is at least the first exponent $h$ by the rejected-preimage argument above. Thus **any two** even occurrences of $Z$ on a rejected trajectory, including those starting later, have separation greater than $2.70\log_2(3^h Z)$. This argument needs the two observations on a common orbit. Times along distinct incoming branches cannot be subtracted.

## 5. What a clock search cannot do

The first test's arithmetic inequality itself is impossible if the elapsed time is too small relative to $h$. Indeed if $p\le L=\lfloor\theta t\rfloor$, then $b=e+h-p\ge e+h-L$. In the identity in §2 both $2^t(y+1)$ and $3^e(x+1)$ are divisible by $3^{\max(0,e+h-L)}$. Since $C>0$ and $C<3^e2^f$, this yields

$$
 3^h<3^L 2^f<2^{t+f}.
$$

In particular $t>h\log_2(3)/2$ is necessary even before imposing minimality. A construction using only a fixed number of steps must separately bound $h$ or treat the remaining exponents in another way. This is a limit of that proposal, independent of proof search.

A surviving construction could use input-dependent times in the windows above or instead [find a meeting with a smaller accepted point](../../cards/inverse.md#sufficient-extension-of-an-inverse-path-theorem). The missing construction must exploit the other properties of the **same** rejected site. If supplied for every site, [`PowerPairedLists.joint_iff`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedPanel.lean&raw=1) gives both official steps. The estimate here is a separation theorem, in the opposite direction from the required existence theorem.
