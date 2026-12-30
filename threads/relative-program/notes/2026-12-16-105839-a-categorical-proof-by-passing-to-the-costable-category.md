# A categorical proof of equidistribution by passing to the costable category

Date: 2026-12-16T10:58:39+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## The theorem

Let C be idempotent complete, extriangulated and of finite type, and
suppose the underlying additive category is linear and Hom-finite over
a commutative Artinian ring. Write P and I for its projectives and
injectives. Subcategories are full, replete, additive and summand closed.
Use Q for closure under targets of deflations and S for closure under
sources of inflations, including deflations from zero and inflations
into zero. Size counts indecomposable isoclasses.

There is a **common recursive parametrization** of the Q-closed and
S-closed subcategories. It preserves size, the smallest subcategory
closed both ways, and the multiset of residue division rings. The
parameters are successive choices of subcategories closed both ways
in smaller finite extriangulated categories.

Here is the whole idea. Work inside the smallest such hull B. Now a
Q-closed subcategory contains the injectives of B and an S-closed
subcategory contains its projectives. Remove these compulsory objects.
Auslander–Reiten translation identifies the two remaining problems
with the two closure problems in a single smaller category:

    B⁺ = B / [injectives of B].

The crucial choice is its extriangulated structure. **First make the
injectives projective as well**, keeping all extensions that allow
this. Then take the ideal quotient. Its injectives are the images of
the old injectives under AR translation. This is exactly what is
needed on the S-side.

This proof is independent of the root and matrix arguments. It uses
neither a grading nor a presentation of the AR quiver.

## 1. Three facts about the boundary

We recall the ingredients to specify the generality. No linearity
assumption on the extension bifunctor is needed.

* There are AR extriangles and enough projectives and injectives.
  For the latter, repeatedly replace nonprojective summands by
  the middle terms of their AR extriangles. Composing gives deflations.
  The remaining nonprojective components eventually vanish by radical
  nilpotence and may be cancelled by idempotent completeness. See
  [the AR and cancellation arguments, §§1–2](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md).
* For an additive subcategory T put `[T](X,Y)` equal to the maps X → Y
  factoring through T. Then

      Y ∈ Q(T)  ⇔  C(P,Y) = [T](P,Y),
      X ∈ S(T)  ⇔  C(X,I) = [T](X,I).                               (1)

  This notation means equality for all objects on the indicated
  boundary. For the first test, lift through a deflation from T in
  one direction. In the other, factor a projective deflation through
  T and cancel. Deflations compose, so one step already gives the
  closure. The other test is dual.
