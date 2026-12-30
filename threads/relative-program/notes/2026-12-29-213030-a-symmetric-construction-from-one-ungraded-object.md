# A symmetric construction from one ungraded object

Date: 2026-12-29T21:30:30+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Owner direction, 2026-12-29, on the input to the common parameter

> ideal I(M) is very natural, but not sure about bounded graded object etc. What happens?

Interpretation (agent) — seek a construction from an ordinary object
that recovers every finite match, including in infinite type.

## 1. The statement for modules

Take a single module M over a finite-dimensional algebra. Form the two
bounds

    Sub M = submodules of finite sums of M,
    Fac M = quotients of finite sums of M.

Assume just one of these has finitely many indecomposable types. We
will assign M a canonical ideal J(M) with

    S(J(M)) ⊆ Sub M,             D(J(M)) ⊆ Fac M,                  (1)

where S reads off sources of monomorphisms and D targets of
epimorphisms in the ideal. Its two families have the same finite
size, and their common subquotient hull is the hull of M.

There is a simple rule when M is a generator or a cogenerator of
its hull. For a generator, S(J(M)) is **all** of Sub M. For a
cogenerator, D(J(M)) is **all** of Fac M. The rule on arbitrary M
agrees with both. It is symmetric under taking opposites.

In particular every match is obtained. Take the direct sum of the
indecomposables in either family. These are two representatives
of the same parameter. Indeed the sum on the submodule side is
a generator of the hull, and the sum on the quotient side is a
cogenerator. We will define equality of parameters before forming
any ideal or either of its two families.

The key choice is to maximize the common hull first. Keep this
choice and maximize the next common hull, and continue. The
maximum exists at every step even when several mutually incomparable
matches satisfy (1).

