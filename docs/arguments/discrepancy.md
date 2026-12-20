# Adaptive sampling inside a changing progression

**Aim.** Can a few independently chosen witnesses in each block prove both open steps? This paper deduction gives a sufficient coverage bound for S24 or the single predicate in [S51](../../cards/crossing.md). Its inputs are two external coalescence estimates. The missing construction is a supply of genuine witnesses in nearly all the indicated blocks.

## The estimate

Let $T$ halve even numbers and send odd $n$ to $(3n+1)/2$. Fix a Boolean label $f$ satisfying $f(Tn)=f(n)$ at every positive integer. Put $p_N=N^{-1}\sum_{n=1}^N f(n)$. Take any sequence of scales $N\to\infty$ and choose a positive modulus $Q=N^{o(1)}$ and any one residue at each scale. List the members in $[1,N]$ as $n_1<\cdots<n_M$, with $M=N/Q+O(1)$, and put $f_i=f(n_i)$. Define

$$
 \epsilon_N(U)=\sqrt{\frac{1+\log U}{\log N}},\qquad
 \Delta_N(Q)=\max_{a\bmod Q}
 \left|\frac{Q}{N}\sum_{\substack{n\le N\\n\equiv a\bmod Q}}f(n)-p_N\right|
$$

where the sum is over positive integers. For arbitrary nonnegative weights $w_i$ with $\sum_{i=1}^M w_i=M$ write

$$
 D=\max_{1\le j\le M}\left|\sum_{i=1}^j(w_i-1)\right|.
$$

Then uniformly over the residue and the weights,

$$
 \left|\frac1M\sum_{i=1}^M w_i f_i-p_N\right|
 \le \Delta_N(Q)+O\!\left(\frac{Q}{N}+ D\,\epsilon_N(Q)\right). \tag{1}
$$

In particular $D=o(\sqrt{\log N/(1+\log Q)})$ suffices for an $o(1)$ error. The weights may be chosen after seeing the labels. The uniformity here is for **one fixed** $f$. The estimate gives no effective rate for $\Delta_N(Q)$ as $Q$ varies.

## Why changing the modulus works

