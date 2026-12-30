# Square-zero diagonals and commutative deformation rigidity

Date: 2026-11-01T14:39:24+09:00
Updated: 2026-11-01T14:43:16+09:00 (smoothing obstruction)
Agent: Codex
Status: proved/agent for the deformation correspondence and coherence
calculation; not independently audited or owner-checked. The literature
comparison identifies a question still listed as open in a specified source,
not a proof of its present unsolved status.

## 1. The question being tested

The preceding faithful-rigid-counterexample note proves that a diagonal
obtained from a normed basis is rigid as a compatible pair: multiplication
and the coassociative cocommutative diagonal have no nontrivial simultaneous
deformations over local Artinian bases. Underlying-algebra rigidity alone
does not recognize normed bases.

A proposed converse would say that every faithful compatible diagonal with
nonreduced coefficient algebras has a nontrivial deformation. This note
shows that this converse already contains the commutative Artinian rigidity
problem, even when the underlying algebra has radical square zero and
already has a normed basis. The reduction concerns all local Artinian
deformations, not just a selected one-parameter construction.

Throughout, k is an algebraically closed field. The algebraic correspondence
itself works over any field. Let D denote k-linear duality.

## 2. A fixed square-zero algebra realizes every commutative algebra

Let K be a nonzero finite-dimensional commutative unital k-algebra, set
V=DK, and form the local algebra

    A_K = k1 ⊕ V,                  V²=0.

Define

    Δ(1)=1⊗1,                     Δ|V=D(m_K).

Here finite-dimensional duality identifies D(K⊗K) with V⊗V. Associativity
and commutativity of K give coassociativity and cocommutativity of Δ.
Multiplicativity follows from V²=0. The unit of K makes multiplication
K⊗K→K surjective, hence Δ|V injective. Thus Δ is injective. It is counital
as a coalgebra: use ε(1)=1 and ε(v)=v(1_K).

For right A_K-modules the product is the ordinary vector-space tensor
product, with action through Δ. It is biexact and symmetric semigroupal.
There is one simple module S=k, and

    S⊙S≅S;        S⊙M and M⊙S are semisimple.

The latter assertion follows from Δ(V)⊂V⊗V. Products of faithful modules
are faithful, by injectivity of Δ and faithful tensor representations of
A_K⊗A_K. Equivalently the regular module embeds into its tensor square.
The first-extension algebra induced by this product is K, since
Ext¹(S,S)=DV and its multiplication is dual to Δ|V.

Any vector-space basis of V, together with 1, is a normed multiplicative
basis of A_K. In particular, as K varies through the n-dimensional
commutative algebras, the underlying algebra A_K is always the same
(n+1)-dimensional square-zero algebra. Its total dual coefficient algebra is

    D(A_K,Δ) = k × K.

It is reduced exactly when K is reduced.

## 3. Equivalence of deformation problems

Let R be a commutative local Artinian k-algebra, with maximal ideal m and
residue field k. All deformations are finite free over R, marked by their
special fibers; all isomorphisms induce the identity on those fibers.

A deformation of the pair (A_K,Δ) consists of an associative unital
R-algebra A_R and a coassociative cocommutative multiplicative R-linear map
Δ_R:A_R→A_R⊗_R A_R, with Δ_R(1)=1⊗1, specializing to the displayed pair.
Neither a counit nor a lift of V nor radical compatibility is imposed.

**Proposition.** These pair deformations are equivalent to commutative
unital algebra deformations of K. Every pair deformation has constant
underlying algebra, after a change of coordinates inducing the identity on
the special fiber. The same correspondence therefore holds for deformations
of the diagonal on the fixed algebra A_K⊗R, modulo its algebra automorphisms.

**Proof.** First note an elementary unit-lifting fact. If a finite free
commutative associative R-algebra L has unital special fiber, choose e
lifting that unit. Multiplication by e is invertible over R. Put
u=L_e^{-1}(e). Then eu=e, and for every x,

    e(ux−x)=(eu)x−ex=0.

Invertibility of L_e gives ux=x. Thus L has a unique unit, even if no unit
was included in its definition.

Apply this to L_R=D_R(A_R,Δ_R). It is commutative and associative, with
special fiber k×K, so it is unital. Equivalently Δ_R has a coalgebra counit
and is split injective as an R-linear map.

The central idempotent (1,0) of k×K has a unique lift e_0 in L_R. Its
factor e_0L_R is free of rank one, hence isomorphic to R; write

    L_R = R × K_R.

