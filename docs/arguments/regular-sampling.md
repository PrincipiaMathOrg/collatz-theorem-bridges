# What a finite automaton can see of an invariant set

**Question.** Can convergence on a sample picked by its digits decide convergence everywhere? The following paper argument proposes a *relative frequency* test. It uses a weak consequence of balanced coalescence. It makes no claim of priority.

[Where this enters the proof](../../cards/automatic.md) · [A different test for sparse samples](cosets.md)

## General sampling lemma

Suppose $a(n)\in[0,1]$ for $n\ge0$, with $p_N=N^{-1}\sum_{n<N}a(n)$, has both properties below.

1. Fixed shifts cost little. For every fixed $h\ge1$, $\sum_{n<N}|a(n+h)-a(n)|=o(N)$.
2. On every fixed proportional subinterval the local mean follows the current global mean. For any fixed $0\le u<v\le1$,

$$
 \sum_{uN\le n<vN}(a(n)-p_N)=o(N).
$$

Then for every fixed base $b\ge2$ and any fixed real bounded $b$-automatic sequence $s$,

$$
 \sum_{n<N}(a(n)-p_N)s(n)=o(N). \tag{1}
$$

There need be no global limiting density. This is a statement about the current mean at the same scale. The selector can look at the entire digit string.

### Proof

Rescale to $|s|\le1$. Use a finite deterministic automaton reading the most significant digit first, with leading zeros ignored. A new initial state can do this, including a choice of output for 0. Write $P$ for its transition matrix averaged over a uniform digit, and $v$ for the output vector.

First take the whole range $0\le n<b^j$. Partition it into blocks of length $b^L$ with $L$ fixed while $j$ grows. On each such block replace $s$ by its average. The error in the normalized pairing tends to zero. In fact subtract the average of $a$ on the same block and bound the result by a fixed linear combination of the normalized shift costs for $h<b^L$. The block average of $s$ is $(P^L v)_q$ at the state $q$ reached just before the last $L$ digits.

Choose $L$ to be a large multiple of the common multiple of the periods of the recurrent classes. For each state in a recurrent class, $P^L v$ then differs by less than $\epsilon$ from a constant depending on its cyclic subclass. To see this, the common power of the transition matrix restricts to an irreducible aperiodic chain on each subclass. A further fixed power has all entries positive. Subtracting the common mass in its rows contracts the range of a vector by a factor strictly below one. Iterate and use finiteness. Every allowed digit advances the cyclic subclass by one. Hence on entering a recurrent class at digit $p$, the approximation at digit $j-L$ depends only on that state and $j-L-p$.

Choose $p$ fixed so that at most an $\epsilon$ fraction of length-$p$ prefixes still end in a transient state. This is possible because from each transient state a bounded word takes it to a recurrent class, giving a uniform positive chance of entry in a bounded time. For $j>p+L$, except on those prefixes the block averages are within $\epsilon$ of a function constant on each of the $b^p$ leading-digit intervals. This function may change with $j$ and is bounded by 1. Property 2 on finitely many intervals makes its centered pairing $o(1)$. The two exceptional costs total at most $3\epsilon$. First send $j$ to infinity, then $\epsilon$ to zero.

For arbitrary $b^{j-1}<N\le b^j$, apply the same argument on the full range with the additional cutoff $n<N$. A cutoff at a leading-digit boundary loses at most $b^{j-p}$ terms and the argument works for every union of the fixed intervals. Increase $p$ to make that error arbitrarily small. The same intervals, without $s$, show $p_N-p_{b^j}=o(1)$ since $N/b^j\ge1/b$. This proves (1).

## Application to the shortcut

Take $a(n)=1_G(n)$ for a set satisfying $n\in G\iff Tn\in G$ on the positive integers. The extension at zero costs one term. [Petojević–Tamura, Corollaries 11.11(c) and 11.12](https://arxiv.org/pdf/2611.39424v1#page=38) give slow oscillation and fixed-shift coalescence. In detail, coalescing inputs have identical membership. [Proposition 12.29](https://arxiv.org/pdf/2611.39424v1#page=57) gives $p_{\lfloor tN\rfloor}-p_N=o(1)$ for every fixed $0<t\le1$. Subtract two prefixes to get property 2. Equivalently one can use the [two-dilation proof](dilations.md), which gets both properties from the adjacent case alone. Approximate a fixed interval in $L^1[0,1]$ by trigonometric polynomials there.

For fixed $A,D>0$, the sequence $a(A+Dn)$ also has both properties. Shift costs are bounded by a full shift cost with shift $Dh$ up to $A+DN$. For any interval of indices, compare its sum to $1/D$ times the sum on the union of the corresponding physical blocks of length $D$. The total difference is bounded by the fixed shift costs for $h<D$. Use property 2 on those physical blocks together, with an $O_{A,D}(1)$ endpoint error. Its overall mean equals $p_{DN}+o(1)$.

For the indicator of reaching 1, put $p$ equal to the current mean on that progression and $s$ a fixed binary predictor of mean $q$. Formula (1) gives error fraction

$$
 p(1-q)+(1-p)q+o(1)\ \ge\ \min(p,1-p)+o(1).
$$

If there is a failure then both labels have positive lower density there by [ProgressionDensity](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1), applied once to the basin and once to the bad set. Thus even a subsequence of vanishing prediction error would resolve Collatz. For a selector of positive relative size it suffices to prove near-total success **inside** the selector along a subsequence, with unrestricted behavior outside.

## What a finite calculation can and cannot check

The argument fixes the selector before taking limits. A different lookup automaton for each input length could encode every bit. The positive relative size assumption in the selector application is also essential to the inference from (1). For example powers of two are regular and all reach 1, but an $o(N)$ error can swallow their entire count. The [finite replay](../../checks/sampling.py) tests that loss of scale and the need to retain the cyclic subclasses.
