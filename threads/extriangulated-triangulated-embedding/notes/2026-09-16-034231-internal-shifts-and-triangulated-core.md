# Internal shifts and the part of an ambient realization they determine

Date: 2026-09-16T03:42:31+09:00
Agent: Codex

## Outcome

Every essentially small extriangulated category has an intrinsic partial
suspension, defined by its zero-middle conflations. This partial suspension
is an extriangulated equivalence between two extension-closed subcategories.
Its infinitely forward-iterable part admits a full extension-closed
triangulated realization by stabilization. Its two-sided iterable part is
already triangulated. These subcategories and their shifts are forced in
every possible ambient realization; they are not choices of an enhancement.

For a Hom-finite, idempotent-complete k-linear category with n
indecomposable classes, the two-sided part is detected after n iterations
of the partial suspension. On the relevant pairs, internal shifts also
determine hypothetical negative morphisms, before an ambient category is
chosen.

The structural arguments here are `proved/agent`. The right-triangulated
criterion and stabilization used in Section 4 are checked literature
ingredients. This is not a construction for the whole extriangulated
category: attachment of the remaining objects is unresolved. In particular,
the core can be zero even when the original category is realizable.
No novelty claim is made for these structural consequences.

## 1. The partial suspension

Let (C,E,s) be essentially small and extriangulated. Define full replete
subcategories

    D = { A : A→0 is an inflation },
    R = { B : 0→B is a deflation }.

For each A∈D choose a conflation

    A → 0 → SA --ω_A⇢.                                 (1)

The two Hom–E sequences give natural isomorphisms, for every X∈C,

    C(X,SA) ≅ E(X,A),     h ↦ h*ω_A,
    C(A,X)  ≅ E(SA,X),    a ↦ a_*ω_A.                    (2)

For f:A→B with A,B∈D, define Sf:SA→SB by

    (Sf)*ω_B = f_*ω_A.                                  (3)

Equation (2) makes this unique and proves additivity, composition and
identity laws. It also identifies the induced map on Hom spaces with

    C(A,B) ≅ E(SA,B) ≅ C(SA,SB).

Thus S is fully faithful. Every object of R occurs as the third term
of a conflation A→0→B, so S:D→R is essentially surjective.
Changing the choices in (1) gives a unique compatible natural isomorphism.
In particular no independent choice of a shift on morphisms is available.

Both D and R are additive and closed under existing direct summands.
For example, if A⊕B∈D, compose the split inflation A→A⊕B with
the inflation A⊕B→0. This proves A∈D without a cancellation axiom.
The argument for R is dual.

## 2. Extension closure and compatibility with realizations

We use the local rotation consequence of (ET4), proved in Section 2 of
the [scalar-conflation note](2026-09-15-221407-scalar-conflations-and-hopf-obstruction.md):
if A∈D and

    A --f--> B --g--> C --δ⇢,

then, writing δ=h*ω_A for h:C→SA, there is a conflation

    B --g--> C --−h--> SA --f_*ω_A⇢.                    (4)

This is a local statement. It does not assume that B or C has a shift,
and its proof uses the dual Baer construction, not an ambient category.

If A,C∈D, equation (4) makes g an inflation. Composing g with
C→0 proves B∈D. Hence D is extension-closed. Dually R is
extension-closed.

For A,C∈D, all three of A,B,C can now be used as first terms in
local rotations. Three successive applications of (4), followed by
the middle automorphism −id_(SB), give a conflation

    SA --Sf--> SB --Sg--> SC

with extension label

    −h_*ω_C ∈ E(SC,SA).                                 (5)

The map δ↦−h_*ω_C is a natural isomorphism

    E(C,A) ≅ E(SC,SA),       A,C∈D,

by the two isomorphisms in (2). The minus sign is the usual rotation
sign; it is not an arbitrary normalization. Consequently S:D→R
is an equivalence of the induced extriangulated categories. In particular
it both preserves and reflects their specified realizations.

Another elementary consequence will be useful: if A∈D, every map
f:A→B is an inflation in C. Factor it as

    A --(1,f)--> A⊕B --(0,1)--> B.

The first map is a split inflation. The second is the direct sum of
A→0 with id_B, hence is an inflation. Their composite is f.
The dual assertion says that every map into an object of R is a
deflation.

## 3. Iteration and the canonical cores

Set D₀=C and define recursively

    D_(r+1) = { A∈D : SA∈D_r }.

Thus A∈D_r precisely when it admits r consecutive zero-middle
conflations. Each D_r is replete, additive, extension-closed, and
closed under existing summands: use Section 2 and induction. Define

    C_+ = intersection of D_r over all r≥0.

This is an extension-closed subcategory of C, S maps C_+ into
itself, and its shift image is extension-closed. For the last assertion,
consider a conflation SA→B→SC with A,C∈C_+. Its middle B
belongs to R. Reflect the conflation across S:D→R. Its inverse
image has endpoints A,C, hence middle B₀∈C_+; thus B≅SB₀.

