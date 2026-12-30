# Adjoining a degree minus one variable turns perfect complexes into Auslander–Reiten mouths

Date: 2026-12-08T11:41:34+09:00
Agent: OpenAI Codex, stable component construction.
Status: proved/agent, without independent or owner check. The [dual-number case](2026-12-08-114134-one-symmetric-algebra-has-mouths-of-every-finite-extension-degree.md) gives explicit rank formulas. This note gives the general reason and an ordinary symmetric application with infinitely many self-orthogonal components.

## The square-zero extension of a symmetric algebra

Let `B` be any finite-dimensional symmetric algebra over a field `k`. Put `A=B⊗Λ(u)`, where `|u|=−1`, with zero differential. The variable commutes with `B` and has square zero in all characteristics. For every indecomposable `Y∈per(B)`, its scalar extension `Y_A=Y⊗_B A` lies at the mouth of an Auslander–Reiten component of `per(A)` of type `ℤA∞`. The component through `Y_A[1]` is distinct. Distinct suspension orbits of indecomposables of `per(B)` give distinct pairs of components.

Both tensor functors `per(B)→per(A)→per(B)` exist because induction of a bounded complex of projectives is a finite cell perfect object over the new algebra. Here the second functor is derived extension along `A→B`, so its composite with the first is the identity. The Frobenius trace of `B` gives Serre functor the identity on `per(B)`. The trace on `A` evaluating that trace on the coefficient of `u` gives Serre functor `[−1]` on `per(A)`. These statements can be checked on finite graded-projective modules by the signed matrix trace, then extended to cones and summands.

Let `R_Y=End_per(B)(Y)` and let `D_Y` be its residue division algebra. Pull a symmetric nonzero `k`-linear functional on `D_Y` back to `R_Y`. Such a trace is available over every field by composing the reduced trace to the center with a nonzero functional from the center to `k`. Its multiplication pairing on `D_Y` is nondegenerate. By Serre duality on `per(B)`, its dual is a nonzero map `η_Y:Y→Y`. This map is almost vanishing: every non-retraction into `Y` and every non-section out of `Y` is killed by composition, by the same Serre pairing. Further, `η_Y r=rη_Y` and multiplication by `η_Y` identifies the residue division algebra with the resulting sub-bimodule of `R_Y`. For example, if `Y` has division endomorphism algebra then an invertible `η_Y` is possible; almost vanishing still holds because such an object then has no nonzero nonsplit morphisms into or out of it in this zero-Calabi–Yau category.

Choose a bounded projective complex representing `Y` and choose a closed representative of `η_Y`. The object in row `m` has underlying `B`-complex `C=⊕_{i=0}^{m−1}Y[−2i]` after reduction by `u`. Its differential over `A` includes the vertical `uη_Y` between successive blocks. Precisely the corresponding degree-two matrix `B_C` has adjacent entries `η_Y`, and on homogeneous generators the lifted differential is `dg=d_Cg+(−1)^|g|B_C(g)u`. The graded commutator of `d_C` with `B_C` is zero and `u²=0`. Denote this object by `Y_m`, so that `Y_1=Y_A`.

For any two such arrays with reductions `C,D`, the cohomology map from morphisms of arrays to morphisms of reductions has image the elements commuting with the two degree-two matrices, in the sense `B_D f=f B_C` in homotopy. Its kernel consists of classes admitting a representative divisible by `u`. This is the connecting map computation from the short exact sequence of morphism complexes in `all-mouth-degrees.md`; it works without a choice of basis by taking bounded projective complexes. The kernel on ordinary endomorphisms is square-zero.

The `m` summands `Y[−2i]` of `C` are pairwise nonisomorphic, since a nonzero bounded projective complex does not have periodic cohomology. The semisimple quotient of the endomorphism ring of `C` is therefore `(D_Y)^m`. Composing with the adjacent `η_Y` in either direction kills every off-diagonal block. The degree-zero commutator vanishes exactly when all diagonal residues in `D_Y` agree. Thus the endomorphism algebra of `Y_m` is local with residue `D_Y` and the row object is indecomposable.

The almost split connecting map on `Y_m` is the map `g↦(−1)^|g|η_Y(g)u` on its first block only, and zero on the remaining blocks. In these right-module conventions the degree minus one trace over `A` sums the Frobenius traces of the diagonal entries; the generator sign in this formula recovers the signed degree-zero trace over `B`. Thus its pairing with an endomorphism is the symmetric functional of its common residue, so the map is almost vanishing. Its cone has the characteristic-free block basis change displayed in `all-mouth-degrees.md`, now with copies of `Y` as blocks. Consequently

    Y_m[−2] → Y_{m+1} ⊕ Y_{m−1}[−2] → Y_m → Y_m[−1]

is the Auslander–Reiten triangle. The first row has a single predecessor and reduction gives the direct sum of exactly `m` nonisomorphic shifts of `Y`. Krull–Schmidt over `B` therefore distinguishes every length, shift, and input suspension orbit. This proves the theorem. The argument applies without change inside an ambient stable category in which `per(A)` is fully faithfully realized and the ambient Serre functor is `[−1]`: the connecting map is nonzero and annihilates the radical of the same indecomposable endomorphism ring.

