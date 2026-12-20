# Why a fixed backward depth cannot buy the minimum

[The S52 target](../../cards/inverse.md) · [Small exact checks](../../checks/inverse.py)

**Question.** Could a certificate of fixed depth, using all legal inverse paths, always reach a smaller stripped cofactor from $x=3^hZ-1$? Even allowing depth proportional to the number of known ternary digits, there is an obstruction to this particular plan. Here the roots are arithmetic test inputs. We make no assertion that they occur at a failed site.

## Depth versus precision

Let $h\ge1$, $L\ge1$ and $D$ the least integer with $3^D>2^L$. If $Z>1$ is odd and $Z\equiv1\bmod 3^D$, **every** positive even predecessor $y$ with $T^v y=3^hZ-1$ and $1\le v\le L$ satisfies

$$
 \frac{y+1}{3^{v_3(y+1)}}>Z.
$$

It also follows that no positive predecessor at any depth through $L$ has strictly lower stripped cofactor. Indeed an odd predecessor reaches an even one by its initial odd run, whose length cannot exceed $v$ since the root is even. The stripped cofactor is unchanged on that run.

**Proof.** Compare to $x_0=3^h-1$. In a backward path from $x_0$ of length $i$, let $r$ be the current value, $e_i$ the number of inverse odd steps, and $b_i=v_3(r+1)$. The exact product identity of the [card](../../cards/inverse.md) gives

$$
 3^{e_i+b_i}\le 3^{e_i}(r+1)\le 2^i 3^h <3^{h+D}\qquad(0\le i\le L).
$$

Every legal inverse word from $x=3^hZ-1$ of length at most $L$ can also be taken from $x_0$. Induct on the matched length $i$. The actual current value exceeds the comparison value by

$$
 \Delta_i=2^i3^{h-e_i}(Z-1).
$$

This is an integer divisible by $3^{h+D-e_i}$, so in particular by 3. Thus when the next inverse branch is odd, the actual node being 2 modulo 3 implies the comparison node is 2 modulo 3 as well. The inverse is positive and integral. An even branch always exists. The formula for the difference follows by multiplying by $2/3$ or 2 respectively.

At the end $v$, the bound also gives $h+D-e_v>b_v$. The two terminal values have identical valuation of their successor. Both are even because the last backward step was even. The comparison product above is then **strict** in its middle inequality, since an even input occurs. Hence

$$
 \frac{y+1}{3^{b_v}}
   =\frac{r+1}{3^{b_v}}+
        2^v3^{h-e_v-b_v}(Z-1)
   >1+(Z-1)=Z .
$$

The factor multiplying $Z-1$ can be rational. Its strict comparison with 1 is all that is used.

## A whole part of the obstruction disappears forward

Choose any $u$ such that $2^u>2\cdot3^h$. For any $D$ impose also $3^hZ\equiv1\bmod 2^u$. The moduli are coprime, so there are arbitrarily large simultaneous positive solutions. On every such solution $Z>1$,

$$
 0<T^u x=(3^hZ-1)/2^u<Z/2.
$$

Its successor is less than $Z$ since $Z\ge3$. Thus its stripped cofactor is already smaller. If the endpoint is odd, take its initial odd run to make it even without changing the stripped cofactor. This supplies an exit for this family at a forward time independent of $D$ before that optional run, while the necessary backward depth alone tends to infinity.

**What survives.** This obstruction concerns a uniform bounded-depth cofactor improvement for arbitrary roots. It leaves open a site-dependent depth, an earlier proof of $P(y)$, the exit $y<m$, or exploitation of other `U` data. For $Z=1$ a strict cofactor decrease is impossible by definition. Any universal statement must have an alternative there. Extending an inverse path theorem only by increasing the odd-step fraction would miss both issues.

