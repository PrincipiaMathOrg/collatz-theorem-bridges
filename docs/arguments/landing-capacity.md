# From query counts to a physical separator

[Directed S72 test](../../cards/directed-separator.md) · [Lower bound for changing labels](strict-cuts.md)

Here are details of the two counting estimates used by the 19 December audit, DQ018 and DQ020, followed by their application to an arbitrary cut and its finite flow interpretation. Everything is in shortcut steps. Write $X=2^j$, $B=\lfloor\sqrt X\rfloor$, $h=1+\lfloor\log_2(B/5)\rfloor$, $p=\log_3 2$, $\theta=H_2(p)$, $\rho=\log_2 3$, $g=1-\rho/2$.

## 1. Small components cost little in total

The [full pool](pooled-collisions.md#1-identify-the-shell-before-filtering-queries) is a finite directed graph of outdegree at most 1. Every component has a unique terminal sink or cycle. The graph contains no 1 because each recorded input starts above $B/2$ and $2^h\le2B/5$. A visit to 2 would require 4 as predecessor. Hence unmarked components have vertices at least 5. All are prime to 3 and all at most $B$ have their outgoing edge.

Each unmarked component supplies a distinct $y\le B$ with $T^i y\ge y$ through $1\le i\le h$. For a cycle of minimum at most $B$, take that minimum. Otherwise take the last state at most $B$ along a path from a shell vertex before the path ends or remains above $B$. Its next value exceeds $B$, hence $y>B/2$. Its own recorded $h$ steps exist, so the path cannot end earlier than those $h$ steps.

By the argument of [*Short drops in every Collatz window*, pp. 2, 5](https://principia-math.com/api/ws/files/6cdcaee6730242eb4f809cc162756ed9#page=5) there are $O(2^{\theta h}/h^{3/2})$ possible words for such $y\ge8(h+8)$. To see the denominator, survival forces $J_i-pi>-1$ since the additive correction to the multiplicative identity is at most $\exp(h/(3y))<3$. Under independent bits of mean $p$, fix $J_h=\lfloor ph\rfloor+r$ with $r\ge0$. Split into thirds. The centered first third stays above $-1$ and the reversed negated last third above $-r-1$. Their probabilities multiply to $O((r+2)/h)$. This uses the usual stopped centered-walk estimate $O((a+1)/\sqrt h)$ for survival above $-a$, obtained by stopping also at $\sqrt h$ and bounding the stopped second moment by $(a+1)(\sqrt h+1)$. Given these thirds, the middle has prescribed count, of probability $O(h^{-1/2})$. Converting back to a count costs $O(2^{\theta h}((1-p)/p)^r)$, summable with the factor $r+2$.

Since $B<5\cdot2^h$, at most five starts have any one word. The $O(h)$ smaller starts and the marked component fit in the same bound. Thus there are $O(B^\theta/j^{3/2})$ components. Those with at most $B^{1-\theta}$ physical starts have $O(B/j^{3/2})$ sites combined.

## 2. How many queries can one landing receive?

For either arm, outside $O_A(Xj^{-A})$ queries for any fixed $A>0$, the first entrance at most $B$ meets the stated timeout and each physical site occurs on at most

$$
 O_A\bigl(X\sqrt j(\log j)^{3/2}/B\bigr)
$$

of the remaining queries. We give the count because a small component count alone cannot control the cover.

At first passage from $X\le n<6X$ to $y\le Y$, $Y\ge B$, in $s=O(j)$ steps,

$$
 \frac{2^s y}{3^{J_s}}=n\prod_{i<s,\,T^i n\ {\rm odd}}\left(1+\frac1{3T^i n}\right).
$$

The product lies between 1 and $\exp(s/(3Y))\le2$. For fixed $s,y$ only $O(1)$ odd counts put the left side in $[X,12X]$. Each count confines $n$ to an interval of length $O(Xj/Y)$. Thus each site has a coarse bound $O(Xj^2/Y)$ summing over clocks, when $Y\le6X$. The two maps from $q$ to its original arms are individually injective.

Use eight levels $Y_i=6X(B/(6X))^{i/8}$, $0\le i\le8$. At each stage the starting value is in $[Y_i/6,Y_i]$ and the required logarithmic drop is $D=\log_2(Y_i/Y_{i+1})=j/16+O(1)$. A first passage outside the interval

$$
 D/g\ \pm\ C_A\sqrt{j\log j}
$$

requires an odd-count deviation of size $\gg C_A\sqrt{j\log j}$ at one of the earlier dates or at the upper deadline. Indeed a hit by a particular date $s$ at its first crossing gives $\rho(J_s-s/2)\le gs-D+\log_2 6$, while a miss through $s$ gives $\rho(J_s-s/2)>gs-D-1$ by the product bound. All dates are below $\lfloor j/2\rfloor$ eventually since $1/(16g)<1/2$. A complete binary period therefore fits in the site range up to $Y_i$. At most twice the fair probability times $Y_i$ sites pass any exceptional parity test. Applying the binomial tail and summing over dates gives $O_A(Y_i j^{-A-4})$ exceptional sites for sufficiently large $C_A$. Pull back the first bad stage by the coarse incidence estimate. This gives the claimed exception budget and leaves $O_A(\sqrt{j\log j})$ possible total clocks centered at $\log_2(6X/B)/g$.

Use also the first hit of $Y=Bj^3$. All but $O_A(Xj^{-A})$ queries take at most $L=\lceil C'_A\log j\rceil$ further steps to $B$. A longer wait would force $\rho(J_L-L/2)>gL-\log_2(2j^3)\ge gL/2$ by the same identity. Here $2^L\le Y$ eventually. The fair tail is exponentially small in $L$, enough for the coarse pullback by choosing $C'_A$ large. This reasoning assumes no independent fresh bits at the selected landing.

Before the last entrance all but at most $L$ inputs exceed $Bj^3$, and all exceed $B$. Thus the original product's logarithm is $O_A(\log j/B)$. The fixed-clock interval length improves to $O_A(X\log j/B)$. Multiplying by the retained number of clocks gives the displayed incidence bound.

## 3. Apply the count to the chosen direction

Suppose a counterexample exists and the assumptions of the [cut transfer](strict-cuts.md) hold. Before deleting small components the selected direction has $\gg X/\sqrt j$ strict queries on the sequence under test. Use §2 with $A=2$. The exceptional budget and all incidences at small components together cost at most

$$
 O\left(Xj^{-2}+X(\log j)^{3/2}/j\right)=o(X/\sqrt j).
$$

Consequently the retained directed boundary still has $\gg X/\sqrt j$ queries. A physical cover of size $K$ must satisfy

$$
 \frac{X}{\sqrt j}\ll K\,\frac{X\sqrt j(\log j)^{3/2}}B ,
 \qquad K\gg\frac B{j(\log j)^{3/2}}.
$$

If the bound failed uniformly over choices, a sequence of ratios tending to zero would give the cheap cuts used in the contradiction. Thus, under the stated hypotheses, the lower bound is uniform over all cuts at late scales. In the single-target version the constant may depend on that target.

## 4. What the minimum means as a flow problem

Make a node for every retained component. For every physical site $x$ in a component $D$ introduce two nodes $x^-,x^+$, a gate $x^-\to x^+$ of capacity 1, and free arcs $D\to x^-$ and $x^+\to D$. Give a query from $x$ to $y$ the free arc $x^+\to y^-$. Use a source at the mark and free arcs from every required 0 component to a common sink. “Free” means capacity larger than the total number of sites.

Any source–sink cut paying only gates induces a component coloring. Every 1-to-0 query crosses a paid gate at one of its endpoints. Conversely, remove the gates of a physical cover of that directed boundary. Every passage to the 0 side would need such a query with both gates unremoved. Taking the reachable side gives a cut of no greater cost. The two minima are equal.

The [max-flow min-cut principle](https://doi.org/10.4153/CJM-1956-045-5) identifies this minimum with the maximum number of directed paths allowed to share component nodes but never a physical site gate. For this integer version, start at zero and augment by one along any directed residual path, allowing cancellation of prior flow on a reversed arc. This stops since the value is at most the number of gates. The residual reachable side then has saturated outgoing arcs and zero incoming flow. Its capacity equals the flow value by conservation. Decompose the integer flow into unit paths after dropping cycles. Each component passage uses only certified pooled connectivity, with no invented arithmetic shortcut.

This is a possible test for a small **directed** obstruction. The [finite control](../../checks/directed_cut.py) contrasts it with covering all intercomponent queries. Neither formulation provides the missing upper estimate.
