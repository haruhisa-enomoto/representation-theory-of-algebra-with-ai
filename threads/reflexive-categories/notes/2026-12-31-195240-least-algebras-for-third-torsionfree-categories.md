Date: 2026-12-31T19:52:40+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check. No novelty claim.

# The least algebra in every third-torsionfree class

Let Γ be a basic finite-dimensional algebra over any field k. Write
TF₃(Γ) for the category of finite reflexive right modules X for which
Ext¹_{Γᵒᵖ}(X*,Γ)=0, with * denoting duality into the regular module.
All equivalences are k-linear and additive.

**Theorem.** Every TF₃-equivalence class of finite-dimensional algebras
has a least basic algebra. It is unique up to isomorphism, is a
TF₃-preserving corner of every basic representative, and is the only
basic representative with the smallest number of simple types.
The following formula works without any finiteness assumption on the
number of indecomposable objects of TF₃(Γ) or ref Γ.

Write S_i and L_i for corresponding right and left simples, and e_i for
the primitive idempotents. Let K consist of i for which S_i or L_i has
nonzero Hom or Ext¹ into the respective regular module. Define

    H = { i outside K : S_i ≅ Ext¹_{Γᵒᵖ}(U,Γ)
                         for some reflexive left module U }.

Use the directed graph with arrow j→i whenever

    Ext²_{Γᵒᵖ}(L_i,Γ e_j) ≠ 0.

Let T₀ be the closure of K∪H under following these arrows, including
paths of length zero. Then with e_T=Σ_{i∈T} e_i,

    Γ₍₃₎ = e_{T₀} Γ e_{T₀}

is the least algebra asserted above. More precisely, a set T gives a
TF₃-preserving restriction exactly when it is graph-closed and contains
K∪H. Thus all the passing sets are closed under arbitrary intersections
and nonempty unions. The description of H is a realization criterion,
with no claim of a decision algorithm.

## 1. Realizing the simple quotients of an Ext defect

Use the [extension-defect calculation](2026-09-13-170407-ext-tests-and-extension-closure.md#the-defect-of-one-extension)
on the opposite side. We give the needed argument to specify which
grades enter.

Let U be a finite reflexive left Γ-module and put

    W=Ext¹_{Γᵒᵖ}(U,Γ),

a right module. For any submodule Z⊆W satisfying

    Hom_Γ(Z,Γ)=Ext¹_Γ(Z,Γ)=0,                               (1)

the quotient W/Z is again Ext¹_{Γᵒᵖ}(Y,Γ) for a finite reflexive left
module Y. Indeed choose generators z₁,…,z_m of Z. Use their extension
classes in the m coordinates to construct

    0 → P → Y → U → 0,          P={}_ΓΓ^m.

The connecting map P*→W sends the coordinate projections to the given
generators, hence has image Z. The long exact sequence gives
Ext¹_{Γᵒᵖ}(Y,Γ)=W/Z since P is projective. For reflexivity put
L=ker(P*→Z). The two dual sequences are

    0 → U* → Y* → L → 0,         0 → L → P* → Z → 0.

By (1) the natural map P≅P**→L* is an isomorphism. Dualizing the
first sequence gives 0→L*→Y**→U**. Its last arrow is onto because
the composite Y→Y**→U** agrees with Y→U followed by the evaluation
isomorphism of U. The evaluation maps thus compare the original short
exact sequence with 0→L*→Y**→U**→0 and are isomorphisms on the ends.
They are therefore isomorphisms in the middle as well.

In particular if the support of W misses K then **every quotient of W**
is realized this way. Indeed every composition factor of every Z⊆W
has zero right Hom and Ext¹ into Γ by the definition of K, and
devissage gives (1). For W≠0 take any simple quotient W/Z=S_i.
We obtain i∈H with i in the support of W.

## 2. Intersection and leastness for natural corners

By the [general corner test](2026-09-14-092626-general-higher-enlargements-and-third-torsionfree-corners.md#a-general-natural-corner-criterion-for-t₃),
restriction (−)e_T induces an equivalence from TF₃(Γ) to
TF₃(e_T Γ e_T) exactly when T contains K, is graph-closed, and meets
the support of every nonzero W as in §1. The last condition forces T
to contain H, by testing the singleton supports. Conversely assume
K∪H⊆T. If such a W has support meeting K it is already detected.
Otherwise its support meets H by the simple-quotient argument. This
proves the stated criterion and in particular shows that T₀ passes.
Graph closure now gives the assertions about intersections and unions.

For nested passing sets T⊆T′, the corner restriction from e_{T′}Γe_{T′}
to e_TΓe_T also induces a TF₃-equivalence. Its composite with restriction
from Γ is the restriction for T, and both functors from Γ are
equivalences on these categories.

## 3. Unpointed algebra representatives

Take basic representatives A,B with equivalent TF₃ categories. The
[common-enlargement theorem](2026-09-14-092626-general-higher-enlargements-and-third-torsionfree-corners.md#common-enlargements-preserve-the-higher-category)
places A and B as passing corners in a single finite-dimensional
algebra. More explicitly, for an equivalence F choose X with F(X)≅B
and take End_A(A⊕X). The two displayed summands yield the two
restrictions by the theorem. Passing to a basic generator of add(A⊕X)
retains the two sets of indecomposable summands and gives the same
restriction functors up to Morita equivalence. The TF₃ condition is
Morita invariant, since it can be expressed on the additive category
of projectives and its opposite, by the
[higher completion description](2026-09-14-081316-higher-reflexive-completions-and-finite-maxima.md#definition-and-algebra-specialization).

Choose A with the smallest number of simple types in the given class.
For every B the least passing corner in the common basic enlargement is
contained in both displayed sets by §2. Its number of vertices cannot
be smaller than that of A. Thus its set is exactly the one for A.
The nested restriction observation gives A as a passing corner of B.
If B also has the smallest number of simple types the two sets coincide,
so the basic algebras are isomorphic.

Consequently the least passing corner computed inside any basic Γ is
isomorphic to this A. Indeed A already occurs as a passing corner of Γ,
and Γ₍₃₎ is contained in every such corner, hence has the same minimal
number of vertices. In particular two basic algebras have equivalent
third-torsionfree categories if and only if the algebras Γ₍₃₎ computed
for them are isomorphic. Proper successive passing-corner reductions
terminate there by finiteness and nested restriction.

## Canonical implications

The general TF₃ minimum problem has a positive answer. The support
test of the earlier graph criterion reduces to compulsory singleton
supports outside K. The proof deals with genuine unpointed leastness
through a common finite enlargement. It does not require abelianness
or an Auslander condition and does not assert a corresponding result
for symmetric higher completions.
