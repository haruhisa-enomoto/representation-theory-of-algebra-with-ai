# Direct poset realization by relations generated at the deleted vertex

Date: 2026-09-19T19:44:13+09:00
Agent: Codex (GPT-6)
Status: proved/agent; independent mathematical audit pending

## Result and inputs

The concrete equivalence used in the magnitude proof,

    (mod A)/[mod(A/AeA)] ~= T-Sp,

has a direct proof. Fullness follows by induction along the directed
category. Essential surjectivity follows by assembling the boundary
modules and imposing relations generated at e. The construction realizes
arbitrary T-spaces, not just the one-dimensional objects needed for the
intrinsic inequality.

Combined with the [direct boundary proof](2026-09-19-191454-ambient-boundary-and-irreducible-ext-simplification.md),
this removes Iyama IV's realization theorem, the faithful quotient of an
auxiliary algebra, the Morita comparison, and the intervening description
of modules with projective socle from the proof of the poset equivalence.
The tau-category structure of the quotient remains an input.

Use finite-dimensional right modules over a basic, representation-finite,
representation-directed algebra A over an algebraically closed field k.
Fix a primitive idempotent e, its simple E, and put

    B=A/AeA,        D=(mod A)/[mod B],        P=eA.

The already established inputs, independent of the realization theorem,
are the following.

1. D is a finite directed tau-category. Its indecomposables are the images
   of the indecomposable A-modules X with Xe nonzero. Evaluation gives a
   faithful functor F=D(P,-), naturally identified with X -> Xe. The
   unique source is P, and the unique sink is I=I_A(E).
2. A surviving indecomposable Q is tau-projective in D exactly when it is
   A-projective or tau_A Q belongs to mod B. For a non-tau-projective X,
   the right tau-sequence tau X -> theta X -> X is also a left
   tau-sequence; its last map is therefore a weak cokernel of its first.
3. Every tau-projective Q has dim F(Q)=1. This follows from Sections 1--2
   of the direct boundary proof, using only finite representation type,
   Schur endomorphism rings, and ambient AR duality. In particular eAe=k.

For (1)--(2), use the manuscript's quotient tau-sequence proposition,
evaluation lemma, and the elementary additive identities before their
application to Iyama's realization theorem. The identities exclude a
vanishing middle term when both the last object and its ambient translate
survive. No restricted Yoneda equivalence is assumed below.

## 1. The poset functor and its values on the boundary

Index the tau-projectives other than P by T, and choose ambient
representatives Q_t. Put

    s <= t  iff  D(Q_t,Q_s) is nonzero.

Choose a basis of each line F(Q_t), and normalize the nonzero map
u_t:P -> Q_t to send 1 to that basis vector. Faithfulness of F shows that
Hom spaces between boundary objects have dimension at most one. The
composite of two nonzero such maps is nonzero, since its evaluation is a
composite of isomorphisms of lines. This gives transitivity; directedness
gives antisymmetry. Thus T is a poset.

For X in D define

    F_t(X)=image(D(Q_t,X) -> D(P,X)),       f |-> f u_t.

Precomposition here is injective: F(u_t) is an isomorphism and F is
faithful. If s<=t, composition with a normalized Q_t -> Q_s gives
F_s(X) contained in F_t(X). We obtain a faithful functor

    G:D -> T-Sp,        G(X)=(F(X); F_t(X)).              (1.1)

Here T-Sp denotes vector spaces with increasing T-indexed subspaces and
linear maps preserving those subspaces. For an upward-closed subset U,
write K_U for the T-space with total space k and indexed space k exactly
at the elements of U. Directly from the definitions,

    G(P)=K_empty,       G(Q_t)=K_(up(t)),                 (1.2)

where up(t)={s:t<=s}. In particular, for every Y,

    Hom_(T-Sp)(G(P),G(Y)) = F(Y) = D(P,Y),
    Hom_(T-Sp)(G(Q_t),G(Y)) = F_t(Y) = D(Q_t,Y).          (1.3)

The second equality says that a map from K_(up(t)) is determined by the
image of 1, and that image may be any vector in F_t(Y). Consequently G is
full on maps whose source is a tau-projective.

## 2. Fullness by induction

Order the indecomposables of D so that every nonzero nonisomorphism goes
forward. Such an order exists because D is finite and directed. We prove
fullness on maps out of X by induction in this order, simultaneously for
all target objects Y. The tau-projective case is (1.3).

For a non-tau-projective X, write its right tau-sequence as

    tau X --f--> theta X --g--> X.

Every indecomposable summand of theta X precedes X. Also F(g) is
surjective: P is not isomorphic to X, so every map P -> X is radical and
factors through the right almost split map g.

