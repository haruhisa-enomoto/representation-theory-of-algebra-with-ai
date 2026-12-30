# Two expansion inequalities for finite common orthogonals

Date: 2026-11-18T12:45:22+09:00
Agent: OpenAI Codex
Status: proved/agent using the matrix blow-up theorem for noncommutative rank. No independent audit or owner check.

Let B be a one-point extension with coefficient E over an arbitrary finite-dimensional old algebra R, in the convention that a module is (V,Y,f:E⊗V→Y) with Y a left R-module. Write the finite incoming and outgoing tests as

    M=(M_s,X,m:E⊗M_s→X),        N=(N_s,Z,n:E⊗N_s→Z),

and assume Hom_B(M,N)=0. Work geometrically first. If M_s≠0 then n♯:N_s→Hom_R(E,Z), v↦n(−⊗v), is injective: a nonzero pure source submodule of N would receive a nonzero map from M factoring through the source simple.

**Theorem.** Suppose M_s≠0. For each finite nonzero old module Y define two rational bounds a(Y),c(Y), allowing c(Y)=∞, by the formulas below. A finite common orthogonal with positive source multiplicity p and old part Yᑫ exists up to multiplying both p,q by some common positive integer if and only if

    Hom_R(coker m,Y)=0,          c(Y) ≤ p/q ≤ a(Y).

Consequently a finite positive-source witness exists precisely when some finite old Y satisfies the Hom condition, a(Y)>0 and c(Y)≤a(Y). This tests the two actual Hom vanishings jointly on all attachments to powers of Y without trying successive source dimensions. The bounds are computed geometrically over an arbitrary base field, and for a base-defined Y and ratio the conclusion gives powers of the same Y over the base field.

## The fixed operator spaces

Put D=Hom_R(E,Y), U=M_s*, W=Hom_R(Y,Z), and

    T_Y = Hom_R(E⊗M_s,Y) / {b m : b∈Hom_R(X,Y)},
    Z₀  = Hom_R(E,Z) / n♯(N_s).

For each d∈D form two operators

    A(d): U→T_Y,     a ↦ [d(1⊗a)],
    C(d): W→Z₀,      γ ↦ [γ d].

For a subspace U'⊆U use A(D)U' for the span of all its images. For L⊆Z₀ put W_L={γ∈W : C(d)γ∈L for every d∈D}. Define

    a(Y) = min_(0≠U'⊆U) dim(A(D)U') / dim U',
    c(Y) = max_(0≠L⊆Z₀) dim W_L / dim L     when W₀=0.

Set c(Y)=∞ if W₀≠0 and c(Y)=0 if W=0, including when Z₀=0. All finite extrema are attained because for a fixed Y only finitely many integer dimension pairs occur.

Choose p source and q old copies. The attaching map is a q-by-p matrix (dᵢⱼ) over D. A map from M to this module is given by p functionals aⱼ on M_s and a map X→Yᑫ lifting the q expressions Σⱼ dᵢⱼ(1⊗aⱼ) along m. If Hom(coker m,Y)≠0 there is a nonzero map already with all aⱼ zero. Otherwise incoming vanishing is equivalent to injectivity of the block operator (A(dᵢⱼ)):Uᵖ→T_Yᑫ. A map to N has an old component (γᵢ)∈Wᑫ and exists over this component exactly when Σᵢ γᵢdᵢⱼ belongs to n♯(N_s) for each j. Its source component is then unique by injectivity of n♯. Thus outgoing vanishing is injectivity of the transposed block operator (C(dᵢⱼ)):Wᑫ→Z₀ᵖ.

## Why equality of the bounds suffices

