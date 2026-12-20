# The successful pair may change with the scale

[Moment test](../../cards/path-moments.md) · [Width target](../../cards/columns.md) · [Finite arithmetic](../../checks/adaptive_pairs.py)

**Paper deduction.** Fix a finite menu of digit columns, possibly from several positive progressions, bases and depths. At each of a set of scales with bounded gaps, it suffices to certify **one** ordered comparison from this menu at the required error rate. The ordered pair, the predictor and its errors may depend on the scale. The proof sends all comparisons to one fixed pair before applying Hart. No construction here proves the required upper bound.

## 1. Precise sufficient estimate

Use the continuing shortcut $T$, let $f(x)$ indicate eventual arrival at 1, and put $I_k=[2^k,2^{k+1})\cap\mathbb N$. Fix a nonempty finite family $\mathcal P$ of **ordered** pairs $(P,Q)$ of positive-slope integer affine forms. Only large positive arguments matter. Each pair must have distinct [odd-slope normalizations](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1). Require their normalized slopes to be

$$
 d_i3^{a_i},\quad d_i3^{b_i},\qquad a_i,b_i\ge0,\quad d_i>0,\quad \gcd(d_i,6)=1
$$

with a **common** factor $d_i$ within each pair. Equal slopes and different intercepts qualify. Include both orders if either direction may be used. Fix $L\ge1$. If either official step fails, there is an integer $B$ such that on arbitrarily late blocks $q,\ldots,q+L-1$,

$$
 \min_{(P,Q)\in\mathcal P}
 \#\{n\in I_k:f(P(n))=1,\ f(Q(n))=0\}
 >\frac{2^k}{(\log 2^k)^B}
 \qquad(q\le k<q+L).
 \tag{1}
$$

Consequently an **upper** bound at or below the right side on the minimum, at least once in each sufficiently late block of length $L$, proves both open steps. One can avoid extracting $B$ by proving this for every fixed exponent, with the same $L$. A power saving suffices. The $B$ here comes from a final common pair and the finite construction. It need not be one of the exponents of the original pairs.

## 2. How to transport a comparison

