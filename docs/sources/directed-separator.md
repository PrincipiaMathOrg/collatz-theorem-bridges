# Source audit for the directed separator

[Target](../../cards/directed-separator.md) · [Transfer proof](../arguments/strict-cuts.md) · [Physical capacity](../arguments/landing-capacity.md)

## What had to change

Mali's December 19 public index returned [M44](https://principiamathorg.github.io/collatz-approach-rating/#record/M44) for `"strict" "events" "paired"` and [M37](https://principiamathorg.github.io/collatz-approach-rating/#record/M37) for `"vertex cover" "paired" target`. The follow-up `"critical" "square-root" "affine"` returned `P-D01` and `L247`. `"flow" "vertex cover" paired` and `"Ford" "Fulkerson"` returned no direct theorem. These were `lit local` queries with ten requested results. A `prior --lit-only --no-refresh` query about directed cuts returned general graph and Collatz references. Those hits did not establish a sharp capacity estimate.

The 19 December audit's DQ015, DQ018 and DQ020 give the pool, small-component count and landing incidence. DQ022 applies a physical cover to all residual strict edges between large components. We checked those deductions and wrote out the versions used in this repository. The transfer to freely chosen component labels is an additional argument for review.

## Statements actually used

* [P346, *The square-root bound for one pair*, 15 December](https://principia-math.com/api/ws/files/1d27d7b3c49c36b5f96d070e7a6baa37). Page 3 states the two external inputs. Page 4 compares a long rotation with one fixed rotation. Pages 5–6 transfer to arithmetic cells and a fixed prefix. Pages 7–10 subtract early and late contacts and allow the initial slope ratio three. The cutoff check in this repository concerns precisely the cells and early contacts. The order-one comparison with a fixed label takes place **before** dividing by the number of rotations. Applying a fixed-label asymptotic separately at each changing cutoff would lack the necessary uniformity.
* [P831, *Short drops in every Collatz window*, 19 December, pp. 2, 5](https://principia-math.com/api/ws/files/6cdcaee6730242eb4f809cc162756ed9#page=5). Only the upper estimate from its three-part parity walk is used. The fixed-residue computation that constructs lower examples does not enter.
* [Leen, *Brownian motion in Collatz orbits*, Theorem 1, Corollary 1.2(d), Theorem 2, Corollary 3.8 and the argument on pp. 20–21](https://doi.org/10.5281/zenodo.23269488). The path law controls the first passage to the shell and the subsequent maximum up to the global minimum. This leaves the deterministic finite connectors and the affine merger input to check separately.
* [Ford and Fulkerson, *Maximal Flow Through a Network*, Theorem 1](https://cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf#page=2). The exact directed version with integer gates is proved directly on the [capacity page](../arguments/landing-capacity.md). Arcs within a contracted component encode the already certified connectivity. The expensive gates represent distinct physical sites.
* [*The asymptotic frequency of permanent disagreements between affine Collatz starts*, C1357 and C1358](https://rstation.ai/problems/collatz/papers/355) treats fixed eventual labels. Its fixed-label frequency alone does not imply the changing-cut statement. We retain P346's precise hypotheses.

The first two PDF SHA-256 values are `b8d22bcc0b1ca69fd81cd40b203e943977ea23ae31c3c3cbf73b8781b47bbddc` and `038f92b149d5d671265e42ab499d1f582555f294560c96c3420c3c50f508d910` respectively. The [other reading record](terminal.md) contains the peak and predecessor details.

[Exact finite controls](../../checks/directed_cut.py) compare minimum site covers and integral gate flows for all 256 subgraphs of an eight-arrow test graph. They also check the two-arm identity and strict event for 2,047 queries on small octaves. The graph examples test the combinatorics of the cut. They need not arise as actual Collatz pools.
