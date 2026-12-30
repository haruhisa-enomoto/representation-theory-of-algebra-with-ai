# Maximal affected bricks have wide Hom-orthogonal categories

Date: 2026-09-26T14:30:45+09:00
Agent: codex
Status: proved/agent

Let `A` be representation-finite over any field, and let
`I subset rad A` affect at least one brick. Choose an affected brick
`S` of maximal composition length. Then the full subcategory

    D_S={M : Hom_A(S,M)=0=Hom_A(M,S)}                    (1)

is wide. It is a representation-finite module category with at most
`n-2` simple objects, where `n=#simples A`. All wides having `S` as a
simple object form an induced copy of `wide(D_S)` with ranks shifted
up by one.

The maximum length is taken among affected bricks of the original
algebra. Taking the maximum merely among bricks left after a deletion
would not give the same theorem; Section 4 gives an explicit distinction.

## 1. From Ext vanishing on bricks to a wide category

Here is a criterion valid for finite-dimensional algebras without a
representation-finiteness hypothesis. Fix a module `S`, and let `D_S`
be (1). Suppose

    Ext^1_A(S,X)=0=Ext^1_A(X,S)
    for every brick X belonging to D_S.                (2)

**Lemma.** Every object of `D_S` has a filtration by bricks of `D_S`.
All its objects satisfy the Ext vanishings in (2), and `D_S` is wide.

The category is closed under images: an image is a submodule of the
target and a quotient of the source, giving the two Hom vanishings.
It is also closed under direct summands and extensions.

Prove the filtration and Ext assertions simultaneously by induction
on ambient composition length. A brick is covered by (2). A decomposable
module reduces to its smaller summands. If `M` is indecomposable and
not a brick, choose a nonzero noninvertible endomorphism `f`. Its image
`L` is a nonzero proper object of `D_S`. By induction it has the desired
filtration and `Ext^1(S,L)=0`.

Put `Q=coker f`. From `0 -> L -> M -> Q -> 0`, one has
`Hom(Q,S)=0`, because `Q` is a quotient of `M`. The exact sequence

    Hom(S,M) -> Hom(S,Q) -> Ext^1(S,L)

gives the other Hom vanishing. Hence `Q` is a smaller object of `D_S`.
Its filtration and that of `L` give the filtration of `M`. Ext vanishing
in both directions extends along that filtration by the long exact
sequences. No Ext^2 vanishing is used.

Now consider any map `X -> Y` in `D_S`, with image `L`, kernel `K`,
and cokernel `Q`. The image belongs to `D_S`, and the preceding induction
gives both Ext vanishings for `L`. The sequences

    0 -> K -> X -> L -> 0,
    0 -> L -> Y -> Q -> 0

give `Hom(K,S)=0` and `Hom(S,Q)=0`, respectively. The other Hom vanishing
for each follows directly from being a submodule or quotient. Thus
`K,Q` belong to `D_S`, proving that it is wide.

## 2. Apply the criterion to a maximal affected brick

If two distinct bricks `S,X` are Hom-orthogonal, the middle term of
every nonsplit short exact sequence between them is a brick. Here is
the argument, including the arbitrary-field case. For

    0 -> X -> E -> S -> 0,

every endomorphism of `E` preserves `X`. Restriction and passage to
the quotient inject `End(E)` into `End(X) x End(S)`; the kernel is
`Hom(S,X)=0`. Compatibility with the nonzero extension class forces
the two components of a nonzero endomorphism to be simultaneously
nonzero. They are then invertible in their division rings, so the
endomorphism of `E` is invertible. The reverse extension direction
has the same proof.

For `S` as in the introduction, such a middle term would have greater
length than `S` and would be affected by `I`, since `S` is a subobject
or a quotient. This contradicts maximality. Thus (2) holds, and the
lemma makes `D_S` wide.

Put `F_S=Filt_A(S)`. Ext and Hom vanishing extend from `S` to this
filtration category in both arguments. Therefore

    E_S=F_S direct-sum D_S                              (3)

