# How many joins can still need two premises?

[Basic arrows](unary-extension.md) · [One-price problem](../../cards/one-premise.md) · [Integer checks](../../checks/path_edges.py)

**Paper corollary for the hard `Later` branch.** Keep the exact one-price sources, walks and targets. Assume $m\equiv15\bmod48$, $m>1$ and use only odd $0<r<w$. Write $J(r)=6r+1$. Then

* **For $w\le4m+195$, `Win` is equivalent to the existence of one path** in the graph constructed below.
* For $r<6m+5$, every join still needing two premises is among
  $$
  r=4s+3,\qquad m<s<(3m+1)/2,\qquad s\equiv15\bmod24.
  $$
  This leaves at most one candidate per 48 consecutive odd indices. The tests below remove further candidates.
* Every odd $r<8m+5$ outside the class $7\bmod8$ has a single-premise replacement. In the class $5\bmod8$ this extends to $r<16m+5$ and to arbitrarily many iterations of a common lifting rule.

These assertions keep every actual caller and its strict price. In particular the upper-price test below needs $u<w$ even when its new argument $u$ exceeds $r$. The construction gives no universal path to a goal. The other obligations of [`PowerPairedUnit.joint_iff`, lines 23–36 and 67–71](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedSplit.lean&raw=1) remain.

## 1. The rules of the graph

Use [`Derive` and `Win`, lines 23–44](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedCrossing.lean&raw=1) with the original [`Input` and `Output`, lines 22–27](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerAdjacentBoundary.lean&raw=1). Keep all sources, including $w,3w$, all walks in their stated directions and every goal, including $J(w)$. Ordinary shortcut steps $T$ are available in both directions. For any odd $r<w$ a rule with premises $r,3r$ and conclusion $J(r)$ is available.

For each certified row replace the rule by the arrow proved below. Use the [basic arrows](unary-extension.md) when applicable. When two arrows are justified one may keep both. An uncertified row keeps its original rule. Reserve any row chosen for goal deletion in its original two-premise form until the deletion step.

Write $P$ for any predicate containing the sources and closed under the original walks and licensed rules. An arrow from either premise to $J(r)$ valid in every such $P$ preserves the full least closure. Indeed the old rule follows from the arrow and every originally closed predicate satisfies the arrow. This argument allows simultaneous replacement even when a certificate uses an original rule at a different price index within the same tuple.

There is also a deletion that preserves **winning**. At $r=4m+3$ the premise $3r$ walks to $2m+1$, a goal, by [the seven identity](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerTriplingBand.lean&raw=1) since $(r-1)/2=2m+1$. Delete this rule after the other replacements. If a derivation of any goal uses it, take a use with no earlier use in its premise trees. Its second premise alone now yields a goal without the deleted rule. This proves the equivalence for `Win`. Arbitrary vertices need not retain their old derivations. The same deletion works at $r=4m+1$, since $T^3r=Tm$. The lifting rule below also gives a full-closure alternative there.

## 2. Two ordinary calculations

For odd $n$, write $n+1=2^e h$ with $h$ odd and let $v=3^{e-1}h$. Call the test $v\equiv1\bmod4$ the **right fork**. When it holds, $n$ walks to $2n+1$. Otherwise $n$ walks to $\lfloor n/2\rfloor$. To see the latter case, after $e-1$ steps the two values are $2v-1,v-1$, and
$$
 T^3(2v-1)=(3v-1)/4=T^2(v-1)
