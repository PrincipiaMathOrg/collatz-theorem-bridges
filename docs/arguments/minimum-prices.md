# One order for many independently found proofs

[Exact S56 target](../../cards/prices.md) · [Small verifier](../../checks/prices.py)

## 1. Compute the least key at which a proof exists

**General statement.** Take any well-ordered set of keys. Each request $x$ has a nonempty set $D_x$ of allowed keys. A fixed menu gives rules $x\leftarrow(y_1,\ldots,y_s)$ with finitely many prerequisites. A rule with no prerequisites is a direct proof. Every rule is sound whenever **all** its prerequisites hold. For this scheduling result the rules and their validity must be independent of the eventual choice of keys, except for requiring each prerequisite to have a strictly smaller key.

A local proof of $x$ is a finite rooted tree of such rules. Choose keys from the specified sets at each occurrence, strictly decreasing towards the leaves. Even multiple occurrences of one request may have different keys. Let $m(x)$ be the least root key of any such tree, or $\infty$ if there is none.

**Claim.** Every request with finite $m$ can be proved simultaneously with its key exactly $m(x)$. One rule per proved request suffices. There is no uniform bound required on tree sizes or the number of alternatives.

**Proof.** Take a minimizing tree at $x$. Its immediate children have keys smaller than $m(x)$. Replacing those keys by their own minima only lowers them. Thus a rule from $x$ to earlier requests is available at the minimum keys, using all its original prerequisites. Select such a rule at every finite minimum. Induction on the common keys proves all these requests. Give arbitrary allowed keys to unused requests. Any request without a tree has been excluded from this induction. It needs its own proof if it is part of the final goal.

