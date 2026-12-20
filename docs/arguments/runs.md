# Directed comparisons may reverse within a scale

[Column criterion](../../cards/columns.md) · [Transport of ordered pairs](adaptive-pairs.md) · [Sparse scales](sparse-scales.md) · [Sampling test](sampled-comparisons.md) · [Official goals](../targets.md)

**Paper deduction.** On a fixed fraction of an octave, it suffices to compare one pair using a table of directions indexed by row residue. The table can change polynomially many times in the octave index. It can reverse the direction on every successive row. The fraction can move and the pair can change from one test to the next. This uses the signed error on each interval after sending the two columns to an equal-slope pair. The required comparison for the actual labels remains open.

## 1. The estimate to prove

Write $I_i=[2^i,2^{i+1})\cap\mathbb N$ and $f(x)=\mathbf 1_{\{\text{the orbit of }x\text{ reaches }1\}}$. Fix a finite nonempty menu of ordered affine pairs $(P,Q)$ as in [the adaptive comparison theorem](adaptive-pairs.md#1-precise-sufficient-estimate). Within each pair the normalized forms are distinct and their slopes are $d3^a,d3^b$ for the same positive $d$ coprime to 6. The parameter $d$ may vary between pairs. This includes distinct normalized binary columns at any one fixed depth.

Fix positive integers $L,m$, $0<\delta\le1$ and $C\ge0$. There exists a finite integer $B$ for which the following would prove **both** open steps. In every sufficiently late block of $L$ consecutive octave indices, find one index $i$ where all of these hold.

1. Choose an interval of consecutive rows $J_i\subset I_i$ with $|J_i|\ge\delta\,2^i$ and one pair $(P,Q)$ from the menu.
2. Partition $J_i$ into $O(i^C)$ consecutive intervals. On each interval, choose a table with $m$ entries. For each residue of $n$ modulo $m$ it prescribes either $f(P(n))\le f(Q(n))$ or $f(Q(n))\le f(P(n))$. The pair stays fixed.
3. Across the **whole** $J_i$, the number of rows violating their chosen comparison is $O(2^i i^{-B})$.

The constants are uniform. The pair is held fixed throughout $J_i$, even when directions reverse. There is no condition elsewhere on that octave. One can avoid extracting $B$ by proving the estimate for every fixed exponent with the other parameters fixed. An error $O(2^{(1-\epsilon)i})$ with any fixed $\epsilon>0$ suffices.

## 2. The chain-cover consequence

At one fixed depth $h$, take the columns $2^h n+r$, $0\le r<2^h$. The [landed binary theorem, lines 74–125](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineBinaryColumns.lean&raw=1) computes the normalized forms and defines their number $N(h)$. Its [implication and chain-cover theorems, lines 214–257](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineBinaryColumns.lean&raw=1) use a fixed predictor and eventual comparisons in a fixed direction for each pair.

For the paper version, on each selected $J_i$ partition the columns into fewer than $N(h)$ classes. Allow a separate predictor on each test. Require that for every two columns in a class their predicted bits are ordered on $O(i^C)$ consecutive intervals covering $J_i$, with one direction table per interval as in §1. The partitions of the **rows** may differ between pairs. The class assignment of the **columns** must hold throughout $J_i$.

Assume $O(2^i i^{-B})$ prediction errors on the tested inputs in total. The same budget of comparison violations per pair is harmless. Choose one representative of each normalization. Two representatives share a class, giving a pair for §1. Each violation on the true bits costs a comparison violation or a prediction error in that row. Distinct rows have disjoint input blocks, so the number of affected rows is at most the number of erroneous inputs. This is the counting argument in [lines 155–184](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineBinaryColumns.lean&raw=1). For a fixed predictor, the landed error hypothesis on $[Y,4Y)$ supplies this budget by taking $Y=2^{h+i}$ and increasing the logarithmic exponent.

## 3. Send every chosen interval to a common pair

**Fix a residue without losing the comparison.** Write $m=2^a m_0$ with $m_0$ odd. For each pair choose $0\le r<m$ such that the normalized forms are still distinct after restricting to $n=m z+r$. Such a residue always exists if we can choose it for each pair before the proof.

Start with the normalized forms of odd slope. On a binary child, substitute $n=2v+c$ and apply the forced shortcut once to each form. If their parities agree, this applies the same injective affine map to both forms. If their parities differ, a collision requires the smaller slope to be tripled and the larger slope to be exactly three times it. The other child flips both parities, so at least one child keeps the forms distinct. The output slopes are odd again and still have a common factor after removing powers of 3. Iterate $a$ times. Restrict the surviving row further by $v=m_0 z$. Odd multiplication preserves distinction and changes the common factor equally in both slopes. These steps also apply to originally unnormalized forms since their forced initial steps persist under substitution.

Use the [ordered transport and scale adjustment](adaptive-pairs.md#2-how-to-transport-a-comparison). For each of finitely many copies of a restricted pair this supplies an increasing affine row index $z$, hence $n=mz+r$, on a common tail $w=w_0+M t$, $M$ odd, such that

$$
 (f(P(n)),f(Q(n)))=(f(w),f(3w-1)).
$$

For each copy we can prescribe any open interval of positive limiting ratios $n/w$ before the construction, by dividing the target ratios by $m$ for $z/w$. The transport uses the [return and trit steering proof](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-5b1de89ac5#n-5b1de89ac5), [the two size adjustments](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-34c7ee3bc4#n-34c7ee3bc4) and the [extra residue adjustment](adaptive-pairs.md#3-preserving-arbitrary-progression-factors). We now specify the copies.

Divide $[1,2]$ into equal cells $(a,b)$ of length $1/m$ with $m>4/\delta$, ignoring the cell endpoints. Every permitted $J_i$ contains all integer rows in the interior of at least one scaled cell $(2^i a,2^i b)$ for large $i$. Choose $\zeta>0$ smaller than one quarter of the smallest $\log_2(b/a)$. Divide $[0,1)$ into a fixed finite number of bins of length less than $\zeta$, with centers $\theta$.

For every pair, cell, bin and $j=0,\ldots,L-1$, prepare a copy with

$$
 \left|\log_2(n/w)-\left(j+\frac{\log_2 a+\log_2 b}{2}-\theta\right)\right|<\zeta
$$

on the late tail. If $q=\lfloor\log_2 w\rfloor$ and the fractional part belongs to this bin, the copy lands strictly in $(2^{q+j}a,2^{q+j}b)$. This holds for all prepared choices at once.

Now restrict the common tail to odd $w$, by taking one parity of $t$. Reparameterize it as

$$
 w=2u+1,\qquad u=u_0+M v .
$$

Every prepared row is still an increasing integer affine function of $v$. A single shortcut step on each arm gives

$$
 (f(w),f(3w-1))=(f(3u+2),f(3u+1)).
$$

The last pair has the **same odd slope** $p=3M$ and consecutive intercepts $b_0+1,b_0$, where $b_0=3u_0+1$. This is the reason for taking the odd sub-tail.

## 4. Charge the direction changes

Fix a sufficiently late dyadic $X=2^\ell$ and $X\le v<2X$. Split this interval by $q$ and the phase bin from §3. The number of pieces is bounded independently of $\ell$ because $w$ is fixed affine increasing and $\log_2 w=\ell+O(1)$. Each piece is contiguous.

For each piece, choose the successful test on $i=q+j$ from the block $q,\ldots,q+L-1$, then the cell inside $J_i$ and the copy for its chosen pair. Its row map is increasing and injective. All its rows have the same residue $r$ modulo $m$. Pull back the direction intervals to the piece, using only the entry for $r$ on each. Thus the final pair has a prescribed direction on $O(\ell^C)$ consecutive intervals of $v$, with $O(X\ell^{-B})$ violations altogether. This uses $i=\ell+O(1)$ and the **same** two final forms on every piece.

Let $d(v)=f(pv+b_0+1)-f(pv+b_0)$. For any interval $[s,t)\subset[X,2X)$ of integer rows and every fixed integer $A\ge0$,

$$
 \left|\sum_{s\le v<t} d(v)\right|\ll_A X/(\log X)^A .
 \tag{2}
$$

Indeed use [`transfer_decay`, line 1058](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionTransfer.lean&raw=1) and [`oddModEquidist_of_transfer`, lines 735–737](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionEquidist.lean&raw=1) with [`reachesOneBool_finDefect`, line 1823](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBasin.lean&raw=1). In [`OddModEquidist`, lines 435–440](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1) take the test function on residues modulo $p$ equal to $+1$ at $b_0+1$, $-1$ at $b_0$ and zero elsewhere. Its mean is zero and the residues are distinct since $p\ge3$. Subtract the prefix sums at $p(t-1)+b_0+1$ and $ps+b_0-1$. This selects exactly the two entries for each row. Both cutoffs are comparable to $X$, so (2) is uniform, even for intervals chosen after seeing the bits.

On a direction interval with $e$ violations, the counts of the two signs of $d$ give

$$
 \sum |d|\ \le\ 2e+\left|\sum d\right|.
$$

Taking $A>B+C$ in (2) and summing over the intervals bounds the total **unsigned** disagreement by $O(X\ell^{-B})$. The two fixed forms have odd slope and different intercepts, so their normalizations differ. Apply [Hart's criterion, lines 96–106](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterion.lean&raw=1). Choose $B$ one larger than the exponent it supplies for this pair. Then the implied constant is absorbed on every sufficiently late octave, as required by [`RareOrientDyadic`, lines 325–327](https://principia-math.com/api/collatz/file?path=Collatz%2FCommunity%2FLedger%2FAffineCriterionBase.lean&raw=1). This proves the implication.

## 5. Optional sparse-scale version

Use the scale intervals and constants in [§5 of the sparse-scale proof](sparse-scales.md#5-from-a-finite-menu-to-the-adjacent-estimate), with the common pair there replaced by $pv+b_0+1,pv+b_0$ and the constants recomputed for this pair. Require the tests of §1 only in the length-$L$ blocks contained in those intervals. On any octave at least a fixed number of indices inside the tested interval, every block $q,\ldots,q+L-1$ needed above lies inside it, since $q-\ell$ is bounded. The proof through (2) and the sign count gives the required unsigned bound there. The steering and adjacent estimates then apply unchanged. This uses the sparse proof's larger choice of $B$ when needed.

## 6. Limits and a correction test

A finite menu of periods works by taking their least common multiple. Arbitrary growing periods would require new control. With a period as large as the row interval every observed pair can be ordered without errors by choosing each entry separately. That says nothing about the labels.

It even suffices to give the comparisons on just one residue per test, provided the normalized forms **after restriction to that residue** are distinct. Include the valid choices of pair and residue in the finite construction in §3. If a chain assignment is only given on that residue, compare the number of classes against the number of normalized forms there. Distinct unrestricted forms may merge on a chosen residue. For example, at depth 3 the columns with offsets $0,2,3$ normalize to $n,3n+1,9n+4$. On odd rows the first two have the same next value. On even rows the last two have the same next value. Choosing those pairs by parity certifies equality everywhere but loses distinction on both tested residues. [Finite tests](../../checks/direction_runs.py) check this collision, the binary-child argument, and the signed counting identity.

An arbitrary dense subset of rows need not contain a whole cell. If the chosen pair can change at every direction reversal, different copies can land outside the portions on which their pairs were tested. Neither situation is covered by this proof. No upper bound or new Lean theorem is claimed here.
