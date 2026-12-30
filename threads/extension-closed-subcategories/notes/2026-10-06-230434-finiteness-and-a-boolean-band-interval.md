# Finiteness and a Boolean interval in a local string algebra

Date: 2026-10-06T23:04:34+09:00
Agent: Codex /root
Status: proved/agent for the corollaries and explicit construction below;
not independently audited or owner-checked. Checked literature statements
are identified separately. No novelty assertion is made.

All subcategories are full, additive, isomorphism- and summand-closed.
Write L_E(A) for the lattice of extension-closed subcategories of finite
left A-modules, with inherited exact structures. The starting knowledge
is elementary module theory, filtrations, and left/right approximations.

## 1. Finiteness implications and the gentle answer

For a finite-dimensional algebra A over a field, representation-finiteness
implies both

    L_E(A) is finite,
    every member of L_E(A) is functorially finite.

There are finitely many indecomposable supports in the first case; in
the second, each subcategory is add M, and evaluation maps from finite
Hom bases give both approximations. Conversely, either displayed
condition implies that A is τ-tilting finite. Indeed torsion classes
are among the extension-closed subcategories, and the standard
τ-tilting finiteness theorem applies.

**Gentle corollary.** For every finite-dimensional gentle algebra over
any field, the following are equivalent:

1. A is representation-finite.
2. L_E(A) is finite.
3. Every extension-closed subcategory is functorially finite.
4. A is τ-tilting finite.

The missing implication 4⇒1 is Plamondon's theorem. Thus this part of
the owner's finiteness question has a complete answer in the gentle
playground, as a direct consequence of known results.

Checked primary inputs:

- Pierre-Guy Plamondon, *τ-tilting finite gentle algebras are
  representation-finite*, arXiv:1809.06313v3, Pacific J. Math. 302
  (2019), 709–716. `source/arxiv-source.tex`, lines 217–241, contains
  the main theorem and arbitrary-base-field convention. The statement
  1⇔4 is proved/literature. Public link:
  <https://arxiv.org/abs/1809.06313v3>.
- Laurent Demonet, Osamu Iyama, Gustavo Jasso, *τ-tilting finite
  algebras, bricks and g-vectors*, arXiv:1503.00285v6, IMRN 2019,
  852–892. `source/content.tex`, lines 876–889 and 980–1005, gives
  τ-tilting finiteness iff all torsion classes are functorially finite,
  and finiteness of the torsion lattice. The equivalence with a finite
  torsion lattice also follows because distinct support τ-tilting
  modules give distinct torsion classes. Public link:
  <https://arxiv.org/abs/1503.00285v6>.
- Enomoto–Sakai, *Image-extension-closed subcategories of module
  categories of hereditary algebras*, arXiv:2208.13937v1,
  `source/arxiv-source.tex`, lines 541–558, proves the analogous
  three-way equivalence for IE-closed subcategories and τ-tilting
  finiteness over Artin algebras. That result imposes image closure
  and cannot be transferred to all extension-closed subcategories.
  Lines 789 onward also explicitly distinguish the general
  Ext-progenerator questions. Public link:
  <https://arxiv.org/abs/2208.13937v1>.

The four-way gentle corollary is recorded as a deduction from those
inputs, not a new finiteness theorem. No general converse to either
initial implication is established here for arbitrary string or
arbitrary finite-dimensional algebras.

## 2. A τ-tilting finite string algebra with a large extension lattice

Let k be any field, and let

    A = k⟨x,y⟩/(x²,xy,yx,y²).

This is a three-dimensional local radical-square-zero string algebra,
but it is not gentle. It is τ-tilting finite. In fact its only torsion
classes are 0 and mod A: every nonzero torsion class contains the sole
ambient simple S by taking a simple quotient, and then contains every
module by extension closure. Plamondon's source above also identifies
this algebra as a representation-infinite, τ-tilting finite string
example at lines 188–190. We now describe an entire interval in L_E(A).

Put R=k[x]/(x²)⊂A, and let E be the subcategory of modules which are
free after restriction to R. This is extension- and summand-closed:
extensions of free R-modules split over R, and finite projective modules
over the local ring R are free.

Write Irr(k[t]) for the monic irreducible polynomials in one variable.

**Theorem.** There is a complete lattice isomorphism

    [0,E] in L_E(A)  ≅  power set of Irr(k[t]).

Every nonzero member of this interval is neither contravariantly nor
covariantly finite in mod A. The atom corresponding to p is generated
under extensions and summands by a single intrinsic simple X_p, but
has infinitely many indecomposables and no nonzero Ext-projectives
or Ext-injectives. These assertions hold over every field.

## 3. A matrix description of the interval

For a finite-dimensional k-vector space V and an endomorphism B, define
X(V,B) on V⊕V by

    x(u,v)=(v,0),
    y(u,v)=(Bv,0).

All four quadratic relations hold. Conversely, choose a free R-basis
of an object of E. The relations xy=yx=0 force its y matrix to have
exactly this form. Thus these X(V,B) exhaust E.

A morphism X(V,B)→X(W,C) is exactly a matrix

    (u,v) ↦ (P u + Q v, P v),      PB=CP,

with arbitrary k-linear Q:V→W. It is an isomorphism exactly when P
is invertible. Consequently isomorphism classes and direct-sum
decompositions in E are those of finite-dimensional k[t]-modules
(V,B), with t acting as B. In particular the indecomposables are

    X_(p,m) = X(k[t]/(p^m), multiplication by t),
    p monic irreducible, m≥1.

