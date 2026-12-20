# From one finite inverse tree to bounds at every larger depth

[Predictor test](../../cards/columns.md) · [Leen's path estimate](column-count.md) · [Exact finite counts](../../checks/column_growth.py)

**Goal.** On the unrestricted binary columns $2^k n+r$, determine how many pairwise incomparable columns an accurate predictor must have if Collatz fails. This gives an explicit threshold against which to test a proposed upper bound. No upper bound on an actual predictor is proved here.

## 1. Distinct normalized forms at a fixed weight

Denote their number by $N_k$. Let $R(k,t)$ count residues of endpoints modulo $3^t$ attainable by a $k$-step word with $t$ odd steps, including $R(k,0)=1$. Then

$$
 N_k=\sum_{t=0}^k R(k,t),\qquad
 R(k+h,t+s)\ge R(k,t)R(h,s).
 \tag{1}
$$

By the [normalization rule](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1) the normalized form has slope $3^t$ and intercept $T^k r$, where $0\le r<2^k$. In fact $T^k r<3^t$. At an intermediate step before the last the integer upper bound $M=3^u2^{k-i}$ is even, where $u$ counts odd inputs among the first $i$ steps. An even state $<M$ gives an output $<M/2$ and an odd state gives an output $<3M/2$. This proves the bound by induction. Consequently endpoint classes at a given weight are literally distinct intercepts.

For each class choose a word. Concatenate a word at $(k,t)$ with one at $(h,s)$. In the ring of rationals whose denominators are coprime to 3 the second word acts by $y\mapsto(3^s y+A)/2^h$ for some nonnegative integer $A$. Its output modulo $3^s$ identifies its chosen class, hence the chosen second word. After fixing it, equality modulo $3^{s+t}$ forces the first outputs to be equal modulo $3^t$. Every concatenated parity word is realized by some binary residue by the [parity bijection](column-count.md#1-binary-parity-and-odd-bases). This gives (1).

For $B_k=\max_t R(k,t)$, the bounds $B_k\le N_k\le(k+1)B_k$ and $B_{k+h}\ge B_k B_h$ imply

$$
 \Lambda=\lim_{k\to\infty}N_k^{1/k}=\sup_{k\ge1} B_k^{1/k}.
$$

Indeed with $k$ fixed, write any larger depth as $ak+b$ and use $B_{ak+b}\ge B_k^a$. This is the superadditive argument applied to $\log B_k$. For example the [checker](../../checks/column_growth.py) reproduces $N_{10}=438$ and $N_{20}=246912$ from [Mali's independent check](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=1d11fb546b93487c9c80559a152f166e). It finds $R(20,12)=57741$, so $N_k\ge57741^{\lfloor k/20\rfloor}$. Replacing 57741 by 246912 here would need an additional decoding argument since different pairs of weights can have the same sum.

## 2. A formula using paths of different lengths

Fix $t\ge1$. For each unit residue $y\bmod3^t$ let $l(y)$ be the shortest inverse word with $t$ odd steps legal there. The [inverse residue formula](column-count.md#3-improve-the-exponent-with-a-path-law) makes the condition constant on that residue. The length is finite. From a unit, double until the value is 2 or 8 modulo 9 and take the inverse odd step $(2y-1)/3$. This leaves another unit, and 2 generates the units modulo 9. Repeat. For a finite subcollection one may also use any explicit admissible lengths, giving a lower bound.

Define $\lambda_t>1$ by

$$
 \sum_{y\text{ unit mod }3^t}\lambda_t^{-l(y)}=1 .
$$

The left side is continuous strictly decreasing from a value at least two to zero. Put $L=\max_y l(y)$. Then for every $k\ge L$,

$$
 N_k\ge\lambda_t^{k-L},\qquad
 \Lambda=\sup_{t\ge1}\lambda_t.
 \tag{2}
$$

To see this, select one shortest inverse word for each residue. Concatenate these words **in inverse order of travel**, starting at the final endpoint and working back. Any such string with $a$ words gives one residue modulo $3^{at}$. Different strings of the same number of words give different residues. The first residue modulo $3^t$ decodes the first word and thus also its length. Undo it to recover the next starting residue modulo $3^{(a-1)t}$ and repeat. Strings with different numbers of words have different slopes. A string shorter than $k$ can be padded at the end by inverse even steps, which impose no new congruence. Thus the strings of total length at most $k$ inject into the normalized columns.

Choose successive words independently with probabilities $\lambda_t^{-l(y)}$ and stop as soon as the total length exceeds $k-L$. Every possible stopped string has length at most $k$ and probability at most $\lambda_t^{-(k-L)}$. Their probabilities sum to one. This proves the first inequality in (2) and $\Lambda\ge\lambda_t$. Conversely every residue counted by $R(k,t)$ for $t>0$ has $l(y)\le k$, so $1\ge R(k,t)\lambda_t^{-k}$. Taking maxima and using (1) proves the reverse bound in (2).

## 3. The same exponential rate on every fixed progression

Use the [progression notation](column-count.md#1-binary-parity-and-odd-bases) $b=2^v w$ with $w$ odd, $h=vk$, and reduce the initial positive form to $A'+D'n$ with $D'$ odd. Write $W_k$ for the number of distinct normalized forms on that progression at base-$b$ depth $k$. Then

$$
 w^k N_h\ \le\ W_k\ \le\ (A'+D'w^k) N_h,\qquad
 \lim_{k\to\infty} W_k^{1/k}=w\Lambda^v.
$$

In fact every column has $A'+D'r=x+2^h z$, $0\le x<2^h$, $0\le z<A'+D'w^k$. If $x$ has $t$ odd departures in $h$ steps, the column has slope $D'w^k3^t$ and intercept $T^h x+3^t z$. The pair $(t,T^h x)$ has $N_h$ possibilities. This proves the upper bound. For the lower bound, each such pair occurs at a representative $r<2^h$ since $D'$ is odd. Adding $i2^h$ for $0\le i<w^k$ gives distinct intercepts in its residue class, disjoint from the classes for other pairs at slope $D'w^k3^t$. This also explains why the calculation at the unrestricted starting form, which includes zero, applies to strictly positive input progressions. With $v=0$ use $N_0=1$.

## 4. How this affects the proof search

A predictor with the [required error bound](../../cards/columns.md#target) and column width below **any one** of the lower bounds at a fixed depth would give both official steps. In particular a width bound $C\rho^k$ with $\rho<\lambda_t$ for one explicit inverse dictionary suffices. The method gives a finite way to certify such a threshold. The qualitative route using [Leen's Theorem 4(a)](https://doi.org/10.5281/zenodo.23268828) still gives $\Lambda\ge3^{0.56124}$ under its certificate. The entropy upper bound in the [counting argument](column-count.md#4-how-much-room-is-there) still applies.

A map check identifies the limitation. Under the odd branch $(3n+5)/2$ the affine offset for each word is multiplied by 5, a unit modulo every $3^t$. The residue counts therefore persist. A single residue need no longer identify the actual integer intercept under that different map. The argument for Collatz requires the numerical bound on the intercept and the [actual Hart implication](path-moments.md#4-which-steps-must-see-the-actual-map). Neither a large dictionary nor a lower bound on width establishes the needed upper bound.
