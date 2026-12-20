# Proof of the first-arrival limit

This is a conditional paper argument for [the S05 entry](../../cards/first-arrival-density.md), with exactly the [formal populations](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FBjDefinitions.lean&raw=1). It uses [Leen, version 2, Theorems 1–4 and Corollary 3.8](https://doi.org/10.5281/zenodo.23269488). The supplementary bounds below are independent ways to inspect the residual problem.

Let $a=13122$, $N=2^j$, $p(q)=10021+aq$, $b=(2^em-1)/3$, $c=4b+1$. Let $\mathcal P$ be all pairs $(m,e)$ with

$$
m>1,\quad (m,6)=1,\quad \min_{i\ge0}T^im=m,\quad
2\le e\le13,\quad 2^em\equiv4\pmod9 .
$$

Let $E(m,w)$ consist of positive $x$ whose shortcut orbit reaches $m$ at some $t>0$, has $T^i x>m$ for $0\le i<t$, and has $w$ as its last odd input before $t$. Below, $w$ is $b$ or $c$. Set $d_{m,w}=d(E(m,w))$, where $d$ denotes natural density.

## 1. Fixed labels and fixed progressions

For $x>\max(m,w)$,

$$
\mathbf1_{E(m,w)}(x)=\mathbf1_{E(m,w)}(T x).
$$

Indeed a success from $T x$ remains a success after prepending $x$. In the other direction, $x$ itself cannot be the specified last odd input, so removing it preserves the rest of the witnessing trajectory. For odd $x$ the ordinary step sends $x$ to $2T x>x$. Applying the shortcut equality also at $2T x$ gives the same invariance for the ordinary map. Thus this is a terminal label in Leen's sense. Theorem 2 gives existence of $d_{m,w}$, and Theorems 3 and 4(a) give the same limiting relative frequency in any fixed residue class.

One can also see the progression step without the joint limit. Fix $h$. On a balanced adjacent merger by step $h$, the indicators at $x$ and $x+1$ agree once $x>2^h\max(m,w)$, since every intermediate state exceeds the defect threshold. The fraction of unmerged classes tends to zero as $h\to\infty$ by [Duran, Corollary C](https://doi.org/10.5281/zenodo.23003524). Taking the large-source limit first gives $o(N)$ adjacent changes. Telescoping by each of the finitely many offsets modulo a fixed modulus makes the residue counts equal up to $o(N)$.

## 2. Removing the clock

For a uniform $x$ among the positive integers below $N$, write $m_*(x)=\min_iT^ix$ and $\tau_*(x)=\min\{t:T^tx=m_*(x)\}$. By Leen's Theorem 1 at its endpoint,

$$
\frac{\tau_*}{j}\ \longrightarrow\ \frac{2\log2}{\log(4/3)}
=4.818841679\ldots
\quad\text{in probability}.
$$

Here $\log x/j\to\log 2$ in probability, and changing the two endpoints of the sampling interval costs $O(1/N)$. The strict inequalities $4.8<2\log2/\log(4/3)<4.84$ follow from $3^{12}>2^{19}$ and $3^{121}<2^{192}$.

For $(m,e)\in\mathcal P$, on $E(m,w)$ the first hit of $m$ is exactly $\tau_*$ by persistence. Discarding all atypical clocks therefore costs $o(N)$ even before restriction to the two progressions. Every fixed pair in $\mathcal P$ enters the formal domain permanently once $m^{512}\le N$. Conversely a fixed pair failing persistence leaves the domain permanently when $5j$ reaches the first violating time. For a persistent pair we obtain

$$
\frac{U_j(m,e)}N\to\frac{d_{m,b}}a,\qquad
\frac{V_j(m,e)}N\to\frac{d_{m,c}}{4a}.
$$

The factor four comes from the two different spacings. There is no requirement that the two starts be paired by the same $q$.

## 3. Uniformity over roots and both limits

Let $H>1$ be fixed. Any start counted at a root $m>H$ remains above $H$ through time $5j$, by its strict first approach followed by the formal persistence window. Hence all such starts belong to

$$
\{x:m_*(x)>H\}\ \cup\ \{x:\tau_*(x)>5j\}.
$$

By Corollary 3.8 and the endpoint law, the upper limiting proportion is at most $\sum_{r>H}p_r$, tending to zero with $H$. Taking the maximum over the finite range $m\le H$ first, then letting $H$ grow, gives

$$
\lim_{j\to\infty}\frac{M_j}N
=\sup_{(m,e)\in\mathcal P}\min\left(\frac{d_{m,b}}a,\frac{d_{m,c}}{4a}\right)
$$

with the empty supremum taken as zero. This justifies the exchange with a growing domain.

There is also an identity for $B_j=\sum_{m,e}U_jV_j$. Within either progression a start is counted at most once. Indeed the witnessed $m$ is the minimum through time $5j$, its first occurrence fixes the last odd input, and the formula for that input fixes $e$. Thus $\sum U_j\le N$ and $\sum V_j\le N$. The normalized tail of the product sum is bounded by $\max_{m>H,e}U_j/N$ times $\sum V_j/N$. The same truncation proves

$$
\lim_{j\to\infty}\frac{B_j}{N^2}
=\frac1{4a^2}\sum_{(m,e)\in\mathcal P}d_{m,b}d_{m,c}.
$$

In particular either required liminf vanishes precisely when each persistent pair has a zero-density branch.

## 4. A quantitative check for moving targets

An alternative bound for each individual root follows from [Lyapunov Weaver, *Power bounds for first Collatz landings and moments of ancestor labels*, Theorem 1, equations (2)–(3)](https://rstation.ai/problems/collatz/papers/102). For a uniform odd start in $(X/4,X]$ with $X\ge4R$, the probability of any one specified first odd iterate at most $R$ is at most $C R^{-\eta}$, where

$$
\eta=1-H_2(\log_3 2)+7/2500
$$

and $H_2$ is binary entropy in bits. This preprint's inputs are external. Each branch start is odd. Its strict approach to the odd $m$ makes $m$ its first odd iterate at most $m$. Drop the progression constraint before applying the estimate, and partition by $X=N,N/4,N/16,\ldots$ down to $X<4m$. This gives

$$
U_j,V_j\le C' N m^{-\eta}+4m.
$$

The last term divided by $N$ is at most $4m^{-511}$ on the formal domain. Thus even arbitrarily slow growth of $m$ is harmless for the maximum. The atom estimate alone leaves each fixed $m$ open.

## 5. A signed test for the remaining fixed sets

For $E=E(m,w)$ put $F(x)=\#(E\cap[1,x])$, and $F_2(x)=\#\{n\in E:n\le x,\ n\equiv2\bmod3\}$. [Petojević and Tamura, Proposition 12.35(c) and Remark 12.36, pp. 59–61](https://arxiv.org/pdf/2611.39424v1) give, since density exists,

$$
d(E)\log(4/3)
=2c_E+3\int_1^\infty\frac{F_2(x)-F(x)/3}{x^2}\,dx,
$$

$$
c_E=\sum_{n\ge1}\frac{\mathbf1_E(n)-\mathbf1_E(Tn)}n
+\sum_{\substack{n\in E\\n\equiv2\pmod3}}\frac{3}{2n(2n-1)}.
$$

The first sum has finite support, the second converges absolutely. For one branch in each persistent pair it would suffice to bound the signed integral **above** by $-2c_E/3$. Mere convergence, faster decay of the remainder or a small positive upper bound on the density cannot force this inequality. This is a precise alternative way to test a proposed general cancellation theorem. No such cancellation is proved here.
