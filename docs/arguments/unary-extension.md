# A path reduction through the cutoff $w=4m+1$

[One-premise card](../../cards/one-premise.md) · [Five-price path test](sparse-joins.md) · [Exact arithmetic checks](../../checks/unary_extension.py)

**Paper result.** On the one-price route every allowed join at $r<4m+1$ can be replaced by a single arrow. Some arrows are ordinary walks at any price. Thus for $w\le 4m+1$, `Win` is equivalent to finding **one path** from an original source to an original goal, using the original walks and the arrows below. The existence of this path at all required sites remains open.

## Statement at a fixed price

Write $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Put $J(r)=6r+1$. Work in any predicate $P$ that contains $0<n<m$ with $m>1$, satisfies $P(n)\iff P(Tn)$ and has the rules

$$
P(r)\land P(3r)\ \Longrightarrow\ P(J(r))
$$

for licensed odd positive $r$. Use one fixed tuple of parameters throughout, including in all auxiliary rules.

* For [`Derive` and `Win`, lines 23–44](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedCrossing.lean&raw=1), the license is $r<w$. The sources are `Input` and $w,3w$. The goals are `Output` or $J(w)$.
* For [`Prove.join` and `Earlier`, lines 30–41](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedPanel.lean&raw=1), the license is $r<w$ or $m\le r$ and $(r<u\ \lor\ (\mathrm{Off}(u,r)\land r<c))$. Keep the original five-price sources, goals and walks.

At a licensed odd $r$ replace its rule by

| Class | Arrow |
|---|---|
| $r\equiv7\bmod8$ | $r\to J(r)$ |
| $r>1$, $r\equiv1\bmod16$, and $\nu_2(r-1)$ odd | $r\to J(r)$ |
| All other odd $r$ | $3r\to J(r)$ |

For **either price system** this works whenever $r<4m+1$, with no auxiliary license. Here $\nu_2$ denotes the exponent of 2. Outside this range one may use the individual tests below. Keep unchanged every rule without a certificate.

## Walks that already settle the rule

Write $3r+1=2^e h$ for odd $h$ and $v=3^{e-1}h$. If $v\equiv1\bmod4$, the arrow from $3r$ is a walk, with no size bound. Indeed

$$
 T^{e-1}(3r)=2v-1,\qquad T^{e-1}J(r)=4v-1.
$$

Each odd step takes $2^k h-1$ to $3\cdot2^{k-1}h-1$. Now $2v-1\equiv1\bmod8$. Apply [`PowerPairedStrict.together`, lines 54–62](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedStrict.lean&raw=1) at $q=2v-1$. Explicitly $T^3(8d+1)=9d+2=T^4(16d+3)$.

This includes **every** $r\equiv3\bmod8$ by taking $e=1$, and every $r\equiv9\bmod16$ by taking $e=2$. Some $r\equiv5\bmod8$ also qualify. The test never selects $r\equiv7\bmod8$, since then $e=1$ and $h\equiv3\bmod4$. Failure of the test leaves open other walks.

## Remaining cases

**Seven modulo eight.** Put $q=(r-1)/2$ and $s=(r-3)/4$. Then $q$ is odd and $q-1=2s$. If $s<m$, the initial interval supplies $P(q-1)$. [`PowerPairedStrict.fork`, lines 47–52](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedStrict.lean&raw=1) gives $P(q)$ from this and $P(2q+1)=P(r)$. By [`PowerTriplingBand.seven`, lines 91–94](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerTriplingBand.lean&raw=1), $P(3r)\iff P((3r-1)/4)\iff P(q)$ since $Tq=(3r-1)/4$. Apply the licensed rule at $r$.

**Five modulo eight.** Write $r=4s+1$ with $s$ odd. Then $T^3r=(3s+1)/2=Ts$. If $s<m$, the initial interval supplies $P(r)$. Apply the rule at $r$ with the assumption $P(3r)$.

**One modulo sixteen.** For $r=1$ use $P(1)$. Otherwise write $r=16a+1$ with $a>0$. The identities $T^4r=9a+1$ and $T^4(3r)=27a+2=T(18a+1)$ give simultaneous labels. While $4\mid b$, starting at $b=a$, replace $b$ by $b'=3b/4$. This preserves both labels because

