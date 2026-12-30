# Two semibricks classify Serre subcategories of the category of opposite pairs

Date: 2026-12-22T06:02:13+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use [D(A)](2026-12-22-060022-opposite-filtrations-and-simple-pairs.md) and
[the monoids P(A) and M(D(A))](2026-12-22-060107-a-commutative-monoid-of-semibricks-with-multiplicities.md) over any field.
Here Serre means that the middle of a conflation belongs iff
both ends belong. Serre subcategories correspond in order to
faces of the Grothendieck monoid. See [Saito, Theorem A, lines
536–550 and 3234–3246](https://arxiv.org/abs/2206.15271v2) and
[Enomoto–Saito, lines 325–333 and § on Serre subcategories
and faces](https://arxiv.org/abs/2208.02928v2). We classify these
faces, including in E-infinite type.

## Classification

The parameters are ordered pairs (S,T) of possibly infinite
semibricks such that

- every finite subset of S∪T is stable at a common integral
  weight (zero on the classes and strictly negative on all proper
  nonzero submodules), and
- each member of each list occurs on its own side of some equality

      Σ_{B∈S} a_B [B] = Σ_{C∈T} b_C [C],                         (1)

  with finitely supported nonnegative integer coefficients. Here
  occurrence means that its coefficient is positive.

Take all pairs in D(A) with X∈Filt S and Y∈Filt T. The resulting
Serre subcategories are distinct and exhaustive. Inclusion is
coordinatewise inclusion of the **wide categories** Filt S, Filt T.
The maximal cancellative quotient of the corresponding face is the
monoid of solutions (a,b) of (1).

For example a common stable semibrick of r members of the same
class gives a face with cancellative quotient

    { (a,b)∈ℕʳ×ℕʳ : Σa_i=Σb_i }.

Its group has rank 2r−1 even though its ordinary class image
has rank one.

## Proof by closing under summands

Put C=mod A × (mod A)ᵒᵖ, d(X,Y)=[X]−[Y]. Given a Serre
subcategory F of D(A), let E=add_C F. We have E∩D(A)=F, since
the complementary summand to a balanced one inside a balanced
object is balanced. The category E is extension closed by padding
the ends with complementary summands and using split extensions
on the added objects.

Let H be the cone of all finite nonnegative **rational** sums of
d(U) for U a subobject in C of an object of F. Let L=H∩(−H).
If U is such a subobject then

    U∈E  iff  d(U)∈L.                                            (2)

Indeed for the forward implication use a complementary summand.
For the reverse clear denominators in an expression of −d(U)
as a sum. Use several copies of U, if necessary, and the other
subobjects to get a balanced subobject in a finite sum of objects
of F. Its quotient is balanced too. The balanced subobject belongs
to F, proving the claim for its summand U.

For a morphism between objects of E the kernel and image are both
subobjects of objects of F. Their d-vectors sum to a vector in L,
so both are in L. This proves kernel and image closure by (2).
For cokernels, write the target as a summand of an object of F
and quotient that object by the image. The dual of (2) applies
to this quotient, whose d-vector is in L. Indeed the vectors of
quotients generate −H, with the same lineality space L.
This gives cokernel closure as well. Therefore E is wide in C and
has the form Filt S × (Filt T)ᵒᵖ. Each simple in E is a summand
of some object in F, giving the participation condition (1).

For a simple of E, every proper nonzero subobject in C has vector
in H outside L by (2). For finitely many simples take the finite
list of possible vectors. There is a rational linear form zero on
L and strictly negative on this list. Indeed their convex hull
modulo L misses zero, since any real convex dependence over the
rational data could be taken rational and would put the participating
vectors in L. Strict separation of a compact polytope from zero
and rational approximation give the assertion. Clear denominators.
In the opposite coordinate negativity on subobjects means positivity
on proper quotients in mod A. This is simultaneous stability as stated.

Conversely fix the indicated S,T. For any one object on the list
choose one stabilizing weight for all the finitely many factors
used on the two sides. A cut uses a submodule on the first side and
a quotient on the second. These have weights ≤0 and ≥0 respectively,
so are both of weight zero. In the abelian category of semistables
the two cut objects and the two remaining objects use only the
respective stable factors. Equivalently, intersect with a stable
filtration, where equality forces each induced piece to be zero
or a full factor. This proves the Serre condition, since extension
closure was automatic. By (1) each indicated simple occurs as
a summand of a balanced pair formed from sums of those simples.
Thus E recovers both lists and proves the order assertion.

The assignment of the two respective composition vectors is additive,
takes values in the solutions of (1), and realizes them all on sums
of simples in the two wide categories. To see universality under
cancellation fix finite supports enlarged so that a solution with
all these entries positive exists. Take the corresponding pair Z of
semisimple objects. For a given (X,Y) on those supports, adding Z
allows one to split off any simple subobject of X in Filt S.
Indeed use a subobject in X⊕Z₁ formed by that simple and the
remaining summands of Z₁ after deleting one copy of this simple,
matched with the quotient Z₂ of Y⊕Z₂. Replacing by the direct sum
of the cut and remainder preserves the extra Z and replaces X by
the simple plus its quotient. Repeat, and work dually in Y.
The two semisimplifications thus determine the cancellative image.
Relations inside a face are computed there, since no conflation
move from a class in the face can leave it.

## Consequences

A is E-finite iff every Serre subcategory of D(A) is invariant
under exchange. In that case **the full lattice is wide A**, by
W↦D(W). Indeed every simple pair is then diagonal. Equivalently
all the stable lists above are finite, their union is a semibrick,
and independence forces S=T. Every W does occur, by the opposite
flag theorem. In E-infinite type take two different bricks stable
at one weight with the same composition class, by [Claim 11](../CLAIMS.md#11-orthogonality-and-descent-to-smaller-categories).
The ordered singletons give a nonsymmetric Serre subcategory.
One also obtains strict chains of arbitrary length, using (S,S)
for arbitrarily large such lists and successively deleting members.
In E-finite type the height is exactly n by rank descent for wide
inclusions and the ordinary Serre chain. Equivalently the natural
group maps from all faces of M(D(A)) into its group are injective
exactly in E-finite type, using the rank example above.

There is a separate criterion for **injectivity alone** of
P(A)→M(D(A)). It holds iff every finite semibrick is simultaneously
stable at some integral weight. For sufficiency, each W=Filt S
gives the Serre subcategory corresponding to (S,S). Thus equality
of two diagonal classes forces equality of their wide closures.
Inside this Serre subcategory the two relative composition vectors
are invariant, proving equality in P(A).

For necessity let a finite semibrick S fail simultaneous stability.
By the same finite separation argument modulo the span of the
classes of S, a nonempty sum of proper nonzero submodule classes
of the members of S lies in their integral span, after clearing
denominators. Moving negative coefficients across gives a submodule
U of a sum of members of S with the same class as a sum V of
members of S. Here U is the direct sum of the chosen proper
submodules and possibly some members of S. In particular U∉Filt S.
Take X to be the direct sum of the containing sum and V. The pair
(X,X) has the cut (U,V). Write (Q,K) for the remainder. Applying
also the exchange duality and regrouping the four pairs gives

    2[(X,X)] = [(U,U)]+[(V,V)]+[(Q,Q)]+[(K,K)].

The analogous equality is impossible in P(A) by its face P(Filt S).
This proves necessity, with a witness already on the double of a
diagonal.
