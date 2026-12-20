# Which denominator bound would exclude a positive cycle?

[One controlled prefix](one-piece.md) · [Multiple pieces](rotated-cuts.md) · [Near-critical examples](near-unit.md)

**One missing inequality.** For every remaining primitive positive gap word let $k$ be its number of odd inputs, $A$ the total number of shortcuts, $s_j$ the position of its $(j+1)$st 1 bit, numbered from zero, and

$$
P=\sum_{j<k}2^{s_j}3^{k-1-j},\qquad D=2^A-3^k,\qquad q=\frac{D}{\gcd(D,P)}.
$$

For $k\ge2966$, $k<A<2k$ and $D>0$, it is enough to prove **$q>1$**. The [Lean reduction and exact hypotheses](higher-abc.md#the-precise-consumer) show why. This excludes a nontrivial positive integer cycle. It leaves divergence open.

**What changed.** A uniform subexponential gcd bound for every fixed valley count fails at three valleys, even for primitive words. A weaker saving appears to survive. The new paper arguments below are open to review. None has been added to the project’s Lean ledger.

| General principle | What survives in this application | What still has to be proved |
|---|---|---|
| [Rotate the affine differences before estimating](rotated-cuts.md) | An explicit lower bound on $q$ works for any number of pieces. It retains the $A/N$ exponent for $N$ nearly equal pieces under a height condition and gives an unconditional family of exclusions. | Find low-height cuts of useful length or a bound on the complementary words. |
| [Near the critical multiplier](near-unit.md) | For each $n\ge200$, this test excludes $2^{\lfloor n/2\rfloor-1}$ primitive words even though they pass the specified packing, density and matching conditions. | Handle arbitrary words with no long pieces of small fixed-point height. |
| [Height and divisibility at neighboring cuts](finite-cuts.md) | An explicit inequality excludes qualifying words even if the number of pieces grows. It uses two cuts bracketing a minimum, with rational fixed points of small height. | Force such cuts in all remaining cases, or cover the words with no such cuts by another bound. |
| [Outside-$S$ gcd on a torus and Fourier support](fixed-r-proof.md) | For each fixed number $r$ of valleys, the proposed bound is $\log q\ge (1/r-o(1))A\log2$. For two primitive valleys the coefficient improves to 1. | Give a cutoff and control the constants, common factors and exceptions when $r$ grows. |
| [Moving polynomial gcd](moving-blocks.md) | For $L$ long pieces of sublinear logarithmic fixed-point height separated by short connectors, the corresponding coefficient is $1/L$. The valley count may be linear in $A$. | Remove the fixed-$L$ and height hypotheses, or prove a quantitative bound for the complementary words. |
| [Sharp higher abc](higher-abc.md) | The paper calculation gives an explicit arity budget (H) sufficient for $q>\sqrt{k}/10$ on the entire target range. | Prove (H) or the stated weaker version. Existing results allow exceptional sets covering all the relevant tuples. |

**Next test.** For a candidate word, first use the actual neighboring cuts at its minimum. If that estimate fails, record the heights and lengths at those cuts. For an argument based on higher abc, check which short linear relations already hold among the positive coordinates before claiming an exceptional hyperplane eliminates the word. The counterexamples in the [integer controls](../../checks/cycle_controls.py) test both the need for primitivity and the risk of ignoring a common factor.

See the [literature, Mali queries and version pins](../sources/cycle-research.md).
