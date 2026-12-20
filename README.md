# Collatz theorem bridges

**Public research draft ? 20 December 2026.** Which general theorems could be extended or combined to settle a precise Collatz proof obligation? Neither official open step is proved here. The proposed transfers are paper arguments for review.

| Start here | What would suffice | What is missing |
|---|---|---|
| [S51 ? Five prices](cards/crossing.md) | On one failed site, certify opposite labels on two samples whose certified fractions sum to more than one by a persistent margin | A uniform construction of the legal certificates |
| [S52 ? Inverse trees](cards/inverse.md) | Find a cheaper ancestor under the same invariant using two orbit clocks | Control of the terminal value at every retained site |

## Arguments to review

- [Finite automata and invariant labels](docs/arguments/regular-sampling.md)
- [Sparse samples and quantitative idempotent theorems](docs/arguments/cosets.md)
- [Fourier cancellation from two dilations](docs/arguments/dilations.md)
- [Obstruction to fixed-depth inverse searches](docs/arguments/inverse-barrier.md)

Run `python checks/inverse.py` for the finite inverse comparison. The test covers 180 roots and 26,678 path endpoints. It does not establish a universal bound.

This first installment uses the December 19 audit identifiers. The [earlier public atlas](https://principiamathorg.github.io/collatz-approach-rating/) provides background. See also [Mali?s controls](https://github.com/makmanalp/principia-coordinator/blob/main/docs/CONTROLS.md) for testing proposed extensions.
