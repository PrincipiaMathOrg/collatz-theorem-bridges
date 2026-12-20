# Can different proof paths choose different prices?

**Goal** · S56 and X02. Prove both steps using the [ordinary meeting criterion](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FHitUniversal.lean&raw=1).<br>
**Result** · A theorem about minimum-cost proofs lets us combine different local prices into one schedule without lengthening a single retained meeting. Only the helpers used in a proof need a price that pays for a witness. The uniform construction of the paths remains open.

## What to prove

For any positive integers $x,y$, a meeting is a pair of nonnegative clocks $i,j$ with $T^i x=T^j y$. Here $T$ is the continuing shortcut map. Put $K=2^{40}$. Use the three kinds of requests with [the hosted values and meeting relation](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FPairedOrbitCover.lean&raw=1) in the 19 December order. The **value** is the start of the orbit. The **key** says what is earlier.

| Request | Value | Key |
|---|---|---|
| Physical $P_n$ | $n$ | $(n,3,0)$ |
| Left $B_q$ | $2^{63}q-5$ | $(Kq,1,0)$ |
| Right $C_v$ | $2^{67}v-17$ | $(r,s,v)$ with $K(t(v)-1)\le r\le Kt(v)$ and $s=2$ at the lower endpoint, $s=0$ elsewhere |

All indices are positive. Use lexicographic order and [the actual $t(v)$](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FPairedGapTransfer.lean&raw=1), given explicitly in [the argument](../docs/arguments/minimum-prices.md). A proof may restrict contacts to a fixed, directed menu of demonstrated meetings. A price can affect only the comparison of keys. Fix that menu before combining proofs.

**Sufficient extension.** For each $q>0$ with $9\nmid q$, find a finite chain from $B_q$ ending at a meeting with 1 or at some $B_p$ with $0<p<q$. Each link is an allowed meeting. Require strictly decreasing keys along **that chain alone**. Intermediate requests may be physical or right. Different chains may select different prices for the same helper. A chain may stop at the first earlier left request it reaches.

For $q=9d$, add the unconditional meeting from $B_{9d}$ to $B_{8d}$. The identity $T^3(8s-5)=9s-5$ at $s=2^{63}d$ proves it by [`univ_three_steps`, lines 44–52](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FHitUniversal.lean&raw=1).

**Why it suffices.** Transitivity already gives `Hit (B q) q` for all $q$, hence every positive start meets 1 by [`PairedOrbitCover.hit_B_all_iff`, lines 192–204](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FHitUniversal.lean&raw=1). This gives the ordinary statement and [both open steps](../docs/targets.md). The unpriced claim with unrestricted clocks is equivalent to Collatz. The **extra** conclusion concerns the actual menu. There is a single choice of prices at which every needed request has an earlier witness from that menu. This enables independent searches with different per-link clock bounds. Transitivity alone can exceed those bounds.

**Unavoidable clock cost.** A [general lower bound for meeting chains](../docs/arguments/clock-obstruction.md) rules out a uniform cap on both clocks and number of links. For some arbitrarily large $q$ the sum of the larger clock on each link must exceed $\log_6(q/2)$, for every choice of prices.

## What the general theorem contributes

[Knuth, *A generalization of Dijkstra's algorithm*, §§3–5](https://web.engr.oregonstate.edu/~huanlian/papers/knuth77.pdf#page=4) computes minimum values of finite derivations when each production cost is nondecreasing in each input and at least the largest input. A production here takes the earliest admissible key strictly above the key of a helper. The [proof and explicit price formula](../docs/arguments/minimum-prices.md) handle the countably many requests, ties and unused helpers. Every right threshold in this problem has at most **two** indices.

Choosing a separate price for **each link** loses the conclusion. A physical buyer and a right helper in its price interval can each appear earlier than the other in different orders. A pair of such offers has no path to a settled request. The [finite checker](../checks/prices.py) tests this failure, the exact tie formula and the joint realization claim.

This is a paper reduction for ordinary meetings. A proof in a particular derivability predicate would have to justify its own rules, including any joint premises and price-dependent guards.
