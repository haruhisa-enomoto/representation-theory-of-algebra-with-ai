# A coherent finite one-degree selector fails every intrinsic counit test

Date: 2026-10-10T06:34:03+09:00
Agent: /root; constructing proof by /root/regular_ext_construction
Constructing agent: /root/regular_ext_construction.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation or expanded algebra allocation.

## 1. Result and scope

There is a choice of the finite one-degree selector of claim5 with a
strict bimodule endomorphism

    η:P→P[−1],          η²=0,                                (1)

such that on every selected module its induced map

    H^0(P⊗M(Y)) → H^(−1)(P⊗M(Y))                             (2)

is the isomorphism between the two copies of M(H(Y)). This is a
finite, actual operator before localization. No global splitting of
P or of P⊗M(Y) is asserted.

For every such coherent choice, the actual intrinsic counit fails
at every exponent:

    F^a ε:F^(a+1)F^R→F^a is not invertible,       a≥0,
    F=P⊗_B^L−.                                              (3)

The proof constructs the coherent choice by a finite diagram lift
over an auxiliary exterior dg algebra and then detects a nonzero
degree−n self-map of the actual right complex P^n for every n.
It does not transfer a right adjoint through localization.

This is a construction class of finite selectors. Earlier selectors
were specified only by non-equivariant denominator choices. It has
not been proved that every such earlier choice admits (1)–(2).
Their intrinsic counit remains outside the all-exponent conclusion.

## 2. Inputs and conventions

Use the finitely presented R, central idempotent e, automorphism α,
three-vertex B, and modules M(Y) of the frozen OpenAI finitistic-
dimension source, with H(Y)={}_α(eY). The source identity/version and
exact local locators are recorded in
[the preceding actual-counit note](2026-10-10-063403-finite-selector-actual-counit-and-terminal-row.md).
Its finite diagram lifting argument works for a Verdier quotient of
any triangulated category with finite direct sums. Its rectification
uses the three-vertex relation homotopies and no longer overlaps.

All complexes are cohomological. Thus a degree−1 closed map is a
map to the shift [−1], and a vector space in degree−1 is k[1].
Write E_i=e_iB for right projectives. Let

    Λ=k[η]/(η²),        |η|=−1,       dη=0.

This is an auxiliary dg algebra, not an ordinary GSC candidate.
We use finite-cohomology dg modules with commuting right B and left
Λ actions. Forgetting Λ gives a perfect right B complex because B
has finite global dimension.

## 3. A finite relative dg setting

Put K_Λ=D_fd(Λ⊗B^op), and let S_Λ be the thick subcategory generated
by Cone(s)⊗k and Cone(s′)⊗k, where k is the trivial Λ-module.
Set Q_Λ=K_Λ/S_Λ.

The exact functor from right B perfects that equips a complex with
trivial η action sends the old localization generators into S_Λ.
It therefore takes the source homomorphism
R→End_Q(E_0) to a homomorphism

    θ:R→End_(Q_Λ)(L),       L=E_0⊗k.                         (4)

Two elementary finite-model facts ensure that working here still
produces a bounded finite bimodule over B.

First, every object of K_Λ has a bounded finite-dimensional dg
module model. For a finite-dimensional nonpositive dg algebra,
construct a bounded-above semifree resolution by killing the highest
remaining cohomology successively. Finite-dimensional cohomology
and finite-dimensional algebra terms require only finitely many
generators in each degree. A sufficiently low intelligent truncation
is quasi-isomorphic and has finitely many finite-dimensional terms.
The nonpositive grading makes the truncation a dg subquotient module.

The same argument handles a finite family of morphisms and homotopies.
Represent maps from a locally finite semifree source, then truncate
below the lower bounds of all finite targets. For a homotopy of degree
−1, truncate one further degree. The maps and homotopies factor through
the finite truncation. Equivalently, the homotopy category of bounded
finite dg modules localized at its acyclic objects gives K_Λ. The
finite diagram lifting argument may be applied to this localization
as well: after finite quasi-isomorphic refinements, a finite directed
B-diagram has chain-map arrows and specified chain null-homotopies
for its relations.

