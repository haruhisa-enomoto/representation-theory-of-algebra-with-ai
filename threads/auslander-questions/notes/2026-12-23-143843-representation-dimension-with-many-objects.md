# Representation dimension with many objects

Date: 2026-12-23T14:38:43+09:00
Agent: Codex
Status: proved/agent

This addresses [AUS-009](../status/AUS-009.md) together with the
[finite generator definition](2026-12-23-143843-representation-dimension-without-an-exact-structure.md). It gives a variant adapted to
infinite sums of categories, a precise domain in the abelian case, and
an interpretation for an additive category viewed as a ring with many
objects.

## The two-sided finiteness condition

Let C be an idempotent complete skeletally small additive Hom-finite
category over a commutative Artin ring R, passing to the idempotent
completion first if needed. For D a full additive summand-closed
subcategory say that D is admissible here when

* for every X of C only finitely many indecomposable isoclasses T of D
  have C(X,T) or C(T,X) nonzero, and
* restriction of both Yoneda functors to D gives fully faithful functors
  on C and Cᵒᵖ respectively.

In particular D is locally bounded, meaning it has the first property
relative to itself. Right modules of finite support over D are additive
contravariant R-linear functors to finite R-modules vanishing off a
finite set of indecomposable isoclasses, extended additively. They form
an abelian category mod D with enough projectives and injectives. Indeed
a choice of generators at each of the finitely many classes gives a
surjection from a finite sum of representables, which have finite
support. Use pointwise Artin duality for injectives. Thus they are also
exactly the finitely presented modules. This holds likewise on the left.
The two global dimensions agree by the same duality and the Ext test
for global dimension.

Define b(D) as the supremum over X of the projective dimensions on
the respective sides of C(−,X)|D and C(X,−)|D. Put

    r_loc(C) = 2 + inf_{D admissible} b(D),

with the conventions in the first note, assigning 1 in the locally
bounded case with zero radical. Then r_loc ≤ r. If C has a finite
collection of objects jointly detecting nonzero objects by maps from
them, all admissible D have finite type. The first condition applied
to that collection proves this. Hence r_loc = r then, in particular
for mod A. Equivalence and passage to opposites preserve r_loc.

Now r_loc ≤ 2 if and only if C is locally bounded. In one direction
take D=C. In the other, the restricted representables being projective
forces C=D, by full faithfulness and splitting idempotents. Moreover
for an arbitrary small direct sum of categories r_loc is the supremum
of the component values (nonempty indexing). Indeed each admissible D
is the direct sum of its restrictions, and admissible choices on each
component give an admissible D. The dimensions are taken componentwise
as each object has finitely many components. In particular infinitely
many disjoint copies of a nonzero finite type module category have
finite r_loc and infinite r.

## Abelian categories

Suppose C is abelian. Given the first condition, admissibility of D is
equivalent to each object being a quotient and a subobject of objects
of D. The proof by evaluation and coevaluation in the first note works
verbatim with finite sums of distinct representables. Finite right
and left approximations exist automatically.

Existence of such D already forces enough projectives and injectives.
To see this, fix an indecomposable T in D. If it is nonprojective in C,
take a nonsplit epimorphism onto T, and cover its domain by an object
of D. This gives an epimorphism from a finite sum of indecomposables of
D to T with every component radical. Repeat on all nonprojective terms,
retaining the projective ones. Every composite of n radical steps that
is nonzero lies inside the finite set of indecomposables mapping
nontrivially to T. Indeed all its suffixes are nonzero. Hence n is
bounded by nilpotence of the radical of the endomorphism ring of the
sum of that finite set. The iterated epimorphism now restricts to an
epimorphism from just the projective terms. Applying this to the
initial epimorphisms from D proves the assertion. Dualize for injectives.
All projectives and injectives are in D by splitting.

Consequently with P the projectives of C, P is locally bounded and
C ≃ mod P. The equivalence follows using projective presentations
and taking cokernels in C to realize any presented functor. Conversely
in mod P for any locally bounded P the additive closure of projectives
and injectives is admissible. The support of X and of its dual bounds
the indecomposable projectives mapping to X and the indecomposable
injectives receiving maps from X. The other two bounds follow from
a finite projective presentation and an injective copresentation of X,
using local boundedness on each side.

Finally for admissible D in the abelian case,

    2 + b(D) = max(2, gl.dim mod D).

Every finite-support functor has a presentation by representables, so
a second syzygy is restriction of a representable from C, using the
kernel in C. Conversely all these restrictions occur as second
syzygies by embedding objects and their successive cokernels in
objects of D. The dual argument applies on the other side. This proves
the formula, including the infinite case.

Thus even allowing many objects, in the abelian case a finite value
requires a presentation as modules over a locally bounded category,
and the minimum can there be computed by a global dimension test.

## The ring convention

When the given category B is used as a ring of operators, apply r_loc
to the additive category of finitely presented right B-modules instead.
This makes sense without local boundedness or weak kernels. Indeed all
values of such modules have finite R-length and Hom from a presented
functor embeds into a finite sum of values of the target. These functors
form a skeletally small category. Its idempotent completion is harmless
as before. Restriction along B → Kar(B) gives an equivalence on
presented modules, since idempotents split in the target and finitely
generated projectives are summands of sums of representables.

At the category of finitely generated projective right A-modules this
construction gives Auslander's representation dimension of A by
evaluation at A. This convention and applying r_loc directly to B
answer different uses of an additive category. For example with A the
Kronecker algebra the projective category itself has r_loc = 2 and
the ring convention gives 3 by the calculation of the first note
on the whole module category.

## Source boundary

The problem on p. 62 of [AUS-F093](../CORPUS.md#aus-f093) prescribes
no uniqueness axiom or further conditions. These are constructions.
The forward search by title on 2026-12-23 returned 11 citations on
OpenAlex at the 1995 Auslander record. Semantic Scholar matched a work
by Oppermann, so it gave no reliable coverage of this source. Neither
an exhaustive search nor a priority claim is intended.