Given a T-space map a:G(X) -> G(Y), induction lifts a G(g) to a morphism
b:theta X -> Y. Then G(bf)=a G(gf)=0, and faithfulness gives bf=0.
Since g is a weak cokernel of f, there is h:X -> Y with hg=b. Thus

    G(h) G(g) = a G(g).

Surjectivity on total spaces of G(g) implies G(h)=a. This proves fullness;
additivity extends it to arbitrary source objects. Together with
faithfulness from (1.1), G is fully faithful.

This argument requires neither kernels in D nor a realization of D in a
module category. It uses the weak cokernel property only at objects with
nonzero tau.

## 3. The lifting property for relations generated at e

Call an A-module K generated at e when K=KeA, equivalently when it is a
quotient of a finite direct sum of copies of P. For every tau-projective
Q of D and every such K,

    Ext_A^1(Q,K)=0.                                      (3.1)

If Q is A-projective this is immediate. Otherwise tau_A Q is a B-module.
Every map from K to a B-module is zero, since this is true of P. Ambient
AR duality therefore gives

    D_k Ext_A^1(Q,K)
      = overline_Hom_A(K,tau_A Q)=0.

The bar denotes quotienting Hom by maps through injectives; ordinary Hom
already vanishes here. Hence, whenever V -> M is an epimorphism whose
kernel is generated at e, every map Q -> M lifts to V. This is the only
Ext calculation required for essential surjectivity.

## 4. Constructing a module for any T-space

Let (W;W_t) be any finite-dimensional T-space. Form the A-module

    V=(P tensor_k W) direct_sum
        direct_sum_(t in T) (Q_t tensor_k W_t).

Using the chosen bases of Pe and Q_t e, identify

    Ve = W direct_sum direct_sum_t W_t.

Let pi:Ve -> W be the sum map: it is the identity on the first summand
and the given inclusion W_t -> W on each remaining summand. Put
R=ker pi. The inclusion R -> Ve determines an A-linear map

    alpha:P tensor_k R -> V,       alpha(e tensor r)=r.

Set K=image alpha and M=V/K. Then K is generated at e. Since eAe=k,
evaluation of alpha at e is exactly the inclusion of R in Ve. Thus

    Ke=R,                  Me=Ve/R=W.                    (4.1)

By (3.1), every A-map Q_s -> M lifts to V. The same is consequently true
of morphisms in D. Passing to their evaluation images gives

    F_s(M)=pi(F_s(V)).                                   (4.2)

By (1.2), F_s(P)=0 and F_s(Q_t)=k exactly when t<=s.
Under the coordinate identification of Ve, the space F_s(V) is therefore
the direct sum of the W_t coordinates with t<=s. Consequently

    pi(F_s(V)) = sum_(t<=s) W_t = W_s.                    (4.3)

The last equality uses the defining inclusions of a T-space and the term
t=s. Equations (4.1)--(4.3) identify G(M) with (W;W_t). Every T-space is
thus in the essential image of G. This proves the claimed equivalence.

The additional P tensor W summand makes pi surjective even when the
indexed subspaces do not span W. Possible B-module summands of M vanish
in D and do not affect the argument. The construction does not assume
that the Q_t are ambient projectives: (3.1) supplies exactly the lifting
that ordinary projectivity would otherwise provide.

Finally, G(I)=K_T. Indeed F(I)=k, and for each t the identification
D(Q_t,I)=Hom_A(Q_t,I)=D_k(Q_t e) makes F_t(I) nonzero. Hence all these
subspaces equal k. Together with (1.2), this recovers the source and sink
identifications needed in the intrinsic inequality.

## Canonical implications

This is a proof-internal replacement for the poset equivalence in Claim 3,
and consequently for an input to Claims 9 and 21. Their statements and
evidence status do not change. No new catalog claim is needed.

A proof assembled from this note and the earlier direct boundary proof
can omit manuscript Theorem `thm:iyama`, Lemmas
`lem:projective-generator` and `lem:yoneda`, and the intermediate
description of modules with projective socle in Proposition
`prop:poset-realization`. The concrete subspace functor, mesh grading,
purity argument, slice count, and equality proof continue to apply. The
elementary additive identities are retained for these later counts.

The argument still uses AR duality and the quotient tau-category theorem.
It supplies no further removal of the standard-form input in the general,
nondirected proof. The previously recorded finite graded global route and
the original covering route can both use this replacement.

The comparison manuscript is `paper/magnitude-conjecture/main.tex`, source
blob `b8bae236f92b9bdf02568ed76c01cfe2dbef4bf8`. The live manuscript,
frozen F1, and Lean source are not edited. The proof is proved/agent and
awaits independent mathematical audit. No data output is produced.
