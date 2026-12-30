# The general canonical unit and the natural bidual map

Date: 2026-09-10T08:43:26+09:00
Agent: /root/fresh_gsc_route, /root and /root/fresh_arc_route
Status: proved/agent; full independent audits, including the scalar-extension and Tor statements. No classical resolution or publication-novelty claim.

Provenance: /root proposed the comparison with the dual of the unit. /root/fresh_gsc_route proved it using transpose, evaluation and an octahedral diagram, and derived the defect sequences. /root/fresh_arc_route supplied the shorter tensor–Hom argument used in section 3; all three checked its map and sign conventions. /root supplied the scalar-extension interpretation, the ideal-action and tensor-defect formulas, and the epic-unit Tor consequence. /root/fresh_gsc_route extended the Tor vanishing to every unit; /root/fresh_arc_route independently audited the complete result.

Independent audit: `.research-scratch/homological-implications/2026-09-10-negative-return/arc/general-unit-natural-bidual-independent-audit.md`.

The unit-isomorphism branch has already been excluded in GSC108 under Euler injectivity. This note retains a completely general degree-zero unit and identifies the resulting ordinary bidual defects. It does not assume that those defects vanish.

## 1. Statement and actions

Let A be finite-dimensional with id(_A A)=pd(DA_A)=2. Set

    T=DA, U=RHom_right-A(T,A), G=RHom_right-A(T,−),
    K=U⊗_A^L T → A --η→ R → K[1],
    S=H⁰R, α=H⁰η:A→S,
    V=H²U=Ext_right-A²(T,A), Q=H¹R.

The left action on U and V comes from the target A; the right action comes from the left action on the source T. For the ordinary right regular dual write

    E=V*=Hom_right-A(V,A),
    V**=Hom_left-A(E,A).

The construction is the actual DA localization of [GSC104–105](../CLAIMS.md).
The exact canonical properties used are

    T⊗_A^L U=A, GR=0,
    RHom_left-A(R,A)=RHom_left-A(DR,A)=0,
    H^jR=0 for j>1.                             (1)

There are natural bimodule identifications

    E=D(Q_A),
    V**≅Ext_left-A²(DS,A),
    V≅Ext_left-A²(DA,A).                        (2)

Under these identifications the NATURAL ordinary evaluation map is

    e_V:V→V** = Ext_left-A²(Dα,A).               (3)

More concretely, V** is the scalar extension S⊗_A V, and e_V is v↦1_S⊗v. This identification retains the natural left S and right A actions. In every case Tor₁^A(S,V)=0. The proofs and the exact kernel/cokernel consequences are given below.

The identification in (3) includes the usual evaluation conventions in the transpose map of (2). In particular it determines kernels and cokernels without choosing an abstract isomorphism V≅V**.

All identities retain both outside A-actions. The left structure on E=D(Q_A) comes from the right structure on Q. On Ext_left(DS,A), the left action comes from the right action on DS, and the right action comes from the target A. These agree with the two actions on V**.

## 2. The bottom dual and the DR edge

Use the top truncation p:U→V[−2]. Since U is supported in degrees 0 through 2, its lower truncation is supported in degrees at most 1. Taking the right regular derived dual gives an isomorphism on the lowest possible cohomology,

    H^(−2)RHom_right-A(U,A)=Hom_right-A(V,A)=E.  (4)

Tensor-dual adjunction identifies RHom_right-A(U,A)=DK. On the other hand, the canonical triangle gives H²K=H¹R=Q. This proves the first identification in (2). Equivalently, the highest tensor edge is Q=V⊗_A DA.

The module E is left semi-Gorenstein-projective. Indeed an ordinary right free presentation of V dualizes to 0→E→P₀*→P₁*. Thus E is a second left syzygy. Since id(_A A)=2,

    RHom_left-A(E,A)=V**[0].                    (5)

The full regular-left-dual spectral sequence of DR has only columns 0,1,2, so every total diagonal is finite even when DR is unbounded above. Its middle column vanishes and its unique d₂ identifies

    Hom_left-A(H^jDR,A)
       ≅Ext_left-A²(H^(j+1)DR,A).

For j=−1, H^(−1)DR=E and H⁰DR=DS; this gives the second identification in (2). The action-preserving exact k-duality between right and left Ext gives the third one. Explicitly, postcomposition by L_a on a right target A transposes to precomposition by r_a on the left source DA; precomposition by L_b on the right source DA transposes to postcomposition by r_b on the left target A.

## 3. The diagram identifying the natural evaluation

Write F=−⊗_A^L T and G=RHom_right-A(T,−), and denote their adjunction unit by u. Thus u_Z:Z→GFZ is an isomorphism for every Z, and the counit ε:K=FU→A satisfies Gε·u_U=id_U.

