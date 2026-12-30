# Constructing the mesh grading directly on a finite directed tau-category

Date: 2026-09-10T17:34:09+09:00
Agent: Codex (GPT-6)

## Result and limits

Status: `proved/agent`; the construction and its application below have
not been independently reviewed or formalized.

A finite directed strict tau-category with scalar indecomposable
endomorphism rings admits a mesh presentation by a direct induction on
its vertices. This constructs the homogeneous grading needed in the
primitive-deletion proof on the factor category itself. It replaces the
separate invocation of Ringel's ambient standardness theorem and the
subsequent passage through a homogeneous quotient ideal.

This is a proof of the required standardness property, not a way to avoid
the need for an actual mesh model. The poset realization and its fullness
are still used to prove purity of the grading. The global standard-form
and universal-cover theorems are unaffected.

The [earlier dependency audit](2026-08-23-145148-directedness-standardness-dependency-audit.md)
identified direct standardness of the factor as a possible replacement
but supplied no such proof. The construction below fills that step. It
does not infer a grading on the original category from its associated
graded category alone.

Use ordinary composition g composed with f for X --f--> Y --g--> Z.

## 1. A finite directed mesh-presentation lemma

Let C be a k-linear Hom-finite Krull--Schmidt strict tau-category, with
finitely many indecomposable isomorphism classes. Assume:

- C has no cycle of nonzero nonisomorphisms between indecomposables;
- End_C(X)=k for every indecomposable X.

Let Q have these indecomposables as vertices and dim_k Irr_C(X,Y) arrows
from X to Y. It is a finite acyclic quiver. Write a right tau-sequence as

```text
tau X --f_X--> theta X --g_X--> X.
```

When tau X is nonzero this is also the left tau-sequence starting at
tau X. Consequently the outgoing arrow multiplicities at tau X agree
with the corresponding incoming multiplicities at X.

**Lemma.** One can choose representatives of every arrow of Q and match
the arrows tau X -> Y with the arrows Y -> X so that

```text
r_X = sum_(a:tau X -> Y) sigma(a) composed with a        (1)
```

maps to zero in C for every non-tau-projective X. The induced functor

```text
kQ/(r_X : tau X!=0) -> ind C                            (2)
```

is fully faithful and the identity on vertices. After additive completion,
it is an equivalence onto C. Here sigma denotes the chosen matching, not
the magnitude surplus. In particular, C has a presentation with all
arrows of degree one and all defining relations homogeneous of degree two.

The matching in (1) need not be specified before constructing the functor.
All parallel-arrow occurrences are counted and matched separately.

### Choosing maps in topological order

Choose a topological ordering of the vertices and process their targets
in that order. At the step for X, every arrow with earlier target has
already been assigned an irreducible representative forming part of the
appropriate basis of Irr.

If X is tau-projective, choose the components of a minimal right
almost-split map theta X -> X as its incoming arrow representatives.
There is no mesh relation at X. This includes theta X=0.

If tau X!=0, each middle summand Y of theta X is earlier than X, and
tau X is earlier than Y. All outgoing arrows of tau X end in these Y:
the right tau-sequence at X is also the left tau-sequence at tau X.
Thus their chosen representatives are already fixed. Collect them into

```text
f:tau X -> direct_sum_(a:tau X -> Y) Y.
```

The components form bases of all outgoing irreducible spaces, so f is
minimal left almost split. To justify this familiar implication here,
the radical of the finite category is nilpotent. Repeatedly expanding
radical maps modulo its square expresses them as sums of compositions of
the chosen irreducible representatives. Hence every radical map out of
tau X factors through f. Minimality follows from linear independence of
the component classes in Irr: an endomorphism h of the target satisfying
h f=f induces the identity on its multiplicity spaces modulo the
radical, and hence is invertible.

By uniqueness of minimal left almost-split maps, f is isomorphic, with
source fixed, to the first map of the actual tau-sequence ending at X.
Transport that sequence through the isomorphism of middle objects and
call its second map g. Its components form bases of the incoming
irreducible spaces at X. Use them for the still unassigned incoming
arrows, matched with the components of f. Then g f=0, which is exactly
the relation (1).

No earlier choice changes. The newly assigned arrows end at X, whereas
all arrows in any previously completed mesh end at earlier vertices.
Induction therefore gives a well-defined functor (2).

### Proving that there are no further relations

Let M be the mesh category on the left of (2). Fix a vertex U and induct
on the target X in the same ordering. Factoring a nontrivial path by its
last arrow gives an exact sequence

```text
M(U,tau X) -> direct_sum_(b:Y -> X) M(U,Y)
           -> rad_M(U,X) -> 0,                          (3)
```

where the first term is zero if X is tau-projective. For clarity, the
first map in (3) has components given by the arrows tau X -> Y matched
with b.

