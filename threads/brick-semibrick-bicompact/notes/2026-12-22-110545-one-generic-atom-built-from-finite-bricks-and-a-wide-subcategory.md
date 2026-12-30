# One generic atom built from finite bricks and a wide subcategory

Date: 2026-12-22T11:05:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k.
Write h_t=t^⊥[1]∗t in finite modules. In this note length
in a heart is internal to the heart. Use [monoform objects
and the opposite ind-category](2026-12-22-105931-uniform-dimension-and-simple-objects-in-the-opposite-ind-category.md).

## A categorical characterization

The following properties of A are equivalent.

1. A is E-finite.
2. Every atom of every h_t is represented by a simple.
3. Every uniform object of every h_t contains a simple.
4. Every noetherian object of every h_t has finite length.
5. Every artinian object of every h_t has finite length.
6. Whenever h_t is noetherian, it is a length category.
7. Whenever the Krull–Gabriel dimension of a nonzero h_t
   is defined, it is zero.

One may use the condition that the atom spectra of all
h_t are discrete. In 6 the premise is equivalently that
Ind h_t is locally noetherian. Indeed when h_t is noetherian
every subobject in Ind h_t of a small object is small by
local coherence and the ascending chain condition. Conversely
locally noetherian implies that every finitely presented
object is noetherian.

In E-infinite type there is a **single** noetherian h_t
whose finite-length part is W[1] for a wide subcategory
W of mod A, with the following structure.

* The quotient h_t/W[1] has finite length on each object
  and **one** simple type. The quotient length, denoted ρ,
  is a nonnegative additive integer on h_t.
* The atoms of h_t are its simples, the W-simples shifted,
  and **one further atom** η. Its residue division ring is
  the opposite of the endomorphism ring of a generic brick
  for the opposite algebra.
* The atom η has ordinary finite A-bricks as representatives.
  They are exactly the modules in

      ℘ = {P∈t | ρ(P)=1}.

  Here the assertion is about representatives concentrated
  in degree zero. This is an infinite family of unbounded
  dimension. All proper submodules of P∈℘ lie in t^⊥.
  All nonzero A-maps between members of ℘ are epic with
  kernel in W. Any two members receive such maps from a
  common member. One recovers the residue division ring
  by fractions of these ordinary maps.
* The complete lattice of wide intervals through t is
  determined by the W-simples and a distinguished subset
  of them with finite complement, described below.

In particular this is a witness to the failure of 2, 3,
4, 6, 7 and discreteness in E-infinite type. A dual
heart gives the failure of 5. No implication from
brick-infinitude to existence of this heart is assumed.

## Obtaining the heart

We use [the exceptional heart over any field](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md)
at the end of the proof there, applied to the **opposite**
algebra. More explicitly it uses a rational weight on the
opposite side with the following properties, by
[the quotient and lifting theorem](2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md).
For the weak numerical torsion class b the small heart h_b
contains the semistable category W′ in degree zero as a
Serre subcategory. The quotient h_b/W′ has finite length
on every object and just one simple type. In the large
heart the unique simple outside Ind W′ is G[1] for a
generic brick G. It lifts the simple of that quotient
and has the same endomorphism ring. This existence
statement uses E-infinitude over k, which is self-dual,
and holds without a splitting hypothesis.

The heart h_b is artinian. For a descending chain in
a fixed object the images in the length quotient stabilize.
Thereafter the successive quotients lie in W′ in degree
zero, so every strict step decreases ordinary H⁰ dimension.
Every small simple belongs to W′ since it stays simple in
the large heart. Hence the full finite-length part is W′.
Take the opposite under finite k-duality and shift by one.
This gives h_t as asserted, with W the finite dual of W′.
The finite-length quotient means that the small
Krull–Gabriel dimension is exactly one.

## The non-simple atom

There is a bijection of the atoms of the noetherian h_t
with simple types of Ind(h_tᵒᵖ) by the
[uniform dimension formula](2026-12-22-105931-uniform-dimension-and-simple-objects-in-the-opposite-ind-category.md).
This gives the list including η and the claimed residue.
Equivalently one can lift the simple from the length
quotient and remove the largest finite-length subobject,
which exists by noetherianity. Call a nonzero object with
ρ=1 and no simple subobject critical here. Each nonzero
subobject of such an object is again critical and has
finite-length cokernel. Thus the object is monoform. Two
such objects have isomorphic nonzero subobjects, by
representing an isomorphism in the quotient by a fraction.
One need only shrink the source since there is no
finite-length subobject in the target.

In fact an object representing η is exactly a critical
one. It cannot have a simple subobject. It then contains a
critical subobject, by lifting a simple subobject from the
length quotient. If its ρ were greater than one, the
quotient by that subobject would have a subquotient
critical for the same atom. To see this, first remove
the largest finite-length subobject, then lift a simple.
This gives a common nonzero subobject of the original
monoform object and a proper quotient of it, impossible.

