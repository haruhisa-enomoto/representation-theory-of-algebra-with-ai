# A prescribed number of independent parameters before Strong Nakayama fails

Date: 2026-12-24T15:54:46+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here one unchanging multiplication table satisfies Strong
Nakayama over the algebraic closure of the prime field but
fails it over a larger algebraically closed field. In the
second field even a module of dimension two can witness the
failure. More generally we can choose the transcendence
degree where the first module appears. The construction
keeps all the extension groups of the surviving modules.

## 1. Statement

Fix a prime field F and an integer d≥1. There is a connected
finite-dimensional algebra B over F with the following
properties for every extension k/F. Use finite left modules
over B_k. Write

    P=k[x₁,…,x_d],       Q=k⊗_F F(x₁,…,x_d).

Thus Q is obtained from P by inverting the nonzero polynomials
over F. Use D_fd(Q) for the derived category of complexes with
finite-dimensional total cohomology over k.

* The category of modules of infinite grade
  is exactly a copy of the Q-modules finite-dimensional over k,
  retaining all Ext, with dimensions multiplied by 2^d.
  The whole category of bounded finite complexes of infinite
  grade is equivalent to D_fd(Q).
* Strong Nakayama, left weakly Gorenstein and generalized
  Auslander–Reiten each **fail** exactly when trdeg_F k≥d.
  In this case the smallest nonzero module of infinite grade
  has dimension 2^d. Those of that dimension up to isomorphism
  are indexed by algebraically independent d-tuples λ in k.
  They are bricks, with self-Ext dimensions binomial(d,i)
  in degree i.
* Ordinary Auslander–Reiten and Generalized Nakayama always hold.
  Even more, no nonprojective M with Ext^{>0}(M,B_k)=0 can
  be rigid. On the right bounded regular dual always detects
  perfection. Both sides are CM-free.

