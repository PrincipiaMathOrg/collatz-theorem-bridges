# An exact height test at two consecutive cuts

**A direct check on the moving-target argument.** Take the notation in [Long pieces](moving-blocks.md). This proof gives an explicit sufficient inequality for a particular word, even if its number of pieces grows. Its conclusion concerns rational words too. It uses no moving-target theorem. If a full decomposition is available, also try the [bound after rotating](rotated-cuts.md).

Write $m=p/q$ in lowest terms for the minimum on the positive rational shortcut cycle. The denominator $q$ is the same at every point since $D$ is coprime to six. Cut a *primitive* cyclic word into at least two nonempty pieces $U_i$ separated by arbitrary connectors $E_i$. Put

$$
L=\min_i |U_i|,\qquad B=\max_i|E_i|,\qquad
H=\max_i\max(|p_i|,d_i),\quad C(U_i)=p_i/d_i
$$

with each rational in lowest terms, $d_i>0$. Then the following inequality is unconditional.

$$
2^{5L}\ \le\ 2^{3B} [H(p+q)]^8.
$$

**Proof.** If $x_i$ is the value at the entry to $U_i$, the fixed point $C(U_i)$ cannot equal $x_i$. This would give a shorter return on the same deterministic rational cycle. At the exit $y_i$, subtraction of their return equations gives

$$
2^{|U_i|}(y_i-C(U_i))=3^{\#1(U_i)}(x_i-C(U_i)).
$$

Clear the odd denominators $q d_i$. It follows that $q d_i(x_i-C(U_i))$ is a nonzero integer multiple of $2^{|U_i|}$. Therefore $2^{|U_i|}\le qH(x_i+1)$.

Choose adjacent starts $x_i,x_{i+1}$ bracketing the minimum. Let $t$ be the number of shortcuts from $x_i$ to the minimum and $s$ the number from there to $x_{i+1}$. Each step multiplies the value plus one by a factor between $1/2$ and $3/2$. Thus, writing $Z=H(p+q)$,

$$
2^{s-B}\le 2^{|U_i|-t}\le Z,\qquad
2^L\le Z(3/2)^s .
$$

Raise the second inequality to power five and use $(3/2)^5<8$ and $2^s\le 2^B Z$. This proves the claim. Only the two indicated cuts are needed once the location of a minimum is known.

**An explicit exclusion.** Multiplying the odd-step equations around the minimum gives

$$
0< A\log2-k\log3=\sum_{j=0}^{k-1}\log(1+1/(3x_j))\le k/(3m).
$$

Here $x_j$ runs over all odd inputs of the word. [Lagarias, Lemma 2.2](https://arxiv.org/pdf/math/0512006#page=10) gives $m\le400 k A^{14}$. With this external estimate, a sufficient condition for $q>1$ is

$$
2^{5L}>2^{3B}\,[H(1+400 k A^{14})]^8.
$$

For the stronger target $q>\sqrt{k}/10$ in [the higher abc argument](higher-abc.md), it suffices to have

$$
10^8\,2^{5L}>2^{3B}\,k^4[H(1+400 k A^{14})]^8.
$$

Both tests are integer comparisons. The first excludes an integral root. The second gives a size bound even for nonintegral roots.

**An example close to unit multiplier.** For $W=(110)^j(100)^n$, take $j=\lfloor n\log(8/3)/\log(9/8)\rfloor$. The ratio is irrational by unique factorization and lies between 8 and 9. Then $0<A\log2-k\log3<\log(9/8)$, and it can be arbitrarily small. The fixed points are $-5$ and $1/5$. Thus $H=5$, $L=3n$, $B=0$, $k<19n$, $A<30n$. The second test holds for every $n\ge600$. At 600 verify the integer inequality using $19n,30n$ as upper bounds. Increasing $n$ by one multiplies the left side by $2^{15}$. The upper bound on the right grows by a factor at most $(1+1/n)^{124}\le e^{124/600}<2$. The [checker](../../checks/cycle_controls.py) evaluates the starting inequality and replays the algebra on small words. Other methods can also exclude such repetitive examples.

**Limit.** A long piece with a rational fixed point of small height gives a divisibility constraint. Arbitrary pieces may have fixed-point height exponential in their length. A short piece with large height can also spoil the displayed minimum-length bound. For a prospective counterexample use the actual two cuts around the minimum before discarding an entire word. No theorem here forces well-placed low-height pieces in every primitive candidate.
