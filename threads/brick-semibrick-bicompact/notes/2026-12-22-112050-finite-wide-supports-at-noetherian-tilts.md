# Finite wide supports at noetherian tilts

Date: 2026-12-22T11:20:50+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra over a field k, and
(t,f) a torsion pair of finite left modules. Assume the
abelian HRS heart h=f[1]∗t in degrees −1,0 is **noetherian**,
meaning that every object satisfies the ascending chain
condition on subobjects. Neither E-finiteness nor an origin
of t from a weight is assumed.

Use the [uniform dimension formula](2026-12-22-105931-uniform-dimension-and-simple-objects-in-the-opposite-ind-category.md)
for h, and the [Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md).
Thus Serre subcategories 𝒮⊆h correspond to wide intervals
[a,b] in the finite torsion lattice with a⊆t⊆b. Write
W=b∩a^⊥. The objects of 𝒮 have their two ordinary cohomologies
in W, and conversely. We have

    K₀(𝒮) ≅ K₀(W),     [Z] ↦ [H⁰Z]−[H⁻¹Z].

In particular the group on the right is free on the W-simples,
which form an ordinary semibrick. Call a type in this basis
a constituent of Y∈W if it occurs in a W-composition series.
Write d(B)=dim_{End B} B for an ordinary brick of either
handedness.

## The finite list

Use k-duality D and shift by one to identify hᵒᵖ with the
small tilt at (b′,f′)=(D f,D t) over Aᵒᵖ. Put Q=(Aᵒᵖ/b′Aᵒᵖ)[1],
where b′ takes the torsion radical. Write

    g = uniform dimension in h of the object opposite to Q.

For an atom η of h, take the corresponding simple of Ind(hᵒᵖ).
Let L be the atoms for which this simple is G_η[1]. Then

* L consists of the degree-zero simples of h and the atoms
  not represented by simples. The other atoms are the shifted
  simples of h.
* The G_η are an ordinary semibrick over Aᵒᵖ and

      Σ_{η∈L} d(G_η) = g < ∞.                                (1)

  The infinite ones are generic bricks and correspond precisely
  to the nonsimple atoms. In particular L is finite.

Indeed the identification with the large HRS heart and the
description of its simples are as in the [large-heart test](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).
Every simple in degree zero there is finite, by taking a
nonzero finite torsion submodule. A small simple stays
simple under Ind-completion by local coherence. The uniform
dimension formula now gives (1), since Hom(Q,−) is zero
on degree zero and evaluates G_η[1] to G_η. Distinct
shifted simples are Hom-orthogonal also as modules.

Recall that a monoform object is nonzero and has no common
nonzero subobject up to isomorphism with any proper quotient.
The atom is given by common nonzero subobjects. For η∈L
each representative has a nonzero subobject P in t with
every proper ordinary submodule in f. Indeed if the shifted
part is nonzero, pass to it. A proper shifted subobject
of a shifted object has strictly smaller ordinary dimension,
by the long cohomology sequence. Since no subobject can be
a shifted simple, this descent reaches a degree-zero object.
Now choose a minimal nonzero ordinary t-submodule. It
embeds in the heart since its quotient lies in t, and has
the stated property by taking torsion radicals. Such P are
ordinary bricks. Every nonzero heart endomorphism is monic
by monoformness, and End(P) is finite-dimensional.

We refer to these P as positive representatives. Inside one
fixed P all nonzero subobjects contain positive representatives.
Between such subobjects P′⊆P, both positive, the map is an
ordinary epimorphism since its image in P is nonzero and
torsion. Its ordinary kernel belongs to f. Thus the pro-object
formula in the uniform dimension note gives

    G_η = colim_{P′⊆P} D P′                                   (2)

as a directed union of ordinary submodules, using only
positive representatives. The indexing by shrinking is
directed by uniformity, and the union is in the large
torsionfree class on the opposite side. Shifting therefore
computes the same colimit in the heart, by the ordinary
cohomology description of filtered colimits for this tilt.

## The ordinary semibrick bound

Fix any 𝒮 as above. Put L(𝒮)={η∈L with a representative
in 𝒮}. Let C be the set of all W-simple constituents of
all modules in t∩W. Then

    Σ_{B∈C} d(B) ≤ Σ_{η∈L(𝒮)} d(G_η) ≤ g.                    (3)

In fact C can be read off from the semibrick on the opposite
side. For η∈L(𝒮), (2) computed inside 𝒮 puts G_η in Ind(D W),
viewed as a full exact subcategory of ordinary modules.
This inclusion is fully faithful by finite presentation of
the finite modules and exact by exactness of filtered colimits.
Use the socle filtration **in Ind(D W)**. Its layers are
invariant under the action of Δ=End G_η. Every nonzero
object of Ind(D W) has a simple subobject since it is a union
of finite-length objects. Hence the filtration ends within
d(G_η) steps. In each layer the isotypical components are
Δ-invariant. A nonzero component of type D B has Δ-dimension
at least d(B). Indeed for V=D B, E=End V it is given by

    Hom(V,component) ⊗_E V,

where V is free of left E-dimension d(B), and the first
term is a nonzero left Δ-space commuting with the right
E-action. This proves the sum bound for all ordinary types
dually occurring in these layers, counting repetitions
between layers if desired.

The finite stages of (2) have just these types in union.
A simple subquotient of the union occurs on a finite stage,
by intersecting with subobjects and using finite generation
of the simple. Conversely each stage in (2) is a subobject
in Ind(D W). Any positive representative of η in 𝒮 is
allowed as initial P. Therefore all its constituents
occur in this finite union of types.

To finish, **every** X∈𝒮 has a finite filtration in the heart
with factors positive representatives or shifted simples.
Each nonzero quotient contains a monoform subobject by
noetherianity, hence a subobject of one of these forms.
Take inverse images successively and use the ascending
chain condition. For X∈t∩W its class in K₀(W) is a sum
of positive representatives minus a sum of ordinary
modules from shifted simples. A constituent absent from
all the positive terms cannot occur in X. This proves
(3) and the description of C.

## Consequences for wide intervals

An arbitrary Serre subcategory generated by objects in t
has W with **all** its simple types in C. Indeed the
condition that both ordinary cohomologies have constituents
only in C is Serre inside 𝒮, by the long exact sequence
in W. It holds on the generators. Also each W-simple
belongs to t or f by restriction of the torsion pair, so it
occurs in one of the two degrees. In particular the sum of
endolengths of this entire ordinary semibrick is at most g.

More generally a Serre subcategory 𝒮 is compact in the
Serre lattice iff W has only finitely many simple types.
Compactness here is equivalently generation by one object
of h. Indeed Serre joins are filtrations by members of
the union and therefore finitary. If X generates 𝒮,
both ordinary cohomologies of X have just finitely many
W-constituents, so the same Serre argument applies.
Conversely when W has finitely many simples, take the
finite direct sum of these in the corresponding degrees.
Its Serre closure has associated wide category containing
those simples and hence all W, proving generation. This
last equivalence needs no chain hypothesis.

In particular for any 𝒮 the Serre closure of **all objects
of t in 𝒮** is compact, even when 𝒮 has infinite rank.
Its associated wide category is exactly the Serre
subcategory of W on C. For equality, its wide category
contains all W-subobjects of objects in t∩W, since their
ordinary quotients are still in t∩W. Taking successive
quotients gives the claimed constituents. The other
inclusion follows from the cohomology argument. The lower
endpoint of its interval agrees with the lower endpoint
for 𝒮, since a^⊥={X finite | tX∈𝒮}.

The dual results exchange the two endpoints and use the
descending chain condition on h.
