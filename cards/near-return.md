# How close to a return is enough for boundedness?

**Goal** · [`NoDivergentOrbit`](../docs/targets.md), the boundedness part of the objective behind S66. This bypasses the demand for a drop by every contraction deadline. It gives no such deadline and allows other cycles.<br>
**Status** · Paper implication. Two actual counting theorems give the number of possible starts. **The needed bound on their average return gap remains open.**

## A sufficient estimate

Use the continuing shortcut $T$. Take $h\ge21$, $L=2^h$. For odd $L\le n<2L$ let $P_q$ be the number of odd inputs before step $q$. Take the **first** $q$ such that

* no iterate through $q$ lies below $n$,
* $T^q n$ is odd, and
* $13P_q-7q\ge30h$.

Let $C_h$ consist of the starts with this first contact satisfying $5h+5\le q$ and $583q\le14550h+2425$. Each start is counted once. For each $n\in C_h$ choose any finite integer $D_n\ge1$, possibly beyond the contact. Define its excess

$$
 d(n)=\left(\min_{1\le t\le D_n}T^t n-n\right)_+,\qquad x_+=\max(x,0).
$$

A return below or equal to $n$ contributes zero. Time zero is excluded. For arbitrarily large $h$, prove

$$
 \boxed{\displaystyle
 \frac{\sum_{n\in C_h}d(n)}{\max(1,\# C_h)}=O(L^{1/20}).}
 \tag{R}
$$

The constant must be uniform along the chosen heights. This even allows a positive mean excess growing with the size of the starts. A shared finite horizon at each height works as well, by extending to the largest chosen date.

## Why this would suffice

An escaping orbit must leave the region below **each** integer threshold $R\in(3L/2,2L]$ for the last time. The last point $n<R$ belongs to $C_h$. Its future always stays at least $R$, so it can account for at most $d(n)$ thresholds. Thus $\sum_{C_h}d(n)\ge L/2$. The first $h$ bits give $\#C_h=o(L^{19/20})$. This contradicts (R).

With [Chuhadar's three-block ballot theorem](https://github.com/BuraChuhadar/collatz-natural-density/blob/fd0ff340b54d5cddfce79ce3ed072b11d92e288f/CollatzMoonshot/BallotMartingaleFutureMinima.lean#L2406-L2418) the mean in (R) need only be $o(L^{1-\eta}(\log L)^{3/2})$, where $\eta=H_2(\log_3 2)\approx0.94995553$ and $H_2$ is binary entropy. The [proof](../docs/arguments/last-exit.md) also permits **four completely uncontrolled starts** across three consecutive bands. It explains the distinction between finite contacts and true minima. The [checks](../checks/last_exit.py) verify the elementary exponent with integers.

## What transferred

[Novgorodtsev, *Source rigidity and first contact in Collatz dynamics*, §§1–3 and 8](https://doi.org/10.5281/zenodo.25430695) identifies the source from its first $h$ parity bits. His `Contact.focused` requires strict descent **after** each retained contact for convergence. His alternative weighted bound would preclude those contacts entirely. Here we keep the finite contact window and measure the total length of the intervals of thresholds that the surviving starts could cover.

[Chuhadar, Theorem 1.2](https://doi.org/10.5281/zenodo.24915806) bounds the count of *permanent* future minima in every interval. We use the [earlier finite count inside its proof](../docs/arguments/last-exit.md#3-using-the-stronger-ballot-bound) for (R). The [project's orbit-weight theorem](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FSummableOrbitWeights.lean&raw=1) independently gives the pointwise version on a single orbit.

**First test.** For a proposed horizon, bound the total number of pairs $(n,R)$ with $n\in C_h$ and $n<R\le\min_{1\le t\le D_n}T^t n$. Even one band with fewer than $L/2$ such pairs rules out escape from below $3L/2$ there. The universal step needs arbitrarily large successful bands. Counting contacts alone does not control how many thresholds each one covers.
