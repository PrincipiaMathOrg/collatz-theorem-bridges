# Reporting a result so another reader can use it

A useful update tells the reader what was sought, what was checked and which precise conclusion survives. We followed Eric Hou's guidance on preserving a valid subcase and the evidence for it when a larger proposal fails.

## What a new entry needs

| Field | Required detail for the reader |
|---|---|
| Goal | Name the official step and the exact theorem that consumes the proposed estimate. |
| Evidence | Give the actual paper version, theorem and proof location, or Lean declaration. Distinguish reading source from checking a build. |
| Objects and hypotheses | Name the point, the predicate, any other labels, the scale, the direction of each map and which clocks must agree. Specify whether choices can change with the scale. |
| Result | Say what was established, the domain and the direction of the inequality. Label an external premise, a paper deduction, a finite check or a proposal. |
| Correction | Identify the inference that failed. Show a witness or explain which quantifier changed. State the surviving result on its real domain. |
| Remaining estimate | Write a sufficient theorem and the chain to the open step. For alternatives use parentheses to distinguish “A or (B and C)” from “(A or B) and C”. |
| Next test | Name a test that could rule out the premise or expand the proven family. If nothing changed, say what was rechecked and keep the earlier evidence. |

## Worked update

**Goal.** Exclude every nontrivial cycle by showing its reduced denominator is greater than one.

**Checked.** We examined the proposed uniform small-gcd bound for primitive words with a fixed number of valleys. We worked at the same rotation, using $D=2^A-3^k$ and the numerator $P$ of that actual word. [Source and calculation](arguments/fixed-r-proof.md).

**Result.** The three-valley family in the proof has an exponential common divisor. Primitivity alone cannot remove this factor. The example refutes the proposed bound. It yields no integer counterexample to Collatz.

**What survived.** The paper argument still gives subexponential gcd for primitive two-valley words. For each fixed valley count it gives an asymptotic saving on the **denominator**. The threshold need not be uniform in that count.

**Open.** Establish a bound valid as the number of valleys grows, or handle words outside the controlled families by an independent estimate. The [rotated-cut bound](arguments/rotated-cuts.md) already handles growing numbers of pieces when their fixed-point heights are sufficiently low.

**Next test.** On a word near multiplier one, compute the actual lengths, fixed-point heights and jumps between successive pieces. Test the strict inequality before assuming that a new cut helps. [An example with every rational phase high](arguments/near-unit.md) and [the finite checker](../checks/near_unit.py) give a comparison case.

## Verification labels

* **Source** means we inspected the statement and the relevant argument or declaration. A manuscript may still have unverified dependencies.
* **Paper deduction** means the reasoning is written here and open to review. Any named external premise remains part of it.
* **Finite check** tests named examples, constants or formulas. Its domain is exactly the one printed by the script.
* **Open** means the missing theorem has not been supplied. A sufficient statement can be logically equivalent to a conjecture without making it easier.

[Formal targets](targets.md) · [Query and reading record](search.md) · [Catalogue](../catalog.md)