Dually define R_r by r consecutive inverse shifts and put

    C_- = intersection of R_r over all r≥0,
    C_bi = C_+ ∩ C_-.

The partial equivalence S:D→R preserves C_bi and restricts to
an autoequivalence there. For example, the positive chain of S⁻¹A
starts with A, while its negative chain continues the negative chain
of A; the analogous observation applies to SA. This proves the
two-sided closure without identifying unrelated choices of successors.

Since each object of C_+ has its conflation (1) inside C_+,
that category has enough injectives and zero is its only injective.
The dual assertion applies to C_-. On C_bi, both assertions hold,
so its induced extriangulated structure is triangulated. Equivalently,
use (2), the autoequivalence S, and the standard extriangulated-to-
triangulated comparison.

These cores are maximal in the appropriate sense. A full
extension-closed subcategory of C on which every object has a
zero-middle successor inside that subcategory lies in C_+.
The dual statement holds for C_-. Any full subcategory carrying a
triangulated structure whose induced extriangulated structure is the
restriction of (E,s) lies in C_bi, since all its shifts give
zero-middle conflations inside C. Thus C_bi is the largest such
full triangulated subcategory.

## 4. The positive core has a controlled triangulated completion

Tattar's criterion applies to C_+: an extriangulated category in
which every A→0 is an inflation is right triangulated with fully
faithful suspension and extension-closed suspension image. Its right
triangles induce precisely the original extriangulated structure.