Every representative contains a degree-zero representative.
Use the canonical sequence with shifted subobject and
degree-zero quotient. If the shifted subobject is nonzero,
it has ρ=1, and the degree-zero quotient must vanish since
it is in W[1]. Thus each critical object is concentrated
in one of the two degrees. There is always a proper
nonzero subobject since there are no simples in this
atom. Inside a shifted representative F[1] a proper
nonzero **shifted** subobject has strictly smaller
ordinary dimension in degree −1, since the quotient is
in W[1]. Thus the descent reaches degree zero.

For P∈t with ρ(P)=1 there is no map from W[1] to P,
so P is critical. Every nonzero subobject of P in h_t
is also in degree zero. Its inclusion is an ordinary
epimorphism with kernel in W by the cohomology sequence.
Conversely any such ordinary epimorphism from a member
of t gives a subobject in the heart. This proves that
every proper ordinary submodule of P lies in t^⊥, by
applying the assertion to its t-radical, which embeds
in P also in the heart. Any nonzero map between two
members of ℘ is monic in the heart, since its image has
ρ=1 so the kernel is of finite length. Hence all such
maps are ordinary epimorphisms as asserted. In particular
the objects are ordinary bricks. A chain of strict
nonzero subobjects gives strictly increasing ordinary
dimensions and can continue forever.

Fix P,Q∈℘. Every map in the quotient from the image of P
to the image of Q is given by a diagram of ordinary maps

    P ← R → Q,            R∈℘,

with the left arrow nonzero, and both arrows nonzero
for a nonzero map in the quotient. Indeed this is the
Serre fraction formula above. The image of each object
here is the unique simple, giving the common source.
Equality and composition can be computed by passing to
common nonzero subobjects and restricting in the heart.
For composition use the pullback along the second
denominator. It is nonzero for a nonzero numerator by
the quotient, and its projections between critical objects
are ordinary epimorphisms. The zero map composes to zero.
No new equality of ordinary maps is introduced on a
fixed source, since there is no nonzero map with
finite-length image. The pro-object (2) of the uniform
dimension formula is thus given by these same ordinary
bricks and epimorphisms, viewed as the opposite directed
union giving G[1].

## Wide intervals through t

Write Σ for the W-simple types, identifying them with
the shifted simple types in the heart. For S∈Σ let
m_S(X) count its multiplicity as a supremum on finite
filtrations. This is additive with values in ℕ∪{∞}
by refining and splicing. Put

    Σ∞ = {S∈Σ | m_S(P)=∞},          P any member of ℘.

The set is independent of P by common nonzero subobjects
with finite-length quotients. This test uses only ordinary
modules. For every S∈Σ,

    m_S(P) = sup { [ker f:S]_W | 0≠f:R→P, R∈℘ },               (1)

where the right-hand side is the multiplicity in the
length category W. In fact any finite filtration of P
begins, after removing zero steps, with a nonzero term
of ρ=1. All its S-factors belong to the remaining
finite-length quotient. Conversely refine the quotient
by any indicated subobject.

For S outside Σ∞ the function m_S is finite on all
of h_t. Every object has a finite filtration by length
objects and critical ones. Indeed lift a composition
series of its image in the length quotient, then remove
the largest finite-length subobject on each factor.
Every critical object contains a member of ℘ with
finite-length quotient. Hence m_S is an integer
homomorphism on K₀(h_t). These homomorphisms and ρ
are independent by evaluation on the simples and on P.
Thus |Σ∖Σ∞|≤n−1 where n is the number of simple types
of A. The set Σ∞ is nonempty, since otherwise Σ is
finite with all multiplicities finite on P whereas an
infinite proper descent inside P accumulates arbitrarily
many simple factors. In particular under a linear
dependence of the ordinary classes of W-simples every
type with nonzero coefficient belongs to Σ∞.

In the atom spectrum the smallest open neighborhood of η
is exactly {η}∪Σ∞. Indeed every critical representative
has all these simple subquotients. For any of the finitely
many unwanted types one can pass to a nonzero subobject
eliminating it completely. Use (1) attaining the finite
maximum and take the corresponding kernel in the heart.
Repeat for the finite list. The atom support of the
resulting representative is the required open, since
proper quotients have finite length. Here opens are
unions of supports of objects, with support given by
monoform subquotients.

More explicitly, the lattice of wide intervals through
t is the lattice of subsets of {η}∪Σ satisfying

    η is included  ⇒  Σ∞ is included.                          (2)

By the [Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md)
it suffices to check this on Serre subcategories of h_t.
The length ones correspond to arbitrary subsets of Σ.
Any other Serre subcategory contains a critical object,
hence all of Σ∞. Let B be its set of simple types.
Such a subcategory must contain every critical object
with no simple subquotients outside B. Indeed intersect
up to isomorphism with the critical object already in
the subcategory, and use the finite-length quotient.
It then contains every object whose simple subquotients
are in B by the filtration just proved. Conversely the
class with simple subquotients in B is Serre by refinement,
and contains a critical object by the elimination above
when B contains Σ∞. This proves (2) without assuming
any classification of Serre subcategories by supports.

The nonempty set Σ∞ prevents discreteness. Applying
[the small atom theorem](2026-12-22-110410-small-atoms-essential-socles-and-chain-conditions-on-tilted-hearts.md) for
E-finite A and the construction here and its dual for
E-infinite A proves all the equivalences.