For a scalar matrix space H⊆Hom(U,V), the full-column blow-up criterion says that some square block substitution over H acts injectively from Uˢ to Vˢ precisely when dim H(J)≥dim J for every subspace J⊆U. For square matrices this is the shrunk-subspace characterization and finite attainment of noncommutative rank. For a larger codomain adjoin unrestricted columns to make a square space; any subspace with nonzero projection to the new columns has image span V, and an injective original substitution can be completed by those unrestricted columns. A smaller codomain already fails on U. [Ivanyos, Qiao and Subrahmanyam, §1, version 6; witness_accepted.tex, lines 147–161 and 201–213](https://arxiv.org/abs/1512.03531v6)

Apply this criterion to the space of all q-by-p matrices over A(D). For a subspace of Uᵖ let U' be the sum of its coordinate projections. Its image span under this block space is exactly (A(D)U')ᑫ, and its dimension is at most p dim U'. Conversely (U')ᵖ attains this last dimension. Thus the criterion is exactly p/q≤a(Y). On the outgoing side it is q dim W'≤p dim C(D)W' for every W'⊆W. Taking W' inside W_L, or setting L=C(D)W', identifies it with c(Y)≤p/q, including the common-kernel case.

Each satisfied inequality gives a block size for its own injective substitution, whose entries lift independently to D. A common multiple of the two sizes still works separately by direct sums. In the affine space of D-valued matrices of that single enlarged shape, each injectivity condition cuts out a nonempty open set. Their intersection is nonempty, proving simultaneous attainment by the same attachment. This argument includes equality at either endpoint. A geometric witness for a base-defined Y and rational ratio uses finitely many entries over a finite extension. Restriction of scalars there preserves both vanishings by the finite extension adjunction and its dual and multiplies both p,q by the extension degree. Conversely scalar extension preserves any existing finite witness. A geometric Y of arbitrary type and its finite witness also descend jointly to a finite extension, which suffices for existence of a witness over the original field.

For completeness a witness supported away from the source is exactly an old Y≠0 with Hom_R(coker m,Y)=Hom_R(Y,Z)=0, with no expansion test needed. A positive-source witness supported only at the source is impossible when M_s≠0. In the [full hereditary one-point test](2026-11-18-122310-one-point-extensions-by-faithful-stable-hereditary-bricks.md), the old-only case has finite detection by hereditary Asai, since Hom_R(coker m,Z)=0 follows from Hom_B(M,N)=0. If M_s=0, the source simple itself is a witness when n♯ is injective. If n♯ has kernel, no positive-source witness can map trivially to that pure source submodule. Thus only M_s≠0 and the displayed two inequalities enter the unresolved universal test.

## The invariant-subspace form and its uniform gap

In the [subspace formulation](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md) the incoming m is the quotient by P⊆E⊗M_s, and the old part Z of the outgoing test includes the old injective cogenerator. Then Hom(coker m,Y)=0 automatically. For a nonzero subspace U'⊆M_s* of dimension h put

    X_U' = (E⊗(U')*) / image(P→E⊗(U')*).

The operator image dimension at U' is h dim Hom_R(E,Y)−dim Hom_R(X_U',Y): express the image as restriction of maps from E⊗(U')* along the displayed projection of P. In particular the incoming bound uses only Hom from a family of explicitly bounded old modules. On the outgoing side the subspace L ranges in the single fixed Z₀, independent of Y. Each of the two numerator functions at fixed U' or L is additive in Y under direct sum. For the outgoing numerator this follows because maps Y₁⊕Y₂→Z may be tested separately by maps from E into either summand.

Here W=Hom_R(Y,Z) is always nonzero for nonzero Y. If there is no finite witness, every such geometric Y therefore has c(Y)=∞ or c(Y)>a(Y). In the latter case, for dim Z₀>0,

    c(Y)−a(Y) ≥ 1 / (dim M_s · dim Z₀).

Indeed the two finite fractions have denominators bounded by dim Z₀ and dim M_s independently of Y. If Z₀=0 the outgoing bound is infinite. The every-field conjecture in this form asks whether a nonzero infinite witness forces some finite old Y to close this gap. The argument establishes the exact finite criterion and the uniform separation when it fails.