[Petojević–Tamura, Theorem 12.40, pp. 62–63](https://arxiv.org/pdf/2611.39424v1#page=62) bounds the limsup of the maximum of $\Delta_N(Q)$ over $Q\le N^{\kappa(\eta)}$ by $4\eta$, for every fixed $0<\eta<1$ and some $\kappa(\eta)>0$. Thus $\Delta_N(Q)=o(1)$ for subpower $Q$. This is also the ingredient in [coset sampling](cosets.md). Replacing $Q/N$ by $1/M$ in that class costs $O(Q/N)$.

To move the weights within the class we need more. For every integer $1\le h<M$,

$$
 \frac1M\sum_{i\le M-h}|f_{i+h}-f_i|
 \ll \epsilon_N(Qh). \tag{2}
$$

Write $Q=2^\ell d$ with $d$ odd. The class has one fixed low binary word of length $\ell$. Hence its first $\ell$ parities are common. If $r$ of those inputs are odd, induction gives

$$
 T^\ell n_i=T^\ell n_1+(i-1)D_0,\qquad D_0=3^r d .
$$

Indeed after $s<\ell$ steps each difference has the remaining factor $2^{\ell-s}$, so the two inputs have the same parity. Each odd step multiplies their difference by $3/2$, each even one by $1/2$. In particular $D_0$ is odd and $D_0\le Q^{\log_2 3}$.

Set $t=\lfloor(\log_2 M)/2\rfloor$. In each complete period of $2^t$ consecutive indices, $T^\ell n_i$ runs through every residue modulo $2^t$. Compare it with $T^\ell n_i+hD_0$. Whether this pair has met in $t$ steps with equal numbers of odd inputs depends only on that residue. Indeed shifting both inputs by $2^t$ preserves the parities through step $t$ and shifts their endpoints by the same amount if their odd counts agree.

[Leen, *Exact rates in Collatz synchronization*, Lemma 2.2 and Theorem 2.11](https://doi.org/10.5281/zenodo.23268751) bounds the unmerged fraction in a complete period by

$$
 B\sqrt{(1+\log(1+hD_0))/t}
$$

with an absolute $B$. Merged pairs have identical labels. The leftover part of the $M-h$ indices costs at most $2^t/M$, which is $O(M^{-1/2})$. Since $\log M\sim\log N$, this proves (2) uniformly, even for a residue selected after fixing the label. For $Q=h=1$ one can use [the adjacent estimate alone](dilations.md#2-arithmetic-inputs-and-where-they-enter).

Finally put $W_j=\sum_{i\le j}(w_i-1)$. Then $W_M=0$ and summation by parts gives

$$
 \sum_i(w_i-1)f_i=\sum_{i<M}W_i(f_i-f_{i+1}).
$$

Apply (2) at $h=1$ and add the class-mean estimate. This proves (1).

**Fixed exceptions are allowed in the estimate.** Suppose $f$ is invariant only for $n>K$ with $K$ fixed. [PT Definition 5.1](https://arxiv.org/pdf/2611.39424v1) defines invariance up to a finite defect set, so its class estimate still applies. In (2) discard pairs with $n_i\le K 2^{\ell+t}$. There are at most $1+K 2^{\ell+t}/Q\le 1+K 2^t$ of them, costing $O_K(M^{-1/2})$. All inputs on each remaining path through $\ell+t$ steps exceed $K$ because no step shrinks by more than a factor of two. Thus (1) also holds for a fixed [first-arrival suffix](branch-shortcut.md). Using it to infer convergence below still requires the actual reach-one label or the exact tree predicate.

## Two ways to use the estimate

**One witness per short block.** Partition the class list into consecutive blocks of length $L=o(\sqrt{\log N/(1+\log Q)})$, with a possibly shorter last block. Assign each block's whole weight to any one member. Then $D\le L$. If all but an $o(1)$ fraction of the full blocks have a certified positive witness, use one there and fill the others arbitrarily. The last block has mass at most $L/M$. Formula (1) gives $p_N\to1$. Reversing signs gives $p_N\to0$. A block of $L$ **members** has physical span $(L-1)Q$.

**A small fraction in much longer blocks.** Let $QL=N^{o(1)}$. In each full block allow any weights of block mean 1 bounded by $W\ge1$. Give leftover members weight 1. Then the error term $D\,\epsilon_N(Q)$ in (1) can be replaced by $O(W\,\epsilon_N(QL))$. Indeed on a full block $I$,

$$
 \left|\sum_{i\in I}(w_i-1)f_i\right|
 \le \frac{W}{L}\sum_{i,j\in I}|f_i-f_j|.
$$

Sum over blocks, group ordered pairs by $|i-j|$ and apply (2) at each $1\le h<L$. This needs no simultaneous merger of all pairs. Thus if nearly all blocks have at least $\rho L$ certified positives, where $\epsilon_N(QL)/\rho\to0$, weight those positives uniformly within each successful block. Taking $W=1/\rho$ again gives $p_N\to1$. For example at $Q=1$ and $L=\lfloor\exp(\sqrt{\log N})\rfloor$ it suffices to cover a fraction $(\log N)^{-1/5}$ in almost all blocks. This is an example of the required estimate, with no claim it has been proved.

## Exact consequences

**S24.** Take $f$ to be the indicator of reaching 1. The hosted [`WalletSyndeticCriterion.open_steps`, lines 26–44](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FWalletSyndeticCriterion.lean&raw=1) permits fixed $m,s,L_0,H$ with $m>0$ and a success in $[t,t+L_0]$ whenever $t\ge H$ and $t\equiv s\bmod m$. That condition supplies a success in every sufficiently late physical block of $m+L_0$ consecutive integers. Either relaxed test here needs only a subsequence of scales. With $p_N\to1$ along it, use [`ProgressionDensity.progression_class_iff_collatz` at modulus one, lines 587–607](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) to obtain both open steps. This argument does not infer fixed bounded gaps from an average count as an intermediate step.

**S51.** Use $f=1_P$ for the one fixed tree of a rejected site. Two samplers of the types above each give $p_N+o(1)$ at common scales. The [crossing criterion](../../cards/crossing.md) applies to their normalized certified masses, even if the two moduli and block lengths differ. A one-sided limit of 1 for either sign contradicts the other sign's positive lower density.

**Separate scales with one additional input.** [Leen, *Brownian motion in Collatz orbits*, v2, Theorem 2 and §8](https://doi.org/10.5281/zenodo.23269488) gives a natural density to every set invariant above a fixed cutoff for the ordinary map. A shortcut invariant is ordinary invariant by halving the output of an odd step. Thus each sampler converges to the same density $d(P)$ on its own sequence. Positive certificates of relative masses $\alpha_N$ and negative certificates of masses $\beta_{N'}$ would suffice if $\limsup \alpha_N+\limsup \beta_{N'}>1$. This relaxes synchronization of scales while preserving the single predicate.

**Failure controls.** An unrestricted point mass can put all its weight on $1$ and has discrepancy of order $M$ in the class containing $1$. It is excluded from (1)'s small-error regime. Requiring some success in an unrestricted long block loses the estimate as well. The method needs either a small enough block or enough certified mass in it. The [finite control](../../checks/discrepancy.py) checks the variation argument and its weighting identities. The existence of the required covers is open.
