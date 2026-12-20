# Allow a small total error in an incoming-mass inequality

**Goal** · S26 and both official steps through [`ProgressionDensity.progression_class_iff_collatz`, lines 589–606](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1).<br>
**Verdict** · The operator characterization is an equivalence. Two finite sufficient tests below relax its global construction. Proving either estimate on arbitrarily large scales remains open.

## What the underlying theorems say

[Assani, *Collatz map as a non-singular transformation*, Theorems 4.1–4.2, pp. 10–11](https://arxiv.org/pdf/2208.11675v3#page=10) characterizes boundedness by a finite measure $\mu$ with positive mass on **every** positive integer and $\mu(T^{-t}A)\le C\mu(A)$ for all sets $A$ and times $t$. For full convergence the conservative part must also be $\{1,2\}$. [Assani, Ebbighausen and Hande, Theorems 2–3](https://arxiv.org/pdf/2208.11801#page=2) give the countable mapping argument. In the construction direction the measure is chosen using the basins. We use the existential statement. A measure fixed in advance need not work.

The stronger-looking [atlas H38](https://principiamathorg.github.io/collatz-approach-rating/#record/H38) kills the orbit on entry to $\{1,2\}$. On $m>2$ write

$$
 (K\pi)(m)=\pi(2m)+\mathbf1_{m\equiv2\bmod3}\pi((2m-1)/3),
$$

using the second term only when integral and extending $\pi$ by zero outside the domain. S26 asks for a strictly positive summable $\pi$ with $K\pi\le\pi$. The proof below needs positivity only in aggregate on a sample. It permits many violations.

## Test A · The positive excess

At each scale $N$ take **any** nonnegative finitely supported $\pi_N$ on $n>2$. Include *all* its destinations, even those above $N$. Let $S_N=\{3\le n\le N:n\equiv3\bmod6\}$ and $r_+=\max(r,0)$. A sufficient bound along one unbounded sequence is

$$
 \sum_{m>2}\big((K\pi_N)(m)-\pi_N(m)\big)_+
 +\sum_{s\in S_N}(1-\pi_N(s))_+=o(N).
 \tag{A}
$$

**Why these seeds.** A forward orbit contains at most one odd multiple of three. After that step it is prime to three forever. The principle applies to **any** sample with no positive-time return to the sample. This particular sample is large and has the formal lower-density theorem. The nonreturn property is what lets us charge all failed starts once.

**Proof.** Let $B\subseteq S_N$ be the starts never hitting $\{1,2\}$. Form $U=\bigcup_{s\in B,t\ge1}\{T^t s\}$. This forward-closed set lies above 2 and misses $B$. Summing $K\pi_N-\pi_N$ over $U$ counts all mass entering from outside, at least $\sum_{s\in B}\pi_N(s)$. Thus the left side of (A) bounds $|B|$. Apply the formal criterion at $B_{\rm modulus}=6,A_{\rm residue}=3$. For one strictly positive summable exact supersolution the excess vanishes. Thus $\sum_{s\in B}\pi(s)\le0$ forces $B$ empty without normalizing the seed weights. A seed on a cycle could itself support stationary mass without reaching 1. This is why arbitrary seeds cannot replace a nonreturn sample in that proof.

**Diagnostic.** There is no benefit from unconstrained optimization alone. The exact infimum in (A) is the number of failures in $S_N$. For each successful seed send one unit along its path up to entry into $\{1,2\}$ and add these occupation counts. This attains that value using knowledge of which starts succeed. A useful construction must estimate the excess independently. The [finite replay](../checks/flow.py) includes overflow destinations and a toy stationary cycle.

## Test B · Signed cancellation through a small cut

[Ford and Fulkerson's minimal cut theorem](https://cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf#page=2) supplies a different sufficient extension. Use **all** $1\le n\le N$ as unit sources. Connect each to its shortcut image wherever both are inside a finite search region. These undirected edges have capacity $N$. Allow each consecutive pair in $[1,N]$ extra capacity $L_N=o(\sqrt{\log N})$. If the maximum flow to 1 is $N-o(N)$ along an unbounded sequence, Collatz follows. Only a total $o(N)$ of the artificial capacity can cross the true failure boundary by [the adjacent estimate](../docs/arguments/dilations.md). This test tolerates many false local steps when they carry little current across that boundary.

[Proof, exact cut inequality and a signed discrepancy formulation](../docs/arguments/flow.md) · [A separate entropy criterion for divergence alone](entropy.md)

The estimates have different limitations. Test A charges each positive residual. Test B allows cancellation, but asks for high throughput with a small capacity on the additional edges. Neither follows from a finite test or from power boundedness without the additional information about cycles.