$$
for $v\equiv3\bmod4$. The right case is proved in the [basic argument](unary-extension.md#walks-that-already-settle-the-rule). These are explicit versions of [`PowerSixTriple.triple`, lines 70–76](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSixTriple.lean&raw=1).

For $w>4m$, every $0<y<2m+1$ with $y\equiv1\bmod3$ already satisfies $P(y)$. This uses the proof of [`one_mod`, lines 32–50](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedUnit.lean&raw=1). Stop at 1. For even $y$ the odd input $(y-1)/3<m$ walks to $y/2$. For $y>1$ with $y\equiv1\bmod4$, replace $y$ by $T^2y=(3y+1)/4$, smaller and still 1 modulo 3. Otherwise $y=6a+1$ with $a$ odd and $3a<m$. Both premises are inputs and $a<w$. There is no assumption of failure at $m$.

Consequently for odd $0<s\le(3m+1)/2$ we have $P(s)$ if $s\equiv1\bmod4$ or $s\equiv3\bmod8$. Indeed $T^2s=(3s+1)/4$ in the first case and $T^3s=(9s+5)/8$ in the second are 1 modulo 3 and below $2m+1$. We also have $P(s)$ if $s\equiv1\bmod3$, or if $s\equiv2\bmod3$ and $2s<3m+1$. For the last case the odd number $(2s-1)/3$ is an input that maps to $s$.

## 3. A repeated lift for five modulo eight

Suppose an odd $s$ has any one of the following certificates in the original system.

1. $P(s)$ is supplied by the sources and rules.
2. $P(s)\Rightarrow P(3s)$.
3. The right fork holds at $3s$.

If $r=4s+1<w$, then $r$ has one of these same three certificates with $s$ replaced by $r$. Indeed $T^3r=Ts$, proving the first case. In the third case $3r+1=4(3s+1)$ multiplies the odd-fork parameter $v$ by 9, preserving the test. In the second case use that same third certificate if the right fork holds at $3r$. Otherwise
$$
 P(3r)\iff P(\lfloor3r/2\rfloor)=P(J(s)).
$$
From $P(r)$ we get $P(s)$ and hence $P(3s)$. The licensed join $s<r<w$ gives $P(J(s))$ as needed. Each of the three certificates yields a single arrow at $r$, from $3r$ in cases 1 and 3 and from $r$ in case 2.

Every odd $s<4m+1$ has one of these certificates by the [basic argument](unary-extension.md). In its one modulo sixteen case use the displayed orientation, without the optional earlier join. Thus the lift covers all $r\equiv5\bmod8$ with $r<16m+5$. Iterating covers
$$
 r=4^k s+(4^k-1)/3<w
$$
for every $k\ge1$ with a certified odd starting $s$. Every intermediate index is smaller than $r$. This also works at $s=m$, since $3m$ is an original input. In particular the earlier example $m=15,r=61$ has a full-closure certificate despite equality in the short test.

## 4. One modulo sixteen up to $8m+5$

Only $r\ge4m+1$ needs further work, so $w>4m$. Use the [simultaneous reduction](unary-extension.md#remaining-cases) for $r=16a+1$, replacing $b$ from $a$ by $3b/4$ while $4\mid b$. Then
$$
 P(r)\iff P(9b+1),\qquad P(3r)\iff P(18b+1),\qquad 2b\le2a\le m
$$
by $r<8m+5$.

* If $b$ is even, the earlier reduction gives $P(r)\iff P(J(s))$ and $P(3r)\iff P(3s)$ for odd $s=3b/2<m$. With $s<r<w$ the join at $s$ gives $P(r)$ from $P(3r)$. Use $3r\to J(r)$.
* If $b$ is odd, take $s=3b\le3m/2$. Then $P(r)\iff P(s)$ and $P(3r)\iff P(J(s))$. For $s\not\equiv7\bmod8$, §2 supplies $P(s)$, so use $3r\to J(r)$. For $s\equiv7\bmod8$, the [basic seven calculation](unary-extension.md#remaining-cases) gives $P(s)\Rightarrow P(3s)$ since $s<4m+1$. Thus $P(r)$ gives both premises at $s<r<w$ and yields $P(3r)$. Use $r\to J(r)$.

The classes 3 modulo 8 and 9 modulo 16 already have ordinary walks at every size. This proves the stated result outside 7 modulo 8.

## 5. The remaining seven rows

Take $r=4s+3$ with $s$ odd and $q=2s+1$. As before $P(3r)\iff P(q)$. Use $r\to J(r)$ whenever the right fork holds at $q$, since $2q+1=r$. If it fails then $P(3r)\iff P(s)$, so the same arrow works whenever $P(s)$ is supplied. At $s=m$ use the goal deletion of §1.

Assume $4m+3<r<6m+5$. Then $m<s<(3m+1)/2$. By §2 the only possible exceptions are $s\equiv7\bmod8$ divisible by 3, equivalently $s\equiv15\bmod24$. Two further tests apply.

* **When $s\equiv7\bmod16$**, write $s=8h-1$ with $h$ odd. Failure of the right fork at $q$ gives $27h\equiv3\bmod4$, so $T^4s=(27h-1)/2$. This value is 1 modulo 3 and below $2m+1$ if $27s+3<32m$. In that range §2 supplies $P(s)$.
* **When $s\equiv15\bmod16$**, set $u=(9s+7)/2$. Then $u\equiv7\bmod8$ and $9r+1=8u$. Directly $T^3(3r)=u$ and $T^3J(r)=J(u)$. Also $P(3u)\iff P((u-1)/2)\iff P(s)$ since $(u-1)/2=T^2s$. If the right fork at $q$ failed, the premise $P(3r)$ gives both $P(u)$ and $P(s)$, hence $P(3u)$. For $u<w$ use the licensed join at $u$ to obtain $P(J(r))$, giving $3r\to J(r)$. For $u=w$ the source $w$ supplies $P(3r)$ already, so use $r\to J(r)$. This leaves only $9r+1>8w$ in this class. The test at $u$ itself works at arbitrary sizes.

In particular throughout $27r<128m+69$ every surviving binary join has $s\equiv15\bmod48$ and $9r+1>8w$. This is a necessary condition only.

## 6. The path cutoff

For $m\ge159$ and $w\le4m+195$ we have $w\le6m+5$. The only possible $s$ left by the first test of §5 would satisfy $m<s<m+48$ and $s\equiv15\bmod24$. Since $m\equiv15\bmod48$, that gives $s=m+24\equiv7\bmod16$. Here $27(m+24)+3<32m$, so §5 removes it. All remaining rules are single edges. A finite derivation is now a path from a source.

For the smaller possible values of $m$, the ordinary identities $T^7(15)=10$, $T^{54}(63)=61$ and $T^{31}(111)=61$ already give paths from inputs below $m$ to the goal $m$ using reverse steps. One can drop every join on these three inputs. This proves the stated path cutoff for the whole hard branch.

The [checks](../../checks/path_edges.py) replay the identities and exercise strict bounds. The argument is on paper. It gives neither an unrestricted path nor a proof of convergence. The longer lifting and upper-price arguments use the **one-price** licenses. Applying them to five prices would require checking each auxiliary `Earlier` condition separately.
