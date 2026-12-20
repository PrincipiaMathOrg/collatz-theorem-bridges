# A sparse pair test on the actual pooled graph

[Single-sample theorem](terminal-sampling.md) · [First exits and cycles](../../cards/terminal-sampling.md) · [Spectral estimates for common endpoints](mixing.md)

**Aim.** Give an alternative to the large-component cover in S70 and S72. The new target is a vanishing fraction of collisions outside the component containing 4 for a sparse coupling of two separately selected samples with uniform marginals. The sampling and matrix implications below are on paper. That vanishing bound is open.

## 1. Identify the shell before filtering queries

Use the shortcut $T$. Let $S_B=\{v:B/2<v\le B,\ 3\nmid v\}$ and $h=1+\lfloor\log_2(B/5)\rfloor$. Record the first $h$ shortcut edges from **every** member. Take connected components after forgetting orientation. In counting their sizes include only starts in $S_B$. For $B\ge8$ mark the component containing 4.

This is the full shell of the December S69 test. It is also exactly the trace pool underlying [M37](https://principiamathorg.github.io/collatz-approach-rating/#record/M37) for $X=2^j$, $B=\lfloor\sqrt X\rfloor$ and $j\ge1000$. Indeed M37 uses $q\equiv1\bmod128$ in $[X,2X)$, first arrivals at most $B$ of both $q,3q$ within $2\,000\,000(j+3)$ steps, and then $h$ trace steps. Both arms are odd, so subsequent states are prime to 3. A downward crossing is a halving. Hence every landing is in $S_B$.

For the converse, the 19 December audit DQ015 gives this construction. Take the least $m\ge0$ with $1024v2^m>729X$. Then $\lfloor j/2\rfloor\le m\le j$ and $1024v2^m<1458X$ since equality is impossible modulo 3. The powers of 2 modulo 729 run through all 486 units. Choose $0\le a<486$ with $2^a\equiv v2^m-276\bmod729$. Set

$$
 z=(v2^m-2^a)/3=243u+92,\qquad
 q=1024u+385=(1024v2^m-1024\cdot 2^a-1959)/729.
$$

The lower margin before the subtraction is a positive multiple of $2^m$, greater than $1024\cdot2^{485}+1959$. The fixed ten-step words of $q,3q$ give $z$ on both arms, all previous inputs exceeding $B$ by $X/2^{10}>B$. After $a$ halvings the odd state $(v2^{m-a}-1)/3$ is still above $B$ since $m-a\ge15$. Its odd step and further halvings give the first joint landing at $v$ at time $m+10$. These particular queries already agree. They certify the **pool**, never the desired cover bound.

## 2. Why sparse physical samples see every large class

Use the [sample parameters and labels from §§1–3](terminal-sampling.md) with $Y=\lfloor B/2^k\rfloor\to\infty$, $3\mid Q$, $3\nmid a$. Here $a$ denotes the sampled residue, independently of the construction above. There is **no early survival condition**, including when $Y=B$. The starting vertex $2^k n$ is in $S_B$ and $k+t\le h$ for large $Y$. Therefore $T^t n$ is physically connected to that start even if an early step exceeds the cap.

Every unit $5\le x\le B$ has its outgoing edge present. Its largest dyadic lift in $S_B$ is $2^d x$ with $d\le h-1$. For fixed minima $m(n)\le R$, the paths in the proof of the single-sample theorem after time $t$ thus remain in the pool except for the $o(1)$ late excursion fraction. If the true class contains 1, stop on reaching 4. A large unit start reaching 1 must pass through 4, and all earlier states exceed 4. For any other class, the finitely many possible unit minima in that class meet by fixed unit paths with states at least 5. These connecting paths fit by increasing $B$.

More explicitly, compare the sample's distribution of physical components with that on all units of the lower shell by applying the coupling of [§2](terminal-sampling.md) to the component containing $T^t n$. Average only over the unit residues modulo $Q$. [Leen, Theorem 3](https://doi.org/10.5281/zenodo.23269488) gives the same minimum law on the two fixed unit classes modulo 3, hence on their shell by subtraction. The exceptional peak fraction is still $o(1)$ because these classes together have positive density.

For each fixed full class, all its finitely many relevant minima therefore feed **one** physical component once the cutoff is high enough. Two different full classes cannot be joined by genuine edges. Letting $R$ increase shows that the sample shares of the physical components converge in total variation to the full class masses after identifying these main components. To make the identification common to two samples at the same cap, choose one fixed unit representative on each full class and include its finite connecting paths. The unused mass is bounded by the minimum tail and the vanishing coupling and peak errors. In particular the marked component has a fixed positive limiting share. A failure would force an additional unmarked component of fixed positive limiting share in every admissible sample.

## 3. Test a vanishing share of all pairs

Choose two such samples $A,B'$ at the **same** cap with the same number $M$ of selected starts. Let $P$ be a nonnegative doubly stochastic matrix between them. Select a uniform row and then a column with that row's probabilities. Let $Z$ be the probability that the two selected starts share an **unmarked** component. Let $u_i,v_i$ be the respective empirical shares of each unmarked component $i$.

Then

$$
 \left|Z-\sum_i u_i v_i\right|\le\sigma_2(P).
$$

Subtract the two means from the two indicators of each component. Their residual pairing is bounded by $\sigma_2(P)\sqrt{u_i(1-u_i)v_i(1-v_i)}$ in the uniform inner product. Sum by Cauchy–Schwarz. Unlike a [mixing test for certified equalities](mixing.md), the statistic here must be **small** on unmarked coincidences.

Consequently, along any growing sequence of caps, $\sigma_2(P)=o(1)$ and $Z=o(1)$ suffice for both official steps. The full graph's second largest component then has sublinear size as in S69. Equivalently a hypothetical failing class with limiting mass $d>0$ contributes at least $d^2-o(1)$ to $Z$. The order or addressing of the two samples can be chosen after computing the components.

**Explicit sparse matrix.** Take a prime $p$, put $M=p^2$, address rows by lines $(a,b)$ and columns by points $(x,y)$ over $\mathbb F_p$. Give weight $1/p$ when $y=ax+b$ and zero otherwise. Every row and column has $p$ incidences. In $PP^\top$ the diagonal is $1/p$, parallel distinct rows have entry zero and different slopes give $1/p^2$. On zero-sum vectors $z$ the quadratic form is

$$
 \frac1p\sum_{a,b}z_{a,b}^2-
 \frac1{p^2}\sum_a\left(\sum_b z_{a,b}\right)^2 .
$$

Thus $\sigma_2(P)\le p^{-1/2}$. Take $Y=B=6Lp^2$ with $L=\max(1,\lfloor(\log p)^{1/4}\rfloor)$, and classes 1 and 2 modulo 3. Each has $Lp^2$ members in the shell. Choose one per block of $L$. It suffices to prove that $o(p^3)$ of the $p^3$ incidences are unmarked collisions for some unbounded sequence of primes. There are $p^4$ possible pairs. The matrix also works for [capped terminals](terminal-sampling.md) with $B=2^kY\ge Y^2$, counting same-exit or same-nontrivial-cycle incidences separately.

**Control.** A matching alone could pair an unmarked half of one sample with a marked half of the other in both directions. The collision count would be zero even with one unmarked component of mass $1/2$ on each side. The singular value condition prevents this. See [finite checks](../../checks/terminals.py).

## 4. The precise limit of this application

S70 and S72 charge a physical vertex cover of residual query edges **between** different large components after pooling. S72 further restricts to $q=256u+1$ with $1+J_i(243u+2)-J_i(81u+1)>0$ for $0\le i\le j-8$, where $J_i$ counts odd inputs of $T$ through $i$ steps. Those are correlated pairs with additional distribution hypotheses. Reweighting only residual edges to declare zero same-component collisions would be circular unless the required marginals and mixing were established independently. In fact the positive mass of the marked component obstructs a strongly mixing coupling supported solely on different components. The matrix test permits all marked pairs and uses fresh addresses. It gives an alternative sufficient estimate. It does not give the $o(B/[j(\log j)^{3/2}])$ subsequence cover required by S72.
