# Two first prices with the same two endpoints

**Goal** · Both official steps via S67. This also gives a restriction on X05 at every lift satisfying its two ordinary identities.

**Status** · Paper reduction. The remaining task is a universal replacement of one comparison at a strict cutoff. There is no such construction here.

## What the first prices miss

For a shortcut-invariant label $P$ write $Q(P,d)$ for $P(d)\leftrightarrow P(9d-1)$ at $d>0$, $d\equiv1\bmod9$. Let $W$ be the [original weight](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314CriticalOriginal.lean&raw=1). The [Sparse weight](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOneFamilySparseLocalizedFailure.lean&raw=1) is $V(d)=d$ on the registered live set $S$ and $V(d)=9Hd$ elsewhere, where $H=196609$.

[`Row314InvariantMinimaClient.witnesses`, lines 26–45](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314InvariantMinimaClient.lean&raw=1) supplies two first failed comparisons, a least opposite $m$ and a separating request issued by $m$. Equality of labels alone supplies no path. [`Row314CriticalTransfer.Link`, lines 25–32 and 130–159](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314CriticalTransfer.lean&raw=1) pairs two comparisons when changing rank. We can additionally insist on the **specific endpoints $1,m$**, give one of the prices priority, and impose a third test involving only requests issued by $m$. The label is chosen in this argument. This extra conclusion is unavailable for an arbitrary fixed label.

## An exact sufficient construction

Use undirected ordinary edges $\{n,Tn\}$ and comparison edges $e_d=\{d,9d-1\}$ at the eligible $d$ above. A comparison is called *anchored* in a graph if its two ends connect by finite paths to $1$ and $m$, in either order.

For every $m>1$ with every $0<n<m$ reaching 1, test the following data.

1. $B\in S$ is positive with $B<Hm$ and `Residual4`. The edge $e_B$ is anchored using ordinary edges and comparisons $V(d)<B$ only.
2. $A>0$, $A\equiv82\bmod576$, with the two possible original prices from [`two_original`](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314CriticalOriginal.lean&raw=1). In the same graph add comparisons $W(d)<W(A)$. The edge $e_A$ is anchored here. Call this graph $G$. Retain $W(A)<W(B)$ and $B<V(A)$.
3. In $G$, a path from $1$ to $m$ must be possible upon adjoining the [filtered list of requests issued by $m$](../docs/arguments/anchored-prices.md#3-the-issuer-list-must-span-the-gap). Their prices may exceed both cutoffs. This is a necessary test on the input.

**Open replacement.** For every such input, connect the ends of $e_B$ **or** the ends of $e_A$ by a path in $G$. Equivalently for these anchored data it suffices to connect $1$ and $m$ in $G$. Do not assume payment of the requests in step 3. The [ordered variant](../docs/arguments/anchored-prices.md#4-more-freedom-in-choosing-a-replacement) permits using earlier ones **in a specified order**.

**Why this suffices.** If convergence fails, fix the actual least positive integer whose orbit avoids 1 $m$. First raise the $V$ cutoff until the terminals $1,m$ connect. Keep the strict lower set, then do the same for $W$. The two critical edges meet the required endpoints before they are added, while $1,m$ remain disconnected in $G$. The component of 1 supplies a single invariant with both genuine minima. The source rule forces step 3. The proposed replacement contradicts the disconnection.

**Payoff for X05.** Under the counterexample construction, on the side of $m$ in step 1 every comparison on a path has $d\in S$ and $8m+2\le d<B$. In particular when $B\le8m+2$, an aligned source $N$ must meet $m$ by ordinary shortcut paths alone. The argument fixes no extra digits of the source. It does not show that this meeting is impossible.

[Graph argument and source checks](../docs/arguments/anchored-prices.md) · [Finite controls](../checks/anchored_prices.py) · [Formal goals](../docs/targets.md)
