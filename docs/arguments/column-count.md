# Counting normalized forms by inverse paths

[The missing width estimate](../../cards/columns.md) · [Exact small examples](../../checks/sampling.py) · [Exponential growth rate](column-growth.md) · [Path and moment test](path-moments.md)

**Paper deduction.** The inverse tree of typical 3-adic units controls the size of a family of affine forms on **every** fixed positive progression. The change of quantifiers works because the conclusion counts columns. It never requires a particular integer to be typical. This is different from the [inverse search at one prescribed root](../../cards/inverse.md).

## 1. Binary parity and odd bases

Normalize $A+Dn$ by taking $v_2(D)$ forced shortcut steps. At each step the constant decides parity and the valuation of the slope falls by one. The resulting form is $A'+D'n$ with $D'$ odd. Substitution $n\mapsto b^k n+r$ preserves these first steps. Put $b^k=2^h w^k$ with $w$ odd. Exactly $h$ further steps finish the normalization.

As $r$ varies modulo $2^h$, the starting point $A'+D'r$ runs over every residue. Each length-$h$ parity word occurs once. The first bit fixes the low digit, and varying the remaining digits makes the next input run over all residues modulo $2^{h-1}$ since its new coefficient is 1 or 3. This proves the assertion by induction.

A word with $e$ odd steps produces slope $3^eD'w^k$. Replacing $r$ by $r+i2^h$ with $0\le i<w^k$ from the least nonnegative representative preserves the word and increases the intercept by $3^eD'i$. Thus each word alone yields $w^k$ distinct forms. When $h=0$ this already gives every column.

## 2. A finite lower bound with no external theorem

Restrict to concatenations of the blocks $1$ and $10$, of total length $h$, in forward order. For a fixed number $e$ of blocks, different block lists have disjoint possible output residues modulo $3^e$.

Indeed an input $a$ to the last block gives $(3a+1)/2$ or $(3a+1)/4$, respectively 2 or 1 modulo 3. So the output residue identifies the last block, and reversing it determines the preceding residue modulo $3^{e-1}$. Induct. Lists with different numbers of blocks have different slopes. Counting the compositions of $h$ gives $W_k\ge w^k F_{h+1}$.

## 3. Improve the exponent with a path law

Let $R(h,t)$ be the number of residues modulo $3^t$ admitting an inverse word of length at most $h$ with exactly $t$ odd inverse steps. Use $1\le t\le h$. The two branches are $E(y)=2y$ and $O(y)=(2y-1)/3$, the latter only at $y\equiv2\bmod3$.

[Leen, *Extremal stopping-time coefficients*, Lemma 3.2, pp. 5–6](https://doi.org/10.5281/zenodo.23268828) gives exactly one admissible residue modulo $3^t$ for each such word. In fact if odd inverses occur at positions $l_1<\cdots<l_t$, numbered from 1, admissibility is equivalent to

$$
 y\equiv\sum_{j=1}^t3^{j-1}2^{-l_j}\pmod{3^t}.
$$

Successively undoing the first odd inverse gives this formula. Trailing even inverses cost no congruence, so pad every selected inverse word to length $h$ by even steps. The reversed word is a permissible forward parity word. Its actual positive endpoint in §1 admits this inverse word and hence is in the selected residue. This transfers classes even when $3\mid D'$. Selecting one word for each residue gives **one common slope** and disjoint sets of intercepts. Therefore

$$
 W_k\ \ge\ w^k R(h,t).
$$

[Leen, Theorem 4(a), Definition 3.3, §§5–6](https://doi.org/10.5281/zenodo.23268828) states that for Haar-almost every 3-adic unit the supremum of the lower limiting odd fractions on infinite inverse paths is a constant $\Theta_\infty\ge0.56124$. The numerical lower bound uses the author's finite drift certificate, which we have not recomputed. Fix $0<\theta<0.56124$. Almost every such unit admits a path with lower limiting fraction strictly greater than $\theta$. For all sufficiently large $h$ on this path, stop on the $\lfloor\theta h\rfloor$-th odd step. The probability of admitting such a word tends to one by bounded convergence. There are $2\cdot3^{t-1}$ unit classes of equal measure and the event is constant on each. Hence for $t=\lfloor\theta h\rfloor$,

$$
 R(h,t)=(2/3-o(1))3^t .
$$

This uses no uniform bound on when the speed starts, and makes no assertion at the endpoint $\theta=0.56124$. At $\theta=14/25$ the strict inequality $3^\theta>1.85$ is certified by $3^{14}20^{25}>37^{25}$.

## 4. How much room is there?

For an upper check let $h>0$ and fix $e$. There are $w^k\binom he$ candidate columns. Every intercept at this slope is a nonnegative integer bounded by $C_{A,D}3^e w^k$. Indeed the offset in the affine numerator is

$$
 \sum_{j=0}^{e-1}2^{s_j}3^{e-1-j},
$$

where $s_j<h$ are the distinct positions of the ones, numbered from zero. Divide by $2^h$ and bound the offset by a geometric sum. This yields

$$
 W_k\le C'_{A,D} w^k(h+1)\exp(h\theta_*\log3),
 \qquad H(\theta_*)=\theta_*\log3,\quad 1/2<\theta_*<1 .
$$

Here $H(p)=-p\log p-(1-p)\log(1-p)$ with its continuous endpoint values. Bound $\binom he\le\exp(hH(e/h))$ by one binomial probability. The maximum of $\min(H(p),p\log3)$ occurs at the stated intersection, about $0.60909$, the same entropy threshold as Leen's Proposition 5.4. This upper check concerns the number of **forms**. It provides no comparable pair of **labels**.

The finite replay independently enumerates normalized intercepts and admissible inverse residues. A computed rate at bounded depth cannot substitute for the path theorem or the missing upper bound on predictor width.
