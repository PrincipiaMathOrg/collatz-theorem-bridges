# Almost stationary after averaging over one scale interval

[Problem and closure tests](../../cards/entropy.md) · [Applications](endpoint-tests.md)

**Paper deduction.** This argument uses the adjacent balanced coalescence bound. It is uniform over the observation time, with no hypothesis on the existence or distribution of cycles. Its aim is to turn a small support or low entropy estimate into a contradiction at a hypothetical unbounded orbit.

Let $\mu_t(R)$ be the distribution of $T^t n$ for $n$ uniform on $1,\ldots,\lfloor R\rfloor$. Write $\mu=\mu_t(N)$ and use total variation distance $\|\mu-\nu\|_{\rm TV}=\sup_A|\mu(A)-\nu(A)|$. The observation time $t$ is any nonnegative integer, the same for all starts. Set $\delta=(\log N)^{-1/2}$.

## Main inequalities

For $t\ge\tfrac12\log_2N$, if $S$ is any set of positive integers satisfying $S\cap T^{-i}S=\varnothing$ for $1\le i\le K$, then

$$
 \mu(S)\ \le\ \frac{3}{K+1}+O(\delta) . \tag{1}
$$

There is **no factor $K$** in the error. For a nonperiodic point the bound is $O(\delta)$, including a point that becomes periodic later. A point of least period $l$ has mass $O(1/l+\delta)$. Moreover for any **fixed** cycle $C$ of length $l$,

$$
 \mu(\{y\})=\mu(C)/l+o(1)\qquad(y\in C). \tag{2}
$$

Each assertion is uniform over its specified time range. The singleton bounds and (2) hold even for smaller times. Constants in the last $o(1)$ can depend on the cycle length. The two assertions play different roles. The first eliminates mass on individual long-period points. The second gives sharp constants on the remaining cycles.

## 1. Couple nearby starts

