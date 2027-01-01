# Polynomial growth excludes cluster tilting in even dimension and over algebraic extensions of finite fields

Date: 2027-01-01T04:32:54+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Theorem

Let Λ be n-representation infinite, n≥2, and suppose its
higher preprojective algebra A has polynomially bounded
graded pieces. Suppose either

* n is even, or
* the base field k is algebraic over a finite field.

Then **mod Λ has no n-cluster tilting subcategory**.
We do not assume noetherianity, primeness, the Goldie
conditions or the existence of any homogeneous regular
element in A.

Two ingredients replace those hypotheses. First, if every
regular module in a proposed cluster tilting subcategory
grows too slowly, the transpose construction would force
an impossible gap in the Hilbert degrees of finitely
presented modules. Second, one can test slow growth on
a single finite-dimensional space of sections, using
only coherence on the two sides.

## Setup

Use left modules and the notation of the
[growth note](2027-01-01-034905-growth-of-opposite-twists-excludes-cluster-tilting-in-even-and-small-higher-dimension.md).
Suppose that C is n-cluster tilting. By the
[coherence consequence](2027-01-01-025245-representation-dimension-from-one-sided-graded-coherence.md)
A is graded coherent on both sides and

    𝒫 ∨ ℐ ⊆ C ⊆ 𝒫 ∨ ℛ ∨ ℐ.

Use qgr A of finitely presented graded modules modulo
finite-dimensional modules, abelian by coherence, and
the equivalence Dᵇ(qgr A)=Dᵇ(mod Λ) of HIO–Minamoto.
Here O is the image of A and (1)=Φ=νₙ⁻¹. For a sheaf X
write Uⱼ(X)=Hom(O,X(j)). In high degrees these sections
recover a finitely presented representative, by the
presentation and vanishing argument in the growth note.
Every section killed by all sufficiently high degrees of
A is zero. Indeed a nonzero image sheaf of the map from
a twist of O would have nonzero high sections, obtained by
composing with maps into that twist. As in the growth note

    ⊕_{j≥0} D U_{−j}(X)

is finitely presented over A on the right up to finite
degrees, by writing the high tail as the cohomology of
Hom_Λ(P•,A) with a grading shift for a finite projective
complex representing X. Here one uses right coherence.
The tensor algebra description gives finitely presented
finite-dimensional graded modules. For example the triangle
in the
[preprojective application](2027-01-01-033857-prime-decomposition-and-the-cluster-tilting-obstruction-for-noetherian-higher-preprojective-algebras.md)
proves perfection of the graded simples and graded global
dimension n+1 without noetherianity. Thus all finitely
presented graded modules have finite resolutions by finite
graded projectives.

The growth note's Jordan form argument applies with the
polynomial bound assumed here. All eigenvalues of Φ on
the Grothendieck group are roots of unity. For some common
period p, all finitely presented graded modules on either
side have eventually polynomial component dimensions on
each residue class, of degrees at most d, where

    h(j)=dimₖ Aⱼ ≍ (j+1)ᵈ,                d ≡ n mod 2.

Here ≍ means comparison by constant positive factors.
We have d≥1 since the ΦʲΛ for j≥0 are rigid pairwise
nonisomorphic modules, hence cannot have bounded dimension
by open orbits after extension to an algebraic closure and
Noether–Deuring. For the rest of the argument a degree
means the maximum over the p residue classes.

## There must be regular modules of degree at least d−1

We give this argument for d≥2. Suppose all regular objects
of C have degree at most d−2 in their positive sections.
For every finitely presented graded right A-module N,

    Extⁱ_{Aᵒᵖ}(N,A) has growth O(j^(d−2)) for every i>0.       (1)

Here Ext includes all internal degrees. It suffices to prove
this for i=1 by syzygies. Take a finite projective presentation
P₁→P₀→N→0. Write (−)* for graded Hom into A and set

    M=coker(P₀*→P₁*).

