# One short-list witness per block, at a common time

[Choice of dates](observation-times.md) · [Endpoint law](endpoint-law.md) · [Full criterion](endpoint-tests.md) · [Changing progressions](discrepancy.md)

**What would suffice.** Along any unbounded sequence of $j$, choose $Q=2^{o(j)}$, one residue $a\bmod Q$, and list its positive members up to $2^j$. Divide the list into consecutive full blocks of $L$ members where

$$
 1\le L=o\left(\sqrt{\frac{j}{1+\log Q}}\right).
$$

One estimate would settle Collatz. Prove that **all but an $o(1)$ fraction of these blocks** have a member $n$ for which

$$
 T^{5j}n=1
 \quad\text{or}\quad
 (T^{5j}n\text{ is even and }T^{5j}n\le j^{13/25}).
 \tag{W}
$$

The selected member can depend on every iterate. Neither the class nor the membership choices need a finite description. The clock itself is shared by the entire sample. Dropping the parity condition gives a test for `NoDivergentOrbit` alone.

## Why the conclusion survives arbitrary choices

Write $N=2^j$, $Q=2^\ell d$ with $d$ odd. Write the sample list as $n_i=n_1+(i-1)Q$. The common low bits force the first $\ell$ parities. Let $r$ count their odd inputs. Then

$$
 T^\ell n_i=v+(i-1)D,\qquad D=3^r d,\qquad v=T^\ell n_1.
$$

As in [the discrepancy proof](discrepancy.md), this follows by propagating the differences. Put $X=3^r N/2^\ell$. Then $\log_2 X=j+o(j)$, $D=2^{o(j)}$ is odd, $v\le 2D$ and the list has $M=X/D+O(1)$ members. The bound on $v$ follows from the affine offset formula, which contributes at most $3^r$ after division by $2^\ell$.

**First comparison.** The uniform distribution of $T^{5j}n_i$ differs in total variation by $o(1)$ from that of $T^{5j-\ell}z$ for $z$ uniform in $[1,\lfloor X\rfloor]$. To see this, put $s=\lfloor\tfrac12\log_2 M\rfloor$. For each fixed $0\le h<D$ couple the progression of initial values $v+(i-1)D$ with its translate by $h$. The initial progression runs through a full binary period modulo $2^s$ on each run of $2^s$ consecutive indices. [Leen, Lemma 2.2 and Theorem 2.11](https://doi.org/10.5281/zenodo.23268751) give a balanced merger by $s$ except for a fraction

$$
 O\left(\sqrt{\frac{1+\log D}{j}}+\frac{2^s}{M}\right).
$$

The case $h=0$ is exact. The bound is uniform in $h$ and a merger persists to time $5j-\ell$. Averaging the translated distributions over $h$ fills an ordinary interval of length $MD$ differing from the desired one by $O(D)$ points. This proves the comparison. In general we have changed both the scale and the time. Equating the original class law and the full law at the unchanged clock would need a separate argument.

**Second comparison.** Use the same coupling with offset $D$ to compare consecutive list members. The total number of adjacent changes of the **entire output integer** is $O(M\sqrt{(1+\log Q)/j}+\sqrt M)$. Any full block on which the output is nonconstant contains such a change. The fraction of affected blocks is therefore $o(1)$ by the condition on $L$. Discarding the final incomplete block costs $O(L/M)$. Any single representative of each remaining block gives the same empirical law to within $o(1)$ in total variation. No union bound over the possible endpoints is needed.

## Finish

Under (W), the comparison law on the ordinary interval assigns $1-o(1)$ to a list contained in $[1,j^{13/25}]$ with no complete nontrivial cycle. Its observation time $5j-\ell$ is at least $\tfrac12\log_2 X$ for all large $j$, and $j^{13/25}=o((\log X)^{10/19})$. Apply the [small-list proof](endpoint-tests.md#a-single-test-for-both-steps). The same argument handles any changing list at that scale with no full nontrivial cycle, or a list of unrestricted values of cardinality $o(\sqrt j)$ satisfying the same cycle condition.

For example $Q=2^{\lfloor\sqrt j\rfloor}$ and $L=\max(1,\lfloor j^{1/5}\rfloor)$ meet the hypotheses. The proof works for all the stated moduli, including even ones. Its content is the transfer from sparse successful observations. It gives no proof of their required frequency.

[Finite replay of the parity conditioning and representative bound](../../checks/block_clock.py) · [Alternative digit-selected witnesses](phase-selectors.md)
