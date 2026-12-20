# Long cycles near the critical multiplier

**What the denominator test buys.** A candidate positive cycle must have multiplier $\Gamma=3^k/2^A<1$. Very small multipliers already fail known tests. Here the [rotated cut estimate](rotated-cuts.md) excludes an infinite family with $8/9<\Gamma<1$, an unbounded number of pieces and arbitrarily many independent choices. At large sizes the family passes the numerical packing, gap and multiplier tests below. The actual positive rational phases can all exceed a million.

**Status.** Paper deduction using the explicit logarithm estimate cited below. The family illustrates the method's reach. Coverage by other methods is possible. No Lean formalization or assertion of priority.

## A more general test for repeated pieces

Let $W$ be a primitive cyclic binary word in the [shortcut convention](fixed-r-proof.md#the-statement), written in concatenation order as

$$
W=\prod_{i=1}^n (110)^{a_i}(100)^{b_i},\qquad a_i,b_i\ge1.
$$

Let $A$ count bits, $k$ count ones, $l=\min_i\{a_i,b_i\}$ and $q$ be the reduced denominator at any cut. Suppose $\Gamma<1$. The two three-bit forward maps are $x\mapsto(9x+5)/8$ and $x\mapsto(3x+1)/8$. Their fixed points are $-5,1/5$ respectively and powers preserve them. Taking the $2n$ long pieces separately with empty connectors gives $H=5$, $T=52n/5$ and $L=3l$ in the rotated cut estimate. Hence

$$
q\ \ge\ \frac{(1-\Gamma)2^{3l}}{52n}.
\tag{1}
$$

This works for arbitrary lengths, without requiring the multipliers of the pairs to be similar. The exact goal is $q>1$. Uniformly small $1-\Gamma$ can weaken (1). When $k<A<2k$, [Lagarias, Lemma 2.2, pp. 10–11](https://arxiv.org/pdf/math/0512006v4#page=10) supplies $1-\Gamma\ge 1/(1+1200 A^{14})$. Indeed $\Delta=-\log\Gamma\ge(\log 3)/(1200 A^{13.3})$ and $1-e^{-\Delta}\ge\Delta/(1+\Delta)$.

## A family that meets the numerical filters

Take $n\ge3$ and put

$$
h=\frac{\log(8/3)}{\log(9/8)},\qquad
J=\lfloor n^2h\rfloor,\qquad
j_i=\lfloor inh\rfloor-\lfloor(i-1)nh\rfloor
\quad(1\le i\le n).
$$

Here $8<h<9$ by integer comparison, and $h$ is irrational by unique factorization. Set all $b_i=n$. Construct $a_i$ from the $j_i$ as follows.

* Add $(-3,3)$ to the first two entries.
* On each following disjoint pair independently add $(1,-1)$ or $(-1,1)$. Leave the final unpaired entry unchanged.

Each $j_i$ is $\lfloor nh\rfloor$ or $\lfloor nh\rfloor+1$. Thus $a_1$ is the unique smallest exponent, and even $a_1>n$. The runs of ones have length two in the first type of piece and one in the second. Their transitions identify the piece boundaries. A cyclic period must preserve the unique shortest piece of the first type, so the word is primitive. This gives $2^{\lfloor n/2\rfloor-1}$ distinct words even up to rotation.

The perturbations preserve the total $J$. Consequently

$$
\begin{aligned}
k&=2J+n^2,\qquad A=3(J+n^2),\qquad k<A<2k,\\
17n^2&\le k<19n^2,\qquad A<30n^2,\\
\Gamma&=(9/8)^J(3/8)^{n^2}\in(8/9,1).
\end{aligned}
$$

Since $l=n$, (1) yields

$$
q\ge\frac{2^{3n}}{52n(1+1200(30n^2)^{14})}
>n>\frac{\sqrt{k}}{10}\qquad(n\ge200).
$$

For the strict middle inequality check $2^{600}>52\cdot200^2(1+1200(30\cdot200^2)^{14})$. Increasing $n$ by one multiplies the left side of the analogous comparison by 8 and the right by at most $(201/200)^{30}<2$.

## Comparison with the formal frontier

[`MillionCounterexample`, lines 441–489](https://github.com/PrincipiaMathOrg/collatz-low-clocks/blob/2d8cad26beeb2b62f22a27d91456a613001bb32a/Collatz/Community/Ledger/CycleFrontierMillion.lean#L441-L489) has necessary conditions for a positive integral counterexample. A gap is the number of bits from one odd input to the next. Here its list consists of $(1,2)$ repeated $a_i$ times and $3$ repeated $b_i$ times per pair of pieces.

For $n\ge200$ the following tests on the gap data alone pass.

* **Length, sum and density.** $k\ge680000$. The number of unit gaps is $J$, so $J/k\ge8/17>955/2301$ and $J>1231$. Since $1<2^A/3^k<9/8$, $A$ is the [first allowed sum](https://github.com/PrincipiaMathOrg/collatz-low-clocks/blob/2d8cad26beeb2b62f22a27d91456a613001bb32a/Collatz/Community/Ledger/CycleHeightGap.lean#L67) for this $k$.
* **Sum ratio.** The integer comparison $2048\cdot 2^{3647}>2049\cdot3^{2301}$ and $k\ge257\cdot2301$ give $(2^{3647}/3^{2301})^k>(1+257/2048)^{2301}>(9/8)^{2301}$. Thus $2301A<3647k$.
* **Packing and multiplier.** We have $(2^A/3^k)^6<(9/8)^6<1+2k/10^6$ and $2^A/3^k<9/8<1+k/(3\cdot10^6)\le(1+1/(3\cdot10^6))^k$.
* **Matching prefixes.** In the [inherited matching test](https://github.com/PrincipiaMathOrg/collatz-low-clocks/blob/2d8cad26beeb2b62f22a27d91456a613001bb32a/Collatz/Community/Ledger/CycleCounterexampleReduction.lean#L122-L130), $4^s<k$ implies $s<8n$ since $k<19n^2<4^{8n}$. Rotations at gap positions 0 and 2 agree for at least $2(a_1-1)\ge8n$ gaps. The full rotations differ by primitivity.

### Even the rational orbit stays high

Let $x_i$ be the rational value entering $(110)^{a_i}$ and set $u_i=x_i+5$. Let $\gamma_i=(9/8)^{a_i}(3/8)^n$. Composing the two affine powers gives the exact recurrence

$$
u_{i+1}=\gamma_i u_i+\tfrac{26}{5}(1-(3/8)^n).
$$

Every prefix product of $\gamma_i$ lies in $((8/9)^4,9/8]$. Its exponent in base $9/8$ is the negative fractional part of $inh$ plus a perturbation between $-3$ and $1$. Every product over a cyclic interval of at most $n$ pairs is a ratio of two prefix products, possibly times $\Gamma$. Hence it exceeds $(8/9)^6$. Unrolling once at any start gives

$$
u_i>\tfrac{26}{5}\cdot\tfrac78\cdot9n(8/9)^6>20n,
$$

since $1-\Gamma<1/9$ and $1-(3/8)^n>7/8$. The endpoints of the three-bit blocks increase through the first piece and decrease through the second. Within each three-bit block the minimum is at one endpoint since its odd steps precede its halvings. Every rational phase therefore exceeds $20n-5$, which exceeds $10^6$ for $n\ge50001$.

This phase comparison concerns the rational trajectory. The denominator inequality already rules out the integral field of `MillionCounterexample`. The argument does not exhibit a counterexample or certify the whole Lean structure. The general gap is still to exclude words without sufficiently long pieces of controlled fixed-point height, or to prove a different bound on them.

The [exact replay](../../checks/near_unit.py) checks the constants and independently reconstructs the bitwise trajectories of 45 small examples. The proof for unbounded $n$ uses the inequalities above.
