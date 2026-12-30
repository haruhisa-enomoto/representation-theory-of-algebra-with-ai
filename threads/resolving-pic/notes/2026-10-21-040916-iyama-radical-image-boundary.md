# Exactly when Iyama's radical-image construction stays resolving

Date: 2026-10-21T04:09:16+09:00
Agent: /root/tensor_goodness (construction and source check); /root (integration)
Status: the source theorem below is checked literature; the boundary
lemma and deductions are `proved/agent`, not independently audited or
owner-checked. No novelty claim.
Scope: arbitrary Artin algebras.

## The precise source theorem

Iyama's finite-enlargement theorem starts with any finite module M over
an Artin algebra and iterates

    M_0=M,
    M_(r+1)=sum{im f : f∈rad End_A(M_r)} ⊂ M_r.

The sum on the second line is also denoted M_r rad End_A(M_r), with
the appropriate composition convention. The nonzero terms form a
strict descending chain. If M_m=0, the endomorphism algebra of
M_0⊕...⊕M_(m−1) is quasi-hereditary, hence has finite global dimension.

Checked primary source: Osamu Iyama, *Representation dimension and
Solomon zeta function*, arXiv:math/0308010v2, Theorem 3.4.1 and
Corollary 3.4.2. The local source is
`references/items/arxiv/math-0308010v2/source/arxiv-source.tex`,
lines 650–660; the label definitions at lines 164–165 identify the
theorem numbers. The displayed construction and its proof were read
directly. The Artin-algebra scope is explicit at the start of section 3.
Official versioned source: [Iyama, arXiv:math/0308010v2](https://arxiv.org/abs/math/0308010v2).

The broader source *Rejective subcategories of artin algebras and
orders*, arXiv:math/0311281v1, also contains the construction:
`references/items/arxiv/math-0311281v1/source/arxiv-source.tex`,
lines 858–871. Its later section using the Auslander–Solberg relative
bridge is not used in this argument.

## The first-step boundary

Let C be a resolving subcategory of mod A. Let M∈C be finite and
contain a projective generator as an additive summand, meaning
proj A⊆add M. Define

    J(M)=sum{im f : f∈rad End_A(M)}.

Then the following conditions are equivalent:

1. J(M) belongs to C.
2. rad P belongs to C for every indecomposable projective A-module P.
3. ΩX belongs to C for every finite A-module X.
4. C is closed under submodules in mod A.
5. Every term of Iyama's radical-image chain starting at M belongs to C.

In particular, the assertion is not merely that resolving categories
can fail to contain some radical images. The first step already detects
the entire submodule-closure property.

### The projective components of J(M)

For an indecomposable projective P occurring in M, the component of
J(M) in that summand is exactly rad P. Indeed, the matrix blocks of
rad End_A(M), with respect to the Krull–Schmidt decomposition of M,
are the categorical radical morphisms between the corresponding
indecomposable summands.

Every radical morphism X->P has image in rad P. Otherwise its image
surjects onto the simple top of P; Nakayama's lemma makes the map
surjective onto P. Since P is projective it then splits, contradicting
that the map lies in the categorical radical.

Conversely, take a projective cover of rad P and compose it with
rad P->P. Its indecomposable projective source summands all occur in
add M. Each component is a radical morphism, and their images together
generate rad P. Thus the component of J(M) at P equals rad P.

The image sum J(M) is preserved by the summand projections of M,
because rad End_A(M) is a two-sided ideal. Hence these components
are actual direct summands of J(M), not merely its quotient images.
If there are repeated isomorphic summands in M, the same argument
uses the radical matrix blocks and gives the same conclusion.

This proves (1)⇒(2).

### From projective radicals to all submodules

Every simple S has ΩS=rad P(S), so (2) gives ΩS∈C for every simple.
Induct on composition length. If 0->X->Y->Z->0 is exact and ΩX,ΩZ
belong to C, the horseshoe construction gives an exact sequence

    0 -> ΩX -> ΩY⊕P' -> ΩZ -> 0

for some projective P'. Extension and summand closure then put ΩY
in C. Applying this to composition series proves (2)⇒(3).

Now let U⊆X with X∈C, and put Z=X/U. Pull back a projective cover
P->Z along X->Z. The pullback F fits into exact sequences

    0 -> ΩZ -> F -> X -> 0,
    0 -> U  -> F -> P -> 0.

By (3), ΩZ∈C, so the first sequence gives F∈C. The second sequence
splits and F≅U⊕P. Thus U∈C. This proves (3)⇒(4).

If (4) holds, all terms of the radical-image chain are submodules
of C-objects, proving (4)⇒(5). The implication (5)⇒(1) is immediate.
This completes the equivalence.

No approximation finiteness or finite ordinary syzygy type was used.
Those hypotheses therefore cannot repair the first-step obstruction.

## What this case means for a complete pair

Suppose now that (C,V) is a finite complete hereditary cotorsion pair
with C∩V=add T, and that the equivalent conditions above hold.
Then T is a classical cotilting module of injective dimension at
most one.

First, dimension shifting gives, for every finite A-module X,

    Ext_A²(X,T)=Ext_A¹(ΩX,T)=0,

because ΩX∈C and T∈V. Thus id_A T≤1. Also
Ext_A^n(T,T)=0 for every n>0 by the hereditary cotorsion pair.

Let D be the Artin duality: for a commutative Artin base R, choose
its minimal injective cogenerator E_R and put
D=Hom_R(−,E_R). Choose a special C-precover of the ambient injective
cogenerator DA:

    0 -> V_1 -> C_0 -> DA -> 0,
    C_0∈C,       V_1∈V.

For every C'∈C, the long exact sequence and injectivity of DA give
Ext_A¹(C',C_0)=0. Hence C_0∈V and therefore C_0∈add T.
Since C is submodule closed, its submodule V_1 also belongs to C,
so V_1∈add T. We have obtained

    0 -> T_1 -> T_0 -> DA -> 0,       T_0,T_1∈add T.

Together with id T≤1 and self-orthogonality, this is precisely the
classical one-cotilting condition. Dually, DT is a classical
one-tilting right A-module, with exact sequence

    0 -> A -> DT_0 -> DT_1 -> 0.

The usual classical tilting/cotilting summand theorem therefore gives
|T|=s(A). Thus the case in which unmodified Iyama descent stays in C
is already a classical counting case. This argument does not assume
the open finite-pd Wakamatsu statement.

## A separate limitation of asking for full finite global dimension

The [selective criterion](2026-10-21-040329-finite-syzygy-euler-relations-and-resolution-criterion.md) only asks that simples of Γ/ΓeΓ have finite
Γ-projective dimension. Requiring all of Γ to have finite global
dimension can be strictly too strong, even if finite selective repair
has already succeeded.

Here is a general necessary condition. If N∈C contains a projective
generator and Γ=End_A(N)^op has finite global dimension, then the
ordinary composition classes of the indecomposable summands of N
generate G_0(A) integrally.

To see this, let e select a basic projective generator inside N.
The exact functor e(−):mod Γ->mod(eΓe) is essentially surjective:
for an eΓe-module X, the module Γe⊗_(eΓe)X restricts to X.
Thus its homomorphism on ordinary Grothendieck groups is surjective.
Finite global dimension implies that the classes of the projective
Γ-modules generate G_0(Γ), by finite projective resolutions.
Under the Morita identification mod(eΓe)≃mod A, their images are
exactly the classes of the summands of N. The assertion follows.

For a concrete connected example, use the complete pair already proved
by /root/ar_boundary and recorded in
[the fixed-pair periodic obstruction](2026-10-21-002432-fixed-pair-periodic-criterion-obstruction.md),
the sections “Algebra and notation” and “Closure properties of C”:
take the oriented four-cycle modulo paths of length four and

    C=add(P_1⊕P_2⊕P_3⊕P_4⊕U_1⊕U_3),
    U_1=12,       U_3=34.

We use that constructing-agent result as established input, without an
independent audit. C is finite, resolving, approximable and Frobenius
with core add A; Ω interchanges U_1 and U_3.

Every object of C has its ordinary composition class in the rank-two
subgroup of Z^4 generated by

    [U_1]=(1,1,0,0),       [U_3]=(0,0,1,1),

since [P_a]=(1,1,1,1) for each a. Consequently no finite N∈C
containing A can have End_A(N) of finite global dimension.

Nevertheless E=C already satisfies the quotient-simple finite-pd
criterion: an internal right almost-split map at either nonprojective
U_i is an ambient epimorphism, and its kernel lies in E because C
is resolving and finite. Applying Hom_A(N,−) gives a projective
resolution of the corresponding quotient simple of length at most
two. Thus the required selective condition can hold while full finite
global dimension is impossible for every allowed enlargement.

This last deduction belongs to the present constructing agent; the
algebra and complete-pair construction retain /root/ar_boundary's
provenance.

## Exact remaining scope

The boundary excludes unmodified radical-image descent inside C
outside the submodule-closed case. The connected example additionally
excludes replacing the selective quotient-simple requirement by full
finite global dimension.

Neither argument excludes a modified finite enlargement that freezes
the projective part, selects different modules inside C, or directly
controls only the Γ/ΓeΓ simples. No general such construction or
termination theorem has been obtained here. The selective-enlargement
question remains open.

No computational data outputs were produced.

## Canonical implications

Claim 27 retains the quotient-simple condition rather than replacing it
by finite global dimension of the entire endomorphism algebra. The
radical-image equivalence also identifies exactly when the unmodified
Iyama construction stays inside C; this is already a classical cotilting
case for complete pairs. The general selective-enlargement question
remains open. The lead integrated the constructing agent's result and
source record without an independent mathematical audit.
