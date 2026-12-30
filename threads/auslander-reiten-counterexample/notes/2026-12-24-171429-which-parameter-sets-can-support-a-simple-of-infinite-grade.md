# The failure sets of Generalized Nakayama in families

Date: 2026-12-24T17:14:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For a finite-dimensional algebra over a field,
Generalized Nakayama (GNC) fails on the left when
there is a **simple** left module T such that

    Extⁱ(T,regular)=0                      for every i≥0.

The degree zero term matters. Such a module has infinite
grade. The word simple has a strong consequence for
families. We give both the restriction and its converse.

## 1. Statement

Use finite free algebras over ℤ[t₁,…,t_r]. Consider
failure on all tuples a in all fields. The following
are precisely the possible sets.

> Take a **finite union** of conditions of the following
> form. Impose finitely many polynomial equations f=0.
> Take an enumerable list of finite tuples of polynomials.
> Require that **each tuple have at least one nonzero
> entry** at a.

Use integer coefficients. There is no bound required on
the number of tuples. Equivalently each piece is closed
intersected with all the opens in an effective list.
The parameter field itself need only supply the values
of t. The answer does not change on any field extension.

One can realize every such set with connected fibres,
CM-free on both sides. The same set can simultaneously
be the failure set on the left for Strong Nakayama, the
weakly Gorenstein property and generalized Auslander–Reiten.
Ordinary Auslander–Reiten holds everywhere in these
examples. At every failure the first failing cutoff
of generalized Auslander–Reiten is two.

In particular on an integral closed subset where the
generic point is good, all failures are contained in
a **proper closed subset**. On the affine line in
characteristic zero, infinitely many bad integer values
force failure at the generic point. If the generic
point is bad, an arbitrary enumerable set of integer
values can be made good, keeping failure at every
other integer. An integral example uses the list of
one-term tuples t−n for the desired integers n.

## 2. Invariance under arbitrary field extension

We recall some details since semisimplicity need not
be preserved. Let A be a finite-dimensional algebra
over k and Ω an algebraically closed extension. For a
simple T over k the factors of T_Ω occur in isotypic
blocks, with the simple types conjugate over k.

Indeed work in the simple Artinian quotient of A acting
faithfully on T. Its centre F is finite over k. The
commutative algebra Ω⊗ₖ F splits into local factors
indexed by the embeddings F→Ω, with residue fields Ω.
After reducing by each maximal ideal the simple Artinian
algebra becomes a full matrix algebra by central simplicity
and algebraic closure. Its kernel before reduction is
nilpotent. Thus each corresponding summand of T_Ω
has a single composition type, and all occur since T
is nonzero over F. The embeddings form one orbit even
in the inseparable case. Every simple over Ω occurs
this way, since the regular module over k has a
composition series which extends to a filtration.

A nonzero module with one composition type has infinite
grade precisely when its composition factor has infinite
grade. For the less immediate direction let j be the
least degree of nonvanishing on the simple. A simple
quotient induces an injection on Extʲ into the regular
module in the contravariant variable, since the kernel
of the quotient has vanishing in all smaller degrees.
For j=0 use left exactness. The other direction follows
by extension closure.

Field extension commutes with the Ext tests in each degree
by finite terms of a resolution. Vanishing for T therefore
amounts to vanishing for any one of its absolute simple
types, since conjugation preserves all the tests. This
proves the assertion over Ω. Using a common algebraic
closure of an extension proves it in general.

## 3. Only finitely many pieces

Let R=ℤ[t] and start on any irreducible closed subset
with coordinate domain R' and fraction field F.
On some nonempty principal open of this subset there
is a finite free commutative algebra D of positive rank
over the localized domain, and matrices over D giving
**all** absolute simple types in every geometric fibre,
using any specialization of D above that fibre.

Here is the elementary construction. Over an algebraic
closure of F project the algebra onto its semisimple
quotient and identify this quotient with a product of
full matrix algebras. All the entries are defined over
a finite extension E of F. In a basis of E localize R'
at a nonzero element so that the identity and product
constants of E and these matrix entries are defined.
This gives D finite free inside E. Over E the map to
the product is onto, splits linearly and has nilpotent
kernel. Enlarge the localization to include the entries
of a basis of that kernel, lifts of the matrix units
and the inverse change of basis. These are finitely
many coefficients in E. Multiplicativity and nilpotence
are identities already over D by injection into E.
Thus the quotient has these properties under **all**
specializations, proving the assertion. No separability
of the generic semisimple quotient is needed.

On this open the condition that one specified simple
have vanishing in degrees 0 through n is open over D.
Indeed use the ordinary bar cochains on its matrix
action into the regular module, with finite free terms.
In each degree the sum of the two adjacent ranks has
to reach the dimension of the middle term. The
composite is zero, and the condition is a finite
union of nonzero minor tests, using zero incoming
rank in degree zero. Take the union over the finitely
many simple types. This gives an open, written as a
finite union of principal opens in D, effectively from
n and the finitely many chosen matrices.

Its image in the base open is again an effectively given
open. For one element g of D, a nonvanishing specialization
above a given point exists precisely when g is not
nilpotent in the finite-dimensional commutative fibre
of D. This is equivalent to g^h≠0 for h the free rank
of D, by the nilpotence bound for a matrix of size h.
Use the components of this power in the free basis.
Clear denominators, retaining the condition defining
the base open. All data in R' can use fixed polynomial
representatives over ℤ. This description needs no
algorithm for choosing a splitting field from the
original family.