$$
 T^2(9b+1)=9b'+1,\qquad T^2(18b+1)=18b'+1.
$$

Each replacement decreases a positive integer. At the end $P(r)\iff P(9b+1)$ and $P(3r)\iff P(18b+1)$.

* If $b$ is odd, put $s=3b$. Then $T(9b+1)=Ts$. For $s<m$ this supplies $P(r)$ outright.
* If $b\equiv2\bmod4$, put $s=3b/2$, which is odd. We have $9b+1=J(s)$ and $18b+1=12s+1$. Since $T^3(12s+1)=(9s+1)/2=T(3s)$, the two labels are $P(r)\iff P(J(s))$ and $P(3r)\iff P(3s)$. Apply [`PowerSixTriple.triple`, lines 70–76](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerSixTriple.lean&raw=1) to $3s$. Either $P(3s)\iff P(J(s))$ or $P(3s)\iff P(\lfloor3s/2\rfloor)$. In the first case $P(r)$ supplies $P(3r)$ without any size bound. In the second case $\lfloor3s/2\rfloor<m$ suffices to supply $P(3r)$ outright. Neither case uses a join at $s$.

The loop subtracts two from $\nu_2(b)$ at each pass, so its final $b$ is even precisely when $\nu_2(r-1)$ is odd. Apply the rule at $r$ using $P(r)$ as the sole assumption when $b$ is even, and $P(3r)$ when $b$ is odd.

## Bounds and the five-price guard

For $r<4m+1$ both the seven and five cases have $0<s<m$. In the one modulo sixteen case $b\le a<m/4$. Thus $s<3m/4$ if $b$ is odd. If $b$ is even, $s<3m/8$ and $0<\lfloor3s/2\rfloor<9m/16<m$. At five prices the **only** guard for the displayed orientation is the original license at $r$.

**Optional opposite arrow.** When $b$ is even one may also keep $3r\to J(r)$ if the direct walk test succeeds at $s$ or if $s$ is licensed. Indeed $P(3r)$ supplies $P(3s)$, and either the walk or the rule at $s$ with the free $P(s)$ supplies $P(J(s))=P(r)$ in the sense of equivalent labels. In the one-price setting $s<r<w$. At five prices, because $s<m$, `Earlier` at $s$ is **exactly** $s<w$. This holds automatically if $8w\ge3m$ or if $r<w$. When the auxiliary license is unavailable, keep just the displayed orientation unless another proof is known.

Both original and modified systems have precisely the same closed predicates. Each old rule follows from its replacement, and the proofs above establish each replacement in any predicate closed under the original rules. Thus the least closures coincide even after adding arbitrary extra assumptions. For $w\le4m+1$ the one-price system has only single-premise edges left. A derivation in this system is exactly a path. For the [five-price adversarial path test](sparse-joins.md), one can fix the indicated arrows on certified rows and restrict exceptional choices to the rest. Any path using the other orientation must be checked again.

## Boundary examples

* The earlier illustration $m=48k+15$, $r=128k+27$, $w=r+2$ has $r\equiv3\bmod8$. The intermediate payment with $3s>m$ in the older descent can be skipped entirely. At $m=15,r=41$ the earlier free-input argument reaches equality, but $41\equiv9\bmod16$, so this too is an ordinary walk.
* At $m=111,r=417,w=419$, the one modulo sixteen branch gives $b=26,s=39$, with $3s=117>m$. Here $P(117)\iff P(58)$ by the left fork, so $P(r)$ suffices. The optional rule at $39$ gives the other arrow too. At five prices, setting $w=39$ disallows that auxiliary join while preserving the proof from $P(r)$ whenever $r$ itself is licensed.
* At $m=15,r=61=4m+1$ the five modulo eight calculation gives $s=m$. The direct walk test fails too. The [repeated lift](path-edges.md#3-a-repeated-lift-for-five-modulo-eight) resolves this row in the one-price system, even though the short test fails.

These examples concern local rules only. They need not be retained sites. The [formal consumer `PowerPairedUnit.joint_iff`, lines 23–36 and 67–71](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedSplit.lean&raw=1) still requires its original full hypotheses, the remaining paths for `Later`, and the separate `Front` and `Flat` obligations. No new Lean theorem or proof of either official open step is claimed.
