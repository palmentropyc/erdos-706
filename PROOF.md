# The growth rate of the chromatic number of the plane with r forbidden distances

Logarithms are natural. |A| is Lebesgue measure for sets of positive measure and cardinality for finite sets.

## 1. Definitions and results

For a set D of positive real numbers, G(R^d, D) is the graph on R^d in which x and y are joined when |x − y| ∈ D, and χ(R^d, D) is its chromatic number. Put

  F_d(r) = max { χ(R^d, D) : |D| = r }.

L(r), the function of Problem 706, is the same maximum for d = 2 over the graphs induced on finite point sets. Clearly L(r) ≤ F_2(r), and the two are equal by the de Bruijn–Erdős theorem. The product of r scaled colourings of the unit-distance graph gives F_d(r) ≤ χ(R^d, {1})^r, so the maxima exist; for d = 2 this is F_2(r) ≤ 7^r. The same product argument gives F_d(r+s) ≤ F_d(r)·F_d(s).

A set *avoids* a distance if no two of its points are at that distance. m_1(R^d) is the supremum of the upper densities of measurable subsets of R^d that avoid the distance 1. (Upper density: limsup of |A ∩ W_L|/|W_L| as L → ∞, where W_L is the ball, or the cube, of size L about 0. Lemma 1 shows that both choices give the same supremum.)

**Theorem 1.** Let d ≥ 2 and 0 < δ < m_1(R^d). There is a constant C = C(d, δ) such that F_d(r) ≤ C·r·δ^{−r} for every r ≥ 1. Hence limsup F_d(r)^{1/r} ≤ 1/m_1(R^d).

**Theorem 2.** For every r ≥ 1,

  L(r) < 6·r·log(5r + 6)·β^r, with β = 4.35987.

Moreover L(11) ≤ 1 617 139 293 < 7^11 = 1 977 326 743, so L(r) < 7^r for every r ≥ 11, and L(r) < 5^r for every r ≥ 60.

**Theorem 3** (Theorem 1 together with lower bounds of other authors, see Section 5). For every d ≥ 2, F_d(r)^{1/r} → 1/m_1(R^d) as r → ∞. In particular

  L(r) = (1/m_1(R²) + o(1))^r, with 4.0485 < 1/m_1(R²) < 4.35987.

Theorems 1 and 2 are proved here completely and hold for arbitrary real distances. Theorem 3 needs the lower bounds quoted in Section 5, which are recent and unrefereed.

## 2. Periodic sets with a margin

**Lemma 1.** Let 0 < δ < m_1(R^d). There are a lattice Λ, measurable Λ-periodic sets K ⊂ U and a number η > 0 such that U avoids the distance 1, every point at distance at most η from K lies in U, and K has density at least δ.

*Proof.* Choose ε > 0 with m_1(R^d) − 4ε ≥ δ, then a measurable set A that avoids 1 and has upper density greater than m_1(R^d) − ε, then s so large that (m_1(R^d) − 3ε)·(s/(s+2))^d ≥ m_1(R^d) − 4ε.

Consider the grid of cubes of side s. The cubes that meet W_L have total volume at most (1 + o(1))·|W_L| as L → ∞. Since |A ∩ W_L| ≥ (m_1(R^d) − ε)·|W_L| for arbitrarily large L, some cube Q of the grid satisfies |A ∩ Q| ≥ (m_1(R^d) − 2ε)·s^d. By inner regularity there is a compact set K_0 ⊂ A ∩ Q with |K_0| ≥ (m_1(R^d) − 3ε)·s^d.

The set of distances {|x − y| : x, y ∈ K_0} is compact and does not contain 1. So there is η ∈ (0, 1/4) such that it does not meet [1 − 2η, 1 + 2η]. Let U_0 be the set of points at distance at most η from K_0. Two points of U_0 are within η of two points of K_0, so their distance differs by at most 2η from a distance in K_0 and is not 1.

Let Λ = (s+2)Z^d, K = K_0 + Λ, U = U_0 + Λ. The set U_0 lies in a cube of side s + 2η. Two points of U in different translates of U_0 differ in some coordinate by at least (s + 2) − (s + 2η) = 2 − 2η > 1. So U avoids 1. The density of K is |K_0|/(s+2)^d ≥ m_1(R^d) − 4ε ≥ δ. ∎

The argument is that of Galán's lemma on periodic sets (section "The upper bound and the corollaries" of the manuscript quoted in Section 5).

## 3. The covering lemma