Then Ext¹_{Aᵒᵖ}(N,A) is a submodule of M killed by every
map from M into a shift of A. Indeed a map P₁*→A(t) killing
the preceding differential is evaluation on an element
of the kernel of P₁→P₀, on which every representative of
Ext¹ vanishes. The same assertion holds in qgr A for every
map from the image of M to a twist of O. Such a map on
the image of P₁* is given by a graded map as above and
the vanishing of its composite with the preceding map can
be checked in graded modules, by the Hom formula between
twists of O, also for summands.

Twist the image of M into mod Λ and take a left
C-approximation. Its projection to preprojective and regular
summands gives a monomorphism in qgr A. Indeed applying
D Hom_Λ(−,D Aₘ) gives injections for all m≥0 since
D Aₘ∈C. On the sheaf terms this computes high sections
for m≫0, as in the proof of (2) in the growth note.
The preinjective summands contribute zero there. By the
preceding paragraph the subobject coming from Ext¹ is
therefore embedded into the regular part alone, proving (1).

If N had degree d−1, take the Euler sum of dimensions in
high degrees in the dual of its projective resolution.
For a finitely generated graded projective P with eventual
Hilbert quasi-polynomial h_P, that of its dual is

    h_{P*}(j) = (−1)ⁿ h_P(−j−1),

evaluating the polynomial extensions on the entire integers.
For P=eA this is Serre duality between
χ(Λe,ΦʲΛ) and χ(Λ,Φ^(−j−1)Λe). It extends to shifts
and sums. Thus by (1),

    dimₖ (N*)ⱼ = (−1)ⁿ h_N(−j−1) + O(j^(d−2)).

The right side has negative leading coefficient on some
residue class since d and n have the same parity. Hence
there could be no finitely presented graded right module
of degree d−1.


This gap is impossible. In the category of finitely presented
graded right modules take the Serre quotient by the objects
of growth O(j^(d−2)). Under the gap assumption the quotient
has finite length objects. Indeed the sum over all residues
of the coefficients of degree d, multiplied by d! pᵈ, is a
strictly positive integer for every nonzero object, by
finite differences and additivity. Twisting induces an
autoequivalence. For t≥0 the image of A(t) is a quotient
of a finite sum of copies of the image of A, by generation
in degrees zero and one. Consequently all nonnegative
twists of each simple composition factor of A belong to
one finite list. Some positive twist b therefore preserves
the Grothendieck class of A in this quotient. We can take b
divisible by p. But the coefficient of degree d−1 on any
fixed residue class is also additive and factors through
the quotient. It differs for A and A(b) since the leading
coefficient of h on that class is positive. This proves
the required existence of a regular R∈C of degree at least d−1.

## Testing images in a fixed degree

For a regular R write Uⱼ=Uⱼ(R). Its dimensions are given by
the same quasi-polynomial on *all* integers by regularity,
so if their degree is r then r is even by nonnegativity
and their growth degree on the negative side is also r.
We prove two assertions.

* If r=d≥1 over any field, some subobject of R has bounded
  positive sections and negative growth of degree d.
* If r=d−1 with d≥3 over a field algebraic over a finite
  field, some subobject of R has at most linear positive
  growth and negative growth of degree d−1.

Set e=0 in the first assertion and e=1 in the second.
For e=0 work over k throughout. For e=1 choose a finite
subfield over which the data of Λ and R, and the bimodule
A₁, are defined. The section action on all degrees is
defined over this same field, since

    Uⱼ=Aⱼ⊗_Λ R,          U_{−j}=Hom_Λ(Aⱼ,R)      for j≥0,

with multiplication and its adjoints. Denote the chosen
field by k₀ in either case. Use the models over k₀ in
the following matrix argument, and extend subspaces back
to k when forming sheaves.

Let E=U₀, a vector space of dimension a, and put

    B = {u∈E | dim Aₚu=O(pᵉ) as p→∞}.

Here and in the estimates in this section the subscript p
on A denotes a variable degree. The common period above
will not be needed in these estimates. The condition defines
a subspace. For fixed u these dimensions are eventual
quasi-polynomials because they compute the high sections
of the image of the map O→R given by u. Moreover any
nonzero eventual growth degree is realized on every
residue class. Indeed A_{p+1}u=A₁ Aₚu, so a lower degree
on one class forces the same upper bound on the next
and then on all classes.

