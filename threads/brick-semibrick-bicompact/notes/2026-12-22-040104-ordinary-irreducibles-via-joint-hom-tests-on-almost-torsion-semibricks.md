# Ordinary irreducibles via joint Hom tests on almost torsion semibricks

Date: 2026-12-22T04:01:04+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be **any** finite-dimensional algebra over **any** field
k. We first do the meet side in finite left modules. The
join side of [Enomoto's Q21](https://haruhisa-enomoto.github.io/questions/#torsion-classes)
will use bricks of right modules.

For a torsion class s in mod A write f=s^⊥ in finite modules,
𝒯=Gen s and ℱ=s^⊥ in Mod A. Call a module H almost torsion
at s if H[1] is simple in the large tilted heart ℱ[1]∗𝒯.
Thus 0≠H∈ℱ, every proper quotient belongs to 𝒯, and a
quotient Y/H with Y∈ℱ is again in ℱ. Denote the semibrick
of their isomorphism classes by S(s). For a finite X use

    O_X = {H∈S(s) : Hom_A(X,H)≠0},      s_H={}^⊥H∩mod A.

## Classification

The following are equivalent.

1. s is meet-irreducible for binary meets, with the top excluded.
2. The space S(s) with subbasic opens O_X is **irreducible**,
   in particular nonempty.
3. S(s) is nonempty and **every countable list** of nonempty
   O_X has nonempty intersection.
4. The monobrick of nonzero E∈f with every proper quotient
   in s is nonempty and directed by embedding.

In this case all members of S(s) are infinite if s is not
completely meet-irreducible. In the completely irreducible
case S(s) consists of one finite brick. In either case

    s = ⋂_{H∈S(s)} s_H.                                      (1)

Each s_H in (1) is **itself** meet-irreducible, even for s
not meet-irreducible. For H infinite it is never completely
meet-irreducible.

Here is a formulation taking the bricks as input. Consider
nonempty semibricks S of possibly infinite modules, up to
equality of their vanishing tests Hom(X,S)=0 on finite X.
Impose just the following two properties.

* For H∈S and 0≠N⊆H, every finite subset of H/N lies in
  a finite submodule Y with Hom(Y,S)=0.
* For any two finite modules X₁,X₂ with Hom(X_i,S)≠0,
  some single H∈S receives nonzero maps from both.

Then S↦{}^⊥S∩mod A induces a bijection onto the ordinary
meet-irreducibles. Its inverse takes s to the class of S(s).
One can restrict to **semibricks of infinite modules** on
the input side to obtain precisely the non-complete cases.
Thus this formulation is intrinsic to finite Hom tests and
proper quotients of large modules.

### When one brick suffices

If the poset in 4 has a countable cofinal subset, a single
H∈S(s) realizes all tests, so s=s_H. In particular this
works over any **countable** field. Equivalently it suffices
that f be generated as a torsion-free class by countably many
modules. Indeed filter those modules by the monobrick and
use the lower-set quotient below. A second sufficient condition,
even without countable cofinality, is proved at the end.

A single-brick description in these cases uses the bricks H
such that every proper quotient is in Gen s_H, modulo equality
of s_H. The canonical choice can be a set of types. All the
single-brick realizations in S(s) are generic points of the
specified topological space, in the sense of having dense
closure. We do not impose pure-injectivity. Over a general
field we distinguish the unconditional semibrick classification
from the stronger problem of a single brick.

### Join-irreducibles

For t∈tors(mod A) set s=D(t^⊥∩mod A) in mod Aᵒᵖ, with D
finite-module k-duality. Apply the classification there, using
right modules H. Then t is join-irreducible iff 2, 3 or 4
holds on that side. For the intrinsic semibrick description
the explicit formula on the original side is

    t = tors{DU : U is a finite submodule of some H∈S}
      = ⋁_{H∈S} j(DH),                                        (2)

where DH is the full k-dual and j takes torsion closure of
the finite quotients. Indeed D(s)=t^⊥ consists precisely of
the Y with Hom(DY,S)=0. A nonzero map DY→H has finite
image, so this is the same as vanishing of Hom from all
the indicated DU. And for finite Y,

    Hom_A(DH,Y) ≅ D² Hom_{Aᵒᵖ}(DY,H).

To see this, dualizing Hom(DY,H) gives DH⊗_{Aᵒᵖ} DY
by a finite presentation of DY. Dualize again.
Thus the right perpendicular is the same for the two
expressions in (2). In the single-brick cases DH is a
pure-injective left representative of this finite-quotient
test. Only H is asserted to be a brick.

For instance the wild Kronecker preinjective torsion class
over **every** field has such a single infinite right
brick. Its positive labels are drawn from the countable
preinjective list. Apply [large-torsion-fibers:7](../../large-torsion-fibers/notes/2026-11-25-000722-kronecker-euclidean-and-wild-preinjective-fibers.md)
(proved/agent) for join-irreducibility and the obstruction
to generic bricks. By that obstruction the right brick
here cannot even be Σ-pure-injective. It lies in the
opposite core since all maps to finite f-objects vanish by
the proper quotient test. In E-finite type there is also
a [left brick realization](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md)
and a compatible pairing of both kinds of irreducibles.

## Directedness and simultaneous realization

The monobrick in 4 is the set of finite negative labels,
ordered by embedding. We use the language of
[Enomoto](https://arxiv.org/abs/2005.01626v3)
(arxiv-source.tex, lines 326–374). Equivalence of 1 and 4
is the dual of [the lower-set quotient](2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md).
In particular complete meet-irreducibility is equivalent to
having a greatest label. Any finite almost torsion module
is maximal among these labels. Indeed a larger one would
give an extension with torsion cokernel and torsion-free
middle, contrary to the almost torsion condition.

We build on [Sentieri](https://arxiv.org/abs/2011.09253v1)
(arxiv-source.tex, lines 553–619), who proves that the
almost torsion semibrick determines the torsion-free class
and embeds every finite negative label into a member using
a simple quotient in the heart. We give the countable
simultaneous version. Recall the [large heart facts](2026-12-22-013421-isolation-after-every-finite-type-localization-of-a-tilted-heart.md)
and [simple tests](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).
Here only local coherence, finite presentation of shifted
finite f-objects and the description of the simples are used.
In particular the set of simple types is small, since each
is a quotient of some finitely presented generator.

Given a countable list X_i∉s take a nonzero negative-label
quotient E_i of each, by taking a shortest nonzero quotient
in f. If 4 holds, choose successive upper bounds U_i of
E_i and the previous U, with arbitrary embeddings of the two
objects into U_i. Use repetitions for a finite list. The
union U belongs to ℱ and every proper quotient is in 𝒯.
Indeed any nonzero submodule meets all the stages from some
point on. Equivalently, any nonzero map from U to a member
of ℱ is monic. In the tilted heart

    U₁[1] → U[1]

is epic since U/U₁∈𝒯. The target is a nonzero finitely
generated object, so has a simple quotient by Zorn. This
quotient is H[1] with H∈S(s), since the shifted modules
form the torsion class in the heart. The ordinary map
U→H is nonzero, hence monic. This realizes the list.

For a single X∉s no directedness is needed, just take
U=E. This proves (1) for every s. It also proves the
single-brick assertion under countable cofinality, by using
the cofinal labels as the list. Indeed any X∉s maps onto
some label, which embeds into one of the cofinal ones.
Clearly 3 implies 2 since finite intersections give a basis.

## Recovering irreducibility from simultaneous tests

Let S be any nonempty family with both properties in the
input description. Write s={}^⊥S∩mod A. For x,y strictly
larger than s take X∈x∖s and Y∈y∖s. There is H∈S with
nonzero finite images B,C in H of X,Y respectively.
One can find a common finite V⊆H containing both such that

    V/B∈s,     V/C∈s.

Indeed use H/B to find one enlargement containing B and C
with the first property, and H/C for the second. Take their
sum. The quotient by either enlargement is a quotient of an
object of s, giving both properties by extension closure.
Now V∈x∩y and V∉s. This proves meet-irreducibility. The
argument applies to S(s) under 2. It also applies to any
singleton {H} with every proper quotient in Gen s_H.
In particular it applies separately to each member of
S(s), since s⊆s_H. This proves all the equivalences and
the input description, including (1).

To check the finite versus infinite distinction, suppose
s is completely meet-irreducible. Then s={}^⊥P for the
greatest finite negative label P by (1) of the lower-set
result, dualized. There is no infinite H∈s^⊥ with every
proper quotient in Gen s. Otherwise Hom(H,P)=0 since P∈f.
Start with a finite nonzero B⊆H. The finite V⊇B with V/B∈s
are directed and exhaust H. Their spaces Hom(V,P) inject
by restriction into Hom(B,P), and the intersection is zero
by uniqueness of extensions to the union. Finite dimension
gives V with Hom(V,P)=0, absurd. Thus S(s) consists of the
only possible maximal label P. Conversely in a non-complete
case with 4 there is no maximal label, so S(s) has only
infinite modules. Even for a semibrick S satisfying just the
input conditions, a finite P∈S would make O_P on S a singleton.
Every nonempty test must meet it. Hence s=s_P and is
completely meet-irreducible by the finite brick test.

## A second sufficient condition for one brick

Assume 4. Write h(E,U)=dimₖ Hom(E,U). Suppose some label E
has a finite bound on h(E,U) over all labels U. Then again
s=s_H for a single H∈S(s).

Choose E minimizing the finite maximum d. For any label U
above E choose one embedding e_U:E→U. The maps e_U[1] are
epic in the heart since their ordinary cokernels belong to
s. The sum of **all** their heart kernels in E[1] is proper.
Indeed for U above E the maximum of h(U,Z) over all labels
Z is d as well. It is at most d by injectivity of restriction
along e_U, and at least d by minimality. For any finite list
of U one can take one Z realizing all these maxima by
directedness and postcomposition with embeddings. Then
every nonzero E→Z factors through every chosen e_U, by
the equality of dimensions. Its heart kernel therefore
contains this finite sum. The whole sum is proper by finite
generation of E[1]. Choose a simple quotient killing it.
As above this gives H∈S(s). Every chosen U embeds in H by
the factorization property, and they are cofinal, as needed.

An analogous sufficient condition uses ratios. It suffices
to have E and for each finite list U₁,…,U_m above E a Z with
h(E,Z)>0 and

    Σ_i (h(E,Z) − h(U_i,Z)) < h(E,Z).

Indeed the same argument uses any nonzero vector in the
intersection of the restriction images.