**Lemma 2.** Let Λ be a lattice in R^d and K ⊂ U measurable Λ-periodic sets such that U avoids the distance 1 and every point at distance at most η > 0 from K lies in U. Let δ > 0 be the density of K, and let X be a set of M points such that every point of R^d is at distance at most η from a point of X + Λ. Then for every r ≥ 1 and every set D of r positive numbers

  χ(R^d, D) ≤ N := ⌊ δ^{−r}·r·log M ⌋ + 1.

*Proof.* Let P be a fundamental parallelepiped of Λ. Choose N·r independent uniform random vectors t_i^{(j)} ∈ P (1 ≤ i ≤ r, 1 ≤ j ≤ N). For p = (p_1, …, p_r) ∈ X^r and a fixed j, the probability that p_i ∈ K + t_i^{(j)} for all i is δ^r, because each p_i − t_i^{(j)} is uniform modulo Λ and the coordinates are independent. The probability that this fails for all j is (1 − δ^r)^N ≤ e^{−Nδ^r} < M^{−r}. There are M^r points p. So we can fix vectors t_i^{(j)} for which

 (1) for every p ∈ X^r there is j with p_i ∈ K + t_i^{(j)} for all i.

Now let D = {a_1, …, a_r} and define

  C_j = { x ∈ R^d : x/a_i ∈ U + t_i^{(j)} for i = 1, …, r }.

*C_j avoids D.* If x, y ∈ C_j and |x − y| = a_i, then x/a_i − t_i^{(j)} and y/a_i − t_i^{(j)} are two points of U at distance 1, a contradiction.

*The sets C_j cover R^d.* Let x ∈ R^d. For each i choose p_i ∈ X and λ_i ∈ Λ with |x/a_i − (p_i + λ_i)| ≤ η, and take j from (1). Then p_i + λ_i − t_i^{(j)} ∈ K and x/a_i − t_i^{(j)} is at distance at most η from it, so it lies in U. This holds for all i, so x ∈ C_j.

Give x the first colour j with x ∈ C_j. This is a proper colouring of G(R^d, D) with at most N colours. ∎

The vectors t_i^{(j)} do not depend on D: one choice serves all sets of r distances.

*Proof of Theorem 1.* Take K, U, η, Λ from Lemma 1 and a finite set X as in Lemma 2 (it exists because R^d/Λ is compact). Lemma 2 gives F_d(r) ≤ δ^{−r}·r·log M + 1 with M independent of r. So limsup F_d(r)^{1/r} ≤ 1/δ for every δ < m_1(R^d). ∎

## 4. Explicit constants in the plane

We use Croft's periodic set (1967). Let h = 0.48277, s = 1 + 2h, and let u_0, u_1, u_2 be the unit vectors at angles 0°, 60°, 120°. Put

  T = { x : |x| < 1/2 and |x·u_k| < h for k = 0, 1, 2 },

an open disc of diameter 1 cut by a regular hexagon, and let Λ be the lattice generated by s·u_0 and s·u_1.

**T + Λ avoids the distance 1.** Two points of the same tile are at distance less than 1. Let x ∈ T + v and y ∈ T + w with v − w = s(a·u_0 + b·u_1) ≠ 0. The numbers (v − w)·u_k/s are a + b/2, a/2 + b and (b − a)/2. They are multiples of 1/2 and the sum of their squares is (3/2)(a² + ab + b²) ≥ 3/2. If all three were smaller than 1 in absolute value, the sum would be at most 3/4. So |(v − w)·u_k| ≥ s for some k, and |x − y| ≥ |(x − y)·u_k| > s − 2h = 1.

**Density.** Let A be the area of T. Since √3/4 < h < 1/2, the hexagon cuts six disjoint caps off the disc, and

  A = π/4 − 6·( (1/4)·arccos(2h) − h·√(1/4 − h²) ).

The density of T + Λ is δ_0 = A/((√3/2)s²) = 0.2293647…, and 1/δ_0 < β = 4.35987 (program `check_constants.py`, two independent methods).

**Margin.** For 0 < η < h let T_η = { x : |x| < 1/2 − η, |x·u_k| < h − η }. Every point at distance at most η from T_η is in T. T_η is the inner parallel set of the convex set T, so its area is at least A − η·per(T). T lies in a disc of diameter 1 and is convex, so per(T) ≤ π. With ρ = π/A the density of T_η + Λ is at least δ_0(1 − ρη).

**Net.** The lattice (1/m)Λ is hexagonal with minimal distance s/m, so every point of the plane is at distance at most s/(m√3) from it. It has M = m² classes modulo Λ. It suffices that m ≥ s/(√3·η).

