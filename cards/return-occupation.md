# From one low visit to many returns

**Goal — `NoDivergentOrbit` only.** A nonrepeating shortcut trajectory can spend very little time below a moving cutoff. A return-time estimate for the actual distribution of low states would turn that upper bound into a contradiction. Eventual cycles of all lengths are allowed.

## The two formal endpoints

Let $T(n)=n/2$ on even positive integers and $(3n+1)/2$ on odd ones. For $x$ uniform in $[1,2^j]\cap\mathbb N$ put

$$
k=\lfloor\tfrac12\log_2 j\rfloor,\quad R=2^k,\quad
L=\lceil j^{49/100}\rceil,\quad
V_j(x)=\#\{0\le t<6j:T^t x<R\}.
$$

[`PairedDistortion.moment_count`, lines 368–380](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FPairedDistortion.lean&raw=1) gives $25V_j64^k\le32\cdot125^k$ for an injective shortcut orbit. Any unbounded ordinary orbit has this property, since a repeated shortcut state would give bounded periodic continuation including the skipped states. Therefore an unbounded orbit has $V_j\le(32/25)j^{\frac12\log_2(125/64)}<L$ for large $j$.

It suffices to prove **$\Pr(V_j<L)=o(1)$ along an unbounded sequence of $j$**. Then bounded starts have upper natural density one. [`noDivergentOrbit_iff_arbitrarilyDenseBoundedOrbits_fromMazur`, lines 9–12](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FMazurConsequences.lean&raw=1) supplies the final implication with the predecessor input discharged.

## What survives from first passage

[Younso, *Individual first landings and joint passage times for the Collatz map*, Theorem 1](https://hexagonmath.org/pdf/2612.01860v1) implies that $t_0$, the first visit to $[1,\lfloor\sqrt R\rfloor]$, occurs before $5j$ outside probability $o(1)$. This guarantees a block of order $\log j$ consecutive visits below $R$ by $T(y)+1\le(3/2)(y+1)$. The gap is between this logarithmic guarantee and $j^{0.49}$ visits. More precise first-entry times do not count returns.

[Kac's lemma and invariance of the induced map, Bruin, Lemma 4 and Proposition 6](https://www.mat.univie.ac.at/~bruin/ET3.pdf#page=23) give mean return time $1/\mu(A)$ at each return to a set $A$ under the induced law of an ergodic invariant probability $\mu$. The entrance law here comes from actual positive integers. Treating it as stationary would assume the key point. Under an invariant probability on a countable set, a singleton of positive mass must return to itself.

## A sufficient finite extension

Let $t_{i+1}$ be the first $t>t_i$ with $T^t x<R$, with missing times set to infinity. For $0\le i<L$ define $\Delta_i=\min(j,t_{i+1}-t_i)$ if $t_i<6j$, and zero otherwise. A missing return from a time before $6j$ therefore costs the full $j$. Only trajectories through time $7j$ are needed.

Prove for some fixed $C$ and all integers $0\le u<j$,

$$
\frac1L\sum_{i<L}\Pr(t_0<5j,\ \Delta_i>u)
\le C(1+u)^{-1/2}.
$$

It suffices to do this along one unbounded sequence of $j$. Summation gives expected total truncated time on early entrants $O(L\sqrt j)=o(j)$. With probability $1-o(1)$ the total is less than $j$, so all these returns occur before $6j$. This proves the desired lower bound on visits.

The [weighted alternative](../docs/arguments/return-weights.md) replaces the tail theorem by an inequality on incoming mass at individual integers. It only needs a finite measure whose excess incoming mass **outside** $[1,R)$ is $o(j^{-0.49})$ and whose mass there is $o(j^{0.51})$. It specifies the required entrance weights and shows the obstruction to a pointwise inequality for plain power weights. Both proposed return estimates remain open.

[Search trail and source versions](../docs/sources/analytic.md)
