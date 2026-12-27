# Notes, Problem 706 (27 December 2026)

## Selection
ops/mm.py 706: open for partials, 0 counted, 0 set aside. No submission on erdosproblemaday.com; the site has a working report (upper bound 7^r there). The plasma-ai wiki marks the polynomial question as answered in the negative and says that "Estimate L(r)" names no target; the community database has it open. Our result concerns the estimate of L(r), not the polynomial question.

## Searches
* ops/ghtree.py 706: grandchallenge/MATH-PROGRAMME (explanatory note; lists "improve 7^r" under what remains), plasma-ai/erdos, lefttosolve2/open-math-agents (Lean, negative answer), rjwalters/lean-genius. ops/ghprior.sh 706: also Javilop/erdos-706-verification (2^r <= L(r) <= 7^r in Lean), Ghuffy1/erdos-706-lean, miraleung/formal-conjectures-proofs, outsidetext/euclidean-chromatic-transfer, daedalus/alphaproof-nexus.
* GitHub code search for 4.36^r and for 1/m_1 with 706: nothing.
* ops/ztitle.py 706 and ops/zfile.py 706: one relevant record, 10.5281/zenodo.24971968 (Henriksson: more than 2^r colours for distances with ratios at least 16). No upper bound.
* ops/prior.py (DataCite) with three phrases: nothing relevant. OpenAlex answered HTTP 429.
* arXiv API: forbidden distances, multiple forbidden distances, excluded distances, avoiding unit distances, Hadwiger-Nelson with distances, measurable chromatic number, distance graphs (September to December 2026). Web search, two queries.
* erdosproblems.com was not opened (its robots file excludes AI agents). The luminaryoddities list was not searched successfully.

## Sources read for an upper bound better than 7^r (none has one)
* Galan, forbidden-distances.tex, version 8: Corollary "Many distances" (chi >= m_1^{-k}; sup of fractional chromatic numbers = m_1^{-k}) and Corollary 706 (4.0485^r < L_2(r) <= 7^r). THIS IS THE CLOSEST PRIOR WORK: the fractional statement is his; we add the step to the ordinary chromatic number.
* Howe, Huffman, Kohlmeyer, Kruer, erdos_706_full.tex (hexagon:2611.00779, version 1): 7^r.
* Bass, Monochromatic distances in finite colorings of the plane, paper.tex: F_2(r) >= m_1^{-r}; no upper bound.
* Crocker, Zenodo 23633577 (version 2 of 23273952): 4.04^m <= chi <= 7^m.
* Davies, arXiv:2610.12301: F_2(k) <= 7^k; sup chi_D(R^d) >= m_1(R^d)^{-k} for d >= 4. The "simple probabilistic argument" there is for one distance and d to infinity; it uses independent random sets and a net.
* Bukh, arXiv:math/0703856: "The only known upper bound" is the product bound.
* Naslund, arXiv:2205.12312: (3+o(1))^{mn} for n to infinity. arXiv:2608.05860 (22 December 2026): product bound (3 sqrt 3/2 + o(1))^{mn}.
* arXiv:2610.24803 (Avoiding Distances): large subsets that avoid k distances; no colourings with many distances.

## Checks
* Constants verified twice (interval arithmetic; rational arithmetic with a different area formula).
* Construction carried out for r = 1, 2, 3, with all net points checked, and the colouring tested on 60000 points and 60000 pairs per distance, seven distance sets.
* Altered copies that fail, as they should: beta = 4.35986; r = 10 instead of 11; constant 5 instead of 6; apothem 0.48377; lattice spacing reduced by 0.01; disc radius 0.52; net 3 and 1.2 times too coarse; margin eta/2; a third of the translates. The first version of check_covering.py did not detect the coarse net; a direct check of the net radius and of the margin was added for that reason.

## Doubts
* The upper bound is a short argument with classical tools. A specialist may call it a corollary of Galan's fractional statement. We found it nowhere, and the papers of October to December 2026 still give 7^r.
* The limit uses the lower bound of Galan and Bass, unrefereed, which depends on OpenAI's theorem on the plane (they say that it is formalised in Lean; we have not built any of it). Theorems 1 and 2 do not depend on it.
* Croft's paper (1967) was not opened. The set and its density are derived in PROOF.md.

## After the referee's report (27 December 2026, a second Claude agent with its own programs)
* No mathematical error. It re-derived all statements, recomputed the constants with 50 digits (area by two integrations), checked the inequality of Theorem 2 for
  r <= 8000 and carried out the covering for r = 1 and r = 2 with the net of Theorem 2 and five distance sets.
* Missed by our searches and now credited: Davies, Colouring Euclidean spaces, arXiv:2612.00608 (1 December 2026), whose proof is our Lemma 2 for one distance, and
  Prosanov, arXiv:1610.02846. Applied directly to a set D of distances, that covering needs a net that depends on the ratios in D; the product of r tori removes this.
* Bass writes that by Bukh's theorem the optimal base for widely separated distances is 1/m_1(R^2); in context this concerns densities. Close prior work.
* Its opinion: a real but modest partial result on "estimate L(r)"; a specialist may call the step routine.
