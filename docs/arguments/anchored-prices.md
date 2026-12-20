# The last comparison before two components meet

[Statement and missing construction](../../cards/anchored-prices.md) · [Finite controls](../../checks/anchored_prices.py)

## 1. From a price to a connecting edge

Let $s,t$ be disconnected in a graph. A set of additional edges has nonnegative integer prices. Suppose some finite path connects $s,t$ after these edges are made available. Let $r$ be the least price at which the edges of price at most $r$ suffice. Just before $r$, call an edge effective if its ends are in different components. If **at most one** edge of price $r$ is effective, that edge joins the two named components. Contract the components before $r$ to see this. A tie with two effective edges in series breaks the inference.

Keep only edges of price strictly less than $r$. Repeat for another price schedule that by itself connects $s,t$ when completely available. The earlier connecting edge keeps both of its paths to $s,t$ through every later step. The final strict graph still separates them. This works for any finite number of schedules with the same uniqueness property. All paths are finite, even in an infinite graph.

The underlying ideas are [Kruskal's Construction A, p. 49](https://www.cs.yale.edu/homes/lans/readings/routing/kruskal-1956.pdf#page=2) and the maximal failing vectors in [Natvig's multistate reliability theory, Definition 4](https://webdoc.sub.gwdg.de/ebook/serien/e/uio_statistical_rr/01-07.pdf#page=5). For the latter, use the connectivity bit as a monotone function of the price cutoffs. The resulting vector is maximal among disconnected states, since increasing any one coordinate through its critical price connects the terminals. This argument uses the deterministic ordering only. It does not require finite numbers of vertices, global distinctness of prices or a model of random independent failures.

## 2. Applying the two schedules

Use the notation in [the statement](../../cards/anchored-prices.md). Under a hypothetical failure choose the **least positive integer whose orbit avoids 1** $m>1$. The terminals $1,m$ start disconnected in the graph of shortcut edges, since reaching 1 is shortcut-invariant. All $0<n<m$ are in the component of 1. Both facts about smaller inputs and invariance persist as long as the terminals stay apart.

In any such graph use the predicate $P$ of membership in the component of 1, with an arbitrary value at 0. It is shortcut-invariant, normalized at 1, and $m$ is its least opposite. [`OneFamilySparseExactIssuer.request_at_least_failure`, lines 42–76](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FOneFamilySparseExactIssuer.lean&raw=1) supplies a failing comparison $c$ from a registered request with source exactly $m$. It has $c\in S$, $V(c)=c<Hm$. If we added all comparisons of $V$ price below $Hm$ without connecting the terminals, this would be impossible since both ends of $e_c$ would already agree. The same argument with all eligible comparisons guarantees a finite connecting path for $W$.

**First schedule.** Let $B$ be the first connecting price for $V$. Thus $B<Hm$. Every off-$S$ edge of price at most $B$ satisfies $9Hd\le B<Hm$, so both ends are below $m$ and hence connected to 1. Among the others only $d=B$ has price $B$. It must be effective. Consequently $e_B$ is anchored in the graph $G_V$ with $V(d)<B$.

**Second schedule.** Starting with $G_V$, raise the $W$ cutoff. An eligible edge of price $w$ effective before that price satisfies [`Active W`, lines 9–14](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314CriticalTransfer.lean&raw=1). Indeed membership in the component of one of its ends is an invariant separating the two ends and respecting every strictly cheaper $W$ edge. This argument works even if neither component contains a terminal. Thus [`original_distinct`, line 87](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314CriticalOriginal.lean&raw=1) gives the required uniqueness. The first connecting edge $e_A$ is anchored in $G$, the union of $G_V$ with all edges $W(d)<W(A)$, and $G$ still separates $1,m$.

For the indicator of the component of 1 in $G$, both $Q(P,A)$ and $Q(P,B)$ fail. All cheaper comparisons of their respective ranks hold. These are therefore the actual minima for **this same predicate**. By [`Row314InvariantMinima.witnesses`, lines 51–100](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314InvariantMinima.lean&raw=1), the pair obeys the original shape and strict inequalities. Its witnesses coincide with $A,B$ by uniqueness of active $W$ prices and the Sparse identity $V(B)=B$ at any $V$ minimum. In particular $B$ satisfies `Residual4`, $B<V(A)$, $W(A)<W(B)$, and $A\equiv82\bmod576$ with $W(A)=A$ or $W(A)=K2^{30} A$ for the exact constant in [`Row314CriticalOriginal`, lines 24–27](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314CriticalOriginal.lean&raw=1).

The predicate may enlarge the true basin of 1. It is chosen **after** imposing the strict cutoffs. This is a reduction to a restricted set of possible contradictions. It makes no assertion that the original first failed pair for `ReachesOne` connects the named endpoints.

## 3. The issuer list must span the gap

Keep the distinct registered parent values $c$ from source $m$ satisfying

$$
 c>0,\quad c\in S,\quad \mathrm{Residual4}(c),\quad
 B\le c<Hm,\quad c\le196608m+212362,\quad W(c)>W(A).
$$

This is a finite set. Add its comparison edges to $G$ for a connectivity test. If 1 and $m$ remain disconnected, take the resulting component of 1 as the new invariant. Both $A,B$ still fail, because the paths attaching them to the two terminals persist. They retain both minima. The exact issuer theorem again produces a separating request $c$. It meets the displayed bounds by that theorem, $V$ minimality and [`strict_issuer`, lines 13–24](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FRow314InvariantMinimaClient.lean&raw=1). Its edge has already been added, a contradiction.

Consequently, after contracting the components of $G$, the filtered issuer edges contain a simple path from 1 to $m$. If just one candidate remains it must itself be anchored in $G$. Several candidates can require a chain. In particular there is no inference that $c=B$ or that all comparisons with $V(d)<c$ are paid.

## 4. More freedom in choosing a replacement

Give the filtered issuers **any total order**. Starting at $G$, add these edges one at a time until the terminals first connect. With $c$ that first connecting issuer, write $G'$ for $G$ plus just the earlier edges in this list. The three comparisons $e_A,e_B,e_c$ are all anchored in $G'$, where $1,m$ are still disconnected. It is possible that $c=B$.

This yields an alternative sufficient theorem. For each input of the card choose an ordering. At every position $c$ for which $e_c$ is anchored in the graph with the preceding list entries included, give a path in that graph connecting the two ends of **any one** of $e_A,e_B,e_c$. Apply the statement at the actual first connecting position. The path contradicts separation. The only extra edges allowed here are earlier entries of this particular source list. The justification for those edges is a separate first-connection argument with its own component predicate. It gives no extra comparisons for an arbitrarily fixed label.

## 5. X05 and compression of the paths on the side of $m$

In $G_V$ every comparison edge in the component of $m$ has

$$
 d\in S,\qquad 8m+2\le d<B .
$$

Indeed the off-$S$ edges were excluded above. [`sparse_profile`, lines 88–94](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTriplingOneFamilySparseRequests.lean&raw=1) gives $d=144r+10$. Direct calculation gives

$$
 T^4d=27r+2=T(18r+1),\qquad 18r+1=(d-2)/8 .
$$

Therefore $(d-2)/8$ belongs to the same component of $G_V$ as $d$. It must be at least $m$. The test applies to **every** traversal on this side. Any ordinary representative of either arm below $m$ removes that edge too.

Suppose $B$ has a positive $N$ with $9B-1$ meeting $N$ by ordinary shortcut paths and $H T^s B\le B$ for some $s$. Since $B<Hm$, the lower arm is in the ordinary component of 1. Therefore $N$ is connected to $m$ in $G_V$. After contracting ordinary components, an ordinary connection is equivalent to an equal iterate with two independently chosen clocks. This follows by transitivity of meeting in a deterministic map. Hence either

* $N$ meets $m$ ordinarily, or
* a path from the ordinary component of $N$ to that of $m$ uses only the displayed restricted Sparse comparisons. Every ordinary component on this path consists of starts whose orbits avoid 1. It can be taken simple and thus uses no comparison twice.

If $B\le8m+2$ the first case is forced. This restriction uses the priority of $V$. Applying it to an arbitrary union of the two cheaper sets would incorrectly allow $W$ edges on the path.

The [73 aligned incidences](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-32f58b725e#n-32f58b725e) in X05 provide exactly those ordinary hypotheses. In the 19 December audit the source is $(27B-14)/16$ on rows 13417 and 14242, and $(27B-30)/32$ on row 12558. The latter is smaller than $B$. The [integer replay](../../checks/anchored_prices.py) checks one ray per row and the general graph argument. The deduction needs only the two ordinary hypotheses, with no cap on meeting times. It does not exclude every aligned incidence, and the same anchor need not occur at a noncritical caller.

## Source and tests

Mali's query `"Row314CriticalTransfer"` returned [the critical comparison note](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-548a6e7365#n-548a6e7365). `"Row314CoupledMinima"` returned the prior first-price reductions, and `"aligned" "Sparse"` pointed to [long gaps in the aligned families](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?note=n-4e5bae796d#n-4e5bae796d). The direct search for multistate cut vectors was empty. The cited papers were checked separately. The [graph controls](../../checks/anchored_prices.py) include ties in series and a case in which first disagreement for a preassigned label has no path to a specified terminal. They check the combinatorial inference, leaving the universal replacement open.