First, ordinary tensor duality and exact k-duality identify

    V**=Hom_left-A(DQ,A)≅Hom_right-A(T,Q).

Under this identification, ordinary evaluation e_V is precisely the ordinary tensor–Hom unit

    v ↦ [t↦v⊗t].

Indeed if f∈E=Hom_right(V,A), the pairing of v⊗t with f is t(f(v)). Transposing the evaluation functional f↦f(v) gives exactly this tensor element. This checks both source and target actions without substituting an abstract bidual isomorphism.

Let p:U→V[−2] be top truncation and let ρ:FV→Q be the degree-zero truncation. The top tensor edge identifies H²K=V⊗_A T=Q, with Q also identified through the connecting map H¹R→H²K of the counit triangle. Consequently

    k:K→Q[−2],   k=(ρ[−2])·F(p)

is the canonical top truncation. Naturality of u along p gives

    H²(Gk·u_U)=H⁰(Gρ·u_V)=e_V                  (6)

under the preceding ordinary tensor–Hom identification. In particular the map in (6) is the natural evaluation, not just a map between isomorphic vector spaces.

Set X=τ≥0R and N=τ≤−1R. The Postnikov triangle is S→X→Q[−1]→S[1]. Write δ:Q[−2]→S for its BACKWARD-ROTATION connecting map; explicitly, if κ:Q[−1]→S[1] is the forward connecting map, then δ=−κ[−1]. There is a morphism of distinguished triangles

    K       --ε→ A --η→ R → K[1]
    | k          | α     |      | k[1]
    v            v       v      v
    Q[−2] --δ→ S ----→ X → Q[−1].              (7)

It is obtained by comparing A→R with S→X and rotating backwards. Its first component induces the identity on Q=H²K, so it is the k already defined: because K≤2, a map K→Q[−2] is determined by its top cohomology map. This also checks the sign in the first square; the exact identity is δk=αε.

Since pd(T_A)=2 and N≤−1, GN≤1. From GR=0 we have GX≅GN[1]≤0. Applying G to the lower triangle in (7) therefore gives an isomorphism

    ξ:=H²(Gδ):Hom_right-A(T,Q)
                  →Ext_right-A²(T,S).

Now apply G to δk=αε and compose with u_U. Taking degree two, using (6) and Gε·u_U=id_U, proves

    ξ·e_V=Ext_right-A²(T,α).                   (8)

Finally exact k-duality identifies Ext_right²(T,S) with Ext_left²(DS,A), and identifies the map on the right of (8) with Ext_left²(Dα,A). The bimodule action check is the one stated at the end of section 2. Use ξ and this transpose to normalize the second identification in (2). This proves (3) with the actual natural evaluation and explicitly includes the minus from backward triangle rotation. No guessed identification of a spectral-sequence map or cone arrow is required.

## 4. Exact kernel and cokernel formulas

The highest Ext functor has the natural tensor description

    Ext_right-A²(T,Y)=Y⊗_A V

for every finite right A-module Y. Indeed, in a finite right projective resolution P₂→P₁→P₀ of T, one has Hom_right(P_i,Y)=Y⊗_A P_i*, and the second Ext is the cokernel of Y⊗P₁*→Y⊗P₂*. Tensor right-exactness identifies this cokernel with Y⊗V. The right source action is retained by using a strict bimodule resolution; if Y is a bimodule, its outside left action is also retained. Equations (2)–(3) therefore give

    V**≅S⊗_A V,
    e_V(v)=1_S⊗v.                               (9)

There is a natural left S action on V**: Q is a left S-module through the multiplication of H*R, so E=DQ is a right S-module, and precomposition gives the left S action on Hom_left-A(E,A). The identification in (9) agrees with this action. To check the edge, represent s∈S by a closed degree-zero element of the dg localization R. Left multiplication gives an endomorphism of R as a right A-complex, and functorial truncation gives the compatible endomorphisms of X, S and Q. The connecting map δ of their Postnikov triangle commutes with these endomorphisms. A boundary in R gives a null-homotopic endomorphism, so this action depends only on s. Consequently ξ and the tensor description are left S-equivariant, as required.

In addition,

    Tor₁^A(S,V)=0.                              (10)

To see this without assuming α is surjective, put L=τ≤1U. In the triangle L→U→V[−2], the first term is bounded above by 1. Thus S⊗_A^L L is bounded above by 1. The finite projective model of U identifies S⊗_A^L U with RHom_right-A(T,S). Its first cohomology vanishes by the canonical middle-column statement Ext_right-A¹(T,S)=0. The degree-one long exact sequence now surjects that zero group onto H¹(S⊗_A^L V[−2])=Tor₁^A(S,V), proving (10).

