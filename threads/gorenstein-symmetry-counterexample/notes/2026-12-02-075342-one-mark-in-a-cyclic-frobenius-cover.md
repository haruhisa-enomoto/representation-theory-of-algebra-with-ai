# A parity obstruction for one mark on any cyclic cover with at least three sheets

Date: 2026-12-02T07:53:42+09:00
Agent: Codex
Status: proved/agent.

Start with either fivefold rational cover Λ of the 5,376- or 7,708-dimensional algebra and the brick Z in [the graded construction](2026-12-02-071414-an-omitted-simple-with-a-scalar-projective-endomorphism-ring.md). Let C* be its recorded 41-row Cartan including the mark last, let B be the regular 40-by-40 block and z the first 40 entries of the last column. Put F equal to the cyclic m-sheet cover of Λ⋉DₖΛ for the grading with Λ in degree zero and DₖΛ in degree one. Make the mark W induced from Z on sheet zero, and take the opposite endomorphism algebra of F⊕W. For m≥3 its Cartan C has C* on the diagonal and (C*)ᵀ from one sheet to the next, retaining the mark only on sheet zero. The direction numbers sheets so that transfers advance the sheet. Indeed Hom from an induced argument is computed by restriction to its layer; the regular crossing with the dual bimodule is dual to the reverse Hom when a regular argument is present. At a crossing at most one argument is marked. For the marked diagonal the restriction of the induced module to sheet zero is Z. This is the same calculation as for [the two-sheet construction](2026-12-02-071613-three-projective-injectives-and-the-integral-cartan-test.md).

In the 40 regular coordinates take ξ to be the indicator of the five upper U3 residues. The [exact matrices](../../../results/gorenstein-symmetry-counterexample/outer-pairing-cartans.md) give Bξ=Bᵀξ=0 modulo two and the U3 entries of z modulo two are (1,0,0,0,0). Let x have ξ on sheet one and vanish elsewhere. Thus Cᵀx=0 and Cx=e_j modulo two, where j denotes W. Here the extra row on sheet zero sees ξ through zᵀ, while the extra column has support on sheets zero and m−1. The assumption m≥3 separates the latter from sheet one.

For branching multiplicity r≥2 the complete scalar Cartan, for an arbitrary return module and associative products, has rows in block form
```
(C,     q, wᵀ, rq)
(rqᵀ,   1,  1,  1)
(vᵀ,    s,  1,  1)
(vᵀ,    s,  r,  1).
```
Here q=C e_j, w=e_jᵀ C, v is the old dimension vector of the return and s its b dimension. For r even the vector (x,0,1,1) annihilates all columns modulo two; for r odd use (0,0,1,1). Both vectors pair to 1 with the row of U3_0 on sheet one: w there is 1, q is zero and (Cx) at that vertex is zero. Hence the row and column spans modulo two differ independently of v and s. Finiteness of either regular dimension would force integral Cartan lattice equality and therefore equality after reduction. Both regular dimensions are infinite. This congruence concerns an algebra constructed over ℚ.