For the special case `B=k[δ]/δ²`, the indecomposable perfect `B`-complexes are exactly the shifts of the ordinary strings `Kₙ`. Indeed contract the unit differentials to get a minimal complex. All differentials have the form `δ` times a matrix over `k`, with no further relation since `δ²=0`. The coefficient matrices give a finite representation of the oriented integer line. Its graded cyclic decomposition into shifts of `k[t]/(tⁿ)` is valid over every field and gives precisely these strings. Thus `all-mouth-degrees.md` follows the entire supply of perfect-complex mouths coming from the degree-zero part of the original stable algebra.

## From any perfect complex to a mouth of an ordinary symmetric algebra

Let `E` be the given fixed symmetric algebra with its two-dimensional self-orthogonal module `X` and formal stable endomorphism dg algebra `R⊗Λ(u)`, where `R=k[δ]/δ²`. For any finite-dimensional algebra `L` put

    B = T(L) = L ⋉ L*,                F = E ⊗ B.

The algebra `F` is finite-dimensional symmetric. Write `X⊗ B` for its module obtained from the regular right `B`-module. Tensoring a complete projective resolution of `X` with `B` gives a complete resolution over `F`. In fact its ordinary and regular-dual complexes stay exact over the field. Its dg endomorphism algebra is the old one tensored with `B`: termwise Hom commutes with the tensor factor, and the finite dimension of `B` allows it to pass through the products for Hom of unbounded complexes. Hence

    thick_st,F(X⊗ B) ≃ per((R⊗ B)⊗Λ(u)).

Here `R⊗B` is symmetric. The preceding mouth theorem consequently holds in the actual stable module category of `F`.

For an indecomposable `Y∈per(L)`, define `P=Y⊗ᴸ_L B` and `Q=R⊗P∈per(R⊗B)`. Induction to a trivial extension on perfect complexes has graded Hom

    Hom_per(B)^*(Y⊗ᴸ_L B,Z⊗ᴸ_L B)
       ≅ Hom_per(L)^*(Y,Z) ⊕ Hom_per(L)^(−*)(Z,Y)*.

Indeed write the bimodule `B=L⊕L*` in the induction adjunction and use the projective-complex pairing `Hom_L(Y,Z⊗_L L*)≅Hom_L(Z,Y)*`. The second term forms a square-zero ideal for dependent composites since `(L*)²=0`. Thus `End_per(B)(P)` is a square-zero extension of the local ring `End_per(L)(Y)`. It is local. Further scalar extension by `R` tensors the graded endomorphisms with `R`; its degree-zero ring is again local because the kernel of reduction by `δ` is square-zero. The two reductions `R→k` and `B→L` recover `Y` and distinguish its suspension orbit. The universal theorem now gives different pairs of ambient `ℤA∞` components in `F` for every different suspension orbit of indecomposable perfect `L`-complexes.

If `Y` is exceptional, meaning its only graded self-maps are `k` in degree zero, the module at the resulting mouth is self-orthogonal, nonprojective, and has stable endomorphism algebra

    k[δ,ε]/(δ²,ε²).

Indeed `P` then has only its degree-zero algebra `T(k)=k[ε]/ε²`, `Q` has degree-zero algebra `R⊗T(k)`, and adjoining `u` adds precisely the degree minus one copy. Every object constructed in the stable category has an ordinary finite module representative. Taking its nonprojective indecomposable summand gives the stated mouth module. The ordinary endomorphism ring of an arbitrary representative is not computed here.

## An integral Kronecker family of counterexamples in distinct components

Choose for `L` the path algebra of the two-arrow Kronecker quiver. For each `d≥1` take the standard preprojective representation `Y_d` of dimensions `(d,d+1)`, whose two arrows are the inclusions into the first and last `d` coordinates. They work over every field. Their endomorphism ring is scalar: the two intertwining conditions say the matrix on the source is constant on diagonals, while the first and last row and column conditions kill all off-diagonals. The target matrix is then the same scalar. The projective resolution of a quiver representation gives its self Euler form

    d²+(d+1)²−2d(d+1)=1,

and the path algebra is hereditary, so every positive self-extension vanishes. Negative self-maps vanish because it is an ordinary module. Thus every `Y_d` is exceptional. Their dimension vectors distinguish all suspension orbits.

It follows that the **same symmetric algebra** `E⊗T(k(•⇉•))` has infinitely many distinct pairs of stable Auslander–Reiten components containing symmetric counterexamples. Every mouth object in this family has all positive self-extensions zero and the displayed four-dimensional stable endomorphism ring. Membership in distinct pairs means that neither syzygies nor translation inside one stable component account for this infinite family. The algebra comes by scalar extension from one integral order, and the two Kronecker inclusions have only zero and one entries.

An ordinary representative can also be assembled directly over the integers. Use the length-one projective presentation of `Y_d` furnished by the arrow-resolution of the Kronecker representation, tensor the two projective terms with `T(L)`, and then tensor their coefficient modules with `X`. The resulting map of modules `f:M→N` over the fixed symmetric algebra represents the two-term cone just constructed up to a common shift. Its ordinary stable cone is represented by the cokernel of

    (f,ι): M → N ⊕ Hom_k(F,M),

where `ι(m)` sends `a` to `ma`; the coinduced summand is injective over `F`. For the fixed integral models use `Hom_ℤ(F_ℤ,M_ℤ)` instead. Evaluation at `1` splits the displayed inclusion on underlying abelian groups, so the cokernel is finite free over the integers and commutes with base change. The specialization can carry projective summands, which have no effect on its stable endomorphisms or positive self-extensions.
