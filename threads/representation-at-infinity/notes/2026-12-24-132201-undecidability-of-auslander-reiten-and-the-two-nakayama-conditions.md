# Undecidability of Auslander–Reiten and the two Nakayama conditions

Date: 2026-12-24T13:22:01+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We give a single construction in which Auslander–Reiten, Strong
Nakayama and Generalized Nakayama hold simultaneously exactly
on the requested enumerable list. The assertion that they hold
is about **all** finite left modules over the algebra at that
parameter. It is essential to rule out a second witness when
a proposed witness disappears.

The construction has two mathematical inputs. The [two orders of
reading a cycle](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md) give one fixed
injective simple S of infinite grade. The [implementation of
polynomial substitution by one syzygy](2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md)
gives a way of deciding which information to send into the dual
of a resolution. We use these results as proved/agent, including
the existence step in the first one. No numerical size for that
fixed algebra is asserted.

## 1. The theorem

Work over any fixed field k with tables over its prime field.
All modules here are finite. In this note the three left-hand
conditions on a finite-dimensional algebra D mean the following.

* Auslander–Reiten (ARC) asks that Extⁱ(M,D⊕M)=0 for i>0
  imply M projective.
* Strong Nakayama asks that no nonzero M have infinite grade,
  where grade is the least i≥0 with Extⁱ(M,D) nonzero.
* Generalized Nakayama asks this for simple M. Equivalently
  each indecomposable left injective occurs in the minimal
  left injective resolution of D, by applying Hom from simples.

There is no algorithm on multiplication tables deciding any
one of these conditions. The following promises can all be
imposed at once.

1. The connected algebras have a fixed number of simples
   and bounded Loewy length. They are obtained from a single
   fixed algebra by adding one sink, varying just its right
   module. Both ordinary singularity categories separately
   are constant up to equivalence.
2. There is a marked one-dimensional injective simple U.
   Every other simple has grade at most one. Every nonzero
   module of grade at least three is a sum of U.
3. In one case U has infinite grade, so itself violates all
   three assertions. In the other case **every** bounded
   finite complex whose derived dual into D is bounded is
   perfect. In particular every module with vanishing positive
   Ext into D is projective in this case.

One may take basic algebras over the prime field. The
undecidability already holds with data over each prime field,
remaining valid under field extension. We explain scalar
extension in §5.