The checked source is Aran Tattar, *Right triangulated categories:
As extriangulated categories, aisles and co-aisles*,
[arXiv:2106.09107v1](https://arxiv.org/abs/2106.09107v1), local
`source/righttrimainv7.tex`:

- Lines 689–707, `thm:nicerighttriextri`: the zero-injective criterion
  and identification with the induced extriangulated structure.
- Lines 419–451: stabilization, its morphisms, and full faithfulness
  when the suspension is fully faithful.
- Lines 470–479, `lem: T extn closed`: extension closure in the
  stabilization and the description inside an existing triangulated category.

Here are explicit preservation checks for the present application.
Write U=C_+. Its stabilization St(U) has objects (A,m), formally
the m-th shift of A. For k≤min(m,n), full faithfulness of S gives

    St(U)((A,m),(B,n)) ≅ U(S^(m−k)A,S^(n−k)B).           (6)

The transition maps between these descriptions are isomorphisms.
Triangles are sequences that become right triangles in U after
a sufficiently large common positive shift, with the standard signs.
In particular U→St(U) is full and

    St(U)(A,B[1]) ≅ U(A,SB) ≅ E(A,B).

For extension closure, positively shift a triangle with endpoints in U
until all three terms lie in U. The shifted endpoints lie in S^rU.
This image is extension-closed, by iterating Section 3, so the middle
also lies in S^rU and can be shifted back to an object of U.
This proof does not require a least possible shift for an object.

Hence U, with its specified structure, is fully realized in St(U).
The dual construction realizes C_-.

If F:C→T is any realization of the original category, the restriction
to U intertwines S with the ambient shift using (1). It extends to a
triangle functor St(U)→T. Formula (6), after the same common shift
in T, proves that this extension is fully faithful. Its image is the
triangulated subcategory generated by F(U), without adding a requirement
to close under arbitrary direct summands. Thus this portion of the
ambient triangulated category is already fixed by C.

## 5. Ambient shifts and negative morphisms are partly intrinsic

Let F:C→T be a realization as in the campaign. For A,B∈C,

    F(B)≅F(A)[1]

holds if and only if C has a zero-middle conflation A→0→B.
One direction is immediate. For the other, transfer the distinguished
triangle F(A)→0→F(B) along the natural identification of E with
ambient degree-one morphisms. Its realization has zero middle term by
full faithfulness. Therefore D and R are exactly the objects whose
successor, respectively predecessor, remains in F(C).

It follows for every r≥1 that

    T(F(A)[r],F(Y)) ≅ C(S^r A,Y)      if A∈D_r,
    T(F(X)[r],F(B)) ≅ C(X,S^(-r)B)    if B∈R_r.          (7)

These are actual morphism groups, not stable quotients. They retain
all maps through projective or injective objects.

At degree minus one, even the weaker axioms of an arbitrary negative
first extension structure N force the corresponding values:

    N(A,Y) ≅ C(SA,Y)       for A∈D,
    N(X,B) ≅ C(X,S⁻¹B)    for B∈R.                     (8)

Apply the negative five-term sequences to (1): both adjacent terms
involving the zero object vanish, so the connecting map is an
isomorphism. Under the minimal negative-first definition these
isomorphisms are natural in Y for fixed A, respectively in X for
fixed B. To identify the other variable through the chosen connecting
maps, require compatibility with morphisms of extensions. Ambient
negative morphisms have that compatibility, as do the endpoint-natural
structures considered in the campaign's completion tests. For these
structures (8) identifies the bifunctor actions, not just the groups.
Thus the search for an ambient negative structure has freedom only on
the remaining pairs, subject to compatibility with (8). No extra
endpoint-naturality axiom is being read into the minimal definition in
Adachi–Enomoto–Tsukamoto, arXiv:2103.09549v1, `def:negative_ext`,
local source lines 194–220.

In particular, C_bi consists exactly of those A for which every
ambient shift F(A)[n], n∈Z, remains isomorphic to an object of F(C).
For objects of this core, all cross morphisms in every degree are
determined by ordinary Hom spaces of C. Their mere compatibility
with a triangulated category cannot be treated as a free choice of N.

## 6. Finite-type detection

Suppose C is Hom-finite, idempotent-complete and k-linear, with n
indecomposable isomorphism classes. It is Krull–Schmidt. Since D and R
are summand-closed and S is fully faithful, S gives a partial bijection
on the n indecomposable classes: each vertex has at most one successor
and at most one predecessor.

The resulting finite directed graph is a disjoint union of cycles and
finite directed paths, including isolated vertices. A path cannot feed
into a cycle, since that would give two predecessors at the entry vertex.
Every path has fewer than n arrows. Consequently

    D_n = R_n = C_+ = C_- = C_bi,

and these are precisely the additive closure of the cycle vertices.
Equivalently, the descending sequences D_r,R_r stabilize by step n.
No computation or assumed list of conflations is used in this bound.

On the core S is essentially surjective because it permutes the finite
set of indecomposable classes. This does not imply that a power of S
is naturally isomorphic to the identity functor: its action on morphisms
may remain nontrivial. Only essential surjectivity is needed.

## 7. Reduction to a one-object enlargement

In the essentially small setting, the realization assertion is equivalent
to the following enlargement assertion:

    For every extriangulated C and every A∈C, there is an
    essentially small extriangulated C' and a fully faithful
    extriangulated functor C→C', inducing isomorphisms on all
    old E groups, such that the image of A admits an inflation
    to zero in C'.                                     (9)

The phrase "inducing isomorphisms" is indispensable. A functor merely
preserving existing conflations is insufficient. Conversely, under the
specified condition its image is extension-closed: every extension
between image objects is an old class, hence its realization is
isomorphic to an old middle object.

An ambient realization gives (9) immediately by adjoining the ambient
shift of A and taking a small extension-closed subcategory containing
the original image. Smallness can be arranged by successively taking
realizations of the set of extensions between the objects already
chosen, and taking finite biproducts, in countably many rounds.

For the converse, assume (9) for all essentially small inputs. After
replacing categories by compatible isomorphic copies, regard the
successive fully faithful functors as inclusions preserving old Hom,
E and s. At a limit stage take the union. It is extriangulated:
each extension and each axiom instance involves finitely many objects,
morphisms and extension classes, so it appears in some earlier stage,
where the necessary realization or axiom witness already exists.
No old Hom or E group changes at a limit.

Starting with C₀, well-order its set of objects and apply (9)
successively so that every object of C₀ acquires a zero-middle
successor. Call the resulting category C₁. Repeat this entire
procedure on C₁, and then on C₂, and so on. Their countable union
C_ω is essentially small, using the fixed small-category universe,
and every object of C_ω has a zero-middle successor in C_ω.
Therefore C_ω is right triangulated with right semi-equivalence.
Stabilization realizes C_ω, and the composite from the original C
is fully faithful, induces isomorphisms on E, and has extension-closed
image. This proves the equivalence.

This is an equivalent-strength reduction, not a proof of (9). In
particular, checking (9) only for the original C does not justify
its repeated application to the enlarged categories.

There is a concrete reason why adjoining a representing functor in
Mod C does not establish (9). A successor SA would have to satisfy
simultaneously

    C'(X,SA) ≅ E_C(X,A),
    E_(C')(SA,X) ≅ C(A,X),

and also End_(C')(SA)≅End_C(A), by (2)–(3). If A is a nonzero
injective object, E_C(-,A)=0 but its successor still has a nonzero
identity. Thus the functor represented by SA on the old objects is
zero while SA is not zero. Restricted Yoneda on the old category
cannot be fully faithful on such an enlargement. New objects and
morphisms invisible to that restriction are genuinely necessary.

## 8. What is still missing

This isolates an intrinsic, realizable part without assuming that the
whole category is algebraic or topological. It does not show that a
realization of C_+ or C_bi extends across the other objects of C.
Such an extension must preserve their cross Hom spaces, the specified
extensions and every realization simultaneously. No gluing theorem with
that generality has been proved here.

There is no claim that a zero core is an obstruction: every exact
category has D=R=0 and is still realizable in the usual small setting.
Nor is the core being asserted to split as an orthogonal direct factor.
The next genuine construction problem is attachment to this fixed
triangulated part, or the general one-object enlargement (9), not
stabilization of the part itself. The reduction has only been stated
in the essentially small setting; it does not settle arbitrary
large-category size issues in the unrestricted question.

## Canonical implications

Record the partial-shift equivalence, the canonical cores and the
forced negative values as structural tools for both construction and
obstruction. The general realization question remains open. The only
new downloaded artifact is the versioned Tattar source in the ignored
literature workspace; no computations or data files were produced.