*Proof of Theorem 2.* Given r, let η = 1/(ρ(r+1)) and m = ⌈s/(√3η)⌉ = ⌈c(r+1)⌉ with c = sρ/√3 < 4.65. Then η < h, m < 4.65(r+1) + 1 ≤ 5r + 6, and the density δ of T_η + Λ is at least δ_0·r/(r+1). Lemma 2 for d = 2 with K = T_η + Λ and U = T + Λ gives

  F_2(r) ≤ (1 + 1/r)^r·δ_0^{−r}·2r·log(5r + 6) + 1 < 2e·r·log(5r + 6)·β^r + 1 < 6·r·log(5r + 6)·β^r,

because (6 − 2e)·log 11·β > 1.

For r = 11 take η = 1/200 and m = 227. The density of T_η + Λ is 0.2247205…, computed with the same area formula for radius 1/2 − η and apothem h − η, and Lemma 2 gives F_2(11) ≤ 1 617 139 293 < 7^11. Since F_2(r+1) ≤ 7·F_2(r), we get F_2(r) < 7^r for all r ≥ 11.

Finally 6r·log(5r+6)·(β/5)^r is smaller than 1 at r = 60, and the ratio of consecutive terms, (1 + 1/r)·(log(5r+11)/log(5r+6))·(β/5), is decreasing in r and smaller than 1 at r = 60. So L(r) < 5^r for r ≥ 60. ∎

## 5. The growth rate

Lower bounds used, none of them ours:

* d = 2: for every r there is a set D of r positive integers with χ(R², D) ≥ m_1(R²)^{−r}. This is Corollary "Many distances" in S. Galán, *Measurable density bounds hold for all colourings of the plane with algebraic forbidden distances* (version 8, 11 October 2026). H. Bass states F_2(r) ≥ m_1(R²)^{−r} and F_3(r) ≥ m_1(R³)^{−r} (*Monochromatic distances in finite colorings of the plane*, 14 October 2026), and C. Crocker has them up to an arbitrarily small loss in the base, conditionally on the theorem of OpenAI (Zenodo, 10 October 2026). All three rest on Theorem 2.3 of OpenAI's *The Euclidean plane is not five-colorable* and on Bukh's theorem that m_D(R^d) → m_1(R^d)^r when the ratios of consecutive distances in D tend to infinity.
* d ≥ 4: sup over |D| = r of χ(R^d, D) is at least m_1(R^d)^{−r} (J. Davies, arXiv:2610.12301, with Bukh's theorem).
* d = 3: Bass, as above.

*Proof of Theorem 3.* These bounds give F_d(r)^{1/r} ≥ 1/m_1(R^d) for every r, and Theorem 1 gives the opposite inequality for the limsup. For d = 2, L(r) = F_2(r) by the de Bruijn–Erdős theorem. The numerical bounds are m_1(R²) ≤ 0.2470 (Ambrus, Csiszárik, Matolcsi, Varga, Zsámboki, arXiv:2207.14179), with 1/0.2470 > 4.0485 (Galán's repository has since October 2026 the unrefereed bound m_1(R²) ≤ 0.24353, which would give 4.1062), and m_1(R²) ≥ δ_0 (Croft's set). ∎

## 6. Remarks

1. **What was known in one line.** The product of seven-colourings gives 7^r. The fractional chromatic number of G(R², D) is at most m_1(R²)^{−r} (random translates; Bukh and Galán have m_D(R²) ≥ m_1(R²)^r). With Lovász's inequality between the fractional and the ordinary chromatic number this gives at most m_1(R²)^{−r}(1 + log n) colours for n points. That bound grows with n and says nothing about L(r). Lemma 2 removes the dependence on n: the net lives in a product of r tori and has only M^r points, whatever D is. The covering lemma for one distance (periodic set with a margin, finite net, random translates) is in Davies, arXiv:2612.00608, after Prosanov, arXiv:1610.02846; the general idea goes back to Rogers and to Erdős and Rogers. Ours is the version for r distances in a product of r tori, which makes the bound uniform in the distances.
2. **What is not determined.** The number m_1(R²) is not known. We do not know whether F_2(r)·m_1(R²)^r is bounded by a power of r: in Lemma 1 the margin η depends on δ in an unspecified way as δ → m_1(R²).
3. For small r the bound is useless: Lemma 2 with the sets of Section 4 beats 7^r only from r = 11 on.