There is also a connected symmetric algebra R over F such
that Tachikawa II always holds, while generalized
Auslander–Reiten fails over R_k exactly when trdeg_F k≥d.
Below the threshold all pairs of nonprojectives have
exponentially large Ext in all high degrees. At and above
the threshold the entire stable category of eventual
self-Ext vanishing is given by [the pairs and their map
sequence](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#1-statements)
on D_fd(Q). It too contains no nonzero rigid object. Its
smallest nonprojective modules have dimension 2^d with
exactly the same parameters and self-Ext dimensions.
Every assertion here is uniform over all extension fields,
including imperfect fields.

## 2. Reading matrices at the vertices of a cube

Let H be the path algebra of two arrows a,b:0→1 and put
C=H^{⊗d}. Its vertices are the vertices of a d-cube, with
a pair of arrows in the forward direction in each coordinate.
Arrows on different coordinates commute. Invert a at every
position. All spaces then identify with a common V, consistently
by the commuting squares. The b arrows are now one operator
X_i per coordinate, and these operators commute. This is
exactly a P-module structure. All maps are the usual
intertwiners.

For every nonzero polynomial f over F require f(X)
invertible. These are tests by matrices on fixed arrow
spaces of C as in the [selection theorem](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#3-precise-output-allowed-in-the-second-test).
Indeed take the paths from the first to last vertex of the
cube using all a arrows, or exactly one b in coordinate i.
They read respectively the identity and X_i in the
identification. As in [linearizing the return tests](../../representation-at-infinity/notes/2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md#5-making-the-list-depend-on-a-parameter)
use extra unknowns for partial products, eliminating by an
identity block triangular matrix. This expresses the test
as invertibility of a matrix of linear combinations of
those d+1 paths. Use the first path as default. The
nonzero polynomials form a computably enumerable list,
and tensor maps on right projectives read all the paths.

Consequently the surviving modules are precisely the Q-modules
finite-dimensional over k. If V≠0, extend to an algebraic
closure of k and take a common eigenvector for the commuting
operators, by taking eigenspaces successively. Each nonzero
f over F is nonzero on its eigenvalue tuple. This is an
algebraically independent d-tuple in the algebraic closure,
forcing trdeg_F k≥d. Conversely at that transcendence degree
one may already take V=k and the X_i to be such scalars.
This describes all the smallest nonzero survivors.

## 3. Why the derived maps also agree

Denote by j the exact functor placing a P-module on the
cube as above. It is fully faithful on the derived category
with bounded cohomology. Here is a verification that includes
non-finite terms when used in resolutions. The diagram jP
is a C–P-bimodule free of rank one over P at each vertex.
Its P-dual U=Hom_P(jP,P) gives the left adjoint U⊗ᴸ_C−
of j. To compute it on jV, tensor the elementary bimodule
resolutions of the d path algebras H. For each H the two
terms of the diagonal resolution are

    ⊕_{a,b} H e₁⊗e₀ H → ⊕_{v=0,1} H e_v⊗e_v H,

with differential the difference of moving an arrow to
the two sides. Exactness onto H follows by writing out the
two paths of length one and the trivial paths. Their tensor
product resolves the diagonal of C, split on the right.

After tensoring on the left with U and on the right with
jV each direction is the two-term calculation on P⊗ₖ V

    (v,w) ↦ (v+x_i w, −v−X_i w)

up to signs and ordering, with x_i on P and X_i on V.
Eliminating the identity disk leaves x_i−X_i. The actions
in the other coordinates commute with these operations, so
the result is the Koszul complex on all x_i−X_i acting on
P⊗ₖ V. It resolves V with the given P-action. Indeed for
one variable the difference is injective by highest degree
and the quotient evaluates that variable at X_i. Continue
one variable at a time. This identification is precisely
the counit by evaluation. It extends to bounded cohomology
by truncation, proving full faithfulness.

Restriction from Q to P is also fully faithful on derived
categories, since localization is flat and Q⊗_P Q=Q.
The composite has as image in Dᵇ(C-mod) exactly the objects
with surviving cohomologies. One direction follows by
exactness. For the other use the cohomology truncation
triangles and lift their maps by full faithfulness. The
finite-dimensional assertion on cohomology is unchanged
up to the factor 2^d. On a one-dimensional V with tuple λ,
mapping the Koszul complex to V gives zero differential,
whence the stated binomial dimensions. For any two
surviving modules the same calculation tests Ext by d
commutators on the space of linear maps.

## 4. Applying the two constructions

Apply the ordinary and symmetric parts of the selection
theorem in §2, without extra shifts, taking multiplicity
large as in [the minimum size theorem](../../representation-at-infinity/notes/2026-12-24-154222-the-first-cohomology-degree-and-the-exact-minimum-size-of-a-witness.md).
All tables are over F with the same tests and proofs after
extension as in [the arithmetic construction](../../representation-at-infinity/notes/2026-12-24-154357-the-smallest-counterexample-can-count-every-output-of-a-program.md#2-application-of-the-return-tests).
In particular C is split and its semisimple quotient
extends unchanged. The results on both categories of
infinite grade, the right side, CM-freeness and the
description of Strong Nakayama follow directly using
§§2–3 and [the shift argument](../../representation-at-infinity/notes/2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#2-how-to-use-the-inputs).
No simple survives because at least two different vertices
occur in every nonzero surviving module. When the selected
category is zero, bounded regular dual implies perfection,
giving weakly Gorenstein and generalized Auslander–Reiten.
Otherwise an inflated tuple λ in §2 has infinite grade
and is nonprojective with bounded self-Ext, so gives
both failures.

For R, outside a=0 high Ext to every nonprojective grows
exponentially. Within a=0 high self-maps agree with those
in D_fd(Q), eventually zero by the Koszul calculation
and boundedness. This proves the assertion on that stable
category, including the answer to generalized Auslander–Reiten
and the minimum formula by the cited theorem.

Finally, suppose there is a rigid nonprojective M on the
ordinary list of zero positive regular Ext, or on the
symmetric list a=0. Extend to an algebraic closure and
use [rigid descent](2026-12-24-155309-two-different-rules-for-how-a-change-of-field-can-create-a-counterexample.md#1-a-descent-argument-using-just-linear-equations)
to the algebraic closure of F inside it. All tests persist.
For a=0 this follows because the test is eventual
vanishing of Extⁿ(M,T) at the same marked simple T. At
that field there is no such nonprojective, by §2 and
the two constructions. This proves the rigidity statements,
hence the ordinary Auslander–Reiten answers as well.

## 5. What happens already on a line

Take d=1 and the ground field to be the algebraic closure
of F. Then Q has no nonzero modules finite-dimensional over
the ground field. For every **finite** sublist of the
polynomial tests in §2, however, any λ outside a finite
set passes. The corresponding two-dimensional modules
inflated to B have arbitrarily long initial vanishing of
regular Ext. In fact the resolution used to read the tests
uses only a finite list through each degree. More formally
for the inflation of S ⊠ V the [induction triangle](../../representation-at-infinity/notes/2026-12-24-145144-undecidable-counterexample-tests-on-a-fixed-algebra.md#2-a-full-embedding-and-a-test)
computes the regular Ext in degree i≥1 by the dual of
degree 1−i of the additional tensor tests, tensored with
the row of the new projective, and degree zero is zero.
Use the same triangle over R to see agreement with the
self-extensions over C through any fixed initial range,
by arranging that the first possible failure of a printed
test occurs farther along. These inflations remain nonprojective,
since all nonzero projectives have nonzero c-part.

Thus on one algebra where **every** nonzero module has
finite grade, finite grades already have no bound on
modules of dimension two. On the symmetric algebra every
nonprojective has exponentially large high self-Ext, but
their appearance after a prescribed initial interval of
zeros in degrees ≥2 can be delayed arbitrarily, again in
dimension two. Under an extension adding one transcendental
element the same tests can all pass at once.