Put I=ker α, B=im α=A/I and C=coker α. These are finite bimodules, with C understood as a bimodule quotient rather than a quotient algebra. The dual map factors as

    DS→DB→DA.

Since id(_A A)=2, the exact sequence 0→DB→DA→DI→0 gives a surjection

    V→V_B:=Ext_left-A²(DB,A),
    ker(V→V_B)=IV.                              (11)

For the kernel, transpose to Ext_right²(T,I)→Ext_right²(T,A). The top tensor formula identifies this map with multiplication I⊗_A V→V, whose image is IV. This also proves V_B≅V/IV directly.

The canonical middle-column vanishing gives Ext_left-A¹(DS,A)=0. Therefore 0→DC→DS→DB→0 gives

    0→Ext_left-A¹(DC,A)→V_B→V**
       →Ext_left-A²(DC,A)→0.                  (12)

By (3), the composite of (11) and (12) is the natural map e_V. Thus

    coker e_V≅Ext_left-A²(DC,A)≅C⊗_A V,
    0→IV→ker e_V→Ext_left-A¹(DC,A)→0.          (13)

These are right-module statements, and they retain the residual left action as well.

There is an equivalent expression wholly in terms of scalar extension. Tensor 0→B→S→C→0 with V and use (10). This gives the exact sequence

    0→Tor₁^A(C,V)→V/IV→V**→C⊗_A V→0.

Therefore

    0→IV→ker e_V→Tor₁^A(C,V)→0,
    coker e_V=C⊗_A V.

Comparison with (12), through the same kernel of V/IV→V**, identifies Tor₁^A(C,V) with Ext_right-A¹(T,C)=Ext_left-A¹(DC,A). The highest Ext tensor identity identifies the cokernels. These identities use the actual unit-induced map, not an arbitrary isomorphism between two modules of equal dimension.

If α is injective, I=0, and the formula simplifies to

    0→Ext_left-A¹(DC,A)→V --e_V→V**
       →Ext_left-A²(DC,A)→0.                  (14)

In particular injectivity of the unit alone does not establish injectivity or surjectivity of evaluation: the two displayed Ext groups are the precise obstructions.

If α is surjective, C=0, evaluation is surjective and

    0→I⊗_A V→V --e_V→V**→0,
    I⊗_A V≅IV,   V**≅V/IV.                    (15)

The first map is injective because Ext_left-A¹(DS,A)=0 in the long exact sequence of 0→DS→DA→DI→0, and Ext_left²(DI,A)=I⊗_A V by the top tensor formula and transpose. It also follows from (10) and the ordinary tensor sequence of 0→I→A→S→0.

In this case E=V* is reflexive on the left. Indeed ordinary evaluation satisfies e_V*∘e_E=id_E. Surjectivity of e_V makes e_V* injective; being already split surjective by the evaluation identity, it is an isomorphism. Hence e_E is an isomorphism. This does not make V torsionless or remove the kernel IV in (15).

## 5. Why the prior trace proof does not yet extend

The failed steps are now finite and identifiable. For an injective unit, the cokernel C controls both ordinary bidual defects through (14). In addition U need not be concentrated in degree two: Ext_right-A¹(DA,A) can survive. Thus _A V need not have the finite projective resolution or the exact endomorphism identification End_left(V)=Aop that powered the trace-extension argument. The canonical identity is End_left(U)=Aop in the derived category, and replacing U by H²U is not justified.

For a surjective unit, E is reflexive, but the kernel of e_V remains IV. Even if e_V is onto, lifting an arbitrary map V→V** to a LEFT endomorphism of V would require a left-linear lift through that kernel; vector-space surjectivity does not supply it. The trace-ideal extension proof needs such a lift or actual right reflexivity together with the correct left endomorphism ring.

No vanishing of the defects in (13), no projectivity of V or E, and no general-unit contradiction has been established here. The new result is that ordinary biduality of the canonical V is exactly scalar extension along the degree-zero unit, with the displayed tensor vanishing and finite defects.

## Canonical implications

[GSC109](../CLAIMS.md) records the natural scalar-extension map, its
first Tor vanishing, and the exact ordinary reflexivity defects.
[GSC108](../CLAIMS.md) retains the exclusion of the unit-isomorphism
case under Euler injectivity and its independent higher-dimensional
cohomology-window theorem. The [trace-quotient proof](2026-09-10-023442-reflexivity-and-the-canonical-trace-quotient.md)
is not extended here to arbitrary units: IV, Tor₁(C,V), and C⊗V
remain uncontrolled, as does the replacement of the perfect complex U
by its top cohomology in the double-centralizer argument.
No full classical conjecture is resolved; the goal and resolution
counts remain unchanged. No computation data files were produced.
