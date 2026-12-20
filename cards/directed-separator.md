# Can one directed separator replace the S72 cover?

**Goal** · Both official steps. The test operates on the full S72 trace pool from the December 19 audit.<br>
**Verdict** · Conditional paper reduction. It needs the distribution and merger inputs of [P346, p. 3](https://principia-math.com/api/ws/files/1d27d7b3c49c36b5f96d070e7a6baa37#page=3) and the stated minimum and peak laws. The separator estimate remains open.

## Exact test

Use $T(2a)=a$ and $T(2a+1)=3a+2$. For integer $j$ put $X=2^j$, $B=\lfloor\sqrt X\rfloor$ and $\theta=H_2(\log_3 2)$, with $H_2$ the binary entropy in bits.

1. Take **every** $q\equiv1\bmod128$ in $[X,2X)$. Follow $q$ and $3q$ to their first values at most $B$, allowing $2\,000\,000(j+3)$ steps on each. Pool the $1+\lfloor\log_2(B/5)\rfloor$-step traces of all jointly landed physical sites by intersection, including chains and different clocks. The [full-shell realization](../docs/arguments/pooled-collisions.md#1-identify-the-shell-before-filtering-queries) includes every site in $(B/2,B]$ prime to 3. Mark the component containing 4.
2. Only **after pooling**, keep queries $q=256u+1$ with
   $$
   1+J_i(243u+2)-J_i(81u+1)>0
   \quad(0\le i\le j-8),
   $$
   where $J_i(x)$ counts odd inputs in the first $i$ shortcuts from $x$. Draw an arrow from the landing of $q$ to that of $3q$ when their components are different and both contain more than $B^{1-\theta}$ physical sites. Component sizes count shell starts.
3. Choose any $R_j\to\infty$ as slowly as desired. Color the marked component 1. Color 0 every other component with more than $B^{1-\theta}$ shell starts containing a **trace vertex** in $[5,R_j]$, including those left isolated by the arrow filter. Color the rest either way, keeping each component monochromatic.
4. Cover just the arrows going **from 1 to 0**. Pay once for each chosen physical landing site, which covers every incident arrow. Let $K_j$ be the minimum cost over the allowed colorings and covers. An empty crossing costs zero.

It suffices to prove

$$
 \liminf_{j\to\infty}\frac{j(\log j)^{3/2}}B K_j=0.
$$

One may consistently reverse the direction. It also suffices to make the number of **crossing queries with multiplicity** $o(X/\sqrt j)$ along one unbounded sequence, independently of the physical cost. The marked component eventually has positive fractional size. If no component needs color 0, take cost zero.

## Why this is a smaller task

S72 asks for a physical cover of all retained arrows. Here an entire intermediate component can switch sides. All internal arrows and all arrows going the other way are free. The [flow interpretation](../docs/arguments/landing-capacity.md) handles repeated use of a site. A bottleneck at a single site can cut off a target even when the original graph has a large matching.

With the two-point input for **every** nonconstant exact invariant, an alternative is available. For each fixed positive $t\ge5$ prime to 3, take just its own component as the required 0 side. If it is marked or outside the retained graph, set the cost to zero. Prove the same lower-limit zero separately for each $t$. The scale sequence, orientation and cut may depend on $t$. A single failed orbit would supply a fixed failed unit $t$ and force a positive lower limit for **both** orientations.

**Why the transfer works.** Extend a cut to large starts by their first entrance at most $B$. Its labels can change with $j$. They agree with the limiting true labels only up to $o(1)$ at high scales. This accuracy suffices at the *initial* long rotation. Thereafter the argument uses the cut labels themselves, which are exactly invariant above $B$. This avoids multiplying an uncontrolled $o(1)$ by $\sqrt j$. [Proof with the moving cutoff](../docs/arguments/strict-cuts.md) · [Physical costs and flow](../docs/arguments/landing-capacity.md) · [Finite checks](../checks/directed_cut.py).

The argument produces a lower bound **under failure**. It provides no construction of a cheap cut. It also leaves the hypotheses of the underlying two-point law explicit. A sample of cheap cuts at bounded $j$ would be evidence only.

The contradiction excludes every failure to reach 1, giving both official steps by [`open_steps_of_collatz`, lines 83 onward](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1). [Source and search notes](../docs/sources/directed-separator.md)
