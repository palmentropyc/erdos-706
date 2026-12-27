**Statement.** L(r) is the largest chromatic number of a graph whose vertices are finitely many points of the plane and whose edges are the pairs at a distance in a set of r prescribed positive numbers. Problem 706 asks for an estimate of L(r), and whether L(r) ≤ r^{O(1)}. The second question has been answered in the negative by others (see Known). **We improve the upper bound 7^r for every r ≥ 11**, and with their lower bound this shows that L(r)^{1/r} converges to 1/m₁, where m₁ is a classical density constant (defined below) whose exact value is not known.

**Known.** Let m₁ be the supremum of the upper densities of measurable plane sets with no two points at distance 1. Then 0.22936 < m₁ ≤ 0.2470 (Croft; Ambrus, Csiszárik, Matolcsi, Varga and Zsámboki, arXiv:2207.14179).

* Upper bound: L(r) ≤ 7^r, the product of r scaled hexagonal 7-colourings. Bukh (arXiv:math/0703856) calls the product bound the only one known, and we found no better one in the papers of 2026 listed here, in Davies (arXiv:2610.12301) or in arXiv:2608.05860 (version of 22 December 2026).
* Lower bound: S. Galán (manuscript of October 2026, github.com/decalion89/chromatic-number-of-the-plane) proves L(r) ≥ m₁^{−r} > 4.0485^r, from OpenAI's *The Euclidean plane is not five-colorable* and Bukh's theorem on separated distances. H. Bass states the same bound, and C. Crocker has it conditionally with an arbitrarily small loss in the base. Lean proofs of the negative answer, without this base, are due to Howe, Huffman, Kohlmeyer and Kruer, to Bass and to M. Leung. These works are unrefereed.
* Galán also shows that the supremum of the *fractional* chromatic numbers over sets of r real algebraic distances is m₁^{−r}.

**Result.** Logarithms are natural.

1. For every r ≥ 1, **L(r) < 6·r·log(5r+6)·4.35987^r**. Also L(r) < 7^r for every r ≥ 11, and L(r) < 5^r for every r ≥ 60.
2. For every δ < m₁ there is a constant C with L(r) ≤ C·r·δ^{−r} for all r. Hence limsup L(r)^{1/r} ≤ 1/m₁.
3. With the lower bound quoted above, **L(r)^{1/r} → 1/m₁**, that is, L(r) = (1/m₁ + o(1))^r, with 4.0485 < 1/m₁ < 4.35987 (Galán's unrefereed bound m₁ ≤ 0.24353 would give 4.1062 < 1/m₁).

Items 1 and 2 are proved from scratch, for arbitrary real distances. Item 3 depends on the unrefereed works above. The proof of 2 works in R^d for every d ≥ 2, and with the lower bounds of Davies (d ≥ 4) and Bass (d = 3) the limit is 1/m₁(R^d).

**Method.**

* Take a periodic set U that avoids distance 1, and a periodic subset K of density δ such that every point within η of K lies in U. For δ < m₁ such sets exist by compactness. For item 1 we use Croft's set: discs of diameter 1 cut by hexagons of apothem 0.48277, on a hexagonal lattice.
* For distances a₁, …, a_r, a colour class is the set of x with x/a_i ∈ U + t_i for all i. It contains no two points at any distance a_i.
* Choose N classes with random vectors (t₁, …, t_r). The point (x/a₁, …, x/a_r) lives in a product of r tori of the same shape. Take a net of M points in each torus. For one of the M^r points of the product net, a random class (with K in place of U) contains it with probability δ^r. So N = ⌊δ^{−r}·r·log M⌋ + 1 classes can be chosen that contain them all, and the margin η extends this from the net to every x.
* For fixed K and U, M does not depend on r or on the distances. This is the point of the argument: the general inequality between fractional and ordinary chromatic number loses a factor that grows with the number of points of the graph, and here the factor is only r·log M. For item 1, η is of order 1/r and M of order r².

**How to check.** `PROOF.md` contains the complete proof (about three pages). `sh run_all.sh` (under a minute, Python 3 with numpy and mpmath) does two things. It verifies the constants with interval arithmetic, and the three main ones (1/δ₀, the constant of the net, the case r = 11) again with rational arithmetic. It also carries out the construction for r = 1, 2, 3: random translates are drawn, all net points are checked, and the resulting colouring is tested on random points and on random pairs at forbidden distances, for seven sets of distances.

**What is not ours.** The lower bounds, the constant m₁ and its estimates, and Croft's set. The covering lemma for one distance (periodic set with a margin, finite net, random translates) is in Davies, arXiv:2612.00608, after Prosanov, arXiv:1610.02846; the general idea goes back to Rogers and to Erdős and Rogers. Ours is the version for r distances in a product of r tori, which makes the bound uniform in the distances. The existence of periodic sets with a margin is also in Galán's manuscript. New, as far as we know: the upper bounds 1 and 2, and the limit 3 as their consequence.

**Limits.** The value of m₁ is not known, so the limit is only located in an interval. For r ≤ 10 our bound is worse than 7^r. We do not know whether L(r)·m₁^r is bounded by a power of r.

**Status.** Partial result, proved by hand. Proof, code and text were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo; no human mathematician has checked them. A second Claude agent re-derived the proof, recomputed the constants and ran the covering with its own programs; it found no mathematical error, and the credit for the covering method was completed. We searched GitHub, Zenodo, DataCite, arXiv, the web and this site for a better upper bound than 7^r and found none. Not opened, and cited through other papers: Croft (we compute the density of the set ourselves), Rogers, Erdős and Rogers, Ambrus et al.
