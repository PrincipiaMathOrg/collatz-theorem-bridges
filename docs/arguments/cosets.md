# Changing sparse samples from quantitative idempotent theorems

**Paper deduction.** It reduces the use of sparse tests to an ordinary residue estimate, even when the description of the test changes at every scale. Its payoff is a sufficient estimate for [one failed S51 site](../../cards/crossing.md) and, separately, for [the true basin](../../cards/fourier.md). No such estimate for all failures has been obtained.

## The two inputs

1. **Structure.** On a finite abelian group use normalized Fourier coefficients and the sum of their absolute values as the algebra norm $M$. [Sanders, Theorem 1.1, p. 2](https://arxiv.org/pdf/1610.07092#page=2) expresses an integer-valued function of norm at most $M$, $M\ge1$, as an integer sum of coset indicators of total absolute coefficient at most $\exp(M^{4+o(1)})$. [Carenini, Theorem 1.6, p. 4 and §9](https://arxiv.org/pdf/2609.27951v1#page=4) gives $2^{C M^4}$ terms with signs and repetitions for the Fourier–Stieltjes norm, even on locally compact groups. On a finite cyclic group the character expansion gives a unitary coefficient representation with product of vector norms equal to the sum of the absolute Fourier coefficients. This upper bound on the Fourier–Stieltjes norm suffices. In the latter paper it is the *equivariant* decomposition that produces cosets. A decomposition into arbitrary block matrices does not give the needed index bound.
2. **Distribution.** For a fixed $T$-invariant subset $G$ of the positive integers, [Petojević–Tamura, Theorem 12.40, pp. 62–63](https://arxiv.org/pdf/2611.39424v1#page=62) gives, for each $0<\epsilon<1$, a $\kappa(\epsilon)>0$ such that

$$
 \limsup_{N\to\infty}
 \max_{q\le N^{\kappa(\epsilon)}}\max_{a\bmod q}
 \left|\frac{q}{N}\#\{n\le N:n\in G,\ n\equiv a\bmod q\}
       -\frac{\#(G\cap[1,N])}{N}\right|\le4\epsilon .
$$

Here and below $1\le n\le N$. Their argument couples translates for the odd modulus and carries the power of two through the actual parity word. The allowable $\kappa$ depends on the tolerance. Thus for any $q_N=N^{o(1)}$ the maximum discrepancy over residues tends to zero. A fixed positive power of $N$ is not supplied for *all* tolerances.

Both are external results. The direct combinatorial version below just needs input 2. Sanders suffices for the norm variant with $M=O((\log N)^{1/4-\delta})$ for fixed $0<\delta<1/4$. The boundary $o((\log N)^{1/4})$ uses the sharper recent preprint.

## Relative sampling lemma

Take $N=b^j$ for one **fixed** integer $b\ge2$, and identify $[1,N]$ with the cyclic group modulo $N$, using $N$ for zero. At each scale choose a nonempty set $S_N$ of relative size $\mu_N=|S_N|/N$. Suppose its indicator is a signed sum of $L_N$ cosets, repetitions allowed, with

$$
 \log(L_N/\mu_N)=o(\log N).
$$

Then for every fixed invariant $G$,

$$
 \frac{|G\cap S_N|}{|S_N|}=\frac{|G\cap[1,N]|}{N}+o(1). \tag{S}
$$

It is enough to have these hypotheses on one unbounded sequence of $j$. The samples may be chosen after fixing $G$.

**Proof.** Each coset is a residue class modulo its index $d\mid N$. Drop the terms of index greater than $H=(L_N/\mu_N)\exp(\sqrt{\log N})$. Their union has size at most $L_N N/H=o(|S_N|)$. Outside that union the remaining signed sum is exactly the original bit. On the union the sum could be large, so take the **indicator that the remaining sum equals 1**. Its support $S'_N$ differs from $S_N$ on $o(|S_N|)$ points, independently of any cancellations.

Let $Q$ be the least common multiple of the retained indices, with $Q=1$ for the empty family. Every prime divisor belongs to the fixed set of prime divisors of $b$. Its largest power in $Q$ is at most $H$, so $Q\le H^{\omega(b)}=N^{o(1)}$, where $\omega(b)$ counts distinct prime factors. Thus $S'_N$ is a disjoint union of full residue classes modulo $Q$. The class sizes are identical. Average the uniform estimate in input 2, then replace $S'_N$ by $S_N$. This proves (S).

**Norm version.** If $\log(1/\mu_N)=o(\log N)$ and $\|1_{S_N}\|_{A_N}=o((\log N)^{1/4})$, input 1 gives exactly the required signed length. A union of arbitrarily many residues at a single subpower modulus dividing $N$ already qualifies directly.

## Two consequences for a missing proof

* **Cover by successes.** If almost every sampled integer reaches 1 along the sequence, (S) with the *bad set* gives a subsequence of failure density zero among all inputs. Use [`ProgressionDensity.progression_class_iff_collatz` at modulus 1](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1), lines 587–607. An explicit finite descent to a proved base is sufficient. Merely going below the sample member need not certify it.
* **A structured predictor of the true bit.** Suppose binary $h_N$ agrees with the actual reach-one bit on all but $o(N)$ inputs and has subpower signed length as above, or the stated small norm. Under a failure, both labels have positive lower density by the same Lean file. Hence $S_N=\{h_N=1\}$ has size bounded below by a fixed positive multiple of $N$. Its success fraction tends to one. The first consequence now contradicts failure.

## Why the scale conditions matter

At $N=2^j$ a single coset of index $2^{\lfloor\sqrt j\rfloor}$ can have density tending to zero and still qualifies. A singleton is also a coset of norm one. Almost every member of the singleton $\{1\}$ reaches 1 for a trivial reason. The denominator in (S) precludes using that observation to infer a global count. With unrestricted prime factors of $N$, the least common multiple step would also need a separate bound.

The [finite replay](../../checks/sampling.py) includes signed cancellation where the truncated sum is 2. It verifies that taking the indicator restores the relative support bound.
