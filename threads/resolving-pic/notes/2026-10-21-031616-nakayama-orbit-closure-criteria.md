# Nakayama orbit closures and the missing uniform filtration bound

Date: 2026-10-21T03:16:16+09:00
Agent: /root/nakayama_extension

Status: proved/agent for the stated implications and criteria; the automatic
approximation and counting conclusions remain open. Not independently audited
or owner-checked.

This is a bounded continuation of the self-injective branch. The orbit
stabilizer theorem is an input supplied by /root. The proof below uses the
existing Nakayama-stable AR theorem and does not independently audit it.

## Scope and inputs

Unless expressly stated otherwise, A is a finite-dimensional self-injective
algebra over an arbitrary field k. Modules are finite left modules, and
subcategories are full, additive and closed under direct summands. Write
S = stable mod A, with suspension [1] = Omega^(-1), Nakayama equivalence nu,
and Serre equivalence Sigma = nu[-1].

The following existing inputs are used.

1. A contravariantly finite resolving subcategory is functorially finite and
   has AR conflations in both directions.
2. A resolving subcategory F satisfying nu(F) = F and having those AR
   conflations is Frobenius, with projective-injectives exactly proj A.
   The currently recorded scope of this input is finite-dimensional
   self-injective algebras over arbitrary fields.
3. A contravariantly finite resolving subcategory has uniform finite
   extension generation. Conversely, uniform finite extension generation
   implies functorial finiteness. Here factors are in add G and direct
   summands are allowed after taking filtrations.
4. The new orbit stabilizer theorem of /root gives nu^m(C) = C for some
   m > 0 whenever C is contravariantly finite and resolving.

Inputs 2 and 3 are recorded, respectively, in
`threads/resolving-pic/notes/2026-10-20-230055-ar-boundaries-and-symmetric-counting.md`
and
`threads/resolving-pic/notes/2026-10-08-202914-intrinsic-generation-and-symmetry.md`.

The orbit dichotomy has the field scope above; input 2 is not extended
to all Artin algebras.

## A connected-block dichotomy

**Proposition.** Suppose A is connected and nonsemisimple. If F is resolving,
contravariantly finite and nu-invariant, then

    F = proj A   or   F = mod A.

**Proof.** Input 2 makes F Frobenius with the ambient projectives as its
projective-injectives. Its stable image L in S is therefore thick. It is
contravariantly finite: reducing an ambient right F-approximation modulo
projective maps gives a right L-approximation.

Choose a minimal right L-approximation L_X -> X. The triangulated
Wakamatsu argument, applied to the extension-closed subcategory L, completes
it to a triangle

    L_X -> X -> B_X -> L_X[1]

with B_X in L^perp. Since L is shift-closed, this means orthogonality
against all shifts of objects of L. The assumption nu(L) = L also gives
Sigma(L) = L. For Y in L^perp and X in L, Serre duality gives

    D Hom_S(Y,X) = Hom_S(X,Sigma Y)
                = Hom_S(Sigma^(-1)X,Y)
                = 0.

Thus L^perp is also left orthogonal to L. In particular the connecting map
B_X -> L_X[1] is zero, so the triangle splits. Consequently

    S = L direct-sum L^perp

as triangulated categories.

Every simple A-module is nonprojective: a projective simple over a
self-injective algebra is also injective and forms a semisimple block,
contrary to connectedness and nonsemisimplicity. Its stable endomorphism
ring is its division endomorphism ring, so it belongs to precisely one of
the two summands. Simples in different summands have zero Ext^1 in both
directions.

The undirected Ext^1 graph on the simple modules of a connected Artin
algebra is connected. For completeness, after passing to a basic algebra,
a partition with no crossing Ext^1 makes the two crossing blocks of
rad A / rad^2 A vanish. Products show that they vanish in every
rad^r A / rad^(r+1) A. Nilpotence of rad A then makes the corresponding
sum of primitive idempotents central, giving a block decomposition.

All simples therefore belong to the same triangulated summand. Every
finite module has a finite composition series, so the stable simples
generate S under extensions. One summand is zero and the other is S.
Finally F contains all projectives and is summand-closed, so L = 0 means
F = proj A, while L = S means F = mod A. QED.

For a general finite-dimensional self-injective A, the same argument
applies block by block. A nu-invariant contravariantly finite resolving
subcategory chooses proj A_b or mod A_b on every connected block A_b.
On a semisimple block these two choices coincide.

## Intersection and join of the finite orbit

Let C be contravariantly finite and resolving, choose m > 0 with
nu^m C = C, and set C_i = nu^i C for 0 <= i < m. Define

    I = intersection_i C_i,
    E = the smallest resolving subcategory containing all C_i.

Both are nu-invariant and resolving. Assume now that A is connected
and that

    proj A is properly contained in C,
    C is properly contained in mod A.

**Corollary.** Under these hypotheses,

    I is contravariantly finite  iff  I = proj A,
    E is contravariantly finite  iff  E = mod A.

Moreover, E is contravariantly finite if and only if it contains every
ambient simple module.

**Proof.** The proposition applies to either closure if it is
contravariantly finite. Since I is contained in the proper category C,
it cannot equal mod A. Since E contains a nonprojective object of C,
it cannot equal proj A. The converse implications use the familiar
approximations for proj A and mod A. An extension-closed subcategory
contains all finite modules if it contains all simple modules. QED.

This gives exact tests for the two orbit approximation problems. It does
not establish either equality automatically.

## The join is an ordinary finite-extension closure