The character χ:L_R→R defined by evaluation at 1∈A_R is multiplicative
because Δ_R(1)=1⊗1. Its value on the unit is an idempotent congruent to 1,
so χ is unital. Moreover χ(e_0)=1 and χ(1−e_0)=0. Consequently χ is the
projection onto the displayed R factor. Dualizing yields a canonical
coalgebra decomposition

    A_R=R1⊕V_R,       V_R=D_RK_R,       Δ_R(V_R)⊂V_R⊗V_R,

which lifts k1⊕V. The term "canonical" refers to the marked deformation:
the idempotent lifting the specified special-fiber factor is unique.

We next show that V_R²=0 for the algebra multiplication on A_R. Initially
V_R²⊂m A_R, because the special fiber has square-zero radical. If
V_R²⊂m^r A_R, multiplicativity and the subcoalgebra property imply

    Δ_R(V_R²) ⊂ m^{2r}(A_R⊗_R A_R).

Indeed each factor in each tensor product on the right is a product of two
elements of V_R. Applying a counit in one tensor position gives
V_R²⊂m^{2r}A_R. Iterating r→2r and using nilpotence of m proves V_R²=0.
Choosing any R-basis of V_R lifting the original basis identifies A_R with
the constant square-zero algebra. The entire remaining datum is the
commutative algebra K_R.

Conversely, from any finite free unital commutative deformation K_R, take
R1⊕D_RK_R with square-zero second summand and the dual multiplication
diagonal. This gives a pair deformation.

Every isomorphism of pairs fixes 1. Its dual is an isomorphism of the
commutative algebras L_R, and preserves the uniquely lifted idempotent e_0.
It therefore restricts to an isomorphism of K_R. Conversely every such
isomorphism, dualized and inverted as appropriate, gives an isomorphism of
pairs. The constructions commute with change of Artinian base. This proves
the equivalence of deformation groupoids. □

The same argument applies over a complete local base with finite free
modules and compatible markings, by passage to Artinian quotients. The
order-doubling argument uses separatedness in place of nilpotence.

## 4. First-order rigidity and its exact scope

Write T¹_comm(K) for first-order commutative algebra deformations of K
modulo coordinate changes. Explicitly it is the space of symmetric
k-bilinear maps f:K×K→K with f(1,a)=0 satisfying

    a f(b,c) − f(ab,c) + f(a,bc) − f(a,b)c = 0,

modulo maps

    (δd)(a,b)=a d(b)−d(ab)+d(a)b,          d(1)=0.

The formula comes directly from associativity of ab+εf(a,b) and a change
of coordinates 1+εd. It is valid in every characteristic; no assertion
identifying it with a characteristic-sensitive version of Harrison
cohomology is needed.

The proposition identifies this space with first-order pair deformations.
It also identifies triviality of all local Artinian deformations on the
two sides. In this setting T¹_comm(K)=0 is equivalent to that triviality:
given a deformation already trivialized modulo m^r, its next coefficient
lies in the above cocycle space tensored with m^r/m^{r+1}. A coordinate
change removes it when its class vanishes. Induction terminates over R;
the converse follows by taking R=k[ε]/(ε²). Over complete bases the
coordinate changes converge. This assertion concerns Artinian rigidity,
not merely absence of a deformation over the single reduced base k[[t]].

For example, if K=k[z]/(z²), the deformation z²=s is nontrivial to first
order in every characteristic. In dual coordinates u,v on K its diagonal
deformation on the fixed three-dimensional square-zero algebra is

    Δ_s(u)=u⊗u+s v⊗v,       Δ_s(v)=u⊗v+v⊗u.

Its first-order multiplication coefficient f(z,z)=1 cannot be a coboundary:
(δd)(z,z)=2z d(z) has zero constant term. This should not be confused with
z²=s z, whose first-order class is zero when 2 is invertible, although it
can give a nontrivial deformation at higher order.

## 5. Associators do not remove this deformation obstruction

Here is a precise additional check within the tensor products constructed
above. Keep a coassociative cocommutative multiplicative Δ_R, but allow
the associator and symmetry of its tensor product to deform from the
ordinary associator and flip. On modules finite free over R, natural
transformations are determined by evaluation on regular modules. Thus an
associator is represented by an invertible element of A_R^{⊗3}, a
tensorator by an invertible element of A_R^{⊗2}, and a braiding by the flip
composed with such an element. All are congruent to the standard ones.

