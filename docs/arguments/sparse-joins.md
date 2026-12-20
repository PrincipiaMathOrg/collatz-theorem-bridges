# Removing adversarial choices at the five-price cut

[One-premise reduction](../../cards/one-premise.md) · [Five prices and one predicate](../../cards/crossing.md)

**Prior result.** [Svenullrich, n-52b8d65b4e, §§1–4](https://principia-math.com/projects/21101d29c1c16bddbe4be7f9951c8db5/notes?channel=findings&note=n-52b8d65b4e#n-52b8d65b4e) gives a path test with one consistent choice at each allowed odd join. Ordinarily the test uses $3r\to6r+1$. An exceptional choice uses $r\to6r+1$. At $j=\lfloor\log_2m\rfloor$ the note bounds even the individual candidates by $384\cdot2^{\lceil19j/20\rceil}$ and imposes pairwise incompatibilities. Its packing argument can therefore tolerate many exceptional choices. We use the note as a paper argument, including its trial construction. No new project build is claimed.

**Additional observation.** At certain rows one can use a fixed arrow with no choice at all. It is valid for **every trial**, including after extra assumptions. This replaces a variable choice by a fixed rule. The cardinality bound above belongs to the prior result.

## Recheck each join

Keep a single [`U s` and its original price](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedGapSite.lean&raw=1). Each row must have $r$ odd and satisfy the exact [`Earlier` and `Prove.join`, lines 30–41](https://principia-math.com/api/collatz/file?path=Collatz%2FLedger%2FPowerPairedPanel.lean&raw=1). Write $J(r)=6r+1$. The trial contains all positive inputs below $m$, respects the same walks, and satisfies each licensed join. Apply the [one-premise table and proof](unary-extension.md) to each such row with $r<4m+1$. Fix $r\to J(r)$ when $r\equiv7\bmod8$ or when $r>1$, $r\equiv1\bmod16$ and $\nu_2(r-1)$ is odd. Fix $3r\to J(r)$ for all other such rows. These orientations require only the actual license at $r$. The direct walk condition in the proof covers additional rows of any size.

**Which license matters?** A different derivation of the *opposite* arrow in the second class can ask for an intermediate join at $s<m$. Then `Earlier` at $s$ reduces to $s<w$ even if $s<r$. A sufficient bound for that optional payment is $8w\ge3m$. The fixed orientation above bypasses this issue by applying the fork at $3s$. No price from a different proof tree has been used.

## What remains sufficient

Keep the original starts, goals, price guards and physical walks from Svenullrich's test. At rows certified above keep only the stated fixed arrow. On the remaining rows permit the exceptional sets of the note restricted to the remaining rows. It suffices to have one path from a permitted start to a goal for **every** such choice.

Indeed, under failure the note supplies one trial $Q$ containing the permitted starts and avoiding all goals. Its canonical exceptions are those rows with $Q(3r)$ and $\neg Q(J(r))$. Restrict that set to the unfixed rows. Cardinality, individual candidate restrictions, and pairwise incompatibilities survive restriction. On those rows every selected edge preserves $Q$. On the fixed rows the preceding argument proves preservation directly, even where the old choice would have been different. Therefore this particular graph has no such path. This proves the sufficient direction by contradiction. Conversely a genuine ordinary meeting at the required price would use no chosen edge.

For a packing argument, use the graph with **fixed arrows already installed**, and count congestion only on remaining exceptional candidates. A route formerly using $3r\to J(r)$ on a row now fixed in the other direction must be rechecked from $r$. The replacement reduces the number of free choices, and can lose a route using the wrong orientation. No universal path or packing estimate is established here.
