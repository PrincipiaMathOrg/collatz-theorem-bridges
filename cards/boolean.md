# What if a few scores identify a successful family?

**Goal** · S63 at modulus 1 gives both official steps. [S51](crossing.md) can use the same sampling test on a different invariant predicate.<br>
**Verdict** · The paper argument gives tests involving all input bits, with coefficients changing at every scale. We have no successful family of the required size.

Let $n$ count bits, $N=2^n$ and $f(x)=1$ when $x$ reaches 1. Set $f(0)=0$ and $p_n=\mathbb E_{0\le x<N} f(x)$. If either official step fails, [`reachesOneBool_both_pos_lower_density_of_not_collatz`](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1) bounds $p_n$ away from 0 and 1. The change of interval costs at most $1/N$. See also [`ProgressionDensity`, lines 484–498 and 589–606](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) for the formal criterion at modulus 1.

## First priority · One positive-density family

Use a bounded number of tests, each either a sign of a bounded-degree real polynomial in the bits or the parity of any subset of bits. Combine the answers by any Boolean function. The bounds on number and degree must be independent of $n$. The weights, selected bits and Boolean rule may change with $n$.

**What would suffice** · On arbitrarily large cubes, select a fraction at least $c>0$ and prove a $1-o(1)$ fraction **of the selected starts** reaches 1. Begin with a single weighted sum of digits and one parity constraint. A proof of one descent on the selected family leaves the eventual label unresolved.

**Why this works** · The [team argument for review](../docs/arguments/noise.md) shows that every such selector sees success fraction $p_n+o(1)$ provided its density stays positive. The proposed construction would force $p_n\to1$ on a subsequence. It combines three steps.

1. [Petojević–Tamura, Corollary 11.12](https://arxiv.org/pdf/2611.39424v1#page=37) gives adjacent coalescence at density one. [Two dilations](../docs/arguments/dilations.md) then preserve the invariant mark up to small mean error.
2. The [bounded-degree argument](../docs/arguments/noise.md) approximates a normalized Walsh polynomial by ordinary frequencies with a bounded number of signed powers of two. Separated scales rule out appreciable total Walsh energy up to **any fixed degree**. A carry calculation extends this to every fixed-radius Hamming ball about a moving parity mask.
3. [OpenAI, Theorem 1 and Corollary 4](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026/main.pdf) bounds total influence of a degree-$d$ polynomial threshold by $8d\sqrt n$. Direct substitution in a small-influence condition fails, even for majority. Random assignment to buckets instead gives probability at most $8\sqrt2\,d\sqrt\eta$ of a changed answer under independent bit flips of probability $0<\eta\le1/2$. That estimate bounds the high-degree tail uniformly in $n$ and supplies the missing approximation of the selector.

## Two other exact targets

| General input | Sufficient strengthening for the actual basin |
|---|---|
| [Kelman et al., Theorem 1.1](https://arxiv.org/pdf/1911.10579v2#page=3) forces a large Walsh coefficient if influence divided by variance is small. [Petojević–Tamura, Proposition 12.13](https://arxiv.org/pdf/2611.39424v1#page=49) handles the lowest $\lfloor n^{1/4}\rfloor$ bits at cost $O(1)$ in total influence. | For a uniform input the expected **number** of single flips among the remaining bits that change its eventual label is $o(\log n/\log\log n)$ on a subsequence. Proving common endpoints with separate clocks except for that many flips suffices. [Proof](../docs/arguments/walsh.md) and [stronger suffix allowance](../docs/arguments/low-boundary.md). |
| [Leen, Theorem 1 and Corollary 1.1](https://doi.org/10.5281/zenodo.23269488) give the typical time to the minimum. Define $F_n(x)=1$ if a shortcut iterate through time $5n$ equals 1. This finite test differs from $f$ on $o(N)$ starts. | For $X$ uniform and $Y$ obtained by independent flips of rate $\eta$, prove $\liminf_{\eta\downarrow0}\liminf_{n\to\infty}\Pr[F_n(Y)=0\mid F_n(X)=1]=0$. The [finite-clock argument](../docs/arguments/noise.md) identifies the inner limit as the global failure density. Fix the flip rate before growing $n$. |

**Use at S51** · Fix one failed tuple with its full hypotheses and the single derivability predicate in [the crossing criterion](crossing.md). Apply the positive-density sampler above separately to legal positive and negative certificates at common scales. If their certified fractions sum to more than one by a persistent margin for every such tuple, both steps follow. Keep each denominator relative to its own sample. The $5n$ clock comparison is specific to the reach-one event.

[Exact carry controls](../checks/check_walsh.py) · [Modulated masks and bucket laws](../checks/check_noise.py) · [Source audit](../docs/sources/bsd-digital.md)
