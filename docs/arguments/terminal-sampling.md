# Sampling terminal components after the first few steps

[The two missing upper bounds](../../cards/terminal-sampling.md) · [Physical pooled traces](pooled-collisions.md) · [Reading record](../sources/terminal.md)

**Status.** A paper deduction. Its new use here is the stability of the entire vector of component masses under sparse, changing choices. The fixed full-cap theorem is due to [Weaver](https://rstation.ai/r/collatz/posts/111).

## 1. Precise law

Use $T$ for the shortcut. Put two positive integers in the same **full class** if their forward orbits have a common value, allowing different clocks. This is an equivalence relation since two forward paths from the same point coincide. Write $g(n)$ for the least positive member of this class. Let $m(n)$ be the least value on the orbit **from** $n$, reached first at shortcut time $\tau(n)$. Usually these two notions of least value need to be kept separate. We only use $g(n)=g(m(n))$.

Label each connected component of the capped graph on $[1,B]$ by its least vertex and its type, either exit, trivial cycle or nontrivial cycle. A finite component has one terminal object since the terminal object is unchanged across each recorded edge. Distinct exits correspond to different components. Label each full class by its least vertex and its true type, using exit for unbounded trajectories. A bounded positive orbit eventually repeats. An unbounded one has no repeated state. Denote these labels by $G_B$ and $G$.

Choose any $k\ge0$ with $Y=\lfloor B/2^k\rfloor\to\infty$. In the lower shell $I=(Y/2,Y]$ take one residue $a\bmod Q$, $Q$ odd and $\log Q=o(\log Y)$. Here any residue works, including $Q=1$. The [physical pool](pooled-collisions.md) separately requires $3\mid Q$ and $3\nmid a$.

List the class in increasing order. Split into consecutive full blocks of $L$ members, dropping the last remainder. Require

$$
  L\sqrt{\frac{1+\log Q}{\log Y}}\longrightarrow0 .
$$

From each block choose one $n$ and use the lifted start $2^kn$. These are shell starts since $Y/2<n\le Y$ with integer $n$ implies $B/2<2^kn\le B$. Put $t=\lfloor(\log_2 Y)/3\rfloor$. Require the chosen $n$ to stay at most $B$ for its first $t$ steps, allowing omission of $o(1)$ of the blocks. This condition holds for **every** choice if $Y\le\sqrt B$ because $T^i n+1\le(3/2)^i(n+1)$. For general $B\ge Y$ and $L\to\infty$, §4 shows a qualifying choice exists in all but $o(1)$ of the blocks.

Let $\pi$ be the limiting law of $G(n)$ on $[1,Y]$. For **every** such sequence of choices the empirical probability law of $G_B(2^k n)$ converges in total variation to $\pi$. Total variation is the largest absolute difference on an arbitrary set of labels. In particular the largest observed fraction of any one exit component tends to the largest full unbounded class density, zero if none. The corresponding statement holds separately for nontrivial cycles.

## 2. Sampling labels that can change at every scale

Let $F_Y(n)=H_Y(T^t n)$ with $H_Y$ any function into a set of labels. All estimates are uniform in this function, including functions chosen with knowledge of the graph. Write

$$
 r_Y=\sqrt{\frac{1+\log Q}{\log Y}}+\frac{Q2^t}{Y}.
$$

The distribution of $F_Y$ on the chosen points differs from its distribution on all of $I$ in total variation by $O(Lr_Y)+o(1)$.

For $0<|c|\le Q$, compare $n$ in one class with $n+c$. A balanced merger by time $t$ gives $T^t n=T^t(n+c)$. By [Leen, *Exact rates in Collatz synchronization*, Lemma 2.2 and Theorem 2.11](https://doi.org/10.5281/zenodo.23268751), the failed fraction among complete binary periods of length $2^t$ is $O(\sqrt{(1+\log(1+|c|))/t})$. A balanced merger uses equal odd counts, so its occurrence is determined by the low $t$ bits. The odd spacing $Q$ visits all residues in each complete period. The incomplete period costs $O(Q2^t/Y)$. Shifting the endpoints by $c$ costs at most a constant number of class members. Pairing the common part of two shifted class lists gives a coupling with failure probability $O(r_Y)$, hence a total variation bound. Average over the other classes with their actual sizes to compare a single class with $I$.

Within that class, the same argument with $c=Q$ bounds the fraction of adjacent list entries with different labels by $O(r_Y)$. Each nonconstant full block contains a change, so their fraction is $O(Lr_Y)$. On a constant block every choice yields its correct empirical law. The final incomplete block and the allowed omitted fraction cost $o(1)$. This proves the claim because $Lr_Y=o(1)$. In particular no sum over the number of components is required. Compare the [weighted discrepancy argument](discrepancy.md) for invariant labels.

## 3. From the early endpoint to the true component

Use $H_Y(x)=G_B(x)$ if $x\le B$ and a special unused symbol otherwise. For a selected survivor, every lifted halving and every step through time $t$ stays under the cap. Therefore the starting component label equals $F_Y(n)$.

On the **full** lower shell, [Leen, *Brownian motion in Collatz orbits*, Corollary 3.8](https://doi.org/10.5281/zenodo.23269488) gives a tight limiting law of the minimum $m(n)$ with masses $p_r$. The law on $I$ is the same by subtraction of two prefixes. Consequently the true label law $\pi$ assigns each label the sum of $p_r$ over its corresponding minima. Tightness upgrades coordinatewise convergence to total variation by discarding a small tail. This argument does not assert that the first minimum on an escaping orbit is periodic.

In the same source, Corollary 1.2(d) gives tightness of

$$
 \frac{1}{\sqrt{\log n}}\max_{0\le i\le\tau(n)}
 \left(\log T^i n-\log n+\tfrac12 i\log(4/3)\right)
$$

for uniform starts up to $Y$, and hence for the shell, whose relative size stays positive. If $T^i n>B$ for $t\le i\le\tau(n)$, the displayed quantity is at least $t\log(4/3)/(2\sqrt{\log Y})\to\infty$. Thus all but $o(Y)$ starts avoid every such late excursion.

Fix $R$. For $m(n)\le R$ we have $\tau(n)>t$ for large $Y$, since the first $t$ steps stay above $Y/2^{t+1}$. Each $r\le R$ and $g(r)$ meet by finite paths. If their class has a cycle, also keep a finite path to it and the whole cycle. For all sufficiently large $B$ these finitely many paths are contained in $[1,B]$. A full unbounded class cannot contain any capped cycle. A capped component cannot contain a smaller vertex than the least member of its full class. It follows that $G_B(T^t n)=G(n)$ outside the late excursions and the minimum tail. Let $Y\to\infty$, then $R\to\infty$, and apply §2.

**Why every full class matters.** Each contains some odd $a$ prime to 3. Take an odd step and strip powers of two. By [`predecessor_progression_lower_density`, lines 555–585](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1) with modulus one, the ordinary predecessors of $a$ have positive lower density. They are shortcut predecessors too because an odd target cannot be skipped. Thus the limiting mass of each full class is positive. This proves both implications on the [card](../../cards/terminal-sampling.md).

## 4. A witness under the cap in almost every long block

Suppose $L\to\infty$. Fix a positive integer $D$. Within each long block, a fraction $2^{-D}+O(1/L)$ of the points are divisible by $2^D$ because $Q$ is odd. They start with $D$ halvings. Write $n=2^D x$, so $x\le Y/2^D$. The $x$ themselves run through one progression of odd spacing $Q$.

For $i\le t$, write $J_i$ for the number of odd steps of $x$ and $P_i=3^{J_i}/2^i$. The affine expansion gives $T^i x\le xP_i+(3/2)^i-1$. On a complete period of $2^t$ inputs the parity words are all equiprobable, by successively choosing the next low bit. Thus $P_i$ is a nonnegative mean-one martingale. The probability that its maximum reaches $2^{D-1}$ is at most $2^{1-D}$, by stopping at that height or at $t$. Outside this event all the required states are at most $Y/2+(3/2)^t\le B$ for large $Y$. The incomplete period costs $o(1)$ for each fixed $D$.

Every block with no survivor must lose all its divisible members. Its proportion among the full blocks is consequently at most $2^{1-D}+o(1)$ for fixed $D$. Let $D\to\infty$. The statement guarantees early survival only. The open problem is controlling how the surviving paths end.