Second, the finite B-diagonal projective resolution replaces all
these models functorially by bounded complexes projective as right
B-modules. Its terms are the vertex, arrow, and quadratic-relation
terms of the three-vertex bar resolution. Tensoring a dg Λ–B module
with this resolution retains its strict Λ action and every specified
map and homotopy. Finite-dimensionality and boundedness are preserved.
Thus no infinite Λ-projective resolution is retained in the final
underlying B-complexes.

## 4. Lifting the free exterior double by two cones

In the idempotent completion of Q_Λ put U=(L,θ(e)). The ordinary
odd-double lemma supplies an object S of Q_Λ with

    S≅U⊕U[1].                                               (5)

At this stage η acts trivially on U. We need the nonsplit exterior
extension of these two summands, not the trivial-action double.

The short exact sequence of dg Λ-modules

    0→k[1]→Λ→k→0

gives the natural triangle

    L[1]→E_0⊗Λ→L --τ→ L[2].                                (6)

It is natural for the right-B maps used to construct θ and therefore
for their roofs. In particular it commutes with θ(e). The formal
idempotent summand is

    U[1]→U⊗Λ→U --τ_U→ U[2].                                (7)

Here U⊗Λ has an unambiguous meaning: forgetting the trivial Λ action
and tensoring freely with Λ preserves S_Λ. Indeed Cone(s)⊗Λ is an
extension of Cone(s)⊗k and its shift, and likewise for s′. The free
tensor functor consequently descends to the quotient, and (7) is
its e summand. No lift of U itself is being assumed.

Using (5), form the map S→S[1] whose matrix on formal summands is

                  U        U[1]
    U[1]         0          Id
    U[2]         τ_U        0.                              (8)

The inclusion of a triangulated category into its idempotent
completion is full, so (8) is a morphism between the existing objects
S and S[1]. Its cone cancels the common identity summand U[1]. The
remaining cone is Cone(τ_U), which is (U⊗Λ)[1] by (7). Hence

    V_0:=Cone((8))[−1]                                      (9)

is an object of Q_Λ isomorphic to U⊗Λ in the completion.
This is the promised finite two-cone construction of the free
exterior double. It uses the actual universal extension τ, not a
dimension count or a splitting of (7).

Give U⊗Λ the source action r↦θ(eα(r)e), acting on U and commuting
with η, and transport it to V_0. Put this same object at all three
vertices of the source output B-diagram, with identity s,s′ and
the prescribed generator actions. All relations hold in Q_Λ.

Apply the source's finite diagram lemma in K_Λ→Q_Λ. This supplies
finite D_i, arrows f_a, and relations zero in K_Λ. Apply the finite
model procedure of Section3 to obtain strict dg Λ-linear f_a and
degree−1 Λ-linear homotopies h_ρ satisfying

    d h_ρ+h_ρ d=Σ_(b,a)ρ_ba f_b f_a.                         (10)

Finally use the finite B-projective replacement from Section3.
All resulting complexes, maps, and homotopies are finite and fixed
before Y is chosen. This is a simultaneous relation-clearing
construction in the enlarged coefficient category. It does not
assert particular numerical matrices for a previously chosen lift.

## 5. Strict rectification retains η

Apply the source's three-column formula

    P=L'_0⊕L'_1[1]⊕L'_2[2],
    d_P=[[d_0,p,h],[0,−d_1,q],[0,0,d_2]].

All its ingredients are dg Λ-linear. On a shifted column [j], the
degree−1 operator acquires the usual sign (−1)^j. Degree−1 relation
homotopies anticommute with η; degree-zero arrow maps commute with it.
These identities give d_Pη+ηd_P=0 and η²=0 on the total complex.
The action commutes with both ordinary B actions, giving (1).
The vertex homotopy equivalences from the source are Λ-linear with
these same shift conventions.