Choose G_C in C and r such that C = add F_r(add G_C). Here F_n(add G)
denotes modules admitting a filtration with at most n factors in add G.
Arbitrary finite direct sums are allowed in each factor. Put

    G = P direct-sum (direct-sum_i nu^i G_C),

where P is the basic projective generator. Then

    E = add union_{n >= 1} F_n(add G).                 (1)

**Proof.** Let E_0 denote the right side. It is extension-closed and
summand-closed, contains all projectives, and contains all C_i. Each
syzygy of a summand of G belongs to the corresponding C_i, hence to E_0.
The horseshoe argument shows that a syzygy of a filtered object is in
E_0, up to adding projectives. Summand closure then gives
Omega E_0 contained in E_0.

For an epimorphism X -> Y with X,Y in E_0, pull it back along a
projective epimorphism Q -> Y. The pullback Z fits into

    0 -> Omega Y -> Z -> X -> 0,
    0 -> ker(X -> Y) -> Z -> Q -> 0.

The first sequence gives Z in E_0, and the second splits. Its kernel
is therefore in E_0. Thus E_0 is resolving and is the required join.
The reverse inclusion in (1) is immediate from extension and summand
closure. QED.

**Uniform filtration criterion.** In the same field scope,

    E is contravariantly finite

if and only if there is a finite N such that

    E = add F_N(add G).                              (2)

**Proof.** The reverse implication is input 3. For the forward implication,
choose H in E and r' such that E = add F_{r'}(add H). By (1), H is
a summand of an object of F_s(add G) for some finite s. Substituting
these filtrations gives

    add F_{r'}(add H) contained in add F_{r's}(add G).

To justify the substitution when summands occur, enlarge each filtration
factor by a complement. An extension of X by Y is a direct summand of
the extension of X direct-sum X' by Y direct-sum Y' obtained by adding
split summands. Iterate this operation along the filtration, then refine
each enlarged factor by its G-filtration. This proves (2). QED.

In the connected proper nontrivial case of the preceding corollary, the
following are therefore equivalent:

1. E is contravariantly finite.
2. E = mod A.
3. Every ambient simple belongs to E.
4. The filtration stages in (1) stabilize up to add at a finite N.

There is also a direct bound from condition 3. Choose s such that all
simples lie in add F_s(add G). If ell is the Loewy length of A, the
radical filtration of any module has at most ell semisimple layers.
The same complement-and-refinement argument gives

    mod A = add F_{ell s}(add G).

The Loewy length is useful only after every simple has been included.
An ambient composition or radical filtration does not supply an internal
G-filtration when some of its simple factors have not been shown to
belong to E.

## What these criteria do and do not imply for counting

The existing complete pair supplies uniform extension generation for
each separate C_i. It does not currently supply a uniform bound on the
number of alternations among the C_i in (1). No proof that every
ambient simple belongs to E, or that I contains only projectives, is
obtained here.

Even a proof that E = mod A would presently establish only the uniform
orbit-filtration statement above and the existence of the trivial
averaged complete pair with left class mod A. It would not identify C
with E, make C nu-invariant, or force the injective core of C to be
projective. A core object is Ext-injective on its own C_i; no vanishing
against all the other C_j has been established. Consequently neither
the join equality alone nor the two extreme equalities together are
claimed to imply resolving PIC here.

Thus the orbit criterion is a structural reduction of the approximation
question, not a proof of the self-injective counting case. Its advantage
is that any future approximation construction must establish one of
these explicit extremes; a proper nontrivial nu-invariant approximable
resolving category is unavailable on a connected block.

## Why a direct skew-group lift retains the intersection problem

This last observation is independent of the connected-block argument.
Let a finite group Gamma act on a finite-dimensional algebra A by
automorphisms, let B = A semidirect-product Gamma, and let C be any
isomorphism-closed subcategory of mod A.

For every B-module X, the operators representing group elements give
isomorphisms between Res_A X and each of its Gamma twists. Therefore

    {X in mod B : Res_A X belongs to C}
      =
    {X in mod B : Res_A X belongs to intersection_g (g C)}.       (3)

The direction of the twist convention does not affect the intersection.
In particular, restricting equivariant objects into one original orbit
class already restricts them into the entire orbit intersection.
Equation (3) supplies no proof that this preimage is contravariantly
finite.

There is a second obstruction for inducing a proposed core. Write
Ind = B tensor_A -, and fix twist notation so that

    Res_A Ind(T) = direct-sum_g gT.

The extension B/A is free on the relevant sides. Induction is exact
and sends projectives to projectives, so the usual adjunction on
projective resolutions gives, for every r >= 0,

    Ext_B^r(Ind T, Ind T)
      = Ext_A^r(T, Res_A Ind T)
      = direct-sum_g Ext_A^r(T, gT).                 (4)

No restriction on the characteristic relative to |Gamma| is needed
for this formula. Even ordinary self-orthogonality of the induced core
therefore requires all cross-orbit Ext groups in (4) to vanish.
Self-orthogonality of T only handles the identity summand.

These facts neither exclude a more elaborate equivariant construction
nor certify any such construction. They show why the direct restriction
and induction proposals do not remove the currently missing orbit
approximation and cross-Ext assertions.

## Outcome

The new proved/agent package is the connected-block dichotomy, the
intersection/join criteria, the exact internal-filtration stabilization
test, and the two direct equivariant obstructions. Automatic orbit
closure finiteness and resolving PIC remain open. No all-Artin
extension of the Nakayama-stable input has been asserted. No data files
or durable computations were produced.
