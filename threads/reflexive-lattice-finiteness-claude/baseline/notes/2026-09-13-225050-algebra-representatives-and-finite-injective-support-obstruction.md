# Algebra representatives and the limit of finite injective support

Date: 2026-09-13T22:50:50+09:00
Agent: /root
Status: proved/agent for the new obstruction; recognition criteria synthesized
from the existing agent proofs and the checked literature input below.

Let k be any field and Ψ(C)=ref_fp C for essentially small Hom-finite
additive idempotent-complete k-categories. Modules are right modules.
Write P_X=C(−,X), P^X=C(X,−), F*=Hom_C(F,C), and mod₁ for finite
presentation. Thus F∈Ψ(C) requires F and F* to be finitely presented
and evaluation F→F** to be invertible. D denotes Hom_k(−,k).

The owner asks which equivalence classes defined by Ψ(C)≃Ψ(C') contain
a finite-dimensional algebra representative, and whether this is a
finiteness property of the canonical maximum E=Ψ(C). An algebra A
is represented in this domain by proj A. Thus the exact target is

    E≃ref A for some finite-dimensional k-algebra A.

The dualizing subclass has the finite-support answer already proved.
In general, finite injective support of E alone is insufficient, even
though Ψ(E)=proj E is automatic. The counterexample below resolves
negatively the earlier finite-presentation recognition gap without
weak kernels and weak cokernels.

## The established recognition criteria on the maximum

For each indecomposable U∈E the standard injectives on the two sides are

    I_U=D P^U∈Mod E,       J_U=D P_U∈Mod(Eᵒᵖ).

Finite injective support means: the first two minimal injective terms
of each P_X and P^X are finite sums of these standard injectives,
and only finitely many labels U occur across all X and both sides.
Both finite multiplicities and finite total label support are required.
The large module categories are used; mod₁ E need not be abelian.

The earlier general recognition theorem says

    E≃ref A for a finite-dimensional A
      ⇔ E has finite injective support and ref_lf E=proj E,

where ref_lf requires F and F* pointwise finite-dimensional and δ_F
invertible. Since Ψ(E)=proj E, its second condition can equivalently
be written ref_lf E=ref_fp E. When the conditions hold, let Σ(E) be
the set of injective labels. Then

    A_min=End_E(⊕_{U∈Σ(E)}U).

For a dualizing k-variety E the additional local-finiteness condition
follows from finite injective support. Moreover the required finiteness
reduces to finiteness of

    Σ(E)={U : Extʲ_E(S_U,P_X)≠0 or Extʲ_{Eᵒᵖ}(S^U,P^X)≠0
                for some X∈E and j∈{0,1}},

where S_U and S^U are the simple tops of P_U and P^U. Thus for a
dualizing canonical maximum, the class has an algebra representative
if and only if Σ(E) is finite. No chosen realization object occurs
in this test. The general and dualizing criteria are proved in
[the finite-support note](2026-09-13-203841-finite-injective-support-and-realization.md)
and [the dualizing note](2026-09-13-205415-dualizing-varieties-and-finite-presentation-recognition.md).

Finitely many indecomposables in E is sufficient, but unnecessary:
module categories of representation-infinite finite-dimensional algebras
also occur as such maxima, by the generator-cogenerator construction below.

## A useful obstruction for intermediate completions

Suppose

    proj A⊆U⊆ref A

for a finite-dimensional A. The categorical restriction theorem embeds
Ψ(U) into ref A. Its image V contains U, and consists precisely of
the Y∈ref A for which both Hom_A(−,Y)|U and Hom_A(Y,−)|U are finitely
presented. In particular

    proj A⊆V⊆ref A,       Ψ(V)≃V.

Every such intermediate category V has finite injective support, by
the necessity argument in the finite-support note: injective
copresentations of finite A-modules induce copresentations of the
representables using the finitely many projective A-module labels.

If V is proper, it cannot be equivalent to ref B for any finite-dimensional
B. Indeed an assumed equivalence ref B→V extends to an equivalence
ref B→ref A by the intermediate-category extension theorem. The extension
agrees with the original functor on its whole domain, which is already
ref B. Thus its essential image would be V and all of ref A at once,
a contradiction. This uses
[the extension proof](2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#equivalences-inside-ref-extend-to-ref).

Therefore any U for which some reflexive Y has a restricted Hom module
that is not finitely generated gives a counterexample to recognition
by finite injective support plus Ψ-completeness.

## Explicit Kronecker construction

Let R be the path algebra of the quiver 1⇉2. Use the convention that
right modules are representations with arrow maps from vertex 1 to
vertex 2; equivalently e_1Re_2 contains the two arrows. All vector spaces
and maps displayed below are over k. For n≥0 put

    B_n=(k^n ⇉ k^{n+1}),
    α_n(e_i)=f_i,       β_n(e_i)=f_{i+1}.

The two indecomposable projectives are B_0 and B_1. The indecomposable
injectives are

    Q_0=(k→0),
    Q_1=(k² ⇉ k),       α=[1 0], β=[0 1].

These projective and injective descriptions follow directly from the
paths starting or ending at a vertex. Set

    U=add({B_n:n≥0}∪{Q_0,Q_1})⊆mod R,
    Z=(k ⇉ k),         α_Z=1, β_Z=0.

We need only the following elementary identities, not a classification
of all Kronecker modules:

    Hom_R(B_m,B_n)=0       if m>n,
    Hom_R(Q_i,Z)=0         for i=0,1,
    dim_k Hom_R(B_m,Z)=1   for every m≥0.

Here is a direct verification. For a map B_m→B_n, let u_j be column j
of the vertex-1 map, and let ι_0,ι_1:k^n→k^{n+1} be the two shift
inclusions. The arrow equations require

    ι_0 u_{j+1}=ι_1 u_j,       1≤j<m.

Thus u_{j+1} is u_j shifted down by one entry, with zero first entry,
and the last entry of each u_j for j<m is zero. When m>n these
requirements force every entry of u_1, and hence every u_j, to vanish.
The vertex-2 map is then zero as well. The case n=0 follows directly
from its zero vertex-1 map and the spanning images of the source arrows.
The same recurrence with m=n gives End_R(B_n)=k, including n=0,
so these are indecomposables. Q_0,Q_1 are indecomposable injectives.

For a map B_m→Z, write the vertex-2 row as (b_1,...,b_{m+1}).
The β equation forces b_2=...=b_{m+1}=0; the α equation determines
the vertex-1 row. This leaves exactly the free scalar b_1, also for
m=0. A map Q_0→Z is killed by the α equation. For Q_1→Z, writing
the vertex-1 row as (x,y) and the vertex-2 scalar as z, the equations
give (x,y)=(z,0) and (0,z)=0, so the map is zero.

Consequently H_Z=Hom_R(−,Z)|U is not finitely generated. For any
candidate epimorphism P_{U_0}→H_Z, Yoneda gives a map U_0→Z.
By Krull–Schmidt, U_0 is a finite sum of the displayed indecomposables.
Choose m larger than every B_n label in this sum. Every composite
B_m→U_0→Z is zero by the identities above, while Hom_R(B_m,Z)≠0.
Hence the candidate cannot be surjective at B_m.

## Passing to a proper canonical maximum with finite support

Let G=R⊕DR, Γ=End_R(G). The generator-cogenerator equivalence gives

    H=Hom_R(G,−):mod R ≃ ref Γ,
    H(add G)=proj Γ.

This literature ingredient is checked in Norihiro Hanihara, *Reflexive
modules and Auslander-type conditions*, arXiv:2412.19625v1, local
`references/items/arxiv/2412.19625v1/source/reflexive.tex`, lines 702–728,
in particular Proposition labelled `mt` and its proof at lines 715–728;
[public version](https://arxiv.org/abs/2412.19625v1).
It is used only as an ingredient for this counterexample, not as a new
correspondence research direction. The Kronecker Hom identities above
have independent matrix proofs over every field.

Our U contains add G. Transport it through H and apply the categorical
restriction theorem to proj Γ⊆H(U)⊆ref Γ. It identifies Ψ(U) with
a full category V⊆mod R containing U, whose objects Y satisfy finite
presentation of Hom_R(−,Y)|U and Hom_R(Y,−)|U. Since H_Z is not even
finitely generated, Z∉V. In particular V is proper.

The preceding obstruction now proves:

1. V is essentially small, Hom-finite, additive and idempotent complete.
2. ref_fp V=proj V, since V is a canonical Ψ-completion.
3. V has finite injective support, because its image under H is a full
   intermediate category containing proj Γ.
4. V is not equivalent to ref B for any finite-dimensional algebra B.

For a more precise view of the missing finiteness, the functor

    L=Hom_R(−,Z)|V

is locally finite and reflexive, with L*=Hom_R(Z,−)|V. Indeed V contains
all projective and injective R-modules, which make the restricted
contravariant and covariant Yoneda embeddings of mod R fully faithful;
the two full-faithfulness statements identify these duals and evaluation.
If L and L* were both finitely presented, Ψ-completeness of V would
make L representable, contradicting Z∉V and full faithfulness. Thus

    ref_fp V ⊊ ref_lf V.

In fact ref_lf V≃mod R: since H(V) contains proj Γ and lies in ref Γ,
the finite-restriction argument for locally finite reflexives gives this
equivalence. This supplies a concrete distinction between the two
completion equivalence relations even in the presence of finite injective
support. V cannot be dualizing and cannot have both weak kernels and
weak cokernels, by the established positive recognition theorem under
those assumptions.

This is a symbolic construction and proof, with no bounded computation,
software-dependent calculation, or machine certificate used.

## A finitely presented reflexive module whose dual is not finitely generated

The same U also settles the previously open independence question in
the definition of ref_fp. Work on the left-module side and put

    F=Hom_R(Z,−)|U.

The restricted contravariant and covariant Yoneda embeddings of mod R
are fully faithful because U contains the projectives and injectives.
Consequently F*=H_Z and F**=F, compatibly with evaluation. We already
proved that F* is not finitely generated.

Nevertheless F is finitely presented. There is an ordinary exact sequence

    0→Z→Q_1→Q_0→0,

where Z→Q_1 has vertex-1 map x↦(x,0) and vertex-2 map the identity,
and Q_1→Q_0 projects onto the second coordinate at vertex 1.
Applying Hom_R(−,T) is right exact for every T∈U: for T=Q_0,Q_1
this follows from injectivity, and for T=B_n one has Hom_R(Z,B_n)=0.
The latter vanishing follows directly from the β equation for a map
Z→B_n, which forces its vertex-1 column u to satisfy ι_1u=0, and
then the α equation kills its vertex-2 column as well. Sums and
summands preserve the assertion. Thus

    0→P^{Q_0}→P^{Q_1}→F→0

is exact in Mod(Uᵒᵖ). It is a finite projective resolution of F.
F is not projective, since the dual of a finitely generated projective
is finitely generated projective, whereas F* is not finitely generated.
Hence pd F=1. Taking C=Uᵒᵖ gives the example with right C-modules:

    F∈mod₁ C,       F≅F**,       F* not finitely generated.

Both finite-presentation conditions in ref_fp are therefore independently
necessary even after imposing reflexivity. This example strengthens the
earlier one whose finitely presented module was not reflexive.

## Canonical implications

Finite injective support plus two-sided finitely presented reflexive
completeness does not imply finite-dimensional realization. The earlier
unrestricted gap is now refuted rather than open. The exact general
criterion retaining locally finite completeness remains valid, as do
the positive finite-support criterion for dualizing maxima and the
version with both weak kernels and weak cokernels.

What remains open is a different intrinsic finiteness condition on the
canonical maximum that characterizes algebra realizability without the
additional locally finite completeness clause. A finite label count,
even strengthened to the full standard-injective copresentation condition,
cannot do this on its own.
The separate question whether a finitely presented reflexive module must
have finitely presented dual is also answered negatively by the construction.
