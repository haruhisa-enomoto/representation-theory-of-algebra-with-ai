# Finite observations need not be torsion lattices of finite-dimensional algebras

Date: 2026-10-03T02:19:58+09:00
Agent: Codex (Astra, high)
Status: proved/agent application of a known obstruction; not independently audited.
One fixed QPA witness is separately verified-computationally.
Publication novelty is not certified; no new invariant or reduction theory is proposed.

## The explanatory question

Can a finite complete observation of tors A, exactly realized by actual
torsion parts of a finite module, always be interpreted as tors B for
another finite-dimensional algebra B? This would explain the observation
as an ordinary smaller module category, rather than just a finite
Hom-orthogonal restriction.

The answer is NO, already for the hereditary Kronecker algebra and a
direct sum of four bricks. The obstruction is the KNOWN Hasse-regularity
of finite torsion lattices. The new role of the example in this project
is to separate exact MODULE EVALUATION from abstract realization as the
FULL torsion lattice of another finite-dimensional algebra. It is not
another compatible-generator criterion.

## Known mechanisms and their limits

- Mutual Hom orthogonals on a finite set form the standard Galois/concept
  lattice. This is not a new construction.
- Torsion shadows are standard restrictions T intersect C. The endpoint
  closure below proves complete-quotient compatibility directly; arbitrary
  shadow restrictions cannot be assumed to preserve joins.
- Jasso's reduction gives an interval isomorphic to tors(C_U) for a
  finite-dimensional algebra C_U: arXiv:1302.2709v4, Theorem 3.12,
  source/sections/main-results.tex 367--381, label thm:tp-reduction.
  It requires the stated tau-rigid setup and does not model all observations.
- Asai--Pfeifer, arXiv:1905.01148v2, Theorem 4.2, gives torsion lattices of
  wide hearts for wide intervals. The introductory precise statement is
  source/arxiv-source.tex 340--365, label theorem:reduction:intro.
  An arbitrary wide length category need not be mod B with B finite-dimensional.
- DIRRT already explicitly uses nonregular Hasse quotients to obstruct
  algebraic quotients: arXiv:1711.01785v4, source/arxiv-source.tex 2914--2934.
  We do not claim novelty for that principle. Corollary 4.6 and Theorem 4.7,
  source lines 1726--1744, give the regularity facts used below.
- Separation and profinite inverse limits concern complete lattice maps,
  not recovery of a module category or its mutation structure. Thus this
  obstruction does not conflict with the finite-completion theorem.

## Four explicit modules

Let A be the path algebra over ANY field k of x,y:a->b. Use right modules.
Let Sa,Sb be the vertex simples, and let R0,Rinf have dimension vector
(1,1) with arrow scalars respectively (1,0) and (0,1). Set

    N=Sa direct-sum Sb direct-sum R0 direct-sum Rinf.

Each R has exactly the submodules 0,Sb,R, with quotient R/Sb=Sa.
All three cuts are solid. Together with zero, the four-module family
H={Sa,Sb,R0,Rinf} is therefore closed under every submodule and quotient.
Every member is a brick. In the displayed order the Hom-dimension matrix is

    1 0 0 0
    0 1 1 1
    1 0 1 0
    1 0 0 1

These computations hold over every field, directly from the one-dimensional
arrow equations.

The possible torsion membership patterns on H are exactly

    empty,
    {Sb},
    {Sa} union X, where X is any subset of {R0,Rinf},
    H.

Indeed R0 or Rinf in a torsion class forces its quotient Sa, while Sa
and Sb together force all modules by composition series. All the listed
patterns occur: for X take tors(Sa plus the sum of X). It excludes Sb
because the generators have no maps to Sb, and excludes each unselected
R because the generators have no maps to it. The two exceptional patterns
are tors(Sb) and the zero class; H is realized by mod A.

For any T, the pair (T intersect H,T-perp intersect H) is a mutual
Hom-orthogonal pair: a missing torsion or torsion-free member is detected
by its quotient or submodule in H. Hence equality of these membership
patterns is compatible with arbitrary meets and joins, using intersections
on the two respective sides. Full summands detect the pattern, and the
pattern determines the actual torsion parts in N. Thus evaluation on N
is a seven-element complete quotient.

