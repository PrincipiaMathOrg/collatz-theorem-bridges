# When can a two-premise rule use just one incoming path?

**Goal** · On the S46 one-price route, keep the original walks and the same cutoff. Resolve the hard Later branch in S53 and X03 without importing any extra price.<br>
**Verdict** · A paper argument reduces every join at $r<4m+1$ to at most one unknown premise. This removes branching for a whole range of prices. It does not produce the remaining path. A separate [expansion test](../docs/arguments/conditional-pairs.md) would handle arbitrary prices if its estimate were proved.

## Exact formal consumer

Use [`PowerPairedUnit.joint_iff`, lines 23–36 and 67–71](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedSplit.lean&raw=1). Retain `Demand`, `Site`, `Limit`, `Anchor`, `Balance`, `Residual`, $x\le203m$, $z\le769m$, and the original `Buy` alternative. Under no `Buy`, prove `Bridge` for `Front`, `Flat` for every `Later` with $3w<m$, and `Win` for every `Later` with $m\le3w$ and $m\equiv15\bmod48$. This proves both official steps. Here we use the precise hosted successor of S46. The earlier masks are not being identified with the newer `Retain` fields. [These fields](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedResidual.lean&raw=1) stay in place.

Write $P$ for [`PowerPairedHeight.Derive`, lines 23–44](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedCrossing.lean&raw=1) at **one** fixed set of parameters. Start from every `Input` and from $w,3w$. In particular $P(n)$ for $0<n<m$ and $m>1$. Use only the actual `Walk` rules. They include both directions of the shortcut map $T$. At odd $0<r<w$ there is a join

$$
 P(r)\land P(3r)\Longrightarrow P(J(r)),\qquad J(r)=6r+1.
$$

A win reaches an `Output` or $J(w)$. The join at $w$ is unavailable.

## When a path suffices

Suppose $w\le4m+1$. On licensed odd $r<w$, replace the join by the following arrow.

| Condition on the licensed row | Keep this arrow |
|---|---|
| $r\equiv7\bmod8$ | $r\to J(r)$ |
| $r>1$, $r\equiv1\bmod16$, and the exponent of 2 in $r-1$ is odd | $r\to J(r)$ |
| Every other odd row | $3r\to J(r)$ |

Keep the original sources, walks and goals. All closed predicates are unchanged, even if one adds arbitrary extra assumptions. Consequently `Win` is equivalent to finding a **single path** from a source to a goal. The [existing flattening lemma, lines 93–118](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedLow.lean&raw=1) uses walks alone for $3w<m$. The larger range here uses the extra arrows. For larger $w$ one can replace all the joins with $r<4m+1$ and any others that pass an individual test.

**Larger range on the hard Later branch.** The [path extension](../docs/arguments/path-edges.md) uses $m\equiv15\bmod48$ and the actual goals. It preserves `Win` through $w=4m+195$. In the range $r<6m+5$ at most one in any 48 consecutive odd indices can still need both premises. Some other rows are covered at arbitrarily large prices by repeated lifting. The goal deletion in this extension need not preserve arbitrary derivations. The full-closure guarantee of the basic table is separate.

## Why this works

The [proof and exact conditions](../docs/arguments/unary-extension.md) start with one fixed predicate containing the initial interval and closed under the original rules. Sometimes $3r$ already walks to $J(r)$ with no size restriction. In the remaining cases the missing premise follows from a smaller input or the [fork theorem](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSixTriple.lean&raw=1). The harder case reduces two labels at once by repeatedly replacing $b$ by $3b/4$ while $4\mid b$. The parity of the terminal $b$ determines which arrow is valid. Each new arrow implies the original join, giving equality of closures in both directions.

The [five-price application](../docs/arguments/sparse-joins.md) has a different license. The table still applies on each licensed row below $4m+1$. It can be used before the adversarial path choices of [Svenullrich's test](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-52b8d65b4e#n-52b8d65b4e).

## Correction and remaining work

A first argument required $3r<8m+1$ and paid for an earlier auxiliary join. At $m=15,r=41$ that method asks the free interval to supply $m$ itself. Yet $41\equiv9\bmod16$, so an ordinary walk already gives the arrow. The [earlier check](../checks/one_premise.py) is retained as evidence for the narrower test. The [stronger check](../checks/unary_extension.py) covers the table and boundary cases. Neither check proves existence of the path.

To close the Later branch one needs paths at **all** required small prices and legal derivations at all higher prices. A [sparse test of conditional pairs](../docs/arguments/conditional-pairs.md) gives an alternative at any price. The independent `Front` and `Flat` obligations in the formal consumer still apply.
