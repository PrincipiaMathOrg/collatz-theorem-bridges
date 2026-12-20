# How many digit columns must be incomparable?

**Goal** · Both official steps via the affine criterion underlying S08.<br>
**Verdict** · The inverse-tree input supplies a lower bound on the necessary complexity of a counterexample. A matching upper bound on an actual predictor would settle the problem. This route admits infinitely many predictor states.

## Target

**New Lean result, 20 December.** The unrestricted binary case has its own formal statement. [`AffineBinaryColumns.lean`, lines 74–125](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineBinaryColumns.lean&raw=1) computes the normalization of $2^k n+r$ for signed $r$. On $0\le r<2^k$ it is $(3^t,T^k r)$ with $t$ odd departures and $0\le T^k r<3^t$. [Lines 214–257](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineBinaryColumns.lean&raw=1) prove both official conclusions if a fixed Boolean predictor has $O_B(Y/(\log Y)^B)$ errors on $[Y,4Y)$ for every fixed $B$ and all sufficiently large integer $Y$, together with either of the following at one depth.

* For two distinct normalized forms, the first predicted column eventually implies the second.
* The columns admit a partition into fewer classes than the number $N(k)$ of distinct normalized forms, with every pair in each class eventually comparable in one direction fixed for that pair.

The [landing report](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-990ad45303#n-990ad45303) records standard axioms. The predictor with the required comparisons remains open. A [paper extension](../docs/arguments/runs.md) permits direction reversals and a moving interval. The version on general positive progressions below is a separate paper argument.

Let $f(n)$ be the true bit for reaching 1. Fix **any** $A,D>0$ and $b\ge2$. For a binary predictor $g$ on the nonnegative integers consider its columns at one fixed digit depth $k$,

$$
 g_r(n)=g(b^k n+r),\qquad 0\le r<b^k .
$$

Partially order the columns by eventual pointwise comparison, identifying columns that eventually agree. Width means the maximum size of a pairwise incomparable subset. Let $W_k$ count distinct **normalized affine forms** of $A+D(b^k n+r)$ using the [project normalization, lines 130–138, 205–214](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1).

**Sufficient theorem.** Find $g$ with $O(X^{1-\epsilon})$ errors among $0\le t<X$ against $f(A+Dt)$, for a fixed $\epsilon>0$ and all large $X$. At even **one fixed** $k$, prove that the width of its columns is less than $W_k$. The bounds below let one replace $W_k$ by an explicit lower bound.

**Proof.** Choose one representative of each normalization. Some two predictors among the representatives must be comparable, say $g_r\le g_s$ eventually. The true orientation $(1,0)$ for the corresponding inputs in $[X,2X)$ can occur only at an error or a finite exception. Its count is $O_k(X^{1-\epsilon})$. For the fixed pair this beats $X/(\log X)^B$ for any fixed $B$ on every sufficiently late dyadic octave. Apply [`AffineCriterion.collatz_of_affine_rare_orientation`, lines 96–106](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1) with [`RareOrientDyadic`, lines 325–327](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1).

The ledger requires distinct normalized **forms**. The audit phrase “unequal normalized slopes” is a stricter special case. Equal slopes with different intercepts are allowed here. With identical predictor columns, [`AffinePowerSaving.open_steps_iff_power_saving`, lines 126–130](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffinePowerSaving.lean&raw=1) applies directly. If the error is $O_B(X/(\log X)^B)$ for every fixed $B$, the orientation proof still works. Merely having $o(X)$ errors is insufficient for **this** proof.

## General lower bounds on the required width

Write $b=2^v w$ with $w$ odd and $h=vk$. The [counting argument](../docs/arguments/column-count.md) gives

| Input | Lower bound for $W_k$ |
|---|---|
| Odd base | Exactly $w^k=b^k$ |
| Elementary binary coding, any $k$ | $w^k F_{h+1}$ with $F_1=F_2=1$ |
| [Leen, Theorem 4(a) and Lemma 3.2](https://doi.org/10.5281/zenodo.23268828), $v>0$ | $(2/3-o(1))w^k3^{\lfloor\theta h\rfloor}$ for every fixed $0<\theta<0.56124$ |

In base two, the elementary exponential rate is about $1.618$. The last one approaches $3^{0.56124}\approx1.853$. For example an upper bound $O(1.85^k)$ on the width of a single predictor meeting the error requirement suffices. A finite number of distinct columns would be much stronger than needed here.

**Extension.** A [finite dictionary of inverse words](../docs/arguments/column-growth.md) gives a lower bound at every larger depth and a formula for the **exact exponential rate** of the normalized forms. The rate on any fixed positive progression is $w\Lambda^v$ for one universal constant $\Lambda$. This counts the forms that a predictor must distinguish if Collatz fails. The [path and moment test](path-moments.md) instead needs only one fixed pair with a rare orientation.

**Scale-dependent predictors.** The [adaptive comparison proof](../docs/arguments/adaptive-pairs.md) allows a separate predictor, pair and direction on one octave in every fixed-length block of logarithmic scales. The column menu must be finite and fixed in advance. Its proof uses additional paper results on steering, including a way to preserve the progression factor coprime to 6.

**Why this changes the search.** A natural try is an ordered family of thresholds on a common signal. Even if the number of distinct thresholds grows rapidly, all thresholds in one orientation give comparable columns. Another try is a cover by chains, each with its own signal. The number of chains bounds the width. In either case the missing theorem must control actual prediction errors.

**Failure test.** Two columns can agree by forced shortcut steps alone. For instance $8n+4$ and $8n+5$ are different inputs. Always normalize before drawing a conclusion from a proposed collision. The [finite control](../checks/sampling.py) locates genuine equal normalizations and checks the separate residue count. Also compare the [automatic sampler](automatic.md), which permits a much weaker accuracy requirement when the entire predictor is one fixed finite automaton.