Suppose first $t\ge \tfrac12\log_2 N$. By [Petojević–Tamura, Proposition 12.13](https://arxiv.org/pdf/2611.39424v1#page=49) or [Leen, Theorem 2.11](https://doi.org/10.5281/zenodo.23268751),

$$
 \#\{1\le a\le 10N: T^t a\ne T^t(a+1)\}\ll N\delta .
$$

Use $s=\lfloor\tfrac12\log_2N\rfloor$ parity bits. Balanced merger by $s$ is constant on residue classes modulo $2^s$, since a shift of the inputs by $2^s$ adds identical amounts to merged endpoints with identical odd counts. The unmerged fraction is $O(1/\sqrt s)$ and the unfinished period costs $O(2^s)$. Mergers persist.

For $R$ between $N/3$ and $3N$, within the ranges used below, this gives

$$
 \|\mu_{t+1}(2R)-\mu_t(R)\|_{\rm TV}\ll\delta,\qquad
 \|\mu_t(3R)-\mu_t(R)\|_{\rm TV}\ll\delta. \tag{3}
$$

Indeed choose $a$ uniform up to $\lfloor R\rfloor$. By halving, $T^{t+1}(2a)=T^t a$. The odd partner $2a-1$ gives the same endpoint except on an $O(\delta)$ fraction, and $T(2a-1)=3a-1$. Thus $T^t(3a-1)$ also has law within $O(\delta)$ of $\mu_t(R)$. Replace $3a-1$ by a uniformly chosen member of $3a-2,3a-1,3a$ using the adjacent bound again. At the upper endpoints there are at most two missing integers, costing $O(1/N)$. These are couplings of the **entire output distributions**, so the errors hold for every event simultaneously.

## 2. Average the rotating measures

For $1\le\lambda<3$ let $R_*(\lambda)$ equal $2\lambda$ below $3/2$ and $2\lambda/3$ otherwise. By (3),

$$
 \|\mu_{t+1}(R_*(\lambda)N)-\mu_t(\lambda N)\|_{\rm TV}\ll\delta .
$$

The downward case uses the factor-three comparison at time $t+1$. The map is rotation by $\log_3 2$ in the coordinate $\log_3\lambda$. It preserves $d\lambda/(\lambda\log3)$. Define

$$
 \nu=\int_1^3\mu_t(\lambda N)\frac{d\lambda}{\lambda\log3}.
$$

Since $T_*\mu_t(R)=\mu_{t+1}(R)$, integration gives $\|T_*\nu-\nu\|_{\rm TV}\ll\delta$. For **any** event $A$, every sample with scale $\lambda N$ contains the full original sample, so $\nu(A)\ge\mu(A)/3$.

The sets $S_i=T^{-i}S$ for $0\le i\le K$ are pairwise disjoint. The sum of the negative parts of the signed masses $(T_*\nu-\nu)(S_i)$ over $i<K$ is at most $\|T_*\nu-\nu\|_{\rm TV}$, by taking the union of the sets with negative mass. But these differences are $\nu(S_{i+1})-\nu(S_i)$. Telescoping gives $\nu(S_i)\ge\nu(S)-O(\delta)$ for **every** $i$. Summing over the disjoint sets proves (1).

For small $t<\tfrac12\log_2 N$ a singleton has mass at most $2^t/N\le N^{-1/2}$ by the two inverse branches. The general set bound cannot extend to all smaller times. At time zero the odd multiples of three have positive density and can never be revisited after one step.

## 3. A bound for sets visited a few times

More generally, take $g\ge0$ with $\sum_{i=0}^{H-1}g(T^i x)\le J$ for every $x$. Put

$$
 V(x)=\sum_{i=0}^{H-1}(1-i/H)g(T^i x).
$$

Then $0\le V\le J$ and $V-V\circ T=g-H^{-1}\sum_{i=1}^H g\circ T^i$. Integrate against $\nu$. The last sum is bounded by $J$ by starting at $Tx$. Thus for the same time range as (1),

$$
 \mathbb E_\mu g \le 3J/H+O(J\delta). \tag{3a}
$$

If $J$ works for all $H$ take $H\to\infty$. This bound allows infinitely many possible endpoints. It controls the number or total weight visited on **one path**, independently of how many paths there are. Use the part of a test function supported on unbounded orbits when the trajectory estimate applies only there. Bounded orbits never enter that support.

## 4. Recover equal shares on a fixed cycle

For a fixed $j\ge1$, iterate the comparison in §2 starting at $\lambda=1$. Then $\mu_{t+j}(\lambda_j N)$ differs from $\mu_t(N)$ by $O(j\delta)$ in total variation, where $\lambda_j=3^{\{j\log_3 2\}}$. For any fixed period $l$ and $\eta>0$, choose $j\equiv1\bmod l$ with $1\le\lambda_j<1+\eta$. This is possible by the density of an irrational rotation, since $l\log_3 2$ is irrational. Removing the extra initial inputs costs at most $\eta+O(1/N)$. It follows that

$$
 \|T^j_*\mu-\mu\|_{\rm TV}\le\eta+O(j\delta+1/N).
$$

For $y\in C$, $T^j y=Ty$. Thus $\mu(\{Ty\})\ge\mu(\{y\})-\eta-O(j\delta+1/N)$, with any incoming mass from outside the cycle only helping. Go around the finite cycle, take $N\to\infty$ at fixed $j$, then $\eta\to0$. This gives (2). For small times the singleton estimate already implies (2).

## 5. Consequence for all fixed moments

For any fixed $p>1$, uniformly in the common time,

$$
 \sum_y\mu(\{y\})^p=\sum_{C\text{ cycle}} |C|^{1-p}\mu(C)^p+o(1). \tag{4}
$$

There are finitely many cycles of period at most any fixed $L$. A parity word of length $l$ has an affine slope $3^k/2^l\ne1$, hence at most one fixed point. Apply (2) on these cycles. Every remaining individual atom is $O(1/L+\delta)$, so their total $p$-moment is $O_p((1/L+\delta)^{p-1})$. The long-cycle part on the right is at most $L^{1-p}$. Send $N$ to infinity first, then $L$ to infinity.

Formula (4) uses **mass already on the cycle at time $t$**. Replacing it by eventual basin mass requires a separate time-to-arrival argument. The [application](endpoint-tests.md) explains this distinction at the central clock.
