# Individual rigid presentations over arbitrary fields and the largest range of scalar extensions

Date: 2027-01-01T05:57:38+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional self-injective algebra over any
field k. Write T for its stable category of finite modules,
[1] for suspension and W for the stable Serre functor followed
by [−2]. Thus W acts as τ₂. Work with additive subcategories
closed under summands. A finite subcategory means add P with
P a single finite object.

## Removing the cardinality restriction

All the conclusions of the
[individual presentation criterion](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md)
and its [separate rigidity version](2027-01-01-013441-separately-rigid-summands-and-finite-cluster-tilting-by-socles.md)
hold in T **without any countability hypothesis**.

In detail, suppose each X is a cone of a map between objects
of some finite W-stable rigid subcategory depending on X.
Then every prescribed finite W-stable rigid subcategory
extends to a 2-cluster tilting subcategory. The converse
necessity of individual presentations for existence holds
when W-orbits of rigid indecomposables are finite, since
the finite terms of the approximation triangle are in a
W-stable 2-cluster tilting subcategory.

If W-orbits of all indecomposables are finite, existence
is equivalent to each of the following tests.

* Every nonrigid X≅WX has some nonzero X→X[1] factoring
  through P[1] for an object P belonging to a finite
  W-stable rigid subcategory.
* Each X is a summand of an extension of two finite sums
  of objects individually belonging to finite W-stable
  rigid subcategories. No mutual compatibility is required.

Indeed the arguments reducing those two tests to individual
presentations have no cardinality restriction. The first uses
induction on the dimension of Ext¹(X,X) for W-invariant X.
The second yields the first by restriction and factorization.
For necessity one can just take the finite rigid presentations
given by a 2-cluster tilting subcategory and use the first
extension calculation in the cited criterion. Only the step
from individual presentations to simultaneous existence
needs another argument.

For a countable field that step is the successive construction
of the cited notes. For uncountable k, choose a countable
subfield F containing the structure constants of A, data
for the prescribed subcategory, and countably infinitely
many algebraically independent elements over the prime field.
We enlarge F countably many times.

* At each stage consider all modules defined over the current
  field. Over k take one individual presentation for each, and
  adjoin the coefficients of the objects and diagrams giving
  the presentation and the finite W-stable rigid subcategory.
* In characteristic p also consider every finite tuple of
  elements in the current field dependent over kᵖ. Adjoin
  coefficients in k witnessing this, that is elements xᵢ,
  not all zero, with ∑aᵢxᵢᵖ=0 for the tuple aᵢ.

Both steps require only countably many new elements. Keep the
name F for the union. The descended algebra is self-injective
since injectivity of the regular module can be tested against
finite modules and reflected by flat base change. Every tester
over F occurs at some finite stage. Rigidity descends, triangles
can be recorded by short exact sequences up to stable
isomorphism and W commutes with field extension up to stable
isomorphism by resolutions, transpose and duality. Stable
isomorphisms and factorizations through finite sums or
projectives use only finitely many coefficients each. Thus
the presentations and the prescribed reservation hold over F.

The second step ensures k/F is separable. Here is the
field argument. For a finitely generated intermediate L, an
Fᵖ-basis of F stays independent over Lᵖ and gives a basis of
FLᵖ over Lᵖ. If P=F(t₁,…,t_d) for a transcendence basis
of L, it follows that

    [FLᵖ:FPᵖ]=[Lᵖ:Pᵖ]=[L:P],           [L:FLᵖ]=pᵈ.

For the first equality, a Pᵖ-basis of Lᵖ stays independent
after adjoining F by the same basis expansion. Choose d
successive generators uᵢ of L over FLᵖ each of degree p.
The monomials with individual exponents below p are a basis.
The uᵢ are algebraically independent over F. Otherwise expand
a relation of least degree by the residues of the exponents
modulo p and by the indicated basis of F over Fᵖ. Independence
forces vanishing of each coefficient, a p-th power of a
polynomial of smaller degree, impossible. Thus L is finite over
F(u) and L=F(u)Lᵖ, so this finite extension is separable.
Indeed iteration gives L=F(u)L^{pᵉ} for e large enough that
the powers lie in the separable part.

Over F the countable construction gives a 2-cluster tilting
subcategory containing the prescribed subcategory, adjoining
projectives in modules. As F has infinite transcendence degree
and k/F is separable, [arbitrary scalar
extension](2027-01-01-055415-cluster-tilting-coherence-and-arbitrary-field-extensions.md) gives
the required 2-cluster tilting subcategory over k. This
proves the assertion.

## One subcategory for all extensions where existence is possible

Now suppose k is algebraically closed and W-orbits of **rigid**
indecomposables are finite. The property is inherited by
algebraically closed extensions, since all rigid objects descend
and their indecomposability is unchanged. The following concerns
existence in finite module categories, including approximations.

