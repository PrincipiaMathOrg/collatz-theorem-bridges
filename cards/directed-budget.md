# How much weight must a family of directed implications carry?

[Reading the BSD inputs](../docs/sources/bsd-budget.md) · [Exact finite tests](../checks/directed_budget.py) · [Two-way version using meetings](mixing.md)

**Goal** · Both open steps, via S63 at modulus one. This also tests one fixed failed site in S51.<br>
**Status** · Paper criterion. No family of arrows with the required bound at unbounded sizes is known here.

## The estimate to prove

For arbitrarily large $M$, use vertices $1,\ldots,M$. Let $f(i)$ be the bit for eventual arrival at 1. Certify arrows $i\to j$ by proving **only** $f(i)=1\Rightarrow f(j)=1$. Keep the same meaning of $f$ throughout. An arrow may use a path of such implications. A physical orbit meeting supplies both directions. Assuming either endpoint already has the desired label without proof would not certify anything.

Give the certified arrows nonnegative weights $W_{ij}$, zero elsewhere. Write $x_+=\max(x,0)$. Find weights for which

$$
 \eta=2-\sum_{ij}W_{ij}^2>0,\qquad
 a+b=o(\eta),\qquad
 a=\frac1M\sum_i(1-\sum_j W_{ij})_+,\qquad
 b=\frac1M\sum_j(1-\sum_i W_{ij})_+ .
 \tag{1}
$$

This is a **single matrix**. Only deficits matter. Row and column sums may exceed one. The gap $\eta$ may shrink. With a fixed gap it suffices to cover all except $o(M)$ rows and $o(M)$ columns to weight at least one.

A concrete sufficient task is to give every active row $i$ a set of $d_i>0$ distinct certified successors, distributing its weight uniformly. Leave $o(M)$ rows inactive. For some fixed $\delta>0$ show

$$
 \sum_{i\text{ active}}\frac1{d_i}\le 2-\delta,\qquad
 \sum_{j=1}^M\left(1-\sum_{i\to j}\frac1{d_i}\right)_+=o(M).
$$

One can use a small number of generating rules and count destinations of paths. With only $o(M^2)$ ordered pairs in the support, (1) cannot hold. Indeed Cauchy gives $|\mathrm{supp}(W)|\ge M^2(1-a)^2/(2-\eta)$.

## Why the threshold is two

For **any** binary mark of share $p$, write $e$ for the sum of weights from a 1 to a 0 divided by $M$. The mass from 1 to 1 divided by $M$ is at least $p-a-e$ by summing the corresponding rows. From 0 to 0 it is at least $1-p-b-e$ by summing the corresponding **columns**. For $0<p<1$, Cauchy on these two disjoint squares gives

$$
 2-\eta\ \ge\
 \left(1-\frac{a+e}{p}\right)_+^2+
 \left(1-\frac{b+e}{1-p}\right)_+^2.
$$

Since $(1-z)_+^2\ge1-2z$, we have

$$
 e+a(1-p)+bp\ \ge\ \tfrac12\eta p(1-p). \tag{2}
$$

For $f$ the arrows give $e=0$. Thus (1) forces $p(1-p)=o(1)$ on a sequence of prefixes. If either official step failed, [the two lower densities in Lean](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1) would bound this product away from zero on **every** sufficiently long prefix. This proves the conditional implication. The same proof works on [one representative per short block](../docs/arguments/mixing.md#1-use-one-representative-per-interval), or for a single [failed proof tree](mixing.md#why-that-count-matters) with a full invariant mark having both signs. In the last application one needs the construction separately for every possible failure.

Signed weights give no extra latitude here. Clipping negative entries lowers the cost and weakly decreases both deficits. Deleting uncertified positive entries of total weight $o(M\eta)$ after clipping increases each deficit by at most $o(\eta)$. This conclusion depends on the one-sided quantities in (1).

## A version without finding the weights

Fix a directed support $E$ of certified arrows. Select nonempty sets $I,J$ of rows and columns that must receive at least one. Other rows and columns may still be used. The minimum cost $\sum W_{ij}^2$ for this problem is

$$
 \left[\min_{u,v\ge0,\ \sum_i u_i+\sum_j v_j=1}
 \sum_{(i,j)\in E}(u_i+v_j)^2\right]^{-1},
 \qquad u_{I^c}=v_{J^c}=0. \tag{3}
$$

A zero minimum inside brackets means infeasibility. Thus with all but $o(M)$ rows and columns required, it would suffice to prove that **every** distribution on these two sets gives a sum greater than $1/2$ by a fixed margin. The distribution may depend on the graph. The arrows can be chosen in response to the distribution if **all** the responses are valid for the same mark, since we can take their union for $E$.

To prove (3), call the minimum on the simplex $D$. For any feasible $W$, the inner product of $W$ with $u_i+v_j$ over $E$ is at least 1. Cauchy gives cost at least $1/D$. At a minimizing distribution move a small fraction of its mass to any allowed row $i$. Nonnegative directional derivative gives $\sum_{j:(i,j)\in E}(u_i+v_j)\ge D$. The column argument is identical. If $D>0$, take $W_{ij}=(u_i+v_j)/D$ on $E$ to attain cost $1/D$. This also proves the zero case by the first inequality.

The **sharp** count 2 has a direct explanation. If a nonempty proper subset $S$ has no outgoing arrow, put half the test mass uniformly on rows of $S$ and half on columns of its complement, taking all rows and columns as required. There is no mixed term. Each square contributes at most $1/4$. Thus $D\le1/2$. Conversely, if one component of mutual reachability covers $M-o(M)$ vertices, using all its paths with uniform weights gives cost 1 and vanishing deficits. Proving (1) through paths still requires real information about which starts can reach each other by implications.

## What can go wrong

* **Row coverage alone.** Give all rows the uniform distribution on the same set of $3M/4$ vertices. If exactly these vertices have mark 1, every implication holds and the cost is $4/3$. The column deficit is $1/4$.
* **Too little margin.** On two equal blocks give each row total mass $1-\tau$ uniformly on its own block and $\tau$ uniformly on the other. With opposite marks, $a=b=0$, $\eta=4\tau(1-\tau)$ and $e=\tau/2$. At $\tau=0$ the cost is exactly 2. As $\tau$ tends to zero the bound in (2) is asymptotically sharp. Merely bounding uncertified mass by $O(M\eta)$ fails.
* **Wrong target.** Mark whether a trajectory visits 5. Both colors have [positive lower densities via the predecessors of 5 and 85](../docs/arguments/signed-steering.md#3-a-necessary-use-of-small-values). Equation (2) forces at least a constant times $M\eta$ of the weight to cross from visiting 5 to avoiding it. Physical meetings proved entirely without the edge $5\to8$ preserve this mark. They cannot suffice.
* **Finite example.** On $1,\ldots,6$ take three groups $\{3,6\},\{1,2\},\{4,5\}$. From each vertex select all arrows to its own group and to the next group cyclically. All hit 2 in respectively $1,0,4,1,3,5$ shortcut steps in natural order. The 24 arrows with weight $1/4$ give cost $3/2$ with no deficits. Five cross the visits-5 mark in the forbidden direction for that mark. This is a check of the argument only.

**Next test.** In the graph supplied by a proposed family, count distinct reachable destinations and incoming mass. If (3) fails, use a minimizing distribution to identify precisely which inputs and destinations lack joint coverage. More applications of a rule that preserves the same two colors cannot fix a deficient cut.
