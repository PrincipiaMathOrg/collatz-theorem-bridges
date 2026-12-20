# An effective denominator bound with any number of pieces

**Paper argument for review.** The affine identity in the [moving gcd argument](moving-blocks.md) gives an elementary test after choosing a rotation carefully. The first bound uses no outside theorem. It controls all pieces in a cyclic decomposition and allows their number to grow.

**Extension.** A [single prefix at a suitable cut](one-piece.md) can suffice even when the remaining word has no short description. This alternative charges for the largest preceding slope product. It gives an [explicit count of excluded words](free-remainders.md) at each admissible length and weight.

## Statement

Use the [binary shortcut convention](fixed-r-proof.md#the-statement). Take a primitive word with $D>0$, $k>0$ and reduced positive rational cycle denominator $q$. Write

$$
W=U_1 E_1 \cdots U_N E_N,\qquad N\ge2 .
$$

Every $U_i$ is nonempty and the connectors $E_i$ may be empty. A word also denotes its prescribed **forward** affine map. Let $C_i=p_i/d_i$ be the fixed point of $U_i$ in lowest terms, $d_i>0$. With cyclic indices put

$$
\Gamma=\frac{3^k}{2^A},\quad
T=\sum_i |E_i(C_i)-C_{i+1}|,\quad
L=\min_i|U_i|,\quad B=\max_i|E_i|,\quad
H=\max_i\max(|p_i|,d_i).
$$

Then $T>0$ and

$$
q\ \ge\ \frac{(1-\Gamma)2^L}{H T}
\ \ge\ \frac{(1-\Gamma)2^L}{3 N H^2 (3/2)^B}.
$$

The first bound excludes integrality whenever $(2^A-3^k)2^L>2^A H T$. It also implies $q>\sqrt{k}/10$ if $100(1-\Gamma)^2 2^{2L}> k H^2 T^2$. Both are exact tests with rational data.

## Proof

Let $x_i$ be the entry value of $U_i$ on the true rational cycle. All reduced denominators are $q$ because each rotated root has denominator dividing $D$, coprime to six, and the forward maps have slopes $1/2$ or $3/2$. The same observation gives odd $d_i$ from the fixed-point formula for $U_i$, including $C_i=0$.

**No deviation vanishes.** If $x_i=C_i$ then $U_i$ alone returns the value in fewer than $A$ positive steps. The branch choices on rationals with odd denominator are deterministic. From an endpoint with odd denominator the inverse maps $y\mapsto2y$ and $y\mapsto(2y-1)/3$ have even and odd numerator respectively, so the affine itineraries here are genuine. A shorter return makes the cyclic word repeat with period dividing $\gcd(A,|U_i|)$, contrary to primitivity. This uses $N\ge2$.

Let $\delta_i=x_i-C_i$, and let $y_i$ be the exit value of $U_i$. The equality

$$
2^{|U_i|}(y_i-C_i)=3^{\#1(U_i)}\delta_i
$$

implies $q d_i\delta_i$ is a nonzero integer divisible by $2^{|U_i|}$, by multiplying through by $q d_i$. Thus $2^{|U_i|}\le q d_i|\delta_i|$.

**Rotate to bound the deviation from above.** Write $\gamma_i>0$ for the slope of $U_i E_i$, and $e_i=E_i(C_i)-C_{i+1}$. Subtracting the two affine trajectories gives

$$
\delta_{i+1}=\gamma_i\delta_i+e_i,\qquad \prod_i\gamma_i=\Gamma<1 .
$$

With $P_j=\prod_{i=1}^j\gamma_i$, choose $j$ minimizing $P_0,\ldots,P_{N-1}$, where $P_0=1$. Rotate to start $j+1$. Every product of consecutive slopes ending just before this start, going back at most one turn, is at most 1. Such a product is $P_j/P_h$ or $\Gamma P_j/P_h$ for some $0\le h<N$.

Renumber the chosen start as 1. Unrolling once,

$$
(1-\Gamma)\delta_1=\sum_{i=1}^N e_i\prod_{j=i+1}^N\gamma_j .
$$

Therefore $0<(1-\Gamma)|\delta_1|\le T$. Combining with the divisibility inequality gives the first claim, with the stronger numerator $2^{|U_1|}$ and denominator factor $d_1$ in place of $2^L$ and $H$ if desired. Every shortcut sends $|x|+1$ to at most $(3/2)(|x|+1)$, in the sense that $|f(x)|+1\le(3/2)(|x|+1)$. Hence $T\le N((3/2)^B(H+1)+H)\le3NH(3/2)^B$, proving the second claim.

## How fast may the number of pieces grow?

On $k<A<2k$, [Lagarias, Lemma 2.2](https://arxiv.org/pdf/math/0512006v4#page=10) gives $1-\Gamma\ge 1/(1+1200A^{14})$. With this external input,

$$
\log q\ge L\log 2-B\log(3/2)-2\log H
-\log(3N)-\log(1+1200A^{14}).
$$

The estimate loses $\log N$, and increasing $N$ also shrinks the possible minimum length $L\le A/N$. If $L=(1-o(1))A/N$ and $B+\log H+\log A=o(A/N)$, then $\log q\ge(1-o(1))(A/N)\log2$ even for unbounded $N$. For very unequal fixed lengths the [moving theorem](moving-blocks.md) can give a larger asymptotic coefficient. If some piece is short, or its fixed-point height is exponential in the length, the explicit bound may become vacuous. There is no general decomposition theorem for the remaining candidates.

## A family with arbitrarily many choices

For any primitive binary string $(b_i)_{i=1}^n$ with $n\ge3$, take

$$
W=\prod_{i=1}^n (110)^{n+1+b_i}(100)^n
$$

in concatenation order. The consecutive one-runs have lengths 2 or 1. Their changes identify the block boundaries, and a period would give a period of the original string. Thus $W$ is primitive. We have $k<A<2k$, since $2k-A=n+\sum_i b_i>0$ and zeros occur. Each pair of pieces has multiplier at most $(9/8)^2(27/64)^n<1/2$. The fixed points alternate between $-5$ and $1/5$. All connectors are empty, $N=2n$, $H=5$, $L=3n$, and $T=52n/5$. The first bound gives

$$
q>\frac{2^{3n}}{104 n}>1 .
$$

The last inequality holds at $n=3$ and the ratio grows thereafter. This exclusion needs no logarithmic estimate. The [replay script](../../checks/cycle_controls.py) compares the exact bound with the actual denominator on small instances. The sharper [near-critical family](near-unit.md) also passes the numerical conditions listed there and can even keep every rational phase above one million.
