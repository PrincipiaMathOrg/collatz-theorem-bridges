# A finite cut inequality with an explicit error budget

[Mass test and formal endpoint](../../cards/flow.md) · [Finite replay](../../checks/flow.py)

**Purpose.** Turn an assertion about every hypothetical invariant into an estimate on a sequence of ordinary finite networks. The new input would be a lower bound on their flow values. Nothing here proves that bound.

## One network

Fix $M\ge N\ge2$ and join positive integers up to $M$ by the following *undirected* edges. Parallel edges are allowed.

* Include $\{n,Tn\}$ of capacity $N$ when both ends lie in $[1,M]$. Any other equality of the same label with a proof may be used as well.
* For $1\le n<N$ add $\{n,n+1\}$ of nonnegative capacity $c_n$.
* Add a source $\star$ joined to each integer in $[1,N]$ by a unit edge. The sink is 1.

Let $F$ be the maximum flow. The source can send at most $N$. Call $A\subseteq[1,M]$ closed under the equalities if both ends of each first-kind edge are on the same side. Write $\partial_N A=\{1\le n<N:1_A(n)\ne1_A(n+1)\}$. The [minimal cut theorem, Ford–Fulkerson, Theorem 1, pp. 400–402](https://cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf#page=2) gives exactly

$$
 N-F=\max_{1\notin A,\ A\ \mathrm{closed}}
 \left( |A\cap[1,N]|-\sum_{n\in\partial_N A}c_n\right).
 \tag{1}
$$

Indeed the source side is $\{\star\}\cup A$. A cut splitting an equality costs at least $N$, and $A=\varnothing$ already costs $N$. On closed sets the cut capacity is $N-|A\cap[1,N]|+\sum_{\partial_N A} c_n$. This is one source and one sink, with no simultaneous pair-routing requirement.

## Why approximate saturation proves both open steps

Take $A$ to be the actual set of failures restricted to $[1,M]$. It is admissible. By [adjacent coalescence](dilations.md#2-arithmetic-inputs-and-where-they-enter), $|\partial_N A|=O(N/\sqrt{\log N})$. Thus

$$
 \#\{\text{failures in }[1,N]\}
 \le N-F+\sum_{n\in\partial_N A} c_n .
$$

Take $N\to\infty$ along any sequence, with $M=M(N)$ arbitrary. It suffices that $N-F=o(N)$ and **any one** of the following holds.

1. $\max_n c_n=o(\sqrt{\log N})$.
2. For some fixed $1<p<\infty$, $(N^{-1}\sum c_n^p)^{1/p}=o((\log N)^{(1-1/p)/2})$. Apply Hölder on the actual boundary.
3. The sum of $c_n$ over a certified superset of indices without equal labels is $o(N)$. One option is to remove all indices with a certified balanced merger.

[`ProgressionDensity.progression_class_iff_collatz`](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) applies at modulus 1. The use of closed finite cuts makes no assumption about how many components there are. Proving that every component is small does not alone give (1) with a small deficit, since unions can have far fewer boundary points.

## The signed formulation

A flow need not be computed by a particular algorithm. Suppose numbers $0\le u_i\le1$ are sent from $\star$ to the first $N$ inputs. For each oriented shortcut edge allow an arbitrary signed current $a_n$ from $n$ to $Tn$ within the search region. Define the remaining demand at every vertex by

$$
 r_i=u_i-\mathbf1_{i=1}\sum_j u_j-\left(a_i-\sum_{Tn=i}a_n\right),
$$

where missing terms are zero and the $u_i$ beyond $N$ vanish. If $r_i=0$ for $i>N$, the residuals on $[1,N]$ sum to zero. Thus the unique neighbor current from $n$ to $n+1$ that balances the residuals is $b_n=\sum_{i\le n} r_i$.

Find $\sum u_i=N-o(N)$ and signed currents with this support and $\max |b_n|=o(\sqrt{\log N})$. This is sufficient even if the $a_n$ are huge. Indeed pair the balance with the actual failure label. Every shortcut term cancels, the sink term is zero, and the remaining absolute value is bounded by $\sum_{n\in\partial_N A}|b_n|$. Alternatively remove directed circulation from a net flow to ensure that first-kind edges carry at most $N$. The test is a **prefix** estimate for the residual. It permits individual residuals of either sign.

## First experiment and failure mode

Contract all certified equality edges and count transitions between the resulting components in numerical order. The first hard test is to bound the largest possible union of components avoiding 1 with few transitions. Test the best possible cut and record its exact sets, with the search cutoff $M$ retained. The finite script checks (1) independently by enumeration for small networks including cases with exits above $M$.

Unlimited artificial capacity would trivially route everything along the line even if there were two invariant components. In a toy graph with classes $[1,N/2]$ and $(N/2,N]$ and all possible equalities inside each class, (1) detects a deficit of at least $N/2-c_{N/2}$. Individual components and isolated crossing examples cannot justify ignoring the size of the boundary.
