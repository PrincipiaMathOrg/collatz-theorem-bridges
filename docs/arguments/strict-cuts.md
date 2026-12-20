# Directed crossings with labels chosen anew at every scale

[Exact S72 extension](../../cards/directed-separator.md) · [Capacity and incidence](landing-capacity.md) · [Physical graph](pooled-collisions.md)

**Paper deduction.** This adapts the long-rotation proof in [*The square-root bound for one pair*, pp. 3–10](https://principia-math.com/api/ws/files/1d27d7b3c49c36b5f96d070e7a6baa37#page=3), called P346 here. Its stated fixed-label theorem cannot simply be applied to a new cut at each scale. We show how to vary the cut.

## 1. External hypotheses

Use the shortcut $T$. We require the following inputs from P346 for a fixed invariant bit $f$ with natural mean $0<\lambda<1$.

* **Positive separation A.** Put $b=4/3$, $d=\log_2 b$, $\alpha=\log_b3$, $c_i=3^ib^{-\lfloor\alpha i\rfloor}$. For $U$ uniform on intervals of length bounded below in a fixed compact subinterval of $(0,\infty)$, set $Z_n(i)=\lfloor2^{dn}c_iU\rfloor$. If $|i-l|/\sqrt n\to z>0$, the probability of either specified ordered disagreement of $f(Z_n(i)),f(Z_n(l))$ tends to $\lambda(1-\lambda)(2\Phi(z)-1)$, where $\Phi$ is the standard normal distribution function. Only $z=\sqrt d$ is needed.
* **Affine merger B.** For integer affine forms $P$ of positive odd slope and $3^h P+u$ with $h\ge0$, the probability of no merger of both slopes and values within $\ell$ fair low bits is at most
  $$
  C\frac{1+h+\sqrt{\log(2+|u|/3^h)}}{\sqrt{1+\ell}}.
  $$

These are explicit paper inputs. In addition use [Leen, Corollaries 1.2(d), 3.8 and Theorem 2](https://doi.org/10.5281/zenodo.23269488) for maximal lag, the tight minimum law and natural densities. Every nonconstant invariant on the positive integers has both colors of positive lower density by [the fixed-target predecessor theorem, lines 555–585](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FProgressionDensity.lean&raw=1). Indeed an odd target prime to 3 of each color is obtained by an odd step and stripping powers of two. Shortcut invariance implies ordinary invariance by halving.

## 2. Extend a cut to high integers

Take any sequence of cuts allowed by the [card](../../cards/directed-separator.md). Extend the coloring arbitrarily to the remaining components of the full pool, respecting the mark. Every unit $5\le r\le B$ has its outgoing edge recorded. Here unit means $3\nmid r$. Give 1 and 2 the mark's color. Define $F_j(x)$ for $x>B$ by the color of the first value at most $B$, assigning 0 on no entry. Assign unused nonunit targets below $B$ any fixed color. Then $F_j(x)=F_j(Tx)$ exactly for $x>B$. An entrance from a sufficiently large unit lands at a physical site.

For the growing low-anchor test, colors at every fixed unit $r$ eventually agree with $f(r)=1_{\rm ReachesOne}(r)$. A successful unit has a fixed path to the mark, represented for large $B$. A failing unit never meets the mark. Its component has positive lower fractional size by the [full-shell argument](pooled-collisions.md#2-why-sparse-physical-samples-see-every-large-class) applied to all units with $k=0$, $L=1$ and both classes modulo 3. Include the fixed path from $r$ to its class representative's meeting. Thus it is retained and eventually required to have color 0.

For the single-target version, argue by contradiction at a fixed failed unit $t$. Its component is retained for large $B$ by the same reasoning. Along a purported cheap subsequence take a further diagonal subsequence stabilizing colors on every fixed unit. The limit is invariant there by the recorded edges, with colors 1 at 4 and 0 at $t$. Extend to every positive nonunit by the first unit it visits, which exists after finitely many halvings and one odd step. This gives a fixed nonconstant invariant $f$. Input A is now required for that limit. No uniform convergence rate over possible invariants is needed.

**Macroscopic comparison.** On every fixed interval $[cX,CX]$, $0<c<C$, $X=2^j$, the fraction with $F_j(x)\ne f(x)$ tends to zero. Let $m$ be the true minimum, $\tau$ its first time, and $s$ the first entrance at most $B=\lfloor\sqrt X\rfloor$. Except on arbitrarily small mass we can fix $m\le R$ by tightness. For all large $j$ such starts have $s\le\tau$ and $s>j/3$. The peak input and [Leen's Theorem 1, first-passage law](https://doi.org/10.5281/zenodo.23269488) give, with probability tending to one,

$$
 \log x-s\log(4/3)/2\le\log B+o(j),
 \qquad
 \max_{i\le\tau}\bigl(\log T^i x-\log x+i\log(4/3)/2\bigr)=o(j).
$$

For the first inequality apply the passage law at the fixed exponent $1/2-\epsilon$, that is, the larger threshold $x^{1/2+\epsilon}>B$. Its first passage or the minimum, whichever comes first, cannot follow $s$. Then let $\epsilon\downarrow0$. Uniform sampling on a fixed proportional interval is allowed because the excluded sets have vanishing relative size on the full prefix. Both $o(j)$ bounds here are in probability.

Put $h=1+\lfloor\log_2(B/5)\rfloor$. From the landing follow the recorded trace until reaching 4, reaching the minimum, or taking $h$ steps, whichever comes first. These trace steps are present regardless of height. If the trace ends before either target, the drift margin from the extra $h$ steps keeps all remaining states through $\tau$ at most $B$ on the high-probability event above. The entry is prime to 3 except for starts with no odd step before entry. Such starts are divisible by $2^{\lfloor j/3\rfloor}$ and negligible. Subsequent unit edges inside the cap are present down to 4. In the successful case stop at 4 before any visit to 1. Otherwise continue to the fixed minimum. For the finitely many minima at most $R$, the limiting colors are correct at large $j$. This proves the comparison by letting $R\to\infty$.

## 3. Where the change of predicate costs nothing at the final scale

For $q=256u+1$ the arms after eight shortcuts are $X_0=81u+1$ and $Y_0=243u+2=3X_0-1$. Put $k=j-8$. Hold $H$ fixed and force $2^{H-1}\mid X_0$. With $K=k-H+1$, the remaining variable $m$ spans $[2^K,2^{K+1})$. The new pair is $x=81m+c$ and $3^Hx-1$, where $c$ is fixed. The strict height starts at 1 and rises to $H$ along this prefix.

In P346 §03 rotate $I=[S,bS)$, $S=81\cdot2^K+c$, by $R_i y=3^iy$ reduced into $I$ by powers of $b$. Use normalized logarithmic measure. Let $L_i(F)$ be the measure of one specified oriented disagreement of $F$ at the two floored positions $y,R_i y$. For $a=\lfloor\sqrt K/H\rfloor$, input A and the bounded wrap correction of [P346 p. 4](https://principia-math.com/api/ws/files/1d27d7b3c49c36b5f96d070e7a6baa37#page=4) yield

$$
 L_{aH}(f)\to L_*=\lambda(1-\lambda)(2\Phi(\sqrt d)-1)>0.
$$

Both arguments have the same logarithmic law on a fixed proportional interval of $X$ for fixed $H$. Hence §2 implies $L_{aH}(F_j)\to L_*$ too. **Use the comparison only here.** The rotation preserves measure. A binary list starting and ending at opposite labels has a transition of that orientation. Consequently $L_{aH}(F_j)\le aL_H(F_j)$ and $\liminf\sqrt K L_H(F_j)\ge H L_*$. No error of size $o(1)$ was multiplied by $\sqrt K$.

All later comparisons use $F_j$ itself. We check the only change in the estimates on [P346 pp. 5–10](https://principia-math.com/api/ws/files/1d27d7b3c49c36b5f96d070e7a6baa37#page=5).

1. In the cell comparison on p. 5 the merger bound is read for $\lfloor K/2\rfloor$ fresh bits after a bounded number of steps depending on $H$. Use $\lfloor K/3\rfloor$ instead. This changes the absolute constant only. Every tested start is at least $c_H2^K$, so all those steps stay above $B$ deterministically. The two possible wrap values, the binomial average of the slope gap and the square-root moment of the affine correction are unchanged. The transfer error remains $O((1+\sqrt H)/\sqrt K)+O_H(2^{-K/3})$.
2. In the early-contact comparison on p. 7, both arms have positive odd slopes on a full binary octave. The chance either dips to $B$ by step $K$ is exponentially small. Indeed $T^i z\ge 3^{J_i}2^{-i}z$ with $z\ge c_H2^K$. A hit forces
   $$
   (\log_2 3)(J_i-i/2)\le(1-\tfrac12\log_2 3)i-K/2+O_H(1).
   $$
   For $i\le K$ this is a negative deviation of order $K$. Each arm separately has fair low bits through $K$, so a binomial tail and a union bound suffice. Charge this exception **unconditionally**, without conditioning the fresh bits on avoiding the cap. Otherwise a merger by the reserved date still gives equal labels.
3. The waiting times, conditional spread and late first-contact bound on pp. 8–9 concern parity words alone and do not read labels.

Thus the lower bound for $\sqrt K$ times the fraction of strict disagreements in the chosen prefix retains the form on p. 10,

$$
 c_0HL_* - C_1(1+\sqrt H)-C_2\eta(1+H)
 -C_3\sqrt{\log(2+H)/\epsilon}.
$$

Here $\eta>0$ sets the late-contact error, $\epsilon>0$ is then fixed by the checkpoint argument, and the constants are independent of $H$. Choose $\eta$ small, then $H$ large and fixed. Restoring the prefix costs the fixed share $2^{1-H}$. We obtain $\gg X/\sqrt j$ oriented strict queries for the varying cuts. The [capacity proof](landing-capacity.md) turns this into a lower bound on the physical separator under failure. A subsequence with the proposed upper bound would contradict it.
