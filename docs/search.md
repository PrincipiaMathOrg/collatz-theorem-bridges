# From the audit to the source

**Scope of this edition.** We started with the Principia audit of 19 December 2026, with 72 sufficient targets and 16 proposed combinations. The [public approach atlas](https://principiamathorg.github.io/collatz-approach-rating/) and the atlas layer in the search release were older at the time of review. Earlier record links are background. The [crosswalk](../data/atlas.tsv) uses the 19 December identifiers and ranks. Entries without a direct treatment are recorded separately there. The rank in the [new list](../catalog.md) is our research judgment about which extension to try, independent of the earlier poll.

## How we decided what to search for

1. Write the exact statement to be supplied. Identify the map, the common or independent clocks, the measure, the direction of the inequality and the formal exit. The two original goals are defined in [`Reduction.lean`, lines 17–24](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1).
2. Search the mathematical operation as well as the Collatz terminology. Examples are invariant sampling, singular values of conditional expectations, approximation by cosets, and gcd bounds outside a finite set of places.
3. Read source statements and the proof steps that have to transfer. Search again for a quantitative, moving, uniform or exceptional-set version when a quantifier fails. A result in the reverse direction is a control, even if its headline sounds relevant.
4. Try a negative example. Keep the surviving restricted result, its assumptions, and the missing strengthening together. A proposed count or an analogy only enters the list if a proof using it is given. See [the reporting template](reporting.md).

## Reproducing the Mali searches

We used [Mali's Principia coordinator](https://github.com/makmanalp/principia-coordinator/tree/593f6ce3a8a0e7f885b966e74941a507a2455cff687494cd8b3d89c701ed7049) and its [19 December public release](https://github.com/makmanalp/principia-coordinator/releases/tag/index-2026-12-19). The manifest reports 127,395 records built at 18:50:02 UTC. The downloaded `unified_public.jsonl.gz` matched SHA-256 `cd739f854f492be522fc640d088c4da1fa27cf9fe50a5d75aad45acbc3c87544`.

The [query log](../evidence/mali-queries.tsv) contains 650 distinct searches, including 31 `prior` calls. There were 276 empty results. It records the query, mode, requested number of hits, expansion flag, shown hits and up to five returned identifiers. Parse the TSV as quoted fields. A hit is a lead. An empty result is about this query and index only. The log omits retrieved document text and local session metadata.

For a fresh copy on a Unix-like system with Git, Python and GitHub CLI, follow the upstream installation notes. Use the dated archive explicitly so that a later release does not change the corpus.

```sh
git clone https://github.com/makmanalp/principia-coordinator.git
cd principia-coordinator
git checkout 593f6ce3a8a0e7f885b966e74941a507a2455cff687494cd8b3d89c701ed7049
gh release download index-2026-12-19 --repo makmanalp/principia-coordinator -p 'unified_public.jsonl.gz' -p 'unified_public.manifest.json' -D snapshot
python3 -c "from pathlib import Path; import hashlib; assert hashlib.sha256(Path('snapshot/unified_public.jsonl.gz').read_bytes()).hexdigest() == 'cd739f854f492be522fc640d088c4da1fa27cf9fe50a5d75aad45acbc3c87544'"
export PRINCIPIA_NO_SNAPSHOT=1
python3 principia.py lit index --import-public snapshot/unified_public.jsonl.gz
python3 principia.py lit local '"automatic" predictor' --n 10 --json
python3 principia.py lit local 'Birch Swinnerton source:oam' --n 6 --expand --json
python3 principia.py prior 'One inverse path above every target in the Collatz tree has an asymptotic ones ratio near log(2)/log(3).' --no-refresh --lit-only --n 10 --json
```

On Windows our one-time import used the native exclusive file lock for the builder in place of Unix `fcntl.flock`. The query code and ranking were unchanged. The `prior` calls were literature-only. We searched indexed notes separately with `lit local`. Search ordering can change with a checkout's additional local material, backend or index version. The public snapshot has source records of varying granularity and does not include the full private statement index.

## Cases where opening the source changed the answer

| Search lead | First result | What we used after checking |
|---|---|---|
| `"average" "odd" "late" Collatz` and `"Leen" "histogram"` | L217 and the oscillating first-arrival law | The [one-bit criterion](../cards/one-bit.md) uses a joint clock law with smoothing. The local histogram cannot be replaced by a bare Gaussian. |
| `"PowerPairedUnit"` | The Front and Later split | [Single-arrow replacement](arguments/unary-extension.md) handles a range of the authorized joins. The path is still missing. |
| `"Hart" "orientation"` | P-D04 | OpenAI’s indirect comparisons suggested the [path moment estimate](arguments/path-moments.md). The moment references came from a separate search. Pure meetings obey a triangle inequality. |
| `"PairedOrbitCover"` and `"Knuth" "shortest"` | A price audit and an empty result respectively | The [minimum derivation argument](arguments/minimum-prices.md) came from following the scheduling problem into the external literature. It reconciles prices on paths of actual meetings. |
| `"future minima" Collatz` and `"Novgorodtsev" "cofactor"` | Chuhadar’s short-interval theorem and the earlier contact manuscript | [Threshold coverage](arguments/last-exit.md) applies a finite ballot estimate to later first contacts. It permits small mean excess at return. |
| `"adjacent" "dilation" Collatz` | P-D02 and a square-root criterion | [A first-crossing argument](arguments/sparse-scales.md) reduces the required tests to sparse sets of scales. |
| `"repeated" "cofactor" "Farey"` | No indexed result | We checked [the original contact certificate](https://doi.org/10.5281/zenodo.25342743), then read Merle’s logarithm estimates in the hosted files to derive [a growing separation window](arguments/growing-window.md). |
| `"direction" "affine" "Hart"` and `"AffineBinaryColumns"` | L199, L203 and P-D04 for the first search. No match for the new file. | The [landed binary result](../cards/columns.md#target) postdates the snapshot. We checked the hosted source directly and used odd-modulus cancellation to [allow reversals](arguments/runs.md). |
| `"Gram" "budget" "Collatz"` and `"packing" "flags" source:oam` | Both empty | Following the project source reviews into [the rank argument and companion paper](sources/bsd-budget.md) yielded a directed weight criterion and a separate packing test. |
| `"automatic" predictor` | D46 and the earlier one-base criterion | [Relative selector counts](../cards/automatic.md) need only adjacent merger and macroscopic interval control. [Inverse speed](arguments/column-count.md) also yields a larger lower bound on the number of digit columns. |
| `"stopping times" "Applegate" source:corpus` | The $14/29$ certificate | Later inverse potentials, the speed ceiling, and [a fixed-depth obstruction](arguments/inverse-barrier.md) show exactly why an endpoint correction matters. |
| `"non-singular" Assani` | Power boundedness | The averaged [finite-time law](arguments/endpoint-law.md) gives occupation control without constructing an invariant probability. The [signed-flow test](arguments/flow.md) compares aggregate error to boundary size. |
| `"finite" "paradoxical" Collatz` | A finiteness criterion | The newer length-density paper and the Lean gap inequality suggested [counting odd departures on a fixed ray](arguments/paradox.md). We excluded a withdrawn manuscript. |
| `source:oam Vojta` | Effective inequalities and higher abc | [The arity calculation](arguments/higher-abc.md) exhibits an exceptional polynomial containing the whole desired family. [Rotated cuts](arguments/rotated-cuts.md) bypass that difficulty in a restricted regime. |
| `Birch Swinnerton source:oam` | Earlier low Selmer corank work | We checked the newer upstream [rank manuscript and Lean files](sources/bsd-digital.md), then used its common Gram space technique and checked the separate prime-square obstruction. |
| `"first exit" "component" Collatz` | Capped components | [Sparse sampling](arguments/terminal-sampling.md) and [a one-sided separator](../cards/directed-separator.md) change the task. The latter retains the original paper inputs. |

The [paper records](sources/general.md), [cycle](sources/cycle-research.md), [analytical](sources/analytic.md), [OpenAI and Anthropic](sources/bsd-digital.md), [terminal graph](sources/terminal.md) and [separator](sources/directed-separator.md) records give theorem numbers, local assumptions and follow-up reading. The [Lean manifest](../evidence/lean.tsv) pins 63 hosted files to the 19 December audit. `AffineBinaryColumns.lean` is pinned separately to its 20 December landing and marked `post-audit`. The public release was supplemented by direct repository checks and primary literature searches. We do not claim a literature exhaustiveness result.
