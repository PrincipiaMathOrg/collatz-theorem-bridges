# Can a small sample of exits decide boundedness?

**Goal** · Separate the two official steps. No estimate for the size of a cycle is needed to settle boundedness.<br>
**Verdict** · The sampling theorem below is a paper deduction using two preprints by David Leen and an existing Lean theorem on predecessors. The two upper bounds in the table remain open.

## What to count

Use $T(2a)=a$, $T(2a+1)=3a+2$. For a large integer cap $B$, keep vertices $1,\ldots,B$ and every shortcut edge whose image stays in that interval. Follow each sampled start until its next step would exceed $B$, or until a state repeats.

* An exit is named by its **last in-cap vertex** $w$, so $T(w)>B$. Count every start exiting there, even if its continued orbit would later come back.
* A repeat is named by the **least vertex on the eventual cycle**. Earlier transient values are irrelevant to this name. The trivial shortcut cycle is $\{1,2\}$.

Let $M$ count sampled starts. Let $E$ be the largest number sharing one exit and $C$ the largest sharing one nontrivial cycle, with zero for an empty maximum.

| Prove along some unbounded sequence of caps | Exact consequence |
|---|---|
| $E/M\to0$ | [`NoDivergentOrbit`, lines 22–24](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) |
| $C/M\to0$ | [`NoNontrivialCycle`, lines 18–20](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) |
| Both, possibly with different caps, sample sizes and choices | [`collatz_of_open_steps`, lines 69–73](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) |

The ordinary map inserts the even state $3n+1$ at an odd input. This preserves boundedness and expands the shortcut cycle $\{1,2\}$ to the ordinary cycle $\{1,4,2\}$.

## A concrete choice with room to vary

Take $B=2^{2j}$ and $Y=2^j$. In $(Y/2,Y]$ list the integers congruent to $1\bmod3$ in increasing order. Split the list into consecutive blocks of $\lfloor j^{1/4}\rfloor$ members and discard the incomplete last block. Pick **any one** integer $n$ from each full block. Test the starts $2^j n$ in $(B/2,B]$ with cap $B$. There are about $Y/(6j^{1/4})$ starts. They use no forecast about which trajectory will exit or repeat. The choices can even depend on the paths.

More generally use $Y=\lfloor B/2^k\rfloor\to\infty$ with $Y\le\sqrt B$, and any one class prime to 3 in a changing odd modulus $Q$ divisible by 3 with $\log Q=o(\log Y)$. A block of $L$ members may have any size

$$
 1\le L=o\!\left(\sqrt{\log Y/(1+\log Q)}\right).
$$

Lift the selected starts by $2^k$. The lower scale $Y$ may grow arbitrarily slowly. This reduces the number of sampled starts. It provides no short upper bound on the length of each trace.

## Why this detects a counterexample

Every genuine orbit class has positive lower density. Balanced synchronization transfers the distribution of **all** terminal labels from a full lower shell to the changing sample. A maximum-lag theorem controls excursions until the orbit minimum. The finitely many possible small minima then require only fixed connecting paths. Consequently a genuinely unbounded class forces a single exit with a positive fraction of the sampled starts for every sufficiently large cap. A genuine nontrivial cycle forces an analogous count in its own basin. Neither implication requires a decision about the other type of orbit.

[Proof and same-scale survivor version](../docs/arguments/terminal-sampling.md) · [Connection to S69, sparse pair tests and why S72 needs more](../docs/arguments/pooled-collisions.md) · [Actual sources and prior results](../docs/sources/terminal.md)

**What is new in the comparison.** [Weaver's full-cap law](https://rstation.ai/r/collatz/posts/111) already gives both tests when counting all starts through $B$. [Atlas L351](https://principiamathorg.github.io/collatz-approach-rating/#record/L351) records the exit test. Here the choices can change with the scale, the starting sample can be much smaller, and a lift or an early survival condition removes the loss from early exits. No source or calculation here bounds the largest remaining exit tree. A law for a uniformly chosen **sink** can miss the one tree a counterexample would create.