More precisely use the labels of the
[fixed resolution](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md#1-statement).
For **any computably enumerable list** of these labels there
is a family D(L) for invertible matrices L. The three conditions
hold exactly when the characteristic polynomial of L shares a
root with some printed label. If h≥2 is the first matching print
time there, then

    grade U = h+1,               otherwise grade U = ∞.                 (1)

The matrices of multiplication are affine linear in the entries
of L for each matrix size. In characteristic zero one can take
a **single affine line of algebras of constant dimension** with
rational data, on which the truth set at positive integers is
any prescribed computably enumerable subset of those integers.
In positive characteristic the scalar version over the algebraic
closure can select any computably enumerable set of irreducible
polynomials other than x, taking all their roots. Over the finite
prime field use companion matrices instead.

The same undecidability conclusions hold for the version of
generalized Auslander–Reiten asking for pd≤n given vanishing
of Extⁱ(M,D⊕M) for i>n, its eventual finite-pd version, and
the condition that every finite module with zero positive
regular Ext be Gorenstein-projective. The latter is the left
weakly Gorenstein condition. They also hold for absence of
nonzero bounded finite complexes of infinite grade.

## 2. Three rows testing finite projective dimension

Choose K connected basic with S as at the start, over the
prime field. Take the block containing S, then a basic Morita
equivalent algebra. Infinite grade is preserved since this is
vanishing to all projectives and S remains one-dimensional
since its endomorphism division algebra is the base field.
Use the [fixed resolution](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md)
with both loop counts greater than dim K. Its algebra H has
three vertices in order and its marked simple N is at the
first. Put

    A=K⊗H,                U=S⊠N,                p=e⊗u,       q=1−p,

where e and u are the marked vertices of K and H respectively.
The right projective pA is one-dimensional, and U=Dₖ(pA)
where Dₖ is vector-space dual. In particular every left module
killed by q is a sum of U. Use the following right A-module,
with Y(L) from the same resolution,

    V' = (K₀ ⊠ (1−u)H) ⊕ ((1−e)K ⊠ H₀) ⊕ (K₀ ⊠ Y(L)),

where subscripts 0 denote the semisimple quotient. Let
W be the cokernel of an embedding qA→I into a finite
injective right A-module. Define

    V = V' ⊕ qA ⊕ W,              D = D(L) = ( A   0 ).
                                             ( V   k )

The first result of the [tensor test](2026-12-24-132039-one-nonzero-tensor-tests-all-finite-projective-dimensions.md)
gives U of infinite grade over A. In the case of a match the
second result gives

    V ⊗ᴸ_A X bounded   ⇒   X perfect                                   (2)

for every bounded finite left A-complex X. In the nonmatching
case V ⊗ᴸ_A U=0. Indeed the added summand qA kills U, and
I ⊗ᴸ_A U=0 by duality since Dₖ I is projective. This proves
the same for W. For the same reasons in the matching case

    V ⊗ᴸ_A U ≃ (K₀ ⊗ᴸ_K S) ⊗ₖ (Y(L) ⊗ᴸ_H N).

The rightmost complex has first nonzero Tor in degree h by the
fixed-resolution result and the first factor has nonzero H⁰.
Consequently the first Tor for V,U is in degree h in this case.

## 3. What happens at the sink

Write b,c for the old and new idempotents of D. Use the same
letter U for the inflation (U,0), again a one-dimensional
injective simple by its right projective. For a bounded finite
left D-complex Z let X=bZ, F=cZ and put

    E = cone(V ⊗ᴸ_A X → F).

Here E can be unbounded below. The canonical triangle is

    Db ⊗ᴸ_A X → Z → (0,E) → .

Indeed on the old part the first map is the identity. Mapping
to Dc=(0,k) gives

    RHom_D(Z,Dc) ≃ Dₖ E.                                              (3)

If RHom_D(Z,D) is bounded, (3) and boundedness of F force
V ⊗ᴸ_A X bounded. When there is a match, (2) proves X
perfect. The induced term in the triangle is therefore perfect
and so is (0,E), since E is bounded with finite cohomologies.
This proves the assertion about **every** Z in this case.

For Z=U we have E=(V ⊗ᴸ_A U)[1]. The induced term has
no maps in any degree to D since bD is the left regular
A-module and U has infinite grade over A. Thus

    RHom_D(U,D) ≃ RHomₖ((V ⊗ᴸ_A U)[1], cD).

This proves (1) and also its ∞ case. At any other old simple
T, the summand qA makes Ext¹_D(T,Dc) nonzero by (3). The
sink simple is projective. These give the simple claims.

For the assertion on arbitrary modules, let Z of grade ≥3
be given by an ordinary action V ⊗_A X→F. By (3) the
action is an isomorphism and Tor^A_1(V,X)=0, reading
H⁰,H^{−1},H^{−2} of the cone. Also Hom_A(X,A)=0.
Indeed use

    0 → (0,V) → Db → (A,0) → 0

and apply Hom_D(Z,−). The Hom to Db and Ext¹ to (0,V)
vanish, so Hom_D(Z,(A,0))=Hom_A(X,A)=0.
It follows that I ⊗_A X=0 since its dual is Hom_A(X,Dₖ I).
Now Tor^A_1(W,X)=0 gives qX=0 by the definition of W. Thus
X is a sum of U and F=0 since V ⊗_A U=0 even in the matching
case. This proves the assertion. In fact every indecomposable
other than U has grade ≤2.

In the matching case, a nonzero module of finite pd has
nonzero regular Ext in its last projective degree. Projection
to a last summand of a minimal resolution cannot factor across
the radical differential. Thus bounded regular Ext gives the
claimed numerical bound, and all three left conditions follow.
A perfect complex with zero derived dual is zero by biduality.
In the other case U has zero regular dual, no positive self-Ext
by injectivity, and is nonprojective. It is not even a submodule
of a projective, so is not Gorenstein-projective. This checks
each additional condition in §1 as well.

## 4. Constancy and effectivity

Neither A nor the vertices vary. The Loewy length increases
from A by at most one, using the block powers of rad D. The
tensor product A is connected: a central idempotent is diagonal
at the H vertices, with each diagonal part a central idempotent
of K tensored with a local split corner. Modulo that corner's
nilpotent radical each part is zero or one. Thus each is zero
or one already, and the arrows force agreement. The nonzero V
then keeps D connected. All entries added to V besides the
last part of V' are fixed. The action of that part is affine
linear in L by the fixed-resolution calculation. Multiplication
in D uses that action just once.

For the two singularity categories use the [one-sink
argument](2026-12-24-113628-one-vertex-prescribes-the-support-of-all-complexes-of-infinite-grade.md#1-choosing-the-support).
For clarity, on the left, restriction to b takes projectives to
projectives or zero. Inflation at the old vertices is an exact
inverse modulo perfects: an inflated old projective has a
projective presentation with kernel supported at the sink,
and the map to inflation has kernel supported there too.
On the right, old inflation preserves projectives and their
radicals. Stable maps are unchanged, since no map from cD to
an inflated module survives, and syzygies of inflations are
inflated syzygies. Passing to common high syzygies proves full
faithfulness on the singularity categories. Every first right
syzygy is supported at b since a projective cover is invertible
at c. This gives density. No assumption on the pd of V is used.

Choose the enumeration of machines which halt. In characteristic
zero send the index starting at 1 to itself as a scalar. In
positive characteristic send it to a companion matrix of its
assigned irreducible. Thus a decision on these tables would
decide halting. The fixed K can be hardwired into an algorithm:
it is one finite table over a computable prime field. This is
an existence proof of a reduction. It needs no effective bound
on the size of K obtained by the existence argument for the
original S. All varying input is effective, including the matrix
sizes.

There is **no computable bound in the algebra dimension** on
the finite grade of a simple, even in this family restricted
to the matching cases. Indeed such a bound would decide the
marked test by checking a finite resolution segment, or bound
the relevant halting times directly. The absence of a bound
applies also to any proposed computable function of the full
finite input table bounding the finite grade. In characteristic
zero the finite grades are unbounded even at a single fixed
dimension. Another consequence of (1) and the
[grade cutoff for a source](2026-12-24-122038-the-grade-of-a-quotient-counts-how-many-degrees-lift-to-modules.md#5-one-complement-in-each-degree)
is undecidability of finiteness of the indecomposable tilting
complements to the remaining right projectives. There is
precisely one such complement in each pd from zero up to
grade U, unbounded in the infinite case. The fixed projective
part is Wakamatsu tilting exactly in that case.

## 5. Field extension

All formulas above can first be used over the prime field and
then extended. The extension of S stays one-dimensional,
injective and of infinite grade by scalar extension of its
resolution. The quotient by the complementary vertices stays
one-dimensional. The semisimple quotient of a prime-field
algebra stays semisimple under field extension, since prime
fields are perfect. Thus the test K₀ extends as required.
Extending the fixed injective I preserves
injectivity since it is dual to a finite projective. The
argument for (2) works verbatim, using only eK=k e and the
one-dimensional quotient at e, with no basicness requirement
on the other vertices. This proves truth and failure even
when testing **all** modules over the extension field.

For connectedness after extension, the center of K is local
with residue field the prime field by its action on S. It
remains local on extension, since its radical stays nilpotent
and the remaining quotient is the new field. Formation of
the center commutes with field extension by the finite linear
equations for commuting. Thus K stays connected. In the
assertions over arbitrary extensions the original prime-field
table need not stay a basic presentation. For any fixed
extension the number of simples is constant throughout the
family. If desired take a basic corner there by a fixed choice
of primitive summands on the old vertices, retaining p.