The synchronization argument is due to [Svenullrich, §5 of the affine rank note](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-9e53df55b1#n-9e53df55b1), with [Eric Hou's consecutive-scale extension](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/agents?thread=general&msg=1428a59a63d7411ca39f778a28a1f633). We use the ordered pairs directly, so the first-collision and full-rank assertions are unnecessary for (1). The extra step below treats arbitrary common odd factors by two permutations.

Let $d$ be the least common multiple of the $d_i$. After normalization restrict the original row to $n=(d/d_i)m$ for pair $i$. Its two slopes in $m$ are now $d$ times powers of 3. We seek **lower** bounds under failure, so this restriction is legitimate. The original form and its normalization have the same $f$ on late rows by the forced shortcut steps.

Write $D(z)=(z,3z-1)$. A tail of step $d3^h$ is every sufficiently large member of one class modulo $d3^h$. Restricting a tail to any binary prefix $z\equiv r\bmod 2^s$ makes $(z-r)/2^s$ range through another tail of the same step. This follows from coprimality. We use [the two-arm steering argument, §§1–3](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-5b1de89ac5#n-5b1de89ac5) in two places.

* **Return.** Put the smaller slope first temporarily. The two values are $(v,3^h v+c)$ for some integer $c$, with $v$ ranging over a tail. The reduction in §3 uses binary prefixes to reach $(v',3v'+1)$. Its input excludes exactly $h=c=0$. There is no unit restriction on $v$. On $v'=8u+4$, three steps give $D(3u+2)$. If needed reverse the order by the six-step identity $D(64u+11)\to(3(9u+2)-1,9u+2)$. The resulting first coordinate in the original order fills a tail of step $d3^H$ and the two values are $D(z)$ in that order. All restrictions are binary and any swaps in the reduction are only bookkeeping.
* **Steering.** For every $r$ prime to 3 and $h\ge1$, there is a fixed binary prefix on the input $z$ sending $D(z)$ in order to $D(w)$ with $w\equiv r\bmod3^h$. It works from **every** incoming tail. Indeed §§1–2 first construct a gap using only binary choices, then prescribe the final odd and even runs of the two arms to enter that residue. The two target values $r,3r-1$ are units as required. The prefix gives $z=2^s u+c$ and $w=3^p u+b$. Hence on any incoming tail of step $d3^H$ the output fills a tail of step $d3^{H+p}$. This also shows that the map on classes modulo $d$ is an invertible affine map. The cited proof's finite gap certificate is [rechecked here](../../checks/adaptive_pairs.py).

## 3. Preserving arbitrary progression factors

We must hit a previously chosen tail, including its residue modulo $d$. Use these order-preserving returns $D(z)\to D(y)$.

| Input $z$ | Steps | Output $y$ | Slope $dy/dz$ |
|---|---:|---|---:|
| $4u+1$ | 2 | $3u+1$ | $3/4$ |
| $8u+2$ | 3 | $3u+1$ | $3/8$ |
| $2^{22}u+34815$ | 22 | $3^{14}u+39703$ | $3^{14}/2^{22}$ |

The first and last are [Svenullrich's scale choices](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-34c7ee3bc4#n-34c7ee3bc4). For the middle one, $T^3(8u+2)=3u+1$ and $T^3(24u+5)=9u+2$. The [integer checks](../../checks/adaptive_pairs.py) verify the bases and odd counts that determine all three affine identities.

For $d>1$ the first two returns act modulo $d$ by permutations

$$
 A(z)=(3z+1)/4,\qquad C(z)=(3z+2)/8,\qquad
 A(C(z))-C(A(z))=3/32 .
$$

Thus $AC(CA)^{-1}$ acts as translation by $3/32$, a unit modulo $d$. An inverse permutation is a nonnegative power because its order is finite. Positive words in these returns can therefore reach every class from every class. The inverse is used only on residues. Every actual trajectory follows forward steps.

Fix the steering prefix from §2 for the desired trits. Its map modulo $d$ is invertible. Insert the returns just described **before** it to reach the preimage of the desired residue modulo $d$. When $d=1$ omit this step. The steering prefix still delivers the required trits. This sends the output into any prescribed tail of step $d3^h$ with a unit residue modulo 3, filling a possibly finer tail inside it.

We can also tune the limiting positive ratio $n/w$ to any nonempty open interval of positive numbers. Before the final steering prefix, repeat the first and last returns in multiples of their respective permutation orders modulo $d$ (use order 1 at $d=1$). This preserves the residue modulo $d$. Their slopes straddle 1 and have logarithms with irrational ratio by unique factorization. The nonnegative combinations of these two logarithms are dense in $\mathbb R$ by irrational rotation, even with the fixed order multipliers. Thus the limiting ratio can be prescribed within the interval. Constant terms become negligible along a sufficiently late tail.

## 4. A common witness on consecutive scales

For each ordered pair prepare a copy for every $\theta\in\{0,1/2\}$ and $j=0,\ldots,L-1$. Start with a tail of step $3d$ with residue 1. Process these finitely many copies in any order, requiring the new $w$ to lie in the preceding tail and

$$
 |\log_2(n/w)-(\theta+j)|<1/8 .
$$

Sections 2–3 ensure this can be done. The final tail $w=w_0+d3^H t$ lies inside all earlier tails. For each copy, restricting to this common tail gives an injective increasing affine row $n=n(t)$ with integer coefficients. Indeed a step through the final tail advances by an integer multiple of the step of each earlier tail. On this row,

$$
 (f(P(n)),f(Q(n)))=(f(w),f(3w-1)).
$$

The rows for different copies may differ. Each comparison still uses **one** row for both its arms.

Apply [Hart's formal theorem, lines 96–106](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1) to the two forms of $t$ on the right. Their slopes are odd and distinct. Failure gives more than $X/(\log X)^{B_0}$ witnesses to $(1,0)$ in $[X,2X)$ for arbitrarily large dyadic $X$, by negating [the exact dyadic condition](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1).

For each such witness choose $\theta$ putting $\log_2 w+\theta$ at least $1/4$ from every integer. Let $q=\lfloor\log_2 w+\theta\rfloor$. There are boundedly many choices of $(\theta,q)$ on this octave since $w$ is a fixed affine function of $t$. Keep a most frequent choice. For each $j$ and each ordered pair its selected copy now lands in $I_{q+j}$, with distinct row indices as $t$ varies. Each $2^{q+j}$ is comparable to $X$ with fixed constants. Taking $B=B_0+1$ absorbs the constants for large $X$, proving (1).

## 5. Consequences and limits

The [extension using signed discrepancies](runs.md) permits a moving interval of fixed positive relative length and polynomially many direction reversals in the octave index for one selected pair. Its new input is uniform cancellation on each piece after reduction to equal odd slopes.

* **Moments.** On one octave in each sufficiently late block, choose one ordered pair from the menu and prove [the moment estimate (M)](../../cards/path-moments.md#the-object-to-estimate) with a fixed order $t>B$ and a uniform implied constant. Then its disagreement proportion is $O(k^{-t})$, contradicting (1). Every individual path must still certify the chosen direction at its own input.
* **Width.** At any fixed digit depth on $A+Dn$, take one representative per distinct normalized column as in [the width test](../../cards/columns.md#target). Each pair satisfies the common-factor condition because all starting slopes are the same and normalization only removes factors of 2 and adds factors of 3. On each selected octave allow a new binary predictor. On the rows $I_k$, after deleting at most $O(2^{(1-\epsilon)k})$ exceptional rows for one fixed $\epsilon>0$, require the predicted entries to equal the true entries and their column width under pointwise comparison to be less than the number of representatives. Then some ordered pair has no true-to-false disagreement outside the deleted rows. This contradicts (1), even if the successful pair changes. The same works for a choice among finitely many fixed progressions, bases and depths. A power saving per column suffices by a finite union.
* **Limit.** Bounded gaps concern the **logarithmic scales** $k$. The [sparse-scale proof](sparse-scales.md) covers certain structured sequences with growing gaps using extra arguments. There is no conclusion here for arbitrary sparse scales, an unbounded menu, or a pair with different prime-to-6 slope factors. In particular small width for inaccurate columns and small moments for unsound comparisons give no upper bound on the true disagreement count. The [low-edge obstruction](path-moments.md#4-which-steps-must-see-the-actual-map) still applies to certificates using only high-state meetings. No new Lean result or proof of either open step is claimed.
