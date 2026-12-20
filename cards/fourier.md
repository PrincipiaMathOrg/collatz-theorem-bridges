# Find one successful sample of low Fourier complexity

**Goal** · S63 at modulus 1 gives both official steps. The same estimates can test a different predicate in [S51](crossing.md).<br>
**Verdict** · There are two independent sampling implications. Neither gives a successful selector by itself.

Write $f(n)=1$ if $n$ reaches 1 and $0$ otherwise. Put $p_N=N^{-1}\sum_{n=1}^N f(n)$. For $g$ on the cyclic group of order $N$, write

$$
 \widehat g(k)=N^{-1}\sum_{n=1}^N g(n)e^{-2\pi i kn/N},\qquad
 \|g\|_A=\sum_{k\bmod N}|\widehat g(k)|.
$$

[`ProgressionDensity`, lines 484–498 and 589–606](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) gives the decisive test. If any positive input fails, both $p_N$ and $1-p_N$ stay above a positive constant for all large $N$. Thus a subsequence with $p_N(1-p_N)\to0$ suffices.

## Two ways to use general structure theorems

| Method | Input and deduction | Exact missing statement sufficient for closure |
|---|---|---|
| [Real-valued approximation](../docs/arguments/dilations.md) | [Petojević–Tamura, Proposition 12.13](https://arxiv.org/pdf/2611.39424v1#page=49) gives adjacent merger control. Dilation by 2 and 3 and [Lagarias, Lemma 2.2](https://arxiv.org/pdf/math/0512006v4#page=10) give the proposed uniform bound $\max_{k\ne0}\lvert\widehat f(k)\rvert\ll(\log N)^{-1/90}$. | For some $N\to\infty$, find $g_N$ with $\mathbb E\lvert f-g_N\rvert=o(1)$ and $\lVert g_N\rVert_A=o((\log N)^{1/90})$. Alternatively find nonnegative weights of mean 1 with this norm and weighted success $1-o(1)$. |
| [Indicator structure](../docs/arguments/cosets.md) | [Carenini, Theorem 1.6](https://arxiv.org/pdf/2609.27951v1#page=4) gives at most $2^{CM^4}$ signed cosets for integer-valued norm $M$. [Petojević–Tamura, Theorem 12.40](https://arxiv.org/pdf/2611.39424v1#page=62) controls the resulting classes after truncation. | For some fixed $b\ge2$ and $N=b^j\to\infty$, find sets $S_N$ of size $N^{1-o(1)}$ with $\lVert1_{S_N}\rVert_A=o((\log N)^{1/4})$ and $o(\lvert S_N\rvert)$ failures inside. Subpower signed coset length suffices directly. |

For the second row [Sanders, Theorem 1.1](https://arxiv.org/pdf/1610.07092#page=2) suffices with exponent $1/4-\delta$ for any fixed $0<\delta<1/4$. A binary predictor with the indicated small norm and $o(N)$ errors works too, by taking its positive set. The first row uses no prime divisor restriction on $N$.

**What to try.** Look for one success certificate covering almost all points of a changing sample. For example the coset test tolerates the loss of a factor $2^{\lfloor\sqrt j\rfloor}$ in the sample size at $N=2^j$. Allowing an error of that size relative to the **ambient** interval instead of the selected set could lose all sampled points.

**What fails.** Small individual Fourier coefficients are compatible with positive variance spread over many frequencies. They cannot be substituted for a small **sum** of coefficient magnitudes of a useful predictor. The two bounds apply to different functions in the proof. The hoped-for construction is the unresolved part.

For low-complexity tests on the binary cube see [Walsh masks and low-degree polynomials](boolean.md). For selectors that can choose a different element in each short block see [discrepancy](../docs/arguments/discrepancy.md).
