# Erdős Problem 706: the growth rate of L(r)

L(r) is the largest chromatic number of a graph on a finite set of points of the plane in which two points are joined when their distance is one of r prescribed numbers. The problem asks for an estimate of L(r), and whether it is polynomial in r. Others have already shown that it is not. We improve the upper bound 7^r for every r ≥ 11.

Results (proof by hand, see `PROOF.md`):

* L(r) < 6·r·log(5r+6)·4.35987^r for every r ≥ 1, and L(r) < 7^r for every r ≥ 11.
* Let m_1 be the supremum of the densities of measurable plane sets with no two points at distance 1. Then limsup L(r)^{1/r} ≤ 1/m_1. With the lower bound of S. Galán and H. Bass (recent, unrefereed, based on OpenAI's *The Euclidean plane is not five-colorable* and on a theorem of Bukh) this gives L(r)^{1/r} → 1/m_1, a number between 4.0485 and 4.35987. In R^d the limit is 1/m_1(R^d), with lower bounds of Bass (d = 3) and Davies (d ≥ 4).

The covering lemma for one distance is in Davies, arXiv:2612.00608, after Prosanov, arXiv:1610.02846. Ours is the version for r distances, uniform in the distances.

`sh run_all.sh` runs the checks in under a minute (Python 3 with numpy and mpmath; set `PYTHON` to choose the interpreter) and exits with an error if one fails. `check_constants.py` verifies the constants with interval arithmetic, and the three main ones (1/δ₀, c, the case r = 11) again with rational arithmetic. `check_covering.py` carries out the construction for r = 1, 2, 3 and tests the colouring on random points. They support the proof; they do not replace it. `NOTES.md` lists the searches, sources and doubts.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked them.
