# The chain to the official statement

Use positive integers throughout. The ordinary map $C$ sends even $n$ to $n/2$ and odd $n$ to $3n+1$. The shortcut $T$ sends even $n$ to $n/2$ and odd $n$ to $(3n+1)/2$. A shortcut step skips a single even state on an odd departure. Reaching 1 and boundedness agree in both conventions. The shortcut loop $1,2$ expands to the ordinary loop $1,4,2$.

## The two open statements

| Lean name | Exact demand |
|---|---|
| [`NoNontrivialCycle`](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) | For positive $n,p$, $C^p n=n$ implies $n\in\{1,2,4\}$. |
| [`NoDivergentOrbit`](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) | For each positive $n$ there exists a finite $B$ such that $C^m n\le B$ for every $m\ge0$. The bound can depend on $n$. |

[`collatz_of_open_steps`, lines 69 onward](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1) combines them. A bounded orbit repeats and its eventual cycle is then the trivial one. `open_steps_of_collatz` gives the reverse implication. The two bodies in [`OpenSteps.lean`](https://principia-math.com/api/collatz/file?path=Collatz%2FOpenSteps.lean&raw=1) remain unfinished. This repository does not change those statements or claim a challenge build.

## Reusable formal points of entry

| Input to prove | Result and source |
|---|---|
| At arbitrarily large scales the number of failures on one **fixed** class $A\bmod B$, $B>0$, divided by the full cutoff tends to zero. | All starts reach 1 by [`ProgressionDensity.progression_class_iff_collatz`, lines 589–606](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1). When a class varies or becomes sparse the additional sampling proof must first transfer to this fixed statement. |
| The fraction of bounded starts has limsup one. | Boundedness of every orbit by [`noDivergentOrbit_iff_arbitrarilyDenseBoundedOrbits_fromMazur`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FMazurConsequences.lean&raw=1). This allows arbitrary extra cycles. |
| For every retained tuple, prove `Buy` or `Cross`. | Both steps by [`PowerPairedLists.joint_iff`, lines 157–182](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedPanel.lean&raw=1). Under a failure the relevant label is one fixed derivability predicate, which may differ from the basin. |
| For a fixed pair of distinct normalized affine forms, one orientation eventually occurs at most $2^k/(\log 2^k)^B$ times on every octave $[2^k,2^{k+1})$, with the exponent supplied for that pair. | Both steps by [`AffineCriterion.collatz_of_affine_rare_orientation`, lines 96–106](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1). Any fixed power saving suffices. |
| Rule out every `MillionCounterexample`. In particular a reduced denominator $q>1$ for every primitive candidate word in the [specified larger family](arguments/higher-abc.md#the-precise-consumer) suffices. | Cycle step by [`noNontrivialCycle_iff_no_million_counterexample`, lines 481–489](https://github.com/PrincipiaMathOrg/collatz-low-clocks/blob/2d8cad26beeb2b62f22a27d91456a613001bb32a/Collatz/Community/Ledger/CycleFrontierMillion.lean#L481-L489). |

Other entries link to their own consumers. A count with the reversed inequality, a fixed finite range or a small positive constant bounding the failure density does not replace the stated input. The source hash table is [here](../evidence/lean.tsv). Its placeholder counts are file-level metadata from the audit. The 20 December [binary-column theorem](../cards/columns.md#target) is separately marked `post-audit`. They are not a new dependency or axiom check.

## Reading the list

**Both** means full coverage of the indicated missing assertion would give both official steps, with all cited premises. **Separate** means the entry contains different estimates for the two goals. A result on one family of primitive words leaves all other families and divergence open. Read the hypotheses in the linked proof before combining two rows. Some entries explicitly use recent external manuscripts. Their transfer to the Lean project is separate work.

[Ranked catalogue](../catalog.md) · [Latest audit crosswalk](../data/atlas.tsv) · [Update format](reporting.md)