Consider the space Dₘ of maps U_{−m}→E given by elements
of Aₘ. We claim that for every linear functional λ on E
annihilating B,

    dim λDₘ = O(m^(r−1)).                                      (2)

These dimensions are eventually quasi-polynomial by
coherence, since λA is a cyclic submodule of the right
module D R⊗_Λ A. They are at most dim U_{−m}. Were (2)
false, we would have dim λDₘ≥c mʳ for arbitrarily large
m and a fixed c>0.

For such m we give a lower bound on compositions with Aₚ.
Start with Dₘ and successively impose the vanishing of its
maps at chosen vectors of U_{−m}. At each stage choose
at most a pairs of a remaining map and a vector such
that their evaluations form a basis of the span in E
of all remaining images. Then impose vanishing at all
the chosen vectors. This costs at most a² dimensions
per stage. Continue for at least c′mʳ stages, where c′>0
is fixed sufficiently small that the final image span
is still seen by λ. Choose uₘ outside B in that final
span. Every preceding stage expresses uₘ as a linear
combination of its chosen evaluations.

For each stage we can select **one** of those evaluations
u such that

    dim Aₚu ≥ (dim Aₚuₘ)/a

by subadditivity, for any given p. Left multiplication of
the associated map by Aₚ therefore supplies at least this
many independent evaluations. All later maps vanish on
the selected vector. Taking lifts of bases and evaluating
in order proves

    h(p+m) ≥ (c′mʳ/a) dim Aₚuₘ.                                 (3)

In the case r=d, this bounds dim Aₚuₘ by a common
constant C for all p≤m. The closed subsets of E defined
by dim Aₚu≤C for 0≤p≤m stabilize as m increases, since
these are rank conditions. For large m this would put uₘ
in B. In the case r=d−1 the space E is a finite set and
every u outside B has growth at least quadratic on all
residue classes. Thus dim Aₘuₘ is bounded below by a
fixed positive multiple of m². Setting p=m contradicts
(3). This proves (2).


Let T⊂R be the image of the maps O→R given by a basis
of B, over the original field. Then T has positive growth
O(jᵉ). The sections of T(−m) inside U_{−m} contain all
vectors whose images by Dₘ lie in B. Indeed the associated
map O(m)→R then factors through T after precomposition
with every map O→O(m), and those maps jointly give an
epimorphism onto O(m) by generation of A. Using a basis
of the annihilator of B in (2) thus gives

    dim U_{−m} − dim U_{−m}(T) = O(m^(r−1)).

This proves both assertions.

## Finishing the cases

Any sheaf with bounded positive sections has finite length
even without noetherianity. As before one sums the eventual
positive values over all residue classes to get a strictly
positive additive integer. In the first assertion above
some simple composition factor S of T must have negative
growth of degree d. Indeed the negative dimensions are
subadditive on exact sequences and are O(mᵈ) for every
sheaf by the right coherence calculation.

Such a simple is impossible. Use the simultaneous section
argument (2) and the ensuing surjection in the section
“Detecting all of A on the positive orbit” of the
[noetherian case](2027-01-01-041906-no-cluster-tilting-in-higher-representation-infinite-type-with-noetherian-preprojective-algebra.md).
Those particular steps require only simplicity, the
HIO–Minamoto equivalence and eventual positive section
generation. For arbitrarily many fixed large t in one
residue class, there is an i such that for m≥i

    Aₘ → ⊕ₜ D U_{t+i−m}(S)

is onto. This contradicts growth degree d of the negative
sections by comparing leading coefficients with h(m).
Hence r=d is ruled out over every field. For even n
this suffices, as d is even and r must be even.

Suppose now k is algebraic over a finite field. Every
object with bounded positive sections is periodic under
twisting by the finite field descent argument in the
[simple object obstruction](2027-01-01-040456-a-simple-object-obstruction-for-odd-higher-dimension.md).
In particular such an object is regular and generated
by its sections in degree zero. Indeed all higher cohomology
vanishes after sufficiently positive twists and therefore
after all twists by periodicity. Then the identification
of each positive degree with Aⱼ⊗_Λ U₀ gives generation.