For comparison with the [single-round
ideal](2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md#1-start-with-one-object),
that earlier ideal uses just the hull of M. Here one remembers
which objects embed in M or occur as quotients of M inside it.
Taking M to be a projective generator or an injective cogenerator
of the hull recovers the single-round ideal whenever the finite
bound holds.

## 2. The largest hull inside two bounds

Use an essentially small, idempotent complete extriangulated category
C, Hom-finite over a commutative Artinian ring with bilinear
extensions. Write Sub, Q, H for closure under inflation sources,
under deflation targets and under both. They include the zero
object, finite sums, summands and isomorphisms. Size counts
indecomposable types. We use

    H(A) = Q Sub(A) = Sub Q(A),

by [commutation of the
closures](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md).

For now take any inflation-closed A and deflation-closed D. At
least one has finite size. Call a hull B eligible if

    B = H(A ∩ B) = H(D ∩ B).                                       (2)

Thus in B every object is a deflation target from A ∩ B and
an inflation source into D ∩ B. All these tests use the original
conflations, since a conflation with middle term in B stays in B.

**Lemma.** There is a largest eligible hull. It can be computed by
starting at C and repeating

    B ↦ H(A ∩ B) ∩ H(D ∩ B).                                      (3)

**Proof.** Both factors are subhulls of B. The operation is
monotone, so it preserves the inclusion of every eligible hull.
At a fixed point both factors are all of B. For termination
suppose A is finite and write Bᵢ for the iterates. The descending
A ∩ Bᵢ stabilize, say to A₀. Then H(A₀) ⊆ Bᵢ₊₁ ⊆ H(A₀)
as soon as stabilization has occurred. The proof for D finite
is dual. Alternatively one may alternate the two operations
separately. Their common fixed points are the same and every
two operations return to the finite side. ∎

When B has enough projectives P and injectives N, (2) just means

    P ⊆ A,             N ⊆ D.

Indeed a deflation onto a projective splits, and an inflation
from an injective splits as well. The converse uses sufficiency
of the two boundaries. This describes the choice entirely by
which boundary objects fit the two bounds.

For the initial input A=Sub M and D=Q M the largest eligible hull
is **automatically H(M)**. In particular there is no iteration of
(3) at the first step.

## 3. The rule

Suppose the first largest eligible B has enough projectives and
injectives. This is automatic if both bounds are finite. In fact
(2) gives a finite generator and a finite cogenerator, so apply
the [hull theorem](2026-12-29-093306-recovering-ar-serre-duality-inside-a-hull-from-deflations.md).
Even with just one finite bound, the same theorem gives AR–Serre
duality and finite boundaries under our hypothesis on B.

For a module M the hypothesis holds because H(M) is the module
category over the quotient by the annihilator of M. The regular
module of this quotient embeds in a finite sum of M by evaluation
on generators. In the extriangulated setting the hypothesis also
holds for every M with one finite bound under [one finite count above the
minimum](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md),
with the assumptions there.

Record B. Stop if both boundaries are zero. Otherwise take

    V = B/[N],          L = π⁺,          R = τπ⁻ : B → V.

Here L is the costable projection and R the stable projection
followed by AR translation to the same category. Use the
[relative structure and the two
projections](2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md#2-one-symmetric-operation).
Replace the two bounds by

    A′ = R(A ∩ B),               D′ = L(D ∩ B)                     (4)

in V, including isomorphic objects. Now apply (3) there, record
the largest eligible hull and continue. In the very first step
for M these new bounds are simply

    Sub(RM),                      Q(LM).

Indeed R takes inflations to inflations, and an inflation into RM
lifts by realizing the relative extension with prescribed middle
term up to projective summands. More explicitly the lifted middle
term belongs to the additive closure of M and the
projectives. The latter already belong to Sub M, so its source
lies in Sub M. Dually for Q. This argument works with powers of
M throughout.

Here are details ensuring the rule is defined.

* By (2) the first bound in B contains P and the second contains
  N. Thus (4) gives families closed in the respective directions,
  and their inverse images in B are exactly A ∩ B and D ∩ B,
  by the relative reduction
  correspondence.
* One finite bound suffices at **all** remaining stages. Indeed
  V has finite boundaries and the factorization and approximation
  lemma
  applies on both sides. The families forced by zero are finite
  because one lies in the finite bound and [partial
  suspension](2026-12-27-165731-closed-singletons-and-simple-objects.md)
  identifies the two. Thus every hull in V has both adjoints to
  its inclusion. Reflect the projectives of V and coreflect the
  injectives to obtain enough of both in any such hull. Indeed
  adjunction gives projectivity or injectivity, and factoring a
  deflation or inflation through the adjunction map and cancelling
  gives sufficiency. Apply the hull theorem again to the finite
  bound restricted to the new largest eligible hull.
* The two boundary sizes are equal by [boundary
  balance](2026-12-29-125106-enlarging-a-hereditary-extriangulated-structure.md#the-two-bases)
  applied using the finite closed generator on its side. In (4)
  the finite bound therefore drops strictly whenever either
  boundary is nonzero. At a zero boundary on both sides every
  object of B is forced on both sides by zero. In particular
  B is finite and is H(0) in the current category.

These steps define a finite list of hulls, with no grading or
length supplied as input. Use the same quotient equivalences when
comparing two lists with a common prefix. Naturally isomorphic
choices do not change any replete subcategory. Opposite interchanges
the bounds and the projections.

## 4. Two distinguished representatives in each class

Call M permitted if at least one of Sub M, Q M has finite size
and H(M) has enough projectives and injectives. Take basic objects
up to isomorphism, ordered by inclusion of their additive closures.
Identify permitted objects when §3 gives the same list. Neither an
ideal nor a match is used to define this relation.

**Theorem.** Each class has a largest representative generating
its hull under deflations. Its additive closure is inflation-closed.
This gives a bijection from the classes to the finite inflation-closed
families whose hull has enough injectives. Dually the largest
cogenerating representatives give the deflation side. The size is

    number of indecomposables in the terminal hull
        + sum of the preceding projective boundary sizes.          (5)

Thus the classes of ordinary objects are common parameters.

**Proof.** Here is the one direction. Given a list computed from
bounds A,D, start with the terminal hull and take full inverse
images successively by R inside the preceding hulls. This gives
an inflation-closed U inside A. Indeed the terminal bound contains
the terminal hull since all its objects are forced, and (4) gives
the induction on bounds. Inverse image preserves the closure by
the reduction correspondence. Each inverse image has the entire
current hull as its hull since it contains P. It restores precisely
the deleted projectives, proving (5).

Take the basic sum u of U. Then

    Sub u = U,          Q u = H(U) = B.

Hence u is permitted. Its list starts with B. Its next two
bounds are exactly the family one step down in our construction
of U and the **whole** next category. Whenever the second bound
is unrestricted, (3) simply takes the hull of the first bound,
and the second remains unrestricted after (4). So the list for
u is exactly the one we started with.

Conversely take any permitted M generating its hull B, so
Q M=B. Its first bound Sub M is finite, since finiteness of
the alternative bound would make B itself finite. With the
second bound unrestricted in B, the successive restrictions
discard nothing on the first side. Taking inverse images by
R therefore recovers exactly Sub M. Thus every generating M
in the class satisfies add M ⊆ U and u is the largest such
representative. This also gives surjectivity for every finite
inflation-closed U with enough injectives in its hull. Indeed
that hull already has enough projectives by finite generation,
and its generating object u recovers U. Injectivity follows
because u belongs to the given class.

Take opposites for the other side. Formula (5) is unchanged by
boundary balance. ∎

In particular for a class with families U,T the generating
representatives are precisely the basic objects satisfying

    P ⊆ add M ⊆ U,        Sub M = U.

Necessity uses splitting of deflations onto projectives. For
sufficiency P makes M a generator. The cogenerating representatives
are characterized by N⊆add M⊆T and Q M=T.

## 5. A universal property and the canonical ideal

Compare the lists of two classes by inclusion at the first
different hull. This is a partial order. The stopping rule rules
out a proper prefix. **Both inclusion orders are respected.**
Indeed inclusion of the U families gives inclusion of their hulls.
When these are equal, inclusion persists on projecting by R.
Repeat, or use the dual argument for T.

Among all classes whose two families lie in A,D respectively,
§3 gives the greatest one for this order. To see this, the
construction of §4 and its dual give a class within the bounds,
even when A,D came from different objects. The hull of any
competitor satisfies (2) since its two families generate it.
A proper inclusion settles the comparison. In case of equality the next two
families of the competitor satisfy (4), so continue. In particular
enlarging both bounds can only increase the answer in this order.

There is no claim of optimization by size or by inclusion of
ideals. The construction of §4 already gives the bijections.
To obtain the [canonical ideal](2026-12-29-195200-closed-subcategories-from-one-ideal-of-the-ambient-category.md#1-read-one-ideal-in-two-directions)
J(M) as well, start at zero and go backwards. In each hull generate
by all inflations whose L- and R-images belong to the next ideal.
Deflations give the same result. The [lift
formula](2026-12-29-210055-constructing-the-ideal-from-a-graded-object.md#2-one-symmetric-operation)
gives exactly the two inverse images in §4. Alternatively use
[just one test on maps between the lifted projectives and
injectives](2026-12-29-211919-what-the-two-projections-remember-about-an-ideal.md#4-a-finite-list-of-source-and-target-objects).
Thus equality of lists, equality of canonical ideals and equality
of either largest representative are equivalent.

## 6. An object whose two bounds compete

Use interval representations of 1→2→3 and let

    M = 13 ⊕ 2.

The hull is all the modules. The projectives are P=add{3,23,13}
and the injectives N=add{1,12,13}. Directly

    Sub M = add(P,2),            Fac M = add(N,2).

For example 1 cannot embed because the first arrow of M is
injective. Nor can 12 embed, since the composite arrow from 1
to 3 is injective. Dually 3 and 23 cannot be quotients, since
the composite is surjective. The other intervals occur as
asserted.

After deletion the category has objects 2,23,3 up to sums,
with the ordinary structure of representations of 2→3. Indeed
the surviving representations are supported there and there are
no maps from an injective to any of them. Their conflations
are relative and they give the entire quotient with this
structure, since restriction to this support identifies their
extension groups. We have R2=3 by the almost split sequence
3→23→2, and L2=2. The new bounds are add 3 and add 2. They
have no nonzero common eligible hull. Thus J(M) is [13], with
families P and N. The common summand 2 in the two original
bounds cannot be kept at this hull. The smaller match
(add 2, add 2) also fits the bounds, so there is no greatest
candidate by simultaneous inclusion of both families.

Now take M′=13 ⊕ 2 ⊕ 1. Since R1=2, the two new bounds are
add{2,3} and add 2. The largest common hull there is add 2.
This gives

    S(J(M′)) = add(P,1),         D(J(M′)) = add(N,2).

The [calculation of the lifted
ideal](2026-12-29-204326-deleting-a-boundary-from-a-two-sided-ideal.md#6-a-small-calculation)
gives generators id₁₃, id₁ and 23→2. The same object 2 that
was discarded for M contributes on the quotient side for M′.

## Canonical implications

Ordinary objects, modulo equality of the successive largest hulls,
already parametrize the finite matches on two-sided hulls. This
works in a single fixed category. The grading is optional. The
rule extends to two arbitrary bounds with one finite and a
two-sided first largest hull. The induced partial order extends
the two inclusion orders simultaneously.
