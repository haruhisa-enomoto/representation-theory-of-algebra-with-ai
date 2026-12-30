# Multiplication by the path residue and the quotient by finite loop modules

Date: 2026-12-06T15:44:49+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

A finite path presentation often has two copies of the ordinary extension groups in its singular mapping spaces. There is a single class whose multiplication gives the entire second copy, simultaneously on all coefficient pairs. Over a rational field this identifies the higher products as well. Outside the finite-total case the failure of this identification is computed by a second, explicit quotient category.

Work over a characteristic-zero field k. Let B be a pointed finite 2-connected space whose double-loop homology is finite in total and nontrivial in positive degrees. Put A=C_*(ΩB;k), and write D for k-linear dual. The rational homotopy of B has r odd generators of degrees dᵢ. Its Poincaré dimension for k-coefficients is m=Σdᵢ, and the top degree of H_*(Ω²B;k) is t=Σ(dᵢ−2). Write s=m−t−1=2r−1. The same proof applies whenever the two indicated Frobenius and Gorenstein conditions in the [two-dual theorem](2026-12-06-153609-duality-and-singular-extensions-for-path-fibers-over-nonformal-bases.md) hold, s is positive and odd, and A is degreewise cohomologically finite with H⁰A=k.

For a finite simplicial X, f:X→B and two finite local systems U,V, let O_f(U,V) and S_f(U,V) denote the ordinary and singular mapping complexes of their path-fiber modules. Thus O_f(U,V) is the cochain complex on the homotopy fiber with coefficient L=Hom_k(U,V). The modules in this statement all lie over a single ordinary finite-dimensional algebra for each f. Choose an orientation of both dualizing lines.

**Theorem.** There is a central class e of degree s from the universal path presentation over B. Let e also denote its pullback along any f. Ordinary-to-singular comparison and multiplication by e give a functor on marked dg categories and a map on each pair

    O_f(U,V) ⊗ Λ(e)  →  S_f(U,V).

This pair map is an equivalence if and only if O_f(U,V) has finite total cohomology. In particular, on any full family with this condition for all pairs, passage to the singular category is precisely extension of the cochain scalars by the cohomology of an odd sphere. This includes composition and all higher associative operations. The class depends on the chosen normalization of the orientation. The assertion is about the path-fiber presentation.

There is also a description of the cone for every pair. Form the perfect A-module P=f_!(L*) as in the two-dual theorem. Let C be per(A)/thick(k), the enhanced quotient of perfect A-modules by the trivial module. In this setting thick(k) is the category of all A-modules of finite total k-cohomology. Then

    cofib( O_f(U,V) ⊗ Λ(e) → S_f(U,V) ) ≃ RHom_C(P,A)[t+1].

All mapping complexes refer to the indicated enhancements. The cone formula is a statement about complexes. The source map in this formula is the map preserving composition in the theorem.

## The class acts before the input map is chosen

Over b∈B let D_b be the space of paths from the basepoint to b. In the category of proper modules over the linearized path category of D_b, tensor products are pointwise tensor products of local systems of complexes. The perfect modules form a tensor ideal. Indeed, tensoring the representable at x by a proper system T is equivalent to tensoring that same representable externally by the perfect k-complex T(x): use transport along the universal path from x on each path space. The assertion then passes to finite cones and retracts. The enhanced singular quotient consequently inherits the symmetric monoidal tensor product. Equivalently one can apply the universal property of the exact localization successively in the tensor variables. Transport of fibers respects these structures.

The ordinary and singular endomorphisms of the constant system on D_b therefore assemble into local systems of commutative derived algebras on B. Denote them by O and S. The map O→S is multiplicative. The fiber comparison already proved, with the point-induced A and the coinduced DA viewed as systems on B, gives a triangle of systems

    A[t] → O ≃ DA → S → A[t+1].

For the coinduced identification, take the dual of the chains of paths from the basepoint and reverse a path to identify it with paths to the basepoint; transport on cochains uses inverse transport. Sections of O over B are C*(PB)≃k. Sections of A are RHom_A(k,A), with their only cohomology k in degree m. Hence the boundary identifies Hˢ(B;S) with this orientation line. Choose e mapping to its generator.

Since s is odd, the free commutative derived k-algebra on one class in this degree is represented by the ordinary exterior algebra. Indeed symmetric powers are exact in characteristic zero and the square of an odd free generator vanishes. A cocycle for e thus gives a map Λ(e)→RΓ(B;S) of commutative derived algebras. Pullback and the central action of endomorphisms of the tensor unit give the claimed maps on coefficient pairs and make them compatible with all compositions. Transporting along the fully faithful enhancements used for scalar shortening gives these same operations on the ordinary finite-algebra marks. No symmetric monoidal structure on all modules over that ordinary algebra is required.

