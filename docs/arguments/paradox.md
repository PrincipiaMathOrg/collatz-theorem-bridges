# One lift per odd count

[Precise targets](../../cards/paradox.md) · [Finite checks](../../checks/paradox.py)

This paper argument uses the same contraction comparison as [Rozier–Terracol, Theorem 3.2](https://arxiv.org/pdf/2502.00948v5#page=9), together with the accumulated logarithmic correction in [Weaver, §4](https://rstation.ai/problems/collatz/papers/231). The new index here is the number of odd departures on one fixed dyadic ray. None of the sufficient upper bounds below is claimed as proved.

## Exact decision for a prescribed $q$

Fix $n>2$. Let $j_q$ be the first time $q\ge1$ odd inputs have occurred in the shortcut orbit of $n$. It exists because an indefinitely even positive tail is impossible. Write $y_q=T^{j_q}n$, $\alpha=\log_2 3$, $a_q=\lceil q\alpha\rceil$ and

$$
 D_q=\frac{2^{j_q} y_q}{3^q n}
     =\prod_{0\le i<j_q,\ T^i n\ \mathrm{odd}}
       \left(1+\frac1{3T^i n}\right).
$$

The product follows by dividing each step by its pure multiplicative factor. The first time a lift $2^k n$ has $q$ odd departures is $k+j_q$. Any additional steps with unchanged odd count must be halvings. Hence at any available total length $s$ with this odd count, the ratio of final to initial value equals $3^qD_q/2^s$. It decreases with $s$.

The least length eligible for strict coefficient contraction is at least $a_q$ since $\alpha$ is irrational. The least eligible length over **all** lifts is actually $\max(j_q,a_q)$, realized by $k=(a_q-j_q)_+$. Thus

$$
 \begin{split}
 A_n(q)=1
 &\iff y_q\ge n\,2^{(a_q-j_q)_+}\\
 &\iff y_q\ge n\quad\text{and}\quad a_q-q\alpha\le\log_2 D_q.
 \end{split} \tag{1}
$$

This also explains why the test uses the output immediately after the odd step. The next odd **input** can be much smaller.

## Frequency law

An unbounded orbit is injective, so it eventually leaves every finite set. The first condition in (1) holds eventually. The right-hand threshold is nondecreasing. The quantities $a_q-q\alpha$ are uniformly distributed on $(0,1)$ by irrational rotation. For clarity, every nonzero integer Fourier mode averages to zero by summing the geometric series with ratio $e^{-2\pi i l\alpha}\ne1$. Approximate any interval from above and below by continuous functions and then trigonometric polynomials. Sandwich the moving threshold between fixed thresholds approaching its limit. This proves

$$
 \delta_n=\min(1,\lim_{q\to\infty}\log_2 D_q).
$$

Even if the product were infinite the argument would work. Its finiteness on an injective orbit follows independently from [the summable-weight bound](endpoint-tests.md#a-single-low-observation-with-an-improved-cutoff) and $\log(1+x)\le x$. The first odd input alone contributes at least $\log_2(1+1/(3n))$.

A bounded orbit is eventually periodic. On every lap it has at least one odd input, so $\log_2 D_q\to\infty$. The second condition in (1) is eventually automatic. The sequence of immediate outputs $y_q$ is eventually periodic in $q$, with one entry for each odd input of the cycle. Thus the fraction of entries at least $n$ is $\delta_n$. At the least point $n$ of a nontrivial cycle this is 1 and all sufficiently late bits are one. That minimum is odd and exceeds 2. On a convergent orbit the only persistent odd step is $1\mapsto2$, so $\delta_n=0$ for every $n>2$ reaching 1.

If every odd $n>2$ has frequency below the first-odd-input bound, these two alternatives exclude every nontrivial cycle and every unbounded orbit. An unbounded orbit from an even start has an unbounded odd tail. Use [`collatz_of_open_steps`](https://principia-math.com/api/collatz/file?path=Collatz%2FReduction.lean&raw=1). For the typical-start version in the card use [`noDivergentOrbit_iff_arbitrarilyDenseBoundedOrbits_fromMazur`](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FMazurConsequences.lean&raw=1).

## A finite counting version for divergence

Choose any finite set $Q_N$ of distinct $q$ with $a_q-q\alpha\le\log_2(1+1/(3N))$. For every $2<n\le N$ the second condition in (1) holds at all these $q$. A zero bit therefore requires $y_q<n$. If $n$ has an unbounded orbit, these are distinct visits below $N$ at distinct times. From [`SummableOrbitWeights.bounded`, lines 61–68](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FSummableOrbitWeights.lean&raw=1) their number is at most

$$
 1200003\,N^{19/20}.
$$

Start the lemma at the first odd input. All counted observations come **after** it, each costing at least $N^{-19/20}$ in the bounded sum. The constant and exponent have no dependence on the maximum selected time. Thus if $|Q_N|=N$ and all but $o(N)$ starts have at least $N^{24/25}$ zeros along some unbounded sequence of $N$, the unbounded starts have lower density zero. The same formal divergence criterion applies. A sufficient stronger condition is $\sum_{2<n\le N,q\in Q_N}A_n(q)=o(N^2)$.

**Quantifier check.** The odd counts in $Q_N$ may be very large. This reduction does not say that a finite census to any fixed date can settle the estimate. Equality in (1) is included on the output side. The contraction comparison is strict because a positive power of three is never a power of two.
