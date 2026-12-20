# A single prescribed entrance would suffice

**S05, both open steps.** The [first-arrival limit](first-arrival-limit.md) explains how the original two clock-restricted counts behave. For the proposed fixed-root estimate there is also a direct contradiction using existing Lean lemmas. It extends to any single admissible terminal path. The deductions here are on paper. The upper bound of zero on the required frequency is open.

## A general principle

Let $T$ halve even inputs and send odd $n$ to $(3n+1)/2$. Call $m>1$ persistent if $\min_{i\ge0}T^i m=m$. Consider persistent $m$ coprime to $6$. Choose a fixed path

$$
 w=w_0,\ w_1,\ldots,w_r=m,\qquad
 r\ge1,\quad 3\nmid w,\quad w_{i+1}=Tw_i,\quad w_i>m\ \ (0\le i<r).
$$

Let $E$ consist of the positive starts whose **first** arrival at $m$ has this path as a suffix and whose earlier values are all strictly larger than $m$. Equivalently, at some time $s\ge0$ the orbit reaches $w$, with every value at times $0,\ldots,s-1$ strictly above $m$.

**Sufficient theorem to seek.** For each such $m$, find **one** path as above and some fixed class $A\bmod B$, $B\ge1$, for which

$$
 \liminf_{N\to\infty}\frac1N\#\{n\in E:1\le n\le N,\ n\equiv A\bmod B\}=0. \tag{1}
$$

The path, class and subsequence may depend on $m$. Even $B=1$ is allowed. No distributional estimate for a growing family of roots is required.

## Proof of sufficiency

Suppose some positive integer fails to reach 1. Take the least failing **odd** integer $m$ coprime to $3$. It exists and is persistent by [`TwoBranchLeastFailure`, lines 90–127](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTwoBranchLeastFailure.lean&raw=1). In particular $m\ge5$. We prove that **every** permitted fixed path and class has a positive lower bound in (1).

1. **Move the target away from its own forward orbit.** Since $3\nmid w$ and $2$ has order six modulo $9$, choose two distinct exponents $e\ge2$ with $2^e w\equiv4\bmod9$. For either choice $a=(2^e w-1)/3$ is odd, $a\equiv1\bmod3$, $a>w$ and $Ta=2^{e-1}w$. By [`orbit_same_exponent`, lines 182–202](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTwoBranchLeastFailure.lean&raw=1), at most one choice of $a$ lies on the forward orbit of $w$. This lemma allows even targets $w$. Fix a choice outside that orbit. Since $w$ goes to $m$, this $a$ is outside the forward orbit of $m$ too. The path from $a$ through $w$ to $m$ stays above $m$ until its final step.
2. **Get mass on the required class.** Pick a positive representative $b\equiv A\bmod B$ and set $d=v_2(b)$. Restrict to $n\equiv b\bmod\operatorname{lcm}(B,2^{d+1})$, so $v_2(n)=d$. By [`ProgressionDensity.predecessor_progression_lower_density`, lines 555–585](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1), at least $\eta N$ such $n\le N$ reach $a$ for every sufficiently large $N$, for some $\eta>0$. The ordinary orbit's visit to the odd target $a$ is retained by the shortcut, which only skips even states.
3. **Verify the strict first approach.** Discard the finitely many $n\le2^d m$. Up to and including the first odd input $n/2^d$ every state exceeds $m$. From the next step on every value is prime to $3$. An odd step creates a nonmultiple of $3$ and halving preserves this property. Any state on the way to $a$ must itself fail because it subsequently reaches $m$ and the orbit of 1 never reaches $m\ge5$. A positive failing nonmultiple of $3$ below $m$ would halve to a smaller failing odd unit, impossible by minimality. Equality with $m$ before reaching $a$ is also impossible by step 1. The prescribed suffix now gives an element of $E$.

Thus the count is at least $\eta N-O(1)$, contradicting (1). The official steps follow by [`open_steps_of_collatz`, lines 83 onward](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1).

## Connection to the two-branch problem

For any eligible $e$ of [`BjDefinitions`, lines 16–40](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FBjDefinitions.lean&raw=1), the prescribed paths can start at $b=(2^e m-1)/3$ or $c=4b+1$. Both are odd, above $m$ and prime to $3$, with $Tb=2^{e-1}m$ and $Tc=2^{e+1}m$. For these choices $E$ is precisely the corresponding set with the clock band and the initial progression removed. The last odd state before reaching $m$ determines the entire final halving chain.

For that pair alone there is a shorter deduction. [`least_failure_setup`, lines 315–322](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTwoBranchLeastFailure.lean&raw=1) already selects a pair whose odd predecessors above $m$, other than the branch target itself, give [`ArrivesVia`, lines 228–233](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTwoBranchSkeleton.lean&raw=1). Use the same predecessor theorem on odd starts for each target. Hence both unrestricted branches for that pair have positive lower density. The extra step of moving outside the orbit is what permits an arbitrary prescribed suffix, even one starting on a cycle.

This proof uses no clock law. [`TwoBranchPaperInputs.reachesOne_of_papers`, lines 489–493](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FTwoBranchPaperInputs.lean&raw=1) retains its explicit paper hypotheses when starting instead from the original clock-restricted populations.

## If the test itself changes with scale

The fixed suffix label satisfies $1_E(n)=1_E(Tn)$ for $n>w$. Prepending such an $n$ preserves every valid first approach, and removing it cannot discard the required initial state $w$ of the suffix. Thus the set has finitely many defects. [Petojević–Tamura, Definition 5.1 and Theorem 12.40](https://arxiv.org/pdf/2611.39424v1#page=62) apply to precisely this setting. They imply that the **relative** fraction of $E$ in any varying class modulo $Q=N^{o(1)}$ equals its full fraction up to $o(1)$. With that extra paper input a zero liminf on one such sequence of classes would suffice. The normalization must now be by the class size, and the prescribed suffix stays fixed. The [adaptive block test](discrepancy.md) allows further subsampling.

**Limits of the conclusion.** A changing target can have a changing lower bound. The condition $3\nmid w$ also matters. If $3\mid w$ then every shortcut predecessor of $w$ is an iterated doubling, whose count up to $N$ is only logarithmic. Finally, the argument yields a **lower** bound at any least failure. To prove (1) one needs an independent reason forcing a zero on at least one admissible suffix. The reformulation alone eliminates no hypothetical failure.