Intersect these images over n. This gives exactly
GNC failure since there are only finitely many simple
types in a field fibre and a type passing every finite
initial test must exist if each finite test can be
passed. More explicitly the sets of passing types are
nested finite sets. Section 2 identifies the result
on arbitrary fields.

Apply the same argument to the remaining closed subset
and its irreducible components. Noetherian induction
gives a finite union as asserted. In particular, on an
irreducible closed subset a piece containing a point
and with dense closed part also contains the generic
point. If that point is good, every contributing piece
therefore has proper closed part. This proves the
generic-point assertion of §1.

## 4. A uniform bound for tuple lengths

One can replace any tuple in the list by one of
length d=2r+2 defining exactly the same common zeros
in every field. We include an effective argument.
Every chain of primes of R has at most d members.
There are at most two segments, one in characteristic
zero and one at a single positive prime. In each
segment strict inclusion lowers the transcendence
degree over the corresponding prime field, after
localization to ℚ in the first case. Indeed lift a
transcendence basis chosen among the coordinates of
the smaller variety and adjoin a nonzero element of
the kernel in the larger domain. A polynomial
relation, divided by the lowest power of that new
element, would contradict independence on reduction.

Let J be the ideal of the given tuple. Choose successively
d elements of J. Each new one avoids all minimal primes
of the preceding ideal which do not contain J. This
is possible by prime avoidance, or directly by taking,
for each such prime, an element of J outside it times
a product of elements in the other minimal primes but
outside this one, and adding these products. The primes
are incomparable and finite in number by Noetherianity.
A prime containing all d elements but not J would
give d strict inclusions by descending through these
minimal primes, impossible. Thus the ideals have the
same radical. To compute replacements just enumerate
linear combinations from J together with expressions
of a positive power of each original entry in their
ideal. Existence ensures termination, including for
a tuple of zeros. An empty tuple can also be replaced
by all zeros.

## 5. Equations and a simple module

For one piece let its equations be f₁=⋯=f_s=0 with
s≥1, adding 0=0 if necessary. Take a quiver with a
central vertex e and vertices i=1,…,s. Use arrows in
both directions with products in composition order

    a_i:e→i,                 b_i:i→e,               b_i a_i=f_i e.

Call its path algebra with these relations C. It is
free over the parameter ring with basis the vertices,
arrows and all a_i b_j. Indeed the reductions decrease
length, and distinct reducible pairs in a word never
overlap. Reducing such disjoint pairs in either order
gives the same result, proving unique normal form by
induction. Thus all multiplications are polynomial.

On each field fibre the right modules eC and the
inflated vertex simples of C/CeC generate the bounded
derived category. Here eCe is the ground field and
C/CeC is the product of the s vertex fields. For a
right module M the evaluation from Me⊗ₖeC to M
induces an isomorphism at e. Its cone has cohomology
over the quotient. This proves the generation and gives
the free generating modules required in [the simultaneous
test](2026-12-24-171309-synchronized-substitutions-test-simultaneous-vanishing.md#4-the-isolation-and-selection-properties).

For selection require that the other vertex components
of the cohomology vanish. If any f_i is nonzero in
the fibre, the relations exclude every nonzero such
module. When all f_i vanish, the surviving modules
are sums of the one-dimensional simple T at e. In
that case for left projectives

    rad P_e = ⊕ T_i,              rad P_i ≃ P_e,

by the paths starting at each vertex. Thus the only
positive self-Ext of T is in degree two, of dimension s.

## 6. Realizing the finite union

Take the product of the algebras of §5, one per piece,
using an impossible piece if the union is empty. Apply
[selection with simultaneous zeros](2026-12-24-171309-synchronized-substitutions-test-simultaneous-vanishing.md#3-uniform-tests-on-a-parameter-space)
with the corresponding lists of §4, imposing the
vertex exclusions of §5 by the projective rows.
Use no extra shifts.

If all pieces fail their requirements, the selected
category is zero. Then on the ordinary output algebra
every module with zero positive regular Ext is projective
and the conditions of §1 all hold. Otherwise for each
qualifying piece its surviving T inflates to a simple of
infinite grade and infinite pd. Indeed inflation is along
a quotient, and its grade assertion is part of selection.
It violates both Nakayama conditions and gives a
generalized Auslander–Reiten witness with cutoff two.
It is not Gorenstein-projective, since a nonzero such
module embeds in a projective and so has nonzero
regular dual. The algebras are CM-free on both sides
by [the shift argument](../../representation-at-infinity/notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#2-how-to-use-the-inputs).

Finally any nonzero selected complex has a nonzero
component in at least one surviving piece. There the
two extreme cohomologies force a nonzero self-map
in degree two plus their distance, by [the extreme
degree calculation](2026-12-24-170729-prescribing-the-last-nonzero-self-extension.md#1-why-the-extreme-cohomology-groups-suffice).
This is also a self-map of the whole complex by the
product decomposition. As there, a witness at cutoff
zero or one would give a nonzero selected complex
with no such self-map. Thus the lower bound and
ordinary Auslander–Reiten assertions hold in all
fibres.