By §3 we can take A_R to be the commutative square-zero algebra. Therefore
tensorators commute with Δ_R and do not change it. In particular they
cannot identify two diagonals unless those diagonals already agree, after
the underlying algebra change of coordinates. No nontrivial K deformation
is lost through this additional categorical equivalence.

In fact the additional coherences themselves can be removed. At each
successive m-adic order, the linearized pentagon is the cocycle equation
in the complex

    C^q=A_K^{⊗q},
    d(c)=1⊗c + Σ_{i=1}^q (−1)^i
          (id^{⊗(i−1)}⊗Δ⊗id^{⊗(q−i)})(c)
          +(−1)^{q+1}c⊗1.

Its finite-dimensional dual is the two-sided bar complex computing
Tor_*^L(k,k), where L=k×K and the augmentation L→k is projection to the
first factor. That k-module is projective, so H^q(C)=0 for q>0. In
particular every infinitesimal associator is removed by a tensorator.
Applying this successively makes the associator standard over R.

With standard associator, write the first remaining coefficient of the
braiding element as r. One hexagon gives

    (Δ⊗id)(r)=r_13+r_23.

Every coefficient of r in the second tensor position is consequently
primitive relative to 1. There are no nonzero such primitives: for
c=λ1+v, comparison in

    Δ(c)=1⊗c+c⊗1

first forces v=0 by the mixed summands, then λ=2λ forces λ=0. This works
also in characteristic two. Hence r=0. Induction makes the braiding the
ordinary flip. These arguments do not require a tensor unit object.

This is a calculation for the stated algebraic tensor deformations and
their natural coherences. It does not classify arbitrary deformations of
an abelian category, nor structures with an initially noncoassociative
quasi-diagonal. Such broader deformation conventions must be specified
before transferring a rigidity claim to them.

## 6. Literature comparison and the consequence for recognition