Evaluation −⊗_B^L M(Y) takes S_Λ to zero and has finite-dimensional
cohomology. Under evaluation, (9) becomes the free dg Λ-module
eY⊗Λ. The transported R action is the α action on eY. Therefore

    H^0(P⊗M(Y))=H^(−1)(P⊗M(Y))=M(H(Y)),

with no other cohomology, and η induces the isomorphism (2).
The usual truncation-triangle induction gives the selection depths
of claim5. No derived right adjoint has been evaluated in Q_Λ.

## 6. The actual tensor-slot maps survive in arbitrarily low degree

The source group algebra has its trivial one-dimensional module Y=k.
Every group element acts by1, α preserves this character, and
e=(1+z_0)/2 acts by1. Consequently H(Y)=Y. Put M=M(k).

Let T_n=F^nM. Then T_n lies in degrees [−n,0] and its two extreme
cohomology modules are both M. The n tensor slots define a strict
bimodule map

    z_n=η_1η_2⋯η_n:P^n→P^n[−n].                            (11)

Koszul signs make the odd slot maps anticommute. Their product is
well defined after fixing an order; no sum over permutations and no
division by n! is involved.

Its evaluation on M induces an isomorphism

    H^0(T_n) → H^(−n)(T_n).                                 (12)

Here is a truncation proof retaining the maps. For T=FM, write
i:M[1]→T and p:T→M for the canonical extreme maps, identifying the
two cohomology modules through η. Since T lies in [−1,0] and T[−1]
in [0,1], the t-structure identifies Hom(T,T[−1]) with
Hom(H^0T,H^(−1)T). Thus

    η_M=i[−1] p                                             (13)

under these identifications. Apply F^(n−1). The map F^(n−1)p
induces an isomorphism on degree0, and F^(n−1)i[−n] induces an
isomorphism at degree−n, by the extreme-cohomology identifications
in the truncation triangle. Naturality of the other n−1 tensor-slot
maps rewrites (11), up to its harmless Koszul sign, as

    T_n --F^(n−1)p→ T_(n−1)
      --z_(n−1)(M)→ T_(n−1)[−n+1]
      --F^(n−1)i[−n]→ T_n[−n].                              (14)

Induction proves (12).

In particular z_n is nonzero already as a morphism of right B
perfects: a right-B null-homotopy would remain a null-homotopy after
tensoring with M. Thus

    Hom_(Perf(B-right))(P^n,P^n[−n])≠0     for every n≥1.      (15)

These are actual finite-complex self-maps, not only maps in a
Verdier quotient.

## 7. Contradiction to every eventual counit

Let G=−⊗_B^L P on right perfects. The preceding actual-counit note
proves directly from evaluation that F^aε being invertible implies

    RHom(X,Y)→RHom(GX,GY)

is a quasi-isomorphism for X∈thick(G^aB) and arbitrary right perfect Y.
In particular, for every n≥a,

    End_dg(P^n)→End_dg(P^(n+1))                              (16)

is a quasi-isomorphism. All these graded cohomology spaces would
therefore equal those of the fixed finite complex P^a. The latter
has bounded self-Hom amplitude. Equation (15), with arbitrarily
large n, contradicts that bound. This proves (3).

Suspending P preserves the intrinsic eventual counit condition,
because the opposite suspension in its right adjoint cancels.
Every shifted version of this coherent selector therefore fails
the eventual counit as well. Its eventual unit already fails by
canonical claim5, whose proof uses only its selection depths and
top-cohomology projections.

## 8. Remaining boundary

This construction provides a finite, source-faithful choice in which
the extra operator and all relation homotopies are coherent, and it
decides that choice at every positive exponent. It is not a claim
that arbitrary denominator-cleared selectors acquire such an operator.
For a lift without (1)–(2), the tensor-slot maps used in (11) need
not exist. Deciding its counit still requires its actual finite
maps or a different uniform obstruction. No finite-side GSC kernel
is obtained from the coherent exterior lift.


## Canonical implications

There are finite coherent one-degree selector choices for which every intrinsic eventual counit and every shifted version fails. The general eventual-unit obstruction still applies. Arbitrary noncoherent previous lifts remain outside this conclusion.
