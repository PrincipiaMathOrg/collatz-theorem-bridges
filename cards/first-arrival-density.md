# Two first-arrival populations reduce to fixed densities

**Goal — S05, both open steps.** The moving roots, time window and starting progressions can all be removed from the remaining *estimate* using a limit theorem. What remains is a statement about two sets of positive integers, one fixed root at a time. This is a paper deduction conditional on the cited inputs. It does not establish the missing zero.

## Formal target

In [`BjDefinitions`, lines 8–55](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FBjDefinitions.lean&raw=1), $T$ halves even integers and sends odd $x$ to $(3x+1)/2$. Take $N=2^j$, $m>1$ coprime to $6$, $m^{512}\le N$, $T^i m\ge m$ for $1\le i\le5j$, and $2\le e\le13$ with $2^e m\equiv4\bmod9$. Write

$$
b=(2^e m-1)/3,\qquad c=4b+1,\qquad p(q)=10021+13122q .
$$

$U_j$ counts starts $p(q)<N$ that reach $m$ at $4.8j<t\le4.84j$ with all earlier values strictly greater than $m$ and last odd input $b$. $V_j$ counts starts $4p(q')+1<N$ via $c$ under the same conditions. The two indices are independent. Take $M_j=\max_{m,e}\min(U_j,V_j)$, zero on an empty domain.

[`TwoBranchPaperInputs.reachesOne_of_papers`, lines 489–493](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTwoBranchPaperInputs.lean&raw=1) takes $\liminf M_j/2^j=0$ as one of its two alternatives, together with explicit hypotheses for [Lau, Theorem 1.3 and Remark 1.4](https://hexagonmath.org/pdf/2610.00249v2) and [Inselmann, Theorem 1.1](https://arxiv.org/pdf/2402.03276v3). It yields convergence of every positive start, hence both open steps. The hypotheses remain part of this formal route.

## What the limit theorem supplies

Call $m$ persistent if $T^i m\ge m$ for **every** $i$. Let $E(m,w)$ consist of *all* positive starts making a first arrival as above via $w$, dropping both the clock band and the starting progression. Write $d_{m,w}$ for its natural density.

[Leen, *Brownian motion in Collatz orbits*, Theorems 1–4 and Corollary 3.8](https://doi.org/10.5281/zenodo.23269488) gives a probability law for the orbit minimum, a typical shortcut time to it of $(2/\log(4/3)+o(1))\log n$, and natural densities for events invariant above a fixed threshold. The clock and terminal labels also have a joint limit on fixed progressions.

**Deduction here.** With the supremum over persistent $m>1$ coprime to $6$ and eligible $e$, taking zero for an empty set,

$$
\lim_{j\to\infty}\frac{M_j}{2^j}
=\sup_{m,e}\min\left(\frac{d_{m,b}}{13122},\frac{d_{m,c}}{52488}\right).
$$

Indeed, prepending one step to a trajectory changes a successful branch label only at a bounded input. For persistent $m$ the first arrival is the global minimum. Its typical clock is $4.81884\ldots j$. A temporarily persistent root above $H$ forces the minimum above $H$ or its first attainment later than $5j$. The probability of that union tends to zero as $j\to\infty$ then $H\to\infty$. The [proof](../docs/arguments/first-arrival-limit.md) gives both endpoints of the limit, the analogous sum-of-products formula and an independent quantitative bound for growing $m$.

## A shorter implication after removing the clock

[One fixed suffix](../docs/arguments/branch-shortcut.md) suffices for every persistent $m>1$ coprime to 6. Choose any valid path from $w>m$, $3\nmid w$, down to $m$ which stays above $m$ until the end. Prove the set of first approaches ending in that path has zero lower density on one fixed class. Existing predecessor lemmas then contradict a least failure directly. This gives another route from the proposed estimate to convergence. The precise limit formula for the **original** populations still uses the external inputs.

## What would suffice

For each such fixed $m,e$, prove that **one** of the two unrestricted sets $E(m,b)$ and $E(m,c)$ has lower density zero. The choice of branch and the subsequence witnessing zero may vary with the pair. The limit theorem makes this equivalent to the required zero. A general sufficient principle is that two disjoint first-entry branches of a persistent minimum above $1$ cannot both carry positive density when their last odd inputs are $w$ and $4w+1$ as above.

There is a real obstruction. At a hypothetical least failing odd unit, [`TwoBranchLeastFailure`, lines 115–127 and 217–254](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTwoBranchLeastFailure.lean&raw=1) supplies a pair off its forward orbit. Lau gives **positive** populations for both. An argument that only improves the clock or equidistribution error cannot rule this out. The [short-interval criterion](short-interval-mixing.md) gives a stronger sufficient principle on *exactly invariant* outcomes, avoiding an unjustified zero-one law for sets with finitely many defects.

[Search trail and source versions](../docs/sources/analytic.md)
