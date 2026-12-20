# A choice between two observation times

[S07 and other clock criteria](../../cards/entropy.md) · [Long windows across scales](long-window.md) · [Formal goals](../targets.md) · [Coupling on a changing class](one-per-block.md) · [Uniform endpoint bound](endpoint-tests.md) · [Finite controls](../../checks/observation_times.py)

**Proposed sufficient theorem.** Let $j$ tend to infinity on any subsequence. At each $j$ choose **two dates** $a_j,b_j\ge 5j$ in shortcut steps. They can be arbitrarily far apart. Use the same two dates for all starts up to $N=2^j$. Partition the starts into consecutive blocks of $L=o(\sqrt{j})$ members. Show that all but a vanishing fraction of the full blocks contain a start $n$ such that **at one of the two dates** its output is

$$
 1\quad\text{or}\quad\text{an even integer at most }j^{13/25}.
$$

Both the witness and the date may be chosen after inspecting the block. This would imply **both** official steps. If the test allows all positive outputs up to the cutoff, it would imply boundedness of every orbit. In both versions one may instead partition a single changing residue class under the conditions below.

**Status.** The implication is a paper deduction from the stated inputs. We have no proof of the required fraction of blocks. A bound for the minimum at a start-dependent hitting time alone would leave this question open.

## A probability distribution on times

The following general theorem gives the two-date statement. Choose a distribution $\pi_j$ on dates $t\ge5j$, common to the entire sample. Define $A_R=\{1\}\cup\{2,4,\ldots,2\lfloor R/2\rfloor\}$. Put

$$
 S(n)=\sum_t\pi_j(t)\,\mathbf1_{\{T^t n\in A_{R_j}\}},\qquad
 c_*=1-\frac{\log 2}{\log(10/3)}.
$$

Take $R_j\ge2$ with

$$
 R_j^{19/20}\min\{j^{-1/2},\ \sup_t\pi_j(t)\}=o(1).
 \tag{1}
$$

It suffices to find a witness with $S(n)\ge c_*-o(1)$ in almost every full block. The tolerance is common to that scale. For boundedness alone take $A_R=[1,R]\cap\mathbb N$ and **any fixed positive** lower threshold for $S$. These statements use ordinary unweighted fractions of blocks.

* With two equally weighted dates, one hit gives $1/2>c_*$ and $R_j=j^{13/25}$ works since $247/500<1/2$.
* With $j$ equally weighted dates, any $R_j=o(j^{20/19})$ works. For example, take $R_j=j$ and require at least half the observations to pass. The dates can be consecutive.
* One may use a different class modulo $Q=2^{o(j)}$ at each scale. Divide its positive members through $N$ into consecutive full blocks of $L=o(\sqrt{j/(1+\log Q)})$ **class members**. There is no separate proof obligation for other classes.

## Proof

