# How much can a sample of rows distinguish?

[Direction tables](runs.md) · [BSD packing source and limits](../sources/bsd-budget.md) · [Finite controls](../../checks/sampled_comparisons.py)

**Paper reduction for S08.** In the [companion paper’s finite packing theorem](../sources/bsd-budget.md#3-which-parts-of-the-companion-paper-survive), one has to bound a joint exponential moment over the entire menu of endpoints. Ordinary binary columns admit a more elementary sampling test. It uses independent **row draws**. It assumes no independence between two columns on the same row, or between consecutive bits on a trajectory.

## 1. Distinct columns on the sampled rows

Use one representative of each of the $D\ge2$ distinct normalizations at a fixed binary depth. On the octave $I_i=[2^i,2^{i+1})$, take $r$ independent uniform rows, with replacement. Let $V$ be the number of distinct $r$-bit strings seen among the $D$ columns of true basin labels. Write $p_{ab}$ for the fraction of all rows of $I_i$ where columns $a,b$ differ. Then

$$
 (1-\min_{a<b}p_{ab})^r\le \mathbb E(D-V)
 \le\sum_{a<b}(1-p_{ab})^r
 \le {D\choose2}\exp(-r\min_{a<b}p_{ab}). \tag{1}
$$

One equal pair saves at least one distinct string. A class of $s$ equal strings saves $s-1\le {s\choose2}$. These facts prove both bounds. They do not fix the winning pair in advance.

**Sufficient upper bound.** For some fixed $\epsilon>0$, show $\mathbb E V\le D-\epsilon$ with $r=\lceil i^B\rceil$ on at least one octave in each sufficiently late block of $L$ consecutive indices, for fixed $L$ and sufficiently large fixed $B$. The upper bound on $\mathbb E V$ would yield $\min_{a<b}p_{ab}\le \log({D\choose2}/\epsilon)/r$. The [adaptive comparison result](adaptive-pairs.md) then proves both official steps. Take $B$ strictly above the exponent needed there. The same test with an inverse polynomial saving in $i$ costs one additional logarithmic factor.

Here is an exact version of the exponential test. Write the true signs as $g_a(n)\in\{-1,1\}$. Given the rows $n_1,\ldots,n_r$, choose independent uniform signs $s_j$. Then

$$
 \mathbb E_s\max_a\prod_{j=1}^r(1+s_jg_a(n_j))=V.
$$

The maximum is $2^r$ on precisely $V$ of the $2^r$ sign vectors and zero elsewhere. Each column alone has expectation one, so summing gives only $D$. The problem is to save something in the **maximum**. This equality is a finite replacement for the moment question. No external flag hypothesis has been assumed.

## 2. A rare successful sample can suffice

Fix the menu, length fraction $\delta$, period $m$, block length $L$ and exponent $C$ from [the direction-table criterion](runs.md#1-the-estimate-to-prove). Fix a constant $K\ge1$. A candidate consists of one menu pair, an interval of at least $\delta 2^i$ rows in $I_i$, at most $\lceil K i^C\rceil$ consecutive pieces in it and one table of $m$ directions per piece. Let $H_i$ be the number of permitted candidates.

Draw $r=\lceil i^{B+C+1}\rceil$ independent uniform rows of $I_i$ with replacement. Call a sample successful if **some** candidate, chosen after seeing it, has no comparison violation among sampled rows in its interval. The interval may also be chosen after sampling. It would suffice to prove

$$
 \Pr(\text{success})\ge \exp(-K' i^{C+1}) \tag{2}
$$

for some fixed $K'>0$ and at least one index in each sufficiently late block. Here $B$ is any fixed exponent large enough for the direction-table criterion. A sample may succeed on different pairs at different draws of the entire experiment. One candidate must serve the whole sample in any single success.

**Proof.** Each endpoint costs at most $\log(2^i+1)$ in the log count. Each table costs $m\log 2$. Thus $\log H_i=O(i^{C+1})$ since the menu is fixed. For a candidate with $v$ violating rows in the interval, the chance of seeing none is $(1-v/2^i)^r$. Let $v_*$ be the minimum over candidates. A union bound gives

$$
 \Pr(\text{success})\le H_i\exp(-r v_*/2^i).
$$

Combining with (2) yields $v_*=O(2^i i^{-B})$, exactly the required scale. Conversely if $v_*/2^i\le c i^{-B}$ for some $B>0$, one candidate succeeds with probability at least $\exp(-2c r i^{-B})$ eventually. This explains why the very small probability in (2) is meaningful. A direct count is preferable to waiting for such a rare event in simulation.

## 3. Controls and limits

* **Reusing a row.** If a pair differs on half the rows, testing one random row $r$ times misses all disagreements with probability $1/2$. Independent draws miss them with probability $2^{-r}$. No orbit property can replace the specified sampling law in (1).
* **Fitting each draw separately.** Choosing the direction after seeing each individual row makes every row pass. The bound on $H_i$ is essential. An unrestricted list of predictions made only for sampled inputs would evade it.
* **Real labels.** These are assertions about the actual eventual labels. An unobserved end to a finite trajectory is not evidence of a 0. A sound finite proof of equality or implication for the sampled pairs could instead supply a lower bound on the success event. The [control script](../../checks/sampled_comparisons.py) verifies the identities on explicit binary input tables. The required saving or success bound for Collatz is still open.
