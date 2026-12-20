# Counting inverse scores after fixing the root class

[The S52 test](../../cards/inverse.md) · [A pointwise obstruction](inverse-barrier.md) · [Integer replay](../../checks/conditional_roots.py)

**Which claim is tested?** In the [first review of S51 and S52 by Mali](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-c40816c1d7#n-c40816c1d7), counting inverse words at a fixed depth gives a $3^{-h}$ upper bound with an unrestricted 3-adic root. The intended root already has the form $x=3^h Z-1$. Conditioning on this restriction costs a factor $3^h$ before also requiring $3\nmid Z$, which costs another factor $3/2$. Here is a replacement bound that decays exponentially even after conditioning, along with a subfamily that shows why one must distinguish the populations.

Fix $h\ge1$. Take positive **odd** $Z$ with $3\nmid Z$, counted by relative natural density. Consider the backward score in [equation (1)](../../cards/inverse.md#sufficient-extension-of-an-inverse-path-theorem) with $u=0$. At depth $v>0$ it asks for **even** $y>0$ with $T^v y=3^h Z-1$ and

$$
 e+v_3(y+1)\ \ge\ h+w,\qquad
 w=\lceil v\log_3 2\rceil ,
$$

where $e$ counts odd inputs from $y$ until that meeting. Put $c=(1+\sqrt5)/4<1$. For each $v$ the relative upper density of such $Z$ is at most

$$
 \frac32 c^h .
 \tag{1}
$$

There are none at $v\le h$. In particular **any** menu of $o(c^{-h})$ depths chosen independently of $Z$ covers a vanishing fraction as $h\to\infty$. The order of limits is first the population cutoff at fixed $h$ and menu, then $h\to\infty$. No statement of uniformity in a short interval of $Z$ is intended.

## Why the elementary word count needs a correction

With coordinate $s=n+1$, an even step sends $s$ to $(s+1)/2$, an odd step to $3s/2$. For a prescribed length-$v$ word define $F$ starting at zero. On bit $i$ numbered from zero update $F$ to $F+2^i$ for even, or $3F$ for odd. Then

$$
 2^v(x+1)=3^e(y+1)+F.
$$

The score implies $2^v(x+1)\equiv F\bmod 3^{h+w}$. For an unrestricted root $x$ this costs $3^{-h-w}$ per word. Summing over $2^v$ words gives at most $3^{-h}$, as in the review. For $x=3^h Z-1$ one must first require $3^h\mid F$. A surviving word fixes **one** value of $Z\bmod 3^w$, costing at most $3/(2\cdot3^w)$ relative to the units. Requiring oddness changes no ternary proportions.

**A test case.** Use the word consisting of an even step and $h$ odd steps. Take $v=h+1$ and impose $2^v Z\equiv1\bmod3^w$. Then $y=2^v Z-2$ has that exact itinerary, and $y+1$ is divisible by $3^w$. This family alone gives relative density $3/(2\cdot3^w)$. At $h=2$, $v=3$, this is $1/6>1/9$. For example $Z=17$, $y=134$ and $T^3y=152$. This refutes carrying the **unconditional** bound unchanged to the conditioned sample. On the positive side, the direct score succeeds for this entire family. These arithmetic roots have not been shown to arise at rejected sites.

## A bound for the surviving words

For a fair binary word of length $v$, let $p(v,h)$ be the largest atom of $F/2^v\bmod3^h$. All powers of two are invertible here. We claim

$$
 p(v,h)\le c^{\min(v,h)} .
$$

For $v=0$ or $h=0$ the bound is 1. For $v=1$ and positive $h$ the two residues are distinct. For $v\ge2$, $h\ge1$, fix an output residue $a$. The normalized offset evolves by the same two affine maps as $s$. If $3\nmid a$ only the even last step is possible, for a contribution at most $p(v-1,h)/2$. If $3\mid a$, the odd last step contributes at most $p(v-1,h-1)/2$. The even last step would require previous residue $2a-1\equiv2\bmod3$. The preceding step would then have to be even as well, so this second contribution is at most $p(v-2,h)/4$. Induction now uses $1/(2c)+1/(4c^2)=1$.

The desired word begins with an even input. Consequently $0<F\le3^{v-1}$. For the upper bound use $F_1=1$ and $2^i\le2\cdot3^{i-1}$ for $i\ge1$. No $v\le h$ can work. At larger depths at most $2^v c^h$ words pass $3^h\mid F$. Multiply by the unit-class cost and use $2^v<3^w$ to prove (1).

## What remains

This is an obstruction to a **uniform direct score**. A real proof could still use the other three exits, a forward leg, a depth depending on the root, or the remaining hypotheses at a rejected site. The bound neither counts actual failures nor makes any independence assumption about their cofactors.

For comparison, [Tao, Propositions 1.14 and 1.17](https://arxiv.org/pdf/1909.03562v7) controls fine-scale oscillation and primitive Fourier coefficients of a Syracuse offset law with independent geometric gaps. The clock and conditioning here are different. A bound on fine-scale oscillation does not by itself give the required **lower** count at this particular class. The binary-word recurrence above uses just divisibility and the order of the two branches.
