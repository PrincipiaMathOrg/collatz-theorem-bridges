# Sampling by a small boundary on the upper bits

**Goal** · Both official steps. This paper argument allows a new set of successful starts at each bit length. The selection rule can change arbitrarily with the lower bits. The unproved step is to cover nearly all selected points by actual certificates of reaching 1.

[Individual Walsh estimates](walsh.md) · [Polynomial thresholds and parity masks](noise.md) · [Two signs at one site](../../cards/crossing.md)

## A sufficient estimate

Use the shortcut $T$. Put $N=2^n$ and sample $X$ uniformly from $[0,N)$. Let $f$ take values in $[0,1]$ and satisfy $f(Tx)=f(x)$ for every positive integer $x$. Set any value at zero. Write $p_n=\mathbb E f(X)$. For a Boolean selector $G$ on the $n$ bits, let $\mu=\mathbb E G(X)>0$ and

$$
 K_L(G)=\sum_{L\le i<n}\Pr[G(X)\ne G(X\oplus 2^i)],\qquad 0\le L\le n.
$$

This is the expected number of flips changing the selection among the upper $n-L$ bits. The bottom $L$ bits incur no charge in $K_L$. With absolute implied constants, uniformly in the selector and cutoff for sufficiently large $n$,

$$
 \left|\mathbb E[(f(X)-p_n)G(X)]\right|
 \ll n^{-1/360}
   +\sqrt{K_L(G)\frac{\log\log n}{\log n}}
   +\sqrt{\frac{1+L}{n}} . \tag{1}
$$

For $L=0$ the last term can be omitted. Divide by $\mu$ to test the mean *within* the sample. In particular, for arbitrarily large $n$ it suffices to find one selector at each such $n$ with

$$
 \mu\gg1,\qquad L=o(n),\qquad K_L(G)=o(\log n/\log\log n)
$$

and show that a $1-o(1)$ fraction of its selected inputs reach 1. The selection rule need have no connection across bit lengths. More generally $\mu$ may tend to zero if the right side of (1) is $o(\mu)$.

Apply (1) to the basin bit $f=\mathbf1_{\mathrm{ReachesOne}}$. The proposed success certificates give $p_n\to1$ along that sequence. A failure forces the opposite label to have positive lower density by [`AffineCriterion.reachesOneBool_both_pos_lower_density_of_not_collatz`, lines 31–44](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FReachesOneLowerDensity.lean&raw=1). This proves the conditional implication to both steps and hence [full convergence](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1). The same sampler works for either sign of [one fixed S51 tree](../../cards/crossing.md), with the true label replaced by that tree's invariant bit.

## Proof on the full cube

First take $L=0$ and $K=K_0(G)$. Use normalized Walsh coefficients $\widehat G(S)=\mathbb E G(X)W_S(X)$, where $W_S$ is $(-1)$ to the sum of the bits in $S$. Parseval after each flip gives $\sum_S |S|\,|\widehat G(S)|^2=K/4$.

Take $d=\lfloor\log n/(500\log\log n)\rfloor$. [Kelman, Kindler, Lifshitz, Minzer and Safra, Theorem 1.3 and §7.1, pp. 4 and 31](https://arxiv.org/pdf/1911.10579v2#page=31) bound the Fourier entropy of the degree-at-most-$d$ part of a Boolean function by an absolute multiple of its influence plus its squared coefficient mass weighted by $|S|\log(1+|S|)$ through degree $d$. Thus

$$
 \sum_{|S|\le d}|\widehat G(S)|^2\log\frac1{|\widehat G(S)|^2}
 \ll K\log(1+d)
$$

with zero coefficients contributing zero. Their proof groups by degree and coefficient size. A bound on the largest coefficient alone would not control the sum here.

Split the nonempty masks in Parseval's pairing with $f-p_n$.

1. Above degree $d$, the squared coefficient mass of $G$ is at most $K/(4d)$.
2. Through degree $d$, the coefficients of magnitude at most $n^{-1/360}$ have squared mass $O(K\log(1+d)/\log n)$ by the entropy estimate.
3. At most $n^{1/180}$ larger coefficients remain since $\mathbb E G^2\le1$. On these masks [estimate (B)](walsh.md) bounds every coefficient of $f$ by $O(n^{-1/180})$. Their combined Euclidean norm for $f$ is $O(n^{-1/360})$.

Cauchy–Schwarz in each part proves (1) for $L=0$. The constant term vanishes when $p_n$ is subtracted.

## Why the bottom bits are free up to a stated error

Write $X=2^L U+V$ and $X'=2^L U+V'$ where $U,V,V'$ are independent and uniform on their respective bit ranges. Put $H=2^L$. Dropping the constraint that both members of a pair lie in the same block gives

$$
 \mathbb E |f(X)-f(X')|
 \le \frac{2}{NH}\sum_{x=0}^{N-1}\sum_{a=0}^{H-1}|f(x)-f(x+a)|
 \ll\sqrt{(1+L)/n}. \tag{2}
$$

For the second inequality use [Leen, *Exact rates in Collatz synchronization*, Theorem 2.11 and Lemma 10.1, pp. 8 and 38](https://doi.org/10.5281/zenodo.23268751) with $h=\lfloor n/2\rfloor$. The mean fraction of offsets whose ordinary iterates still differ at time $2h$ is at most $C\sqrt{(1+\log H)/h}+2^h/N$ over $N$ positive anchors. Ordinary and shortcut invariance agree by halving. Use the positive anchors $1,\ldots,N$ and pay $2/N$ for zero. No control on a particular offset at a particular anchor was used.

By symmetry, replace $G(X)$ in (1) by $G(X')$ at the cost of (2), since $\mathbb E f(X)G(X)=\mathbb E f(X')G(X')$. For each fixed $V'=v$ we now have a selector $G_v(X)=G(2^L U+v)$ ignoring the bottom bits. Its full influence averaged over $v$ is $K_L(G)$. Average the full-cube bound, using concavity of the square root. This proves (1).

The same replacement lets [the tests in the noise argument](noise.md) be chosen separately for every bottom-bit string when $L=o(n)$. Keep the number of tests and degrees uniformly bounded. For each fixed suffix extend its test to the full cube by ignoring the bottom bits, use that argument's uniform $o(1)$ discrepancy and then average over the suffix. This version gives absolute error $o(1)$.

## Scope and first test

Take any $0<a<1$ and $t=\lfloor a\log_2\log n\rfloor$. For every low-bit string let the selector prescribe the values of any $t$ distinct upper bits, possibly different positions and values for each string. Then $\mu=2^{-t}$ and $K_L=2t\mu$. For $L=o(n/(\log n)^{2a})$ the right side of (1) is $o(\mu)$. One could seek a rule choosing such patterns from legal orbit certificates and bounding the exceptions relative to this sample. No such success guarantee is proved here.

A singleton such as $\{1\}$ has vanishing total influence, but its mass is exponentially smaller than the error allowed by (1). A decreasing value along a trajectory also need not certify reaching 1. Both the relative error and the endpoint in the proposed theorem are essential.