## The orientation gives cellular approximation

Multiply local ordinary scalars by the global section e, and then take the boundary of the triangle. Upon shifting the source back this is a morphism of A-modules

    α : DA → A[m].

Applying RHom_A(k,−) gives an equivalence. On global sections its value on the scalar 1 is the boundary of e, precisely the chosen generator in degree m of RHom_A(k,A). Both sides of this new comparison have scalar cohomology in degree zero only.

The source DA belongs to the localizing subcategory generated by k, which allows arbitrary direct sums as well as cones. Its cohomology lies in nonnegative degrees and is finite in each degree. Each finite upper truncation is in thick(k), by the finite Postnikov filtration and H⁰A=k, and the filtered colimit of these truncations is DA. Thus α is the k-cellular approximation of A[m]: its cone is right orthogonal to k in every degree and its source is generated by k. This identifies the topological residue action with the usual cellular duality map. [Dwyer–Greenlees–Iyengar, §4, cellular approximation](https://arxiv.org/abs/math/0510247v1)

Return to f and L. The map from O_f to S_f is obtained by applying RHom_A(P,−) to O→S. This follows either by the adjunction for f_! or by transporting L in each chart and taking sections, as in the two-dual theorem. The composite of the second summand O_f[−s] with the boundary to RHom_A(P,A)[t+1] is RHom_A(P,α)[−s]. Taking the cone of the full two-summand map consequently gives RHom_A(P,cofib α)[−s]. This argument uses the boundary of the actual universal triangle, so the chosen e gives the result on multiplication as well as on the underlying groups.

The trivial A-module is perfect since B has finite CW type. Localization of D(A) by the localizing subcategory generated by k therefore induces on the perfect objects the small quotient by thick(k), up to retracts. Its right-local representative of A[m] is cofib α. Hence the last displayed cone is RHom_C(P,A)[t+1]. For the compact localization comparison see [Keller, *On differential graded categories*, the equivalence of compact and derived localization, source lines 1644–1667](https://arxiv.org/abs/math/0601185v5).

If ordinary cohomology is finite in total, P is in thick(k), hence the cone vanishes. Conversely, if the full two-summand map is an equivalence, all shifted maps from P to A in C vanish. The image of A generates C by finite cones, shifts and summands. Thus all maps from P to itself vanish, including its identity. The kernel of the quotient is thick(k), so P has finite total cohomology. One may also see the necessity from the two duals: RHom_A(P,A) is bounded above for every perfect P, whereas DP is bounded above only when P is bounded below.

The obstruction itself can be expressed over one finite ordinary algebra. Take the incidence algebra of a finite simplicial model of B. Let T be the direct sum of the cokernels of the face-arrow maps between representables, and let U₀ be the constant module. Quotienting its bounded derived category first by T gives per(A) up to retracts. The image of U₀ is the constant path module k, by extension along the localization of faces to paths. Hence quotienting once by the single ordinary module T⊕U₀ gives C up to retracts, with the same mapping complexes on the displayed objects. The free A and the endpoint P are represented respectively by a chosen face projective and an induced finite face complex. This gives an ordinary finite-algebra test for the failure of multiplication by e. [Face localization and endpoint induction](2026-12-06-120028-finite-fundamental-groups-and-all-degree-path-pullbacks-in-ordinary-derived-quotients.md)

## Products one can read off

Let B₀ be the unit S⁵-bundle over S³×S³ with nonzero rational Euler class described in the two-dual note. For the bundle projection f:B₀→S³×S³ the fiber cochains are Λ(v₅). The comparison identifies the full rational singular algebra with Λ(v₅,e₃). In particular the old fiber class multiplied by the universal class gives a generator in degree eight. For the projection B₀×B₀→B₀ the ordinary cochains have a nonzero triple Massey product. The singular cochains are equivalent to C*(B₀)⊗Λ(e₅); the original class and its e₅-multiple are independent, and the retraction e₅↦0 detects the nonzero original operation. The same argument retains any higher cochain operation on a finite-total pair where it is defined, with the usual change of indeterminacy on extension of scalars.

Already the point inclusion into S³ illustrates the boundary of the theorem. Its ordinary cohomology is k[u₂]; its local singular cohomology is k[u₂,u₂⁻¹]. The degree-one universal residue restricts to zero in this fiber. The missing negative Laurent powers and the killed e-multiples are both detected by the cone formula. [The one-variable chart calculation](2026-12-06-114618-singular-maps-by-descent-and-the-punctured-space-of-path-variables.md)