Every sheaf with at most linear positive growth is now
noetherian as an object of qgr A. In an ascending chain
of subobjects the linear coefficients eventually stabilize
on every residue class by additivity and discreteness. After
quotienting by the subobject at that stage all subsequent
subobjects have bounded positive sections. As just seen
they are generated by degree-zero sections, and their
spaces of such sections stabilize inside the fixed
finite-dimensional space of the ambient quotient. Hence
the chain stabilizes.

For d≥3 the only remaining possibility from the first part
is a regular object of degree d−1. Apply the second assertion
to obtain T of at most linear positive growth with negative
growth degree d−1. In the argument of the simple object
obstruction take the traces tY inside this T. We explain
why no further noetherian assumption is needed. Each tY
is generated by finitely many maps from regular modules
and their twists since Y⊂T is noetherian. It captures the
sufficiently negative sections of Y by the same right
C-approximation proof. In a descending chain of traces
the spaces of degree-zero sections stabilize inside U₀(T),
which gives stabilization of the subobjects since the traces
are generated by those sections. Thus there is a minimal
trace M of negative growth degree d−1. Each proper subobject
has strictly smaller negative growth by minimality.
Take a simple quotient S of M. It has negative growth at
least d−1 and at most d, hence exactly d−1 as the simple
case of degree d was excluded above.

We spell out why the simultaneous action estimate for
linear positive growth in the simple object obstruction
also works here. In the proof there, V=⊕ⱼ D U_{−j}(S)
was quotiented by all elements of small positive growth.
Instead take maps from a **fixed** positive cut t∈ℤ
using the full Uₜ(S). Choose finitely many distinct large
t in one residue class and choose i so that (2) of the
noetherian case is onto. For each t the image of Aᵢ
contains an isolated tensor in

    U_{t+i}(S) ⊗ₖ D Uₜ(S)

of E-rank one for E=End(S), with some row generating a
right module of degree d−1. Such a row exists since
D Uₜ(S)·Aₘ=D U_{t−m}(S), and any functional occurs among
the rows of an E-rank-one map. A product with Aₘ on the
right yields a space of maps from U_{t−m}(S) to a fixed
E-line in U_{t+i}(S), of dimension at least cₜ m^(d−1)
for large m. To make the lower bound uniform in t, one
can take cₜ to be a fixed positive constant by finite
differences and the common period.


Choose successive maps and evaluation vectors as in the
growth note, each map vanishing on the previous vectors
and contributing a nonzero evaluation. This gives at least
cₜ m^(d−1)/dimₖ E maps. All nonzero evaluations on the
fixed E-line give the same dimensions after multiplication
by Aₘ on the left since E acts invertibly and commutes
with A. Those dimensions are at least a positive constant
times m if S has linear positive growth. Indeed any
nonzero section generates S as a sheaf by simplicity, so
the relevant Hilbert function is a translate of that of
S in sufficiently high degrees. The constant can again
be chosen independent of the finite set of slots, with
the threshold allowed to depend on them.

Consequently the joint action of A_{2m+i} contains at
least a fixed positive multiple of mᵈ independent maps
supported in each slot. This is impossible for arbitrarily
many slots. Thus S has bounded positive sections, which
contradicts its negative growth by periodicity.

Finally if d=1, all objects of qgr A and qgr Aᵒᵖ are
noetherian by the linear growth argument. This implies A
is two-sided noetherian. For an ascending chain of finitely
generated homogeneous left ideals, the images in qgr A
stabilize at some ideal I. Subsequent quotients by I are
finite-dimensional graded submodules of A/I. Their degrees
are uniformly bounded since A/I agrees in high degrees
with the section module of its sheaf, which has no nonzero
finite-dimensional graded submodules. Thus the chain
stabilizes in graded modules, proving graded noetherianity.
The same holds on the right. Passing to highest-degree
ideals gives ordinary noetherianity. The linear case of
the growth note now gives the contradiction. This completes
the proof.