* There is an additive equivalence

      τ : C/[P] → C/[I]

  sending each nonprojective indecomposable Y to the start of its AR
  extriangle. In particular |P| = |I|. To check the hypotheses carefully,
  use [Lin, *Abelian quotients arising from extriangulated categories
  via morphism categories*](https://arxiv.org/abs/2007.15806v1),
  source lines 591–632.
  The duality there assumes enough projectives and injectives. It sends
  the contravariant defect of an extriangle to its covariant defect,
  between the finitely presented functors on the two quotients.
  Compose with ordinary Artin duality on the target. Both additive
  quotients have Artinian endomorphism rings of additive generators,
  so this gives a covariant equivalence of module categories, hence
  an equivalence on projectives by Yoneda. The defect of a right almost
  split map is simple at Y, and the other defect is simple at τY.
  Duality on values preserves support, so projective covers give the
  asserted labelling. This uses the defect duality before the further
  hypotheses of Lin's AR formula. An additive equivalence suffices.

## 2. Restriction to a hull

Call a subcategory B closed both ways if Q(B) = B = S(B). Use on B
precisely the ambient extriangles with all three objects in B.

Here are the details since extension closure of B is unnecessary.
For endpoints in B take the extensions having middle term in B.
Under pushforward along a map from the first object into B, the new
middle is a deflation target of the old middle plus the new first
object. Dually a pullback middle inflates into the old middle plus
the new last object. See the construction of the pushforward
conflation in [Nakaoka–Palu](https://arxiv.org/abs/1605.05607v4),
source lines 1683–1776.
Thus both stay in B. Together with direct sums this gives a biadditive
subfunctor on B, by the diagonal and codiagonal formula for addition.
Realization and the two square-completion axioms restrict by fullness.
In (ET4) the single new object is a deflation target of a given
object, and in its dual an inflation source, so both axioms restrict
as well (same source, lines 324–373).

Moreover **every ambient extriangle whose middle lies in B is already
in B**. Consequently Q and S inside B are the original operations on
subcategories contained in B. The projectives and injectives *in B*
are precisely the objects that split all deflations to them and all
inflations from them in B, respectively. They can be new.

## 3. Detecting the full hull

Let H(T) be the smallest subcategory closed both ways containing T.
It is obtained by alternating the two closures. By (1), the space

    [T](P,I) ⊆ C(P,I)

does not change under either operation. Indeed a map P → Q(T) factors
through T and a map S(T) → I factors through T. In particular

    T Q-closed  ⇒  (H(T) = C  ⇔  I ⊆ T),
    U S-closed  ⇒  (H(U) = C  ⇔  P ⊆ U).                             (2)

For the forward implication every map P → I factors through T, so
I ⊆ Q(T) = T. Conversely S(I) = C. The other side follows by duality.
No commutation of the two closure operators is needed.

## 4. The smaller category

Let C⁺ be C/[I] with the following structure. Retain the extriangles
whose deflation is surjective on maps from I, then take their images
in the quotient. This is the relative structure and ideal quotient of
[Iyama–Nakaoka–Palu](https://arxiv.org/abs/1805.03776v3),
source lines 1683–1725
with the subcategory I. The dual relative condition there is automatic
because I consists of injectives. The extension groups of this relative
structure descend unchanged to the quotient. In particular this is
a genuine extriangulated category. It again satisfies our hypotheses.
Indeed the surviving indecomposables retain local endomorphism rings
and their residue division rings, and remain pairwise nonisomorphic.
The quotient is Krull–Schmidt and idempotent complete, as is also seen
by using the surviving basic generator and lifting idempotents modulo
the radical ideal of maps through I on that generator.

Its boundary is

    P⁺ = image of P,                 I⁺ = τ(image of I in C/[P]).    (3)

For example the relative projectives before quotienting are exactly
add(P ∪ I). The relative condition holds on the AR extriangle ending
at every indecomposable Y outside this union, by right almost
splitness. This leaves precisely those nonprojective Y. The same AR
extriangles pair them with their old translates, since an almost
split extension retained in a relative structure remains almost split
(same source, lines 734–735 and 1730–1757). Thus the relative
injectives are add(I ∪ τI), omitting projective summands before
applying τ. Quotienting gives (3).

Here is the key pair of correspondences. A bar denotes image in the
indicated ideal quotient.

    Q-closed T with I ⊆ T   ↔  Q-closed in C⁺,    T ↦ T̄ in C/[I],
    S-closed U with P ⊆ U   ↔  S-closed in C⁺,    U ↦ τ(Ū in C/[P]). (4)

Indeed the first test of (1) takes place in C/[T]. Since I ⊆ T, this
is just C⁺/[T̄], with the same testing objects by (3).
The second test takes place in C/[U], equivalently (C/[P])/[Ū].
Transport by τ. This gives C⁺/[τŪ], and the objects testing the
second condition have become exactly I⁺. The two maps on all
subcategories containing the indicated boundary are plainly invertible
by reinstating it. This proves (4) in both directions.

## 5. Induction and the common parameters

For each choice of B closed both ways, apply (2) inside B. If its
injective boundary is empty, so is the projective boundary, and (1)
forces both choices to be B itself. Otherwise use (4) in B. We have
removed the same positive number of vertices and have the original
problem on B⁺. This proves the theorem by induction. In formulas,

    Φ_C(T) = add(P_B ∪ τ_B⁻¹ Φ_{B⁺}(T̄)),             B = H(T),         (5)

where τ_B⁻¹ takes representatives outside P_B. At an empty boundary
use Φ_C(B) = B. Every B closed both ways is fixed, by induction with
the whole category as input. All steps commute on isoclasses with
equivalences preserving the extriangulated structure.

For the residue statistic, the equivalence τ_B matches the complements
of P_B and I_B preserving residue division rings. Cancelling from the
multiset for B shows that P_B and I_B carry equal multisets too.
Induct in (4). In particular the proof also identifies the whole
sequence of boundary multisets along the common parameters.

## 6. Two consequences

**Faithful strata.** For C = mod A with A representation-finite Artin,
the hulls are mod(A/J) for two-sided ideals J. Indeed a faithful finite
module over its annihilator factor contains the regular module of
that factor inside a finite power, by evaluation on generators. Taking
submodules and then quotients therefore gives that whole module
category. Its induced extriangles are the ordinary exact sequences over
the factor. Thus for B = mod(A/J) and n the number of simple A/J-modules,

    Σ_{Q-closed T, ann T=J} q^|T| = q^n Z_{B⁺}(q),

where Z is the common enumerator and the same formula holds on the
submodule side. For the zero factor use the terminal convention.
This identifies the entire faithful problem with an unrestricted one
over a costable category.

**Deleting a terminal part of the translation orbits.** More generally
let W satisfy τ⁻¹(W ∖ I) ⊆ W. In the relative structure making W
projective, the new projectives are add(P ∪ W) and the new injectives
are add(I ∪ τ(W ∖ P)), by exactly the AR argument in §4. Thus W is
also injective in that structure. The same quotient construction gives
an extriangulated C/[W] whose Q-closed sets correspond to the original
Q-closed sets containing W, with W removed. The dual statement uses an
initial part and S. For a common projective-injective subcategory both
correspondences apply to the very same quotient.

## Canonical implications

This gives an intrinsic proof of [claim 38](../CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories)
and the residue refinement without the sorting theorem. It explains
why the [earlier use of one costable algebra](../../op-invariance/notes/2026-07-15-132705-codex-coordinate-wall-cross-absorption-by-full-colons.md)
admits iteration. The quotient's relative extriangulated structure and
the restriction to a hull supply the next step. No assertion about
transposing arbitrary coordinate quotients is used.