**Move to the full interval.** Write $Q=2^\ell d$ with $d$ odd. Take $Q=1$ for the unrestricted version. Use [the two comparisons](one-per-block.md#why-the-conclusion-survives-arbitrary-choices) on the entire vector of outputs. Merger at the early comparison time gives equality at every later time at once. This applies to infinitely many dates as well. Thus a uniform input $z$ through $\lfloor X\rfloor$ with $\log_2 X=j+o(j)$ has the required score except for a fraction $o(1)$ when the dates are all reduced by $\ell=o(j)$. In detail, the first $\ell$ parities are fixed on the chosen class and contain $r$ odd steps, so $X=3^r2^{j-\ell}$. The weights of the shifted dates are unchanged. All shifted dates are at least $\tfrac12\log_2 X$. In the remainder use the shifted dates and this uniform sample.

**Discard low nonperiodic observations.** Let $\mathcal D$ contain all points that are not themselves periodic. This includes points heading into a cycle. At any one date the mass of low observations in $\mathcal D$ is $O(R_j^{19/20}/\sqrt j)$ by [the finite-prefix argument](endpoint-tests.md#a-single-low-observation-with-an-improved-cutoff). Its constants are uniform in the date. Independently, on **every single path** the number of visits to $\mathcal D\cap[1,R_j]$ is $O(R_j^{19/20})$ by the same [Lean weight estimate](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FSummableOrbitWeights.lean&raw=1). Weighting the first bound by the date probabilities or the second by their largest atom gives (1) as an upper bound up to a constant. The expected score contributed by these observations is therefore $o(1)$.

An unbounded trajectory has no periodic point, so the high-score condition implies that the fraction of unbounded starts tends to zero along the sample scales. Apply [the boundedness criterion](../targets.md#reusable-formal-points-of-entry). This argument uses no parity restriction.

**Test a fixed hypothetical nontrivial cycle.** Its basin $B$ has positive lower density by [the predecessor argument](endpoint-tests.md#2-a-freely-chosen-time-for-full-convergence). Suppose the cycle has length $l$, with $u$ odd members. The odd members are at least 3. They cannot all be 3, since $3\to5$. Multiplying the successive ratios around the cycle gives

$$
 2^l=\prod_{x\text{ odd on the cycle}}(3+1/x)<(10/3)^u,
 \qquad r_C=\frac{l-u}{l}< c_* .
$$

At any date, the periodic observations from this basin are on this cycle. By [equal shares on a fixed cycle](endpoint-law.md#4-recover-equal-shares-on-a-fixed-cycle), the accepted periodic mass is at most $r_C\Pr(B)+o(1)$, uniformly over the shifted dates. Average over $\pi_j$. The transient contribution is $o(1)$ as proved above. Yet from the witness assumption the expected score **restricted to this same basin** is at least $c_*\Pr(B)-o(1)$. The fixed positive gap $c_*-r_C$ gives a contradiction. No uniform gap over all possible cycles is required.

## If only one hit is available among many dates

Let $K_j$ be the number of shared dates, all at least $5j$. If $K_j R_j^{19/20}=o(\sqrt j)$, a single hit at any one of them on almost every block suffices for **boundedness**. Use a union bound on the nonperiodic mass. To get **both steps** with this one-hit rule, the following are two sufficient alternatives.

1. Accept only 1, 2 and multiples of $2^{h_j}$ at most $R_j$, with $h_j\to\infty$. A fixed nontrivial cycle eventually has no acceptable member at all.
2. Retain the original even list. Require that for every fixed $l$ the chosen dates eventually occupy at most two residue classes modulo $l$. For a length-$l$ nontrivial cycle, each class accepts at most $r_C l<l/2$ possible initial phases. Their union misses a phase. The shift by $\ell$ from changing the sample preserves this condition.

For the second argument, define the initial phase by extrapolating the eventual cycle backwards modulo $l$, even for a start that has yet to enter the cycle. Each phase has positive lower density. Indeed, from each basin member up to $X/2^l$ multiply by a suitable $2^h$, $0\le h<l$, to get the desired phase up to $X$. Each image has at most $l$ preimages in this construction. The missing phase therefore contributes a fixed positive mass which can pass only through nonperiodic hits. The union bound excludes that possibility.

The first alternative also admits a **larger list**. It suffices to have $K_j(1+R_j/2^{h_j})^{19/20}=o(\sqrt j)$. On an unbounded orbit, accepting a multiple $y=2^{h_j}z$ implies a low nonperiodic observation $z\le R_j/2^{h_j}$ exactly $h_j$ steps later. In the basin of a fixed nontrivial cycle $C$, either this later point is nonperiodic too, or $y\in 2^{h_j}C$. For large $j$ all members of this last list belong outside $C$ and enter $C$, hence are nonperiodic. Their total mass at any fixed observation date is $O_C(1/\sqrt j)$ by [the singleton bound](endpoint-law.md#main-inequalities). Summing over the menu gives the claim.

Without a common distribution or a controlled menu, a start can choose a low transient visit with no charge to a particular date. The proof supplies no bound for this unrestricted selection.