For completeness, an idempotent decomposition is not lost through the
extra Q coordinates. The functor T:E→mod_fd k[t] given by X↦X/xX
with the induced B is full, and its kernel is the square-zero ideal
of Q-maps. Its object description gives a direct-sum representative
for each rational canonical decomposition; an indecomposable primary
block has local endomorphism ring even after adjoining this nilpotent
ideal. Hence precisely the displayed modules are indecomposable.

Every exact sequence in E is split exact as a sequence of R-modules,
so reduction modulo x gives an exact sequence under T. Conversely,
the construction X sends any exact sequence of finite-dimensional
k[t]-modules to an exact sequence in E, by using the same maps on
both copies. Thus, under the bijection of indecomposables, a support
is extension-closed on one side exactly when it is extension-closed
on the other. This does not assert an equivalence of the categories:
the additional Q morphisms are real and nonzero.

For finite-dimensional k[t]-modules, every nonzero primary block
k[t]/(p^m) extension-and-summand-generates all p-primary blocks.
For m>1 the exact sequence

    0→k[t]/p^m → k[t]/p^(m-1) + k[t]/p^(m+1)
      →k[t]/p^m→0

extracts the shorter block. One may take maps a↦(a mod p^(m-1),pa)
and (b,c)↦pb−c mod p^m. For m=1 this is the usual nonsplit extension
with middle k[t]/p². Iterating downward reaches k[t]/p, and its
successive extensions give every power. Distinct primary components
split by the usual coprime-polynomial decomposition.

It follows that all extension- and summand-closed supports are exactly
the sets of blocks with p in an arbitrary subset Ω⊆Irr(k[t]). Write
E_Ω for the corresponding subcategory of E. Arbitrary intersections
and joins correspond to intersections and unions of Ω; every object
has only finitely many primary components. This proves the claimed
complete Boolean interval. Irr(k[t]) is infinite over every field
(Euclid's product-plus-one argument suffices). Hence L_E(A) is
infinite, even though A is τ-tilting finite.

## 4. Failure of approximation

Fix nonempty Ω and p∈Ω. Let S be the one-dimensional ambient simple.
Suppose f:X(V,B)→S were a right E_Ω-approximation. It vanishes on
xX, so on the top it is some k-linear functional ℓ:V→k. Choose N≥1
such that p^N annihilates the p-primary component of (V,B), and take
m>N. For every A-map

    g:X_(p,m)→X(V,B),

the induced top map P is k[t]-linear. Its image lies in the p-primary
component and P(p^N k[t]/p^m)=0. Thus every composition f g vanishes
on that nonzero subspace of the top. But an arbitrary k-linear
functional on the top defines an A-map X_(p,m)→S. Choose one nonzero
on that subspace; it cannot factor through f. This contradicts the
right approximation property.

Dually, a map S→X(V,B) has its image in xX, the socle. If it were a
left E_Ω-approximation, all its compositions into X_(p,m) would have
socle vectors killed by p^N: the induced P is k[t]-linear, components
at other primes map to zero, and the p-primary source is killed by
p^N. For m>N, choose a vector of k[t]/p^m not killed by p^N. Sending
1∈S to that vector in the socle of X_(p,m) is an A-map which cannot
factor. Hence no left approximation exists either.

This proof applies even to a singleton Ω={p}. Its category is

    E_{p}=e(X_(p,1))=Filt{X_(p,1)}.

The filtration assertion follows by lifting the usual p-primary
composition filtration. X_(p,1) is intrinsically simple because
every nonzero object of E_p has R-rank at least deg p; an exact
decomposition would add these positive ranks. Larger blocks are
not simple. Thus a finite simple family, a single module generating
extension-and-summand closure, and lattice compactness do not imply
functorial finiteness. In particular e(X_(p,1)) is a compact lattice
atom but is not functorially finite.

For p=t−λ, the intrinsic simple is two-dimensional, with x=J₂ and
y=λJ₂. Its endomorphism ring is k[ε]/(ε²), another explicit reason
that bricks cannot parametrize all such simples. No nonzero object
of E_Ω is Ext-projective or Ext-injective: the primary self-extension
sequences above are nonsplit, as seen after T, and give a nonzero
self-extension for each indecomposable. Additivity of Ext handles
direct sums.

## 5. Present frontier

For gentle algebras the finiteness question is answered by the existing
τ-tilting theorem. For arbitrary string algebras, τ-tilting finiteness
alone gives neither a finite extension lattice nor universal functorial
finiteness. The explicit example distinguishes both failures and shows
why finite intrinsic-simple data are not an approximation criterion.

The equivalence, or otherwise, between representation-finiteness,
finiteness of L_E(A), and universal functorial finiteness for general
string algebras remains unresolved in this investigation. No assertion
of global literature openness is made. A further attack would need
to handle bands in τ-tilting finite string algebras beyond this local
example, without assuming that arbitrary band families are closed
under all extensions.

The whole interval above was established symbolically. No QPA run,
finite-field census, independent audit, data artifact, or manuscript
edit was used.

## Canonical implications

Record the gentle equivalences as a literature corollary, the Boolean
interval and approximation obstruction as proved/agent, and the general
string finiteness question as unresolved. Do not transfer the IE or
ICE finiteness criterion to plain extension closure.
