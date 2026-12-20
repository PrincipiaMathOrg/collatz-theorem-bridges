# How much higher abc would suffice to exclude every remaining cycle?

**Target.** Exclude every primitive nontrivial positive integer cycle. This would prove `NoNontrivialCycle`. Divergent orbits are a separate problem.

**Status.** The cited result is available in OpenAI's Lean sources. The uniform estimate (H) below is an open extension. Its implication for cycles is a paper calculation that uses an external lower bound for a linear form in logarithms. We have not run a joint Lean check.

## The precise consumer

The [million-counterexample equivalence](https://github.com/PrincipiaMathOrg/collatz-low-clocks/blob/2d8cad26beeb2b62f22a27d91456a613001bb32a/Collatz/Community/Ledger/CycleFrontierMillion.lean#L441-L489) and the [fields it inherits](https://github.com/PrincipiaMathOrg/collatz-low-clocks/blob/2d8cad26beeb2b62f22a27d91456a613001bb32a/Collatz/Community/Ledger/CycleCounterexampleReduction.lean#L110-L125) show that it suffices to rule out primitive lists of positive odd-to-odd gaps with

$$
k\ge2966,\qquad k<A<2k,\qquad D=2^A-3^k>0,\qquad q=1 .
$$

Here $k$ is the **number of odd inputs**, $A$ is the sum of the gaps, and $q$ is the reduced denominator of the rational root. [CycleFormula.lean](https://github.com/PrincipiaMathOrg/collatz-low-clocks/blob/2d8cad26beeb2b62f22a27d91456a613001bb32a/Collatz/Ledger/CycleFormula.lean#L158-L186) gives $q=D/\gcd(D,P)$ and invariance under rotation. We drop some additional necessary restrictions in the Lean structure. Restoring them would narrow the domain on which we need a bound.

Write the binary word as a 1 followed by $a_i-1$ zeros for each gap $a_i$. Primitivity of the gap list excludes a proper power of this binary word since repetition would match successive 1 positions. [Halbeisen and Hungerbühler, Lemmas 1–2](https://matwbn.icm.edu.pl/ksiazki/aa/aa78/aa7833.pdf#page=2) give the rational orbit construction. Rotate to a minimum $m=p/q>0$ in lowest terms. Its next bit must be 1, since an even step decreases the value. With $s_j=\sum_{i<j}a_i$ and indices from zero,

$$
P=\sum_{j=0}^{k-1}2^{s_j}3^{k-1-j},\qquad qP=pD .
$$

Both $p$ and $q$ are coprime to six. For $P$ only the first term survives modulo 2 and only the last survives modulo 3.

## The theorem and the obstacle

Specialize OpenAI's [sharp_higher_abc, lines 11–26](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/OAI/NumberTheory/Vojta/Unbounded/SharpHigherAbc.lean#L11-L26) to the rationals with degree bound one. For fixed $n\ge2$ and $\epsilon>0$ there are a nonzero homogeneous polynomial in the first $n$ coordinates and a constant $C$ such that every zero-sum tuple of $n+1$ nonzero rationals off that polynomial's zero set satisfies

$$
h\le (1+\epsilon)R+C .
$$

On a primitive integral representative, $h$ is the log of the largest absolute coordinate, $R$ the log of the product of the distinct primes dividing any coordinate. The polynomial is guaranteed to be 1 in the triple case. Consider instead the following $k+2$ coordinates, indexed from zero,

$$
\left((q\,2^{s_j}3^{k-1-j})_{0\le j<k},\quad p3^k,\quad -p2^A\right).
$$

They sum to zero and have no proper nonempty vanishing subsum, as just one term is negative. They are primitive since the gcd of the first $k$ is $q$ and that of the last two is $p$. Consequently

$$
h=A\log2+\log p,\qquad R=\log\operatorname{rad}(6pq).
$$

Two independent obstructions remain. The arity grows with $k$, so the theorem gives no usable bound on $C$ here. Also the entire family at each arity lies on the zero set of the nonzero polynomial

$$
\prod_{a=1}^{2k-1}(3X_1-2^a X_0).
$$

One can multiply any allowed exceptional polynomial by this product and preserve the cited theorem. The quantifiers therefore offer no guarantee even for a single such tuple. Nonvanishing of proper subsums does not resolve this issue. An effective exceptional set still needs a proof that the excluded cases satisfy the desired bound or can be disposed of separately.

## A sufficient generalization

Seek a height bound for zero-sum tuples whose positive summands trace a path with consecutive ratios $2^{a_i}/3$, primitivity of the cyclic path, and the two endpoint terms above. For **every** such primitive positive rational word in the stated range it suffices that at a minimum rotation

$$
\tag{H} h\le \tfrac{33}{32}R+k\log3-\log k .
$$

This gives an explicit allowance for the growing dimension. The same argument works with $\log(6pq)$ in place of $R$, or with exceptions for words already proved to have $q>\sqrt{k}/10$. This is a sufficient target. There is no assertion that it is optimal or that it follows from the currently formalized theorem.

**Why it is enough.** Multiplying the shortcut ratios around the orbit, with $x_j$ the odd inputs, gives

$$
0<\Delta=A\log2-k\log3
=\sum_{j=0}^{k-1}\log(1+1/(3x_j))\le k/(3m).
$$

[Lagarias, Lemma 2.2, equation (2.4)](https://arxiv.org/pdf/math/0512006#page=10) with numerator $k$ and denominator $A$ gives $\Delta\ge(\log3)/(1200A^{13.3})$. Hence

$$
p\le 400 k A^{14}q\le400\cdot 2^{14} k^{15}q .
$$

Exponentiate 32 times (H) and use $2^A>3^k$. Then

$$
k^{32}<6^{33}p q^{33}\le 400\cdot 2^{14}\cdot 6^{33}k^{15}q^{34}<10^{34}k^{15}q^{34}.
$$

Thus $q>\sqrt{k}/10>1$ throughout the required range. This contradicts the integral field of every million-counterexample.

**A failed extension with a surviving case.** Dropping primitivity fails. The word of gaps $(1,1,3)$ gives the minimum $19/5$ and the other two odd values $31/5,49/5$. Repeating the word 1,000 times gives $k=3000$, $A=5000$ and the same minimum. It violates (H) by an [integer comparison](../../checks/cycle_controls.py). The primitive question survives. The [finite two-cut test](finite-cuts.md) already proves the required denominator bound for certain words independently of (H). The [fixed-valley](fixed-r-proof.md) and [moving-block](moving-blocks.md) arguments give asymptotic bounds under different hypotheses. No one of those hypotheses has been established for the whole residual family.

See the [source audit](../sources/cycle-research.md) for the effective Vojta, subspace and counting variants checked against this gap.