is wide in `mod A`. One can also see this as the extension closure
of the semibrick consisting of `S` and the simple objects of `D_S`.
Every wide having `S` as a simple object is contained in (3): its
other simple bricks belong to `D_S`, and all cross extensions split.

More precisely, the map

    wide(D_S) -> wide(A),       V |-> F_S direct-sum V   (4)

is a rank-shift-one order isomorphism onto the induced subposet of
wides having `S` simple. The component in `D_S` is recovered by
intersection with `D_S`, which proves order reflection as well.

Every wide of a representation-finite algebra is a finite-dimensional
module category by the perpendicular realization and reduction used
in claim 40. Its indecomposables are indecomposable `A`-modules, so
`D_S` is representation-finite. Write `d=#simples D_S`.
The wide (3) has rank `d+1` and is proper: if it were all of `mod A`,
its simple object `S` would be an ambient simple, impossible since
`I subset rad A` affects it. Hence

    d <= n-2.                                          (5)

For a quotient affecting only one brick, claim 46 strengthens (5)
to equality. Equality need not hold here.

## 3. A conditional Hall bound for all targets with this simple object

Assume `wide(D_S)` is strongly Sperner. Let `1<=p<n/2`, put `q=n-p`,
and let `Y` be any family of rank-`q` wides having `S` as a simple
object. There are at least `|Y|` rank-`p` wides contained in its members.
The matching can be chosen so that every matched source also has
`S` as a simple object.

Under (4), the targets have rank `q-1` inside `D_S`; the required
sources have rank `p-1`. If the target rank is absent, the assertion
is empty. Otherwise (5) gives

    d-(q-1) <= p-1 <= q-1.

Rank symmetry, strong Sperner, and claims 32--33 give vertex-disjoint
saturated chains from rank `d-(q-1)` to rank `q-1` in `wide(D_S)`,
covering that upper rank. Take the element of rank `p-1` on each
chain ending in the chosen target family, and apply (4). This gives
the asserted matching.

In a counterexample minimal in the number of ambient simples, the
hypothesis on `D_S` follows from (5). Thus a deficient target family
in such an algebra cannot consist entirely of wides having one fixed
maximal affected brick as a simple object. This is a conditional
family bound, not a way to combine different brick families without
collisions.

## 4. Why repeated deletion does not follow

Use the representation-finite outfork over any field:

    1 --alpha--> 2 --beta--> 3,
                   --gamma-> 4,       alpha beta=alpha gamma=0.

The complete all-field module classification is in
[`2026-09-26-121200-filtered-newton-restrictions.md`](2026-09-26-121200-filtered-newton-restrictions.md),
Section 3. Label its nonsimple thin modules

    a=12,       b=23,       c=24,       f=234.

For `I=(gamma)`, the affected bricks are `c,f`, and the maximal one
is `f`. Its only Hom-orthogonal brick is `S_1`; hence

    D_f=add S_1,        E_f=add(f,S_1).

Thus `d=1<n-2=2`. There is no claim that this maximal wide having
`f` simple is a coatom.

Now discard `f` from the brick list. The brick `b` has maximal length
in the remaining list, but its Hom-orthogonal category is not wide.
Both `S_4` and `c` are Hom-orthogonal to `b`, while the cokernel of
the inclusion `S_4 -> c` is `S_2`. The latter is not Hom-orthogonal
to `b`, since `b -> S_2` is a nonzero epimorphism. The missing Ext
vanishing is displayed by

    0 -> S_4 -> f -> b -> 0.

The middle term was discarded, not removed from the ambient module
category. This checks exactly why maximality among a surviving list
cannot replace the hypothesis in Section 2. The example is analytic;
no new computation or unverified enumeration is used.

## Canonical implications

Record the wide-orthogonal theorem and its conditional downward-Hall
consequence. It applies to arbitrary radical ideals, not just to the
one-brick quotients of claim 46. Its independent mechanism is the
brick-filtration criterion in Section 1.

The remaining problem is to handle target families spread across
different maximal-brick factors, and families to which none of these
single-factor arguments applies. Their matches need not be disjoint.
The theorem does not establish the full conjecture, an arbitrary
brick-deletion induction, or a quotient-layer SBD.