**Theorem.** Suppose A admits a 2-cluster tilting subcategory.
There is a 2-cluster tilting subcategory C over k such that
for every extension L/k,

    C_L is 2-cluster tilting  ⇔  A_L admits any such subcategory.

The possible transcendence degrees are either all cardinals
or exactly 0,1,…,d for some finite integer d. In particular,
existence separately in every finite transcendence degree
gives existence in arbitrary transcendence degree.

In the space of maximal W-stable rigid subcategories of T,
with the topology of agreement on finite lists of rigid
indecomposables, the subcategories working simultaneously
in this sense form a dense countable intersection of open
sets. We may prescribe any finite W-stable rigid reservation.

## Proof

Over an algebraically closed extension all rigid labels come
from k by the open orbit argument. Thus any 2-cluster tilting
subcategory there is the scalar extension of a subcategory
over k, and that subcategory is itself 2-cluster tilting.
Indeed both approximation properties reflect, and both
perpendicular equalities reflect by base change of Ext and
reflection of membership in an additive closure. Membership
is tested by factorization of the identity through finite sums.
The same reflection for an extended subcategory works over
any field. Existence over L is equivalent to existence over
an algebraic closure of L. One direction uses separable
ascent when L is perfect. For general L here we give the
details next.

Even over L, all rigid objects descend to k. An isomorphism
over the algebraic closure descends since invertibility in
the space of homomorphisms is detected by a determinant and L
is infinite. All indecomposable rigid labels therefore have
residue division algebra L. Algebraic ascent applies by
the separable residue condition of the preceding note.
Conversely a 2-cluster tilting subcategory over the algebraic
closure descends to k as a set of labels and hence reflects
to L.

For a fixed scalar extension of a subcategory over k its
2-cluster tilting property therefore depends only on the
transcendence degree, by passing to the algebraic closure.
For an infinite degree it suffices to test all finite degrees,
by reflection and the directed union argument in the preceding
note. In particular existence with arbitrary large finite
transcendence degree requires a simultaneous choice of labels
to deduce the assertion about infinite extensions.

First take k countable and, for each finite d admitting
existence, fix an algebraic closure k_d of the rational
function field in d variables. In the stable category keep
as labels the W-orbits that are internally rigid. A subset
of the labels gives a W-stable rigid subcategory exactly when
no incompatible pair occurs. A 2-cluster tilting subcategory
is maximal among these. For maximal sets every omitted label
has an incompatible label in the set. Consequently a finite
list of required presences and absences consistent with a
given maximal set can be enforced by finitely many presences,
by including one witness to each absence.

For each d under consideration and each tester X over k_d,
require a two-term presentation of X by the selected labels
in the stable category. This is an open condition since the
presentation uses finitely many labels. It is dense even with
any finite compatible reservation. In fact existence over k_d
implies individual presentations there by the finite-orbit
assumption. The criterion therefore gives a completion of the
reservation there. Its presentation of X uses only finitely
many more labels, all available over k. Adding those to the
reservation enforces the condition.

There are countably many requirements. They can be met
simultaneously starting with any finite compatible reservation,
by successively enlarging it as just described and then
taking the union. Any desired finite absences from a maximal
set can first be protected by witnesses. The resulting
subcategory is 2-cluster tilting over every k_d in the list,
since all testers are presented. Indeed the triangles are
right approximations by rigidity, and rotation after applying
the condition to shifts gives left approximations. The
perpendicular equalities follow by splitting and W-duality.
In particular the subcategory is already maximal at d=0.
Conversely these countably many open conditions characterize
simultaneous success by the directed union and reflection
arguments above.

Thus if the allowed finite degrees are unbounded then this
same choice works in every degree. They form an initial
segment by reflection using descent of labels. This proves
all assertions for a countable k.

If k is uncountable, descend the algebra to a countable
algebraically closed subfield of infinite transcendence
degree. The label space and its compatibility relation are
the same. All 2-cluster tilting subcategories over the
larger field reflect, and all those over the smaller field
ascend to every extension by the preceding note. The
same countable intersection therefore works.

When A has no finite 2-cluster tilting object, this gives
continuum many simultaneous choices even in any nonempty
open set of the maximal space. Indeed after including the
witnesses for finite absences, apply
[independent changes on infinitely many cycles](2027-01-01-054055-independent-changes-on-infinitely-many-higher-auslander-reiten-orbits.md)
at a largest successful finite degree, or over k of infinite
transcendence degree if available. If all degrees work and
k has finite transcendence degree over the prime field,
apply it over an algebraic closure of the field of rational
functions in countably many variables. The subcategories
there all descend as sets of labels and reflect to lower
degrees. They work universally in the latter case by
the directed union argument. No finite subcategory could
occur there by reflection, and W-periodicity on the rigid
labels supplies the cyclic orbits needed for that construction.
The upper bound is countability of rigid labels, by finitely
many open orbits for each dimension.