Joachim Jelisiejew, *Open problems in deformations of Artinian algebras,
Hilbert schemes and around*, [arXiv:2307.08777v2](https://arxiv.org/abs/2307.08777v2),
revised 11 July 2026, still asks whether an irreducible finite k-scheme
other than Spec k can have T¹=0. The discussion explicitly takes
characteristic zero for this rigidity question. For a finite scheme,
irreducibility means that its coordinate algebra is local; T¹ is the
space of first-order abstract commutative algebra deformations used above.

Checked TeX: `references/items/arxiv/2307.08777v2/source/open-problems-revised.tex`,
lines 88–113 for identity and the purpose of the 2026 update, and 893–908
for the problem labelled `prob:rigid`, its convention, and its Gorenstein
comparison. The updated abstract says that solved problems were marked.
This problem is still in a `problem` environment, not `closedproblem`.

A forward-citation check on 1 November 2026 completed both Semantic
Scholar and OpenAlex pagination and returned 27 deduplicated citing works.
The titles were screened; the abstracts of arXiv:2509.10121v2,
2507.04436v2, 2507.19587v1 and 2512.09428v1 were inspected as possible
deformation-related follow-ups. They advertise, respectively, results
about deformations to semisimple algebras, construction of deformations,
characteristic numbers, and low-degree Hilbert schemes. None announces a
general settlement of the rigidity question. This is bounded discovery,
not an exhaustive current-status certification. No theorem from those
abstracts is used in the proof. The checked primary source is sufficient
for the narrower assertion that the July 2026 problem list leaves the
question open. Earlier abstract-only Aleksandrov leads are not used as
load-bearing evidence here.

By §§2–4, the proposed statement

    every Artinian-rigid faithful diagonal pair has reduced coefficients

would imply, already in characteristic zero, a negative answer to that
Artinian rigidity question. For each local K≠k, reducedness fails; a rigid
K would supply a rigid nonreduced diagonal pair on the normed algebra A_K.
Thus the fixed-product converse is not an elementary replacement for the
reduced-coefficient hypothesis.

This does **not** refute, or reduce the same way, the weaker existential
proposal

    A has a normed basis iff A admits some rigid faithful diagonal pair.

All algebras A_K in the construction already have normed bases, and each
admits a different diagonal obtained from a basis of V. That diagonal is
rigid by the preceding note. A hypothetical rigid nonreduced K would only
refute the assertion about every chosen rigid diagonal. Nor do the results
here prove that the existential proposal is true. Its converse still needs
a mechanism that extracts some normed structure without requiring the
chosen structure to have reduced coefficients.

## 7. A faithful product need not deform to a basis product

There is a further consequence that does not depend on the unresolved
rigidity question. Say that K is smoothable if it occurs as the special
fiber of a finite flat commutative algebra over k[[t]] with geometrically
reduced generic fiber. Equivalently its corresponding finite scheme lies
in the closure of the distinct-points locus in a Hilbert scheme. To pass
between the descriptions, lift algebra generators along a free deformation
and use Nakayama to obtain an embedded family. Conversely choose a curve
through the given point with generic point in the distinct-points locus,
normalize it, and complete at the special point. The field is algebraically
closed, as stipulated in §1.

The complete-local version of §3 proves:

    (A_K,Δ) admits a compatible formal deformation with geometrically
    group-like generic diagonal  iff  K is smoothable.

Here "geometrically group-like" means that after extension to an algebraic
closure of k((t)), the coalgebra has a basis of group-like elements. For
these pairs this is equivalent to being the diagonal of a normed basis:
the algebra is square-zero, and the group-like basis of its radical,
together with 1, is automatically normed. The equivalence follows because
the generic total coefficient algebra is k((t))×K_{k((t))}, and its
geometric reducedness is exactly the stated condition. The underlying
algebra may be allowed to vary in the deformation; §3 still makes it
constant. Tensorators and the coherences considered in §5 do not alter
this conclusion.

An explicit nonsmoothable algebra is

    K = k[x1,x2,x3,x4] /
        (x1², x1x2, x2², x3², x3x4, x4², x1x4+x2x3).

It has basis 1,x1,x2,x3,x4,p=x1x3,q=x2x4,r=x1x4 and Hilbert function
(1,4,3). Nonsmoothability is a checked literature input: Dustin A.
Cartwright, Daniel Erman, Mauricio Velasco and Bianca Viray,
*Hilbert schemes of 8 points*, [arXiv:0803.0341v2](https://arxiv.org/abs/0803.0341v2),
Algebra & Number Theory 3 (2009), 763–795. Local source
`references/items/arxiv/0803.0341v2/source/hilb.tex`, lines 6–11, identifies
the work; `intro.tex`, lines 9–23, states the main component theorem and
its characteristic restriction. The exact witness above and its tangent
space are in `waldo.tex`, lines 21–43, Proposition `prop:h48red`. The
immediately following remark, lines 46–48, explicitly extends that
proposition and proof to characteristics two and three. Thus the witness
is nonsmoothable over every algebraically closed field, although some
other statements in the paper exclude those characteristics.

Specifically the source computes tangent dimension 25 at this point of
Hilb_8(A^4), whereas the smoothable component has dimension 32. A point
of that component has tangent dimension at least 32. This verifies the
exact implication used here. No new computer calculation is claimed.

For clarity, its diagonal on the nine-dimensional algebra A_K can be
written explicitly. Let v0,v1,v2,v3,v4,P,Q,T be the duals of the listed
basis of K. They all belong to the square-zero radical of A_K, whose
identity is a separate element 1. In addition to Δ(1)=1⊗1, set

    Δ(v0)=v0⊗v0,
    Δ(vi)=v0⊗vi+vi⊗v0                 (1≤i≤4),
    Δ(P)=v0⊗P+P⊗v0+v1⊗v3+v3⊗v1,
    Δ(Q)=v0⊗Q+Q⊗v0+v2⊗v4+v4⊗v2,
    Δ(T)=v0⊗T+T⊗v0+v1⊗v4+v4⊗v1−v2⊗v3−v3⊗v2.

The dual construction proves all diagonal axioms and injectivity. The
algebra A_K is normed, yet this faithful compatible diagonal cannot deform
to a normed-basis diagonal even while its algebra multiplication is
allowed to deform. Thus an arbitrary auxiliary tensor product cannot be
made suitable merely by a flat deformation. This refutes the universal
smoothing shortcut, not the existence of some suitable product on A_K.
The constant family at a different, basis-defined product still exists.

## Canonical implications

- Record the equivalence of square-zero pair deformations with arbitrary
  finite-dimensional commutative algebra deformations, including the
  order-doubling argument that eliminates multiplication deformations.
- Replace the suggestion that the strong rigidity converse has an easy
  radical-square-zero test by its precise commutative rigidity dependency.
- Preserve the distinction between this strong converse and the weaker
  existential recognition proposal. Neither the general characterization
  nor the existential proposal is resolved here.
- Record the nine-dimensional all-characteristic normed example with a
  faithful diagonal that cannot deform to a normed-basis diagonal. A
  proposed global construction must choose a suitable product rather than
  assume every faithful one can be smoothed.
- Keep the program active. This is an in-scope route obstruction, not an
  allocation of the commutative rigidity problem as a separate target.