This is the well-ordered version of [Knuth's proof by minimum derivation value, §§1, 3–5](https://web.engr.oregonstate.edu/~huanlian/papers/knuth77.pdf#page=2). For a rule producing $x$, use the function

$$
 g_x(r_1,\ldots,r_s)=\min\{d\in D_x:\ \forall i,\ r_i<d\}
$$

with empty minimum $\infty$. It is monotone and increases strictly above every finite argument whenever the output is finite. On any finite restriction with finitely many keys, relabel those keys by integers in increasing order and use this definition for real thresholds, so it is a superior function as required. Knuth's finite computation accepts the cheapest current offer with all prerequisites settled. If it charged more than the true minimum, a minimizing tree would contain a still-unsettled vertex of smaller value with all children settled. The offer there contradicts the choice. Infinite menus need no effectiveness assumption in the argument above. To **compute** with such a menu one must specify how to find or exclude the relevant contacts.

## 2. The exact two-price calculation at a common threshold

For [the hosted factor, lines 20–36](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FPairedGapTransfer.lean&raw=1), put $a=\nu_2(v)$ and

$$
 F(v)=
 \begin{cases}
 257 & 3\mid v\text{ or } a\ge11,\\
 2^{19-a}+1 & 3\nmid v,\quad4\le a\le10,\\
 65537 & 3\nmid v,\quad0\le a\le3,
 \end{cases}
 \qquad t(v)=4608 F(v)v.
$$

Every $F(v)$ is odd. Thus $t(v)$ determines $a$ and there are at most two choices of $F(v)$, each determining $v$. When two different indices share a threshold, the larger has factor 257 and is divisible by 3. The other index has factor divisible by 3, possible only for $a=4,6,8,10$. Conversely $v=257\cdot2^a w$ and $u=(2^{19-a}+1)2^a w$ with $w$ odd and prime to 3 realize these four kinds of ties.

Fix a threshold $t$ that occurs, with $L=K(t-1)$ and $U=Kt$. Different thresholds give disjoint right intervals because they are multiples of 4608. The following formula is for **one-prerequisite** rules, including S56 meetings. A direct terminal meeting has no prerequisite. Assume that all earlier right intervals have been processed. A fixed request used as a prerequisite must itself be proved at its fixed key. The computation can scan fixed requests and right offers in increasing key order as explained below.

For each index $v$ of this threshold, let $a_v$ be the cheapest numerical price of an offer using **no right request at this same threshold**. Take the minimum among these options supported by the menu.

* A terminal meeting, an earned right at an earlier threshold, or an earned left $B_p$ with $p<t$ offers $L$.
* An earned physical $P_n$ offers $\max(L,n+1)$, provided this is at most $U$.
* There is no offer from a left $B_p$ with $p\ge t$ or from a later right interval.

Here “earned” means a rooted proof exists. The endpoint conventions matter. At $L$ a right follows $B_{t-1}$, at $U$ it precedes $B_t$, and at either price it precedes the physical request at that price. Missing or unaffordable offers cost $\infty$.

Then the minimum numerical price of the right proof is

$$
 r_v=\min\left(a_v,\
 \min_{\substack{u\ne v,\ t(u)=t\\ C_v\text{ may use }C_u}}
 \operatorname{cap}(a_u+\mathbf1_{u>v})\right),
 \qquad
 \operatorname{cap}(x)=
 \begin{cases} x&x\le U,\\ \infty&x>U. \end{cases}
$$

The second minimum has at most one term. At equal prices smaller indices come earlier. Using a larger index therefore costs one extra tick. A minimizing path using a peer can be chosen without a return to its original request. Otherwise keep the subtree at that return, which has a strictly lower key. Since there are at most two peers including the original, this proves the formula. A path reaching a fixed request may stop its local calculation there, provided that request has already earned its key.

**No circular evaluation.** For a bounded menu, sweep the keys from low to high. A physical $P_n$ can affect the above formula only at prices at least $n+1$. A right with price $n$ can pay $P_n$ immediately. The first can never be used to justify the second at the same price. Any fixed request with no eligible earlier proof is left unearned. For S56 every bounded key prefix has finitely many requests, since $t(v)\ge4608\cdot257v$. With a specified finite cap on each clock, checking a contact on a given edge is also finite.

For the stronger design that demands **every fixed request**, there is a convenient shortcut. Treat all fixed requests as available at their fixed keys, compute the formula in increasing threshold order, and then verify each fixed request has a direct or strictly earlier offer using these prices. If all tests pass, induction justifies the initially assumed availability. Conversely any valid schedule dominates the computed prices by induction on thresholds, so it passes these fixed-request tests. Requiring every right request as well adds the condition that every $r_v$ be finite.

## 3. Application to the entire left family

Use the chains specified in [the card](../../cards/prices.md). If $9\mid q$, include the free edge to $B_{8q/9}$. Recursively join each chain to a proof at its final smaller left index. Left keys are fixed, so a splice is legal. Induction on $q$ gives a finite rooted proof at each $B_q$. Section 1 now selects the single common price assignment, keeping each retained certificate at its original two clocks. The right threshold formula supplies the explicit implementation for this particular family.

In this version every left request is earned, but **unneeded physical and right requests can fail the menu test**. The [`univ_meets_B` lemma, lines 170–188](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FHitUniversal.lean&raw=1) brings every positive integer into some left class without a price bound. Thus all starts succeed once all left requests do. This last passage makes no claim about the clocks needed for those unpriced meetings. It explains precisely why omissions from the induction are safe here.

**Negative test.** Suppose the only two offers are $P_n\leftarrow C_v$ and $C_v\leftarrow P_n$ with $L\le n<U$. At $r=L$ the first is affordable and at $r=U$ the second is affordable. Since neither is rooted, both minima are infinite. In contrast, any genuinely earned $P_{n-1}$ offering a meeting to $C_v$ puts $r_v\le n$ and makes both $C_v$ and $P_n$ payable. Here the offers are an abstract menu test, without a claim that any chosen integer pair actually meets. The [checker](../../checks/prices.py) also compares the minimum formula with enumeration for all its small menus.

## 4. The second leg in X02

A useful consequence applies to **every** right index $v$ with $\nu_3(v)=2$. Suppose we are testing one second leg from $C_v$ in the full schedule requiring all fixed requests. The buyer is a left request $B_q$ with $q>t(v)$, so the first leg is valid at every price of $C_v$. For this local comparison assume the same permitted pair of clock bounds for a physical contact and a right contact to the same value.

There is no new destination at exactly the same threshold. Indeed $F(v)=257$. If there is a distinct peer $u$, Section 2 gives $u<v$, $a=\nu_2(v)\in\{4,6,8,10\}$, $F(u)=2^{19-a}+1$ and $3\nmid u$. Equating the thresholds forces $\nu_3(F(u))=2$. The four factors $32769,8193,2049,513$ have respective 3-adic valuations $2,1,1,3$. Thus only $a=4$ works. In this case $C(u)=2^{67}u-17<K(t(v)-1)$, because $4608\cdot32769>2^{27}+1$. The **same pair of clocks** therefore meets an already cheaper physical request at every allowed price of $C_v$. This substitution uses the full schedule. It would need an earned physical proof in the left-only version.

At the upper price $K t(v)$, a genuinely new second-leg right contact can consequently be sought only among

$$
 t(u)<t(v),\qquad 2^{67}u-17\ge K t(v),\qquad
 0<u<v,\qquad (3\mid u\ \text{or}\ 32\mid u).
$$

The first inequality already implies $u<v$ since $F(u)\ge257$. If the last disjunction fails then $F(u)\ge32769$, making the physical value cheaper. These restrictions concern gains over the physical option. They do not themselves prove a meeting or exclude gains from earlier left requests. Global compatibility of the other requests still uses Section 2.

To locate X02 precisely, put $D=3^{42}$, $M=3^{83}$ and take

$$
 v_0=(D-5+17\cdot2^{20})2^{-87}\bmod DM,\qquad
 v=v_0+DM b,\qquad q=(2^{20}C(v)+5)/D,\quad b\ge0.
$$

These are the E028 lifts from the 19 December audit. They have $v\equiv1989\bmod2187$, hence $\nu_3(v)=2$. The [checker](../../checks/prices.py) verifies the residue and the affine coefficients giving $t(v)<q$ on every lift. [`univ_B_iterate`, lines 66–71](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FHitUniversal.lean&raw=1) gives $T^{63}B(q)=Dq-5=2^{20}C(v)$, so $T^{83}B(q)=C(v)$. Thus the same-threshold simplification applies to the entire requested family without eight additional halving steps. Finding a valid second leg on that family is still open.

## Source trail and remaining estimate

Mali's local search for `"PairedOrbitCover"` returned [the strict-price audit](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-9822eaccd2) and [the ordinary-class equivalence](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-fb357d45fe). Searching `"directed" "rank" "well-founded"` surfaced the earlier cheaper-helper criterion L240. The local queries `"generalization" "Dijkstra" "algorithm"` and `"Knuth" "shortest"` returned no result. A separate primary literature search located the cited 1977 paper. Its finite theorem solves the scheduling part, without providing any new orbit meetings.

To finish via this construction, prove the chain condition for **each** $q>0$ with $9\nmid q$. A single pair of clocks working on one residue class gives no uniform bound on other requests. Varying the price at unrelated appearances of an unproved helper would also fail the rooted test.
