# How much time does one directed replacement save?

**Goal** · Exclude every S54 witness, in either orientation. This proves both official steps.<br>
**Verdict** · A single jump has a seven-step allowance on either side. Finding one valid meeting for every witness remains open. The paper’s density result allows multiple jumps and exceptions.

## The exact target

Write $T(2n)=n$, $T(2n+1)=3n+2$, and let $\tau$ be the first time to 1, with value $\infty$ on failure. In [`PowerPairedClock.Joint` and `open_steps_iff`, lines 112–143](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedClock.lean&raw=1), $(x,y)$ is $(t,9t+2)$ in either order with $\tau(x)=h$, $\tau(y)=\infty$. The time $h$ is least over **every** such disagreement, in either order. Keep the other hypotheses on $m,w$. The selected $t$ may differ from $w$.

The general principle is to compress both endpoints of a proposed connection by known numbers of steps. For a positive pair $(a,b)=(u,9u+2)$ in either order, suppose $T^{i+e}r=T^i a>2$ and $T^{j+d}r'=T^j b>2$ for $e,d\ge0$. A sufficient certificate is

$$
 T^p x=T^q r>2,\qquad q<p+e,\qquad
 T^k y=T^\ell r'
$$

for arbitrary nonnegative $k,\ell$. Indeed, $\tau(r)=h-p+q$, since the orbit after 1 stays in $\{1,2\}$. Hence $\tau(a)=h-p+q-e<h$ while $b$ fails. Apply [`Least.fresh`, lines 69–90](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedClock.lean&raw=1). Only the saving on the successful side matters. The other common value just has to exist.

## A source of such pairs

The replacement in [*Power-smaller witnesses for a directed Collatz test*, § One smaller implication](https://rstation.ai/problems/collatz/papers/345) has $z=1+2^{14}v$, $z'=3z-1$, $s=128v$, $A(s)=81s+2$, $B(s)=729s+20=9A(s)+2$, for $v\ge1$. Direct iteration gives

$$
 T^8 z=T A(s)=1+64\cdot81v,\qquad
 T^{13} z'=T^6 B(s)=1+2\cdot3^7v .
$$

Thus **either** ordering $(r,r')=(z,z')$ or $(z',z)$ saves seven steps on the successful arm. The finite search for a candidate $r$ can stop at $r\le 2^{h+6}$ since $\tau(r)<h+7$ and $T(n)\ge n/2$. There is no comparable bound here on the failed-side meeting clock.

**Sufficient strengthening.** For each `Joint` find a $v\ge1$ and either ordering satisfying the displayed certificate with $e=7$. One can also use the weaker requirement $\tau(r)<h+7$ and a meeting of $y,r'$ alone. This would settle S54 even if some $t$ admit no density-based steering path. The special congruence comes directly from the two compression identities. A different compressed pair works just as well.

## What blocks an iteration?

* If the actual successful arm first visits $z$, then $A(s)$ has already earned its price. Minimality gives success of $B(s)$ and hence of $z'$. It gives no upper bound on $\tau(z')$. For $v=5$ the clocks jump from 45 to 164. Each later departure needs its own time bound.
* At the X04 center $-1/3$, [`PairedOddThird.third`, lines 41–48](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FPairedOddThird.lean&raw=1) buys both orientations with a lag bound. Write $3t+1=2^K D$ and $3u+1=2^{K-2}D$. At $(K,D)=(16,7405)$, the clocks on $(t,u)$ are $(102,100)$ but on $(9t+2,9u+2)$ they are $(113,192)$. The second pair cannot have the required above-2 meeting with the stated lag. This [prior counterexample](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-ab326e7c12#n-ab326e7c12) concerns a universal lag estimate. All four starts succeed. When $x=t$, the first saving suffices **if** the two other arms meet at any clocks. For $x=9t+2$ that saving is on the wrong side.

The [signed steering alternative](../docs/arguments/signed-steering.md) uses all replacements without transporting their clocks. It reaches a different exact formal criterion and gives a test that rules out an entire class of proposed bounds. [Integer replay](../checks/paired_clock.py).