Here is the relation check behind (3). In the path category, every
positive-length path ending at X has a unique last-arrow component. A
defining relation ending at an earlier vertex, followed by a path to X,
is already zero in the corresponding summand M(U,Y) after factoring out
the last arrow. The remaining defining relation is r_X itself,
precomposed with paths from U to tau X, and these are precisely the image
of the first map in (3). Acyclicity excludes a positive-length suffix
from X back to X. This proves exactness; it is not an assumption that
formal mesh relations already describe C.

The defining weak-kernel and right almost-split properties give the
corresponding exact sequence in C:

```text
C(U,tau X) -> direct_sum_(b:Y -> X) C(U,Y)
           -> rad_C(U,X) -> 0.                          (4)
```

All targets in the first two terms are earlier than X. The induction
hypothesis therefore identifies those terms and their maps in (3) and
(4), and hence identifies their cokernels. For U!=X these radicals are
the full Hom spaces. For U=X, both endomorphism spaces are k and the
functor identifies the identities. This proves full faithfulness and
the lemma.

Both the left and right tau-sequence properties are essential in the
argument. Acyclicity alone does not assert that an arbitrary directed
algebra has only quadratic relations. The assertion here is for the
finite category with the stated tau-structure and scalar endomorphisms.

## 2. Application to the primitive factor

Let A be a basic representation-finite representation-directed algebra
over an algebraically closed field k, let E be simple with idempotent e,
and put

```text
D=(mod A)/[mod(A/AeA)],       P=P_A(E),       F=D(P,-).
```

Iyama's factor theorem and the additive-function realization theorem
give the finite strict tau-category D. As detailed in the
[Schur-image boundary proof](2026-09-10-113511-zero-end-boundary-from-schur-images.md),
it is directed and each surviving indecomposable has endomorphism ring k.
Section 1 therefore supplies the mesh presentation of D directly.
Transport its path-length grading to the actual Hom spaces of D.

The [concrete realization](2026-09-10-095630-faithful-quotient-and-concrete-realization.md)
and the boundary proof identify D with T-Sp, with

```text
F_t(X)=Im[D(p_t,X) -> D(P,X)],       g |-> g u_t,
```

where D(P,p_t) is a line and u_t is its nonzero generator. Each u_t is
homogeneous in the newly constructed grading. Consequently each F_t(X)
is a graded subspace of F(X).

Projection of F(X) onto one degree preserves all F_t(X). Fullness of the
concrete realization lifts it to an endomorphism of X, and faithfulness
makes that endomorphism idempotent. Indecomposability forces the projection
to be zero or the identity. Thus F(X) occupies one degree, denoted g(X),
with g(P)=0.

A nonzero homogeneous morphism X -> Y of degree n induces a nonzero map
F(X) -> F(Y), by faithfulness, so g(Y)=g(X)+n. In particular every
irreducible raises g by one and every nonzero mesh has
g(X)-g(tau X)=2. Since the mesh category is generated in degree one,
rad^n is the sum of the components of degrees at least n. The resulting
g(X) is therefore also the unique nonzero radical-layer degree of D(P,X).
It is intrinsic even though the choice of arrow representatives was not.

The [slice-count and support-inclusion proof](2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md)
now applies without change, giving

```text
epsilon=L-|T|>=0,
epsilon=0 implies dim F(X)=1 for every indecomposable X.
```

The poset-width and two-filtration arguments remain in that proof. This
note simplifies how its grading is obtained; it does not replace those
arguments or infer purity from Hom dimensions without fullness.

## 3. Inputs and canonical implications

The tau-category properties used in Section 1 are recorded in Osamu
Iyama, *The relationship between homological properties and representation
theoretic realization of artin algebras*, arXiv math/0307392v1,
local TeX,
lines 379--401: the weak-(co)kernel exactness, almost-split factorization,
uniqueness, and identification of a nonboundary right tau-sequence with
the left tau-sequence at its translate. The elementary mesh-presentation
proof above is agent evidence, not a standardness theorem attributed to
that source. The source writes composition in the opposite typographical
order; all compositions here are explicitly ordinary function composition.

The construction replaces the local appeal to Ringel, *Tame Algebras and
Integral Quadratic Forms*, 2.4(10)--(11), followed by the homogeneous
quotient argument. The actual homogeneous mesh model is still needed
and is now proved directly for D. The global use of standard forms and
universal covers in Claim 21 is separate and unchanged.

Claim 3's grading and hence Claims 9 and 21 gain this direct construction
as evidence. Their statuses remain `proved/agent`. The older standardness
proof and dependency audit remain valid for their recorded route. No live
paper or Lean source was edited, and no data output or new reference
derivative was produced.
