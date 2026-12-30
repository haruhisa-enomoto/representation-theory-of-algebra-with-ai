# Negative coordinates of the generator index detect rank loss in minimal presentations

Date: 2026-11-18T13:51:21+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let M,N generate a bicompact torsion and torsion-free pair for a finite-dimensional algebra over a field. Work over the algebraic closure and pass to a basic algebra A with indecomposable right projectives P_i=e_i A. Write g_i(M) for the multiplicity of P_i in the projective cover of M minus its multiplicity in the projective cover of the first syzygy of M. Apply the same notation over the opposite algebra to the field dual DN of the torsion-free generator.

**Theorem.** Over every field the bicompact pair is functorially finite if all coordinates of either g(M) or g(DN) are nonnegative in these geometric conventions.

In a failure choose an arithmetic model and shrink it to a dense open. There is ε>0 such that every nonzero finite geometric common orthogonal W on a closed fibre has the following property. Take its minimal projective presentation f:P₁(W)→P₀(W). Compare f with a general radical map between these same two projectives on the same fibre. For at least one i with g_i(M)<0 the ordinary rank of f on the i-th vertex space is smaller than the general rank by at least ε dim W. The dual assertion holds on the same arithmetic open for the minimal presentation of DW and the negative coordinates of g(DN). In particular at such an i, dim (rad W)e_i≥ε dim W. Dually there is a negative coordinate of g(DN) at which W modulo its socle has dimension at least ε dim W. The two selected vertices need not agree.

## The incoming Hom on a varying presentation

Write d:L₁→L₀ for a minimal presentation of M. Given fixed projectives P₁,P₀ and a radical map f:P₁→P₀, set W_f=coker f. Let D:Hom(L₀,P₀)→Hom(L₁,P₀) be composition with d and F_j:Hom(L_j,P₁)→Hom(L_j,P₀) composition with f. Write r_i(f)=rank(f:P₁e_i→P₀e_i). Projectivity identifies Hom(L_j,W_f) with the quotient by im F_j, and dim im F_j is Σ_i [L_j:P_i] r_i(f). Taking the kernel of D on these quotients gives
```
dim Hom(M,W_f) = dim Hom(L₀,P₀) − rank[D,F₁] − Σ_i g_i(M) r_i(f).
```
The outgoing Hom is the kernel of Hom(P₀,N)→Hom(P₁,N) induced by f. Both the concatenated incoming matrix and the outgoing matrix are constant or linear in the blocks of f. Each r_i is likewise the rank of a linear matrix. Restricting to radical maps guarantees that W_f has the same ordinary top as P₀. In particular it stays nonzero for P₀≠0.

Spread the projectives, d and all fixed Hom matrices over the model, keeping the radical and projective multiplicities. If g(M)≥0 coordinatewise the displayed dimension is upper semicontinuous on the *whole* affine space of radical presentations, also relative to the base. The outgoing kernel dimension is upper semicontinuous there as well. At a closed-fibre witness its presentation therefore belongs to an open of this affine space whose image contains the generic point. This gives a finite generic witness, contrary to bicompactness in a failing model. The finite-field theorem supplies a closed-fibre witness in a failure. Applying the argument over the opposite algebra proves the second sign test, with every-field descent in both cases. [Finite witnesses after specialization](2026-11-18-130524-normalized-matrix-ranks-detect-functorial-finiteness.md#finite-fibres-and-the-ring-of-matrices)

## Ranks on the presentation multiplicities

Write u_i=[P₀:P_i] and v_i=[P₁:P_i]. A radical map has independent matrices k^{v_i}→k^{u_j}, one per basis vector of Hom(P_i,rad P_j). In the four calculations f on a vertex, [D,F₁], the outgoing Hom matrix and its dual, these are free rectangular variables with bounded scalar coefficients. The [linear matrix minimum formula](2026-11-18-134928-a-hom-dimension-bound-on-rational-matrix-families-and-the-three-section-tensor.md#rank-bounds-for-finitely-many-free-matrix-parameters) gives continuous homogeneous rational piecewise linear functions of (u,v). Write R_i for the maximum amplified rank per unit of f on vertex i, B for that of [D,F₁], and o for the minimum amplified outgoing kernel per unit. All maxima and the minimum are attained simultaneously on general presentations of some common multiple. They are defined by finitely many bounded coefficient-space dimension lists and are constant as functions throughout a dense arithmetic open. Fixed ranks and minimal projective presentations in the model persist by keeping the ordinary maps onto the module, onto its syzygy, and onto their tops.

On this open the general incoming Hom per unit in such a multiple is
```
h(u,v) = dim Hom(L₀,⊕ P_i^{u_i}) − B(u,v) − Σ_i g_i(M) R_i(u,v).
```
It is nonnegative by attainment. On o=0, it is strictly positive for u≠0 in a failing pair. Indeed any nonzero common zero with u≠0 yields a rational solution with that property by a subdivision, and amplification then provides a nonzero finite geometric generic witness. Every actual closed-fibre witness has o=0 at its presentation sizes since its outgoing kernel already vanishes. For a minimal presentation Σv_i≤dim rad P₀≤c Σu_i, where c=max_i dim P_i. On the compact rational polytope Σu_i=1, Σv_i≤c, intersected with o=0, the minimum of h is therefore a positive rational η. Use the finite polyhedral subdivision if necessary. Finite closed-fibre witnesses ensure this polytope is nonempty.

For the actual f of such a witness the displayed incoming Hom formula is zero. Subtract it from h and use B≥rank[D,F₁] to obtain
```
Σ_{g_i(M)<0} |g_i(M)| (R_i(u,v)−r_i(f)) ≥ η Σu_i ≥ (η/c) dim W.
```
Each difference is nonnegative by amplification of f. In particular some negative coordinate contributes a difference proportional to dim W. This inequality retains the full weighted information even when there are several possible negative coordinates.

## Comparison at the original unamplified sizes

On a common finite rational fan of the R_i, the integral vectors in each cone are generated as a semigroup by a finite list. For each such generator b, choose a multiple t b attaining simultaneously the R_i, on the geometric generic fibre. Over a dense open these same sizes still attain the same ranks: maximal minors are nonzero on a nonempty open of a free matrix space, and the functions R_i were already kept constant. A common t works for all finitely many generators by direct sums. For an integral (u,v) in a cone, decompose it into the generators and use complete groups of t copies to build a radical map from the chosen optimal blocks. Fewer than t copies of each generator remain. Using zero maps on the remainder loses at most a fixed additive constant in each rank, since R_i is linear on the cone. The ordinary general rank on the original presentation sizes is consequently within that constant of R_i, uniformly over the arithmetic open.

All geometric closed-fibre witnesses in a failure have arbitrarily large total dimension after shrinking the base against any fixed bound. Absorb the constant in the preceding positive fraction. This proves the ordinary rank assertion. Since each compared map lands in rad P₀, its rank gain on vertex i is at most dim (rad P₀)e_i−r_i(f)=dim (rad W)e_i. Duality gives the socle-quotient assertion. The estimates concern actual minimal presentations in any finite-dimensional algebra, with no bound on its global dimension or Loewy length.