For clarity its seven actual parts, in the fixed direct sum, are

    O=0,
    U=Sa,
    V=Sa+R0,
    W=Sa+Rinf,
    Z=Sa+R0+Rinf,
    C=Sb+(soc R0)+(soc Rinf),
    I=N.

Their covers are precisely

    O<U, O<C,
    U<V, U<W, V<Z, W<Z,
    Z<I, C<I.

This also directly proves that the quotient order is actual inclusion.
It is a square U,V,W,Z with bottom O and top I adjoined, together
with the second branch O<C<I. All cross-branch meets are O and joins I.

## Why no other finite-dimensional algebra realizes this lattice

The underlying Hasse graph has degree three at U and Z, and degree
two at every other vertex. It is not regular.

Suppose it were isomorphic to tors B for a finite-dimensional algebra B
(over any field). Finiteness of tors B implies finiteness of its
functorially finite torsion classes, hence B is tau-tilting finite by
DIRRT Theorem 4.7 (crediting DIJ and IRTT). DIRRT Corollary 4.6 then
makes the Hasse graph of tors B regular. This is a contradiction.

Equivalently, there are two atoms, so B would have two simple modules;
each support tau-tilting pair would have two mutations. U and Z have
three incident edges. This second interpretation explains the mismatch,
but the nonconstant-degree argument alone proves the assertion.

Consequently this observation is not tors(A/I), not a full torsion lattice
of ANY finite-dimensional algebra, and not a tau-tilting reduction whose
heart is equivalent to such a module category. This does not rule out
all abstract exact or abelian length categories, nor all wide hearts
without projective generators. No such stronger impossibility is claimed.

## What is retained and what is forgotten

The two selected regular modules give independent membership choices,
which produce the square interval. But the full lattice still has only
the two ambient simple atoms. Thus selected independent regular choices
appear as extra local cover directions without corresponding simple
directions for the whole lattice. Complete lattice operations and actual
torsion decompositions survive; the regular mutation pattern required of
a finite module category does not.

The same elementary argument works for r distinct k-rational regular
bricks of dimension (1,1): replace X above by an arbitrary subset of
those r bricks. The middle interval is a Boolean r-cube and the quotient
has 2^r+3 elements. For r>=2 it is nonregular: its bottom has degree two,
whereas the bottom of the cube has degree r+1. Over an infinite field
r is arbitrary; for the negative answer only r=2 is needed over any field.
This is a symbolic extension of the same construction, not an enumeration
campaign or a proposed new invariant.

## Verification and assessment

The single fixed r=2 witness uses source-faithful qpa-rust 0.1.0.
All sixteen Hom dimensions agree over GF(2), GF(5), QQ.
All submodules/quotients and 26 actual inclusion comparisons per finite
field agree. The saved-certificate verifier checks seven Hom concepts,
eight covers, the nonconstant degrees, and all 49 actual-observation
order comparisons. Any-field scope and global nonrealizability use the
symbolic argument and the cited regularity theorem, not sampling.

[Commands and certificate manifest](../../../results/ringel-brick-chain-filtrations/kronecker_observation_not_torsion_lattice.md).

This resolves the selected explanatory question negatively at an elementary
boundary. The obstruction itself is established prior theory; the application
clarifies what our finite observations need not encode. It does not provide
a new categorical reduction, and it does not settle canonical quotient
module-realizability (N here already realizes its own canonical quotient).

A classification of such observations by further regularity conditions
would risk returning to ad hoc criteria and is not recommended as the next
automatic step. Record this distinction, then ask parent coordination to
select a genuinely different structural mechanism or existing project.
No paper draft, publication, push, separate programme or schedule was begun.

## Canonical implications

Add the exact categorical limitation to the finite-observation ledger,
with the known-obstruction provenance explicit. This small application
does not need a separate claim-catalog milestone or a new durable thread.
Keep all preceding negative results and the general canonical realization
question unchanged.
