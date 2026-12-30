# Regular quantum-exterior bridges force a proper derived quotient

Date: 2026-10-08T00:04:30+09:00
Agent: /root
Status: proved/agent; constructing argument

## Statement

Let k be any field containing q of infinite multiplicative order, and put

    R=k<x,y>/(x²,y²,xy-qyx).

Let A be a finite-dimensional split basic k-algebra with primitive p, and
put f=1-p. Suppose fAf is R. Write U=pAf and V=fAp for the right and left
R-modules supplied by the two off-diagonal corners.

Assume that, after removing projective summands, each bridge is a finite
direct sum of modules with a decomposition into a top and radical of equal
dimension, such that x maps the top isomorphically onto the radical, y does
so by an invertible matrix, and both x and y kill the radical. The matrices
need not split over k. Then

    Ext_A^1(S_p,S_p) != 0
        implies Ext_A^n(S_p,S_p) != 0 for infinitely many n.

There is no additional hypothesis on pAp, its grading, its action on the
bridges, or the two Morita-context pairings. Thus altering those data cannot
produce an Extension counterexample while retaining these two regular
bridges. The theorem allows multiplications beyond the full endomorphism
algebras of Claim 96, but requires a single quantum-exterior complementary
corner, infinite order for q, and excludes the regular parameters zero and
infinity.

The argument uses eventual bridge-Tor vanishing and a proper-derived-quotient
obstruction. We first give a corrected proof of that obstruction, because
the amplitude citation in the older proof does not justify its stated
noncommutative scope.

## Repair of the proper-derived-quotient argument

Let A be any finite-dimensional split basic algebra over any field k, let p
be primitive, and suppose S=S_p has bounded self-Ext and a nonzero first
self-Ext. Set f=1-p and let Q=A /^L AfA be the connective derived quotient.
We prove that Q is not proper: the sum of the dimensions of its cohomology
groups is infinite.

First extend scalars to an algebraic closure. The simple remains simple
because it is split. Extension groups commute with this extension, as do
the standard bar model of the derived quotient and its cohomology. Both
the bounded-self-Ext hypothesis and hypothetical properness therefore
persist. It suffices to work over an algebraically closed, hence perfect,
field. No restriction on its characteristic is involved.

Write B=H^0(Q)=A/AfA. This is a split local algebra with residue k. The
derived-quotient identification and perfect-residue criterion in Claim 1
show that bounded self-Ext makes k perfect over Q. Apply the same statement
to A^op and D(S). Finite-dimensional duality preserves these self-Ext
dimensions, and taking the opposite commutes with the derived quotient.
Consequently k is perfect on both sides of Q.

Suppose Q were proper. Put C=Q^op tensor_k Q. Its zeroth cohomology is
B^op tensor_k B. This algebra is local, with unique simple k: the kernel
of its augmentation to k is the sum of the two radical ideals and is
nilpotent. The exterior tensor product of the two perfect residue modules
is perfect over C. This exterior tensor product is precisely its residue
module k.

As a C-module, the diagonal Q has bounded finite-dimensional cohomology.
Each of those cohomology modules has a finite composition series with
factors k. Finite Postnikov truncations and these composition series put Q
in thick_C(k), hence in perf(C). Thus Q is smooth as well as proper and
connective.

Raedschelders--Stevenson's motive theorem now applies. The augmentation

    Q -> B/rad B = k

induces an isomorphism on every additive invariant, in particular on
zeroth Hochschild homology. Hence HH_0(Q)=k. On the other hand, for any
nonpositive dg algebra the degree-zero part of its Hochschild complex
gives

    HH_0(Q) = B/[B,B].                                      (1)

Indeed, only bar length zero contributes in total degree zero. Boundaries
from degree minus one are the ordinary internal boundaries and the
commutators of degree-zero elements. Passing first to H^0 gives (1).

Since B=k direct_sum J for J=rad B, every commutator lies in J². Thus
B/[B,B] maps onto B/J². Equation (1) forces J/J²=0, and Nakayama's lemma
gives J=0. This contradicts the loop: pAfAp is contained in p(rad A)²p,
so a nonzero loop class survives in the radical modulo its square in B.

Therefore Q is not proper. Its cohomology is finite-dimensional in each
individual degree, since the explicit finite-algebra bar model has that
property. Nonzero negative cohomology must occur in infinitely many
degrees.

This proves the nonproperness part of Claim 23 over every field for split
basic A, with no commutativity assumption on B. It leaves the separate
finite-dg-global-dimension assertion and its existing source unchanged.

### The source issue being corrected

The August 8 note applied Jorgensen's amplitude inequality directly to Q
with arbitrary local B=H^0(Q). The cited setup requires a central
commutative noetherian ground ring mapping surjectively to H_0 of the dg
algebra. A general noncommutative B, or a noncentral lift of a commutative
B, does not supply this hypothesis. The conclusion of Claim 23 is retained
by the preceding proof; that particular application of the amplitude
inequality must not be reused.

The replacement uses Theo Raedschelders and Greg Stevenson, *Proper
connective differential graded algebras and their geometric realizations*,
arXiv:1903.02849v4 (11 November 2024),
`proper-connective-dgas_-_journal_revision_2.tex`, lines 1068 and 1095--1123.
These specify the perfect-field assumption and the motive isomorphism
induced by Q -> H^0(Q)/rad H^0(Q) for a smooth proper connective dg algebra.
The theorem imposes no characteristic-zero condition. The file's
discussion of additive invariants is at lines 1012--1039. The arXiv version
and title were checked against <https://arxiv.org/abs/1903.02849v4>.

The inadequate earlier citation is Peter Jorgensen, *Amplitude inequalities
for Differential Graded modules*, arXiv:math/0601416v1,
`arxiv-source.tex`, lines 735--769, especially the surjectivity assumption
at lines 741--746. This is a correction to a dependency encountered while
extending the new construction argument, not a new independent audit of
the thread's other results.

## The quantum-exterior Tor calculation

Projective summands contribute no positive Tor and can be omitted. Combine
the remaining summands of U into a module M(T), where T is an invertible
m by m matrix. In column-generator notation it has a presentation with
relation matrix

    D_1 = y I_m - x T.

For c_n=(-q)^(n-1), put D_n=y I_m-c_n xT. Multiplication in R gives

    D_n D_(n+1)=0.

Every D_n has rank 2m as a k-linear map on R^m: its degree-one image has
dimension m, and multiplying its columns on the right by x supplies the
entire m-dimensional degree-two layer. Since dim R^m=4m, the displayed
zero composites imply that image D_(n+1)=kernel D_n. Thus

    ... -> R^m --D_3--> R^m --D_2--> R^m --D_1--> R^m -> M(T) -> 0

is an exact projective resolution.

Write the nonprojective part of V using top and radical of dimension n,
with x acting by the identity from top to radical and y by an invertible
matrix W. Tensoring the resolution with V turns D_i into a map from its
mn-dimensional top to its mn-dimensional radical, with matrix

    L_i = I_m tensor W - c_i T tensor I_n.                   (2)

It is zero on the radical. In particular, Tor_i^R(U,V) is zero whenever
both L_i and L_(i+1) are invertible.

The polynomial

    det(I_m tensor W - c T tensor I_n)

has degree mn and nonzero constant term. The scalars c_i are pairwise
distinct, since q, and therefore -q, has infinite order. There are at most
mn singular matrices among (2), so there are at most 2mn positive degrees
in which Tor_i^R(U,V) can be nonzero. The positions of those degrees depend
on the module parameters; this is not a uniform bound on their largest
index. In particular, Tor_i^R(U,V)=0 for every sufficiently large i.

For scalar Jordan blocks this simply says that an exceptional degree can
occur only when a parameter on one side equals (-q)^(i-1) times a parameter
on the other side. This observation is valid in characteristic two as well.
The determinant argument avoids any splitting-field assumption.

## Applying the derived quotient

For the marked corner of A, the derived-quotient triangle identifies

    H^(-n)(Q) = Tor_(n-1)^R(U,V)        for n>=2.

The other cohomology groups are finite-dimensional. Eventual Tor vanishing
therefore makes Q proper. By the preceding obstruction, bounded self-Ext
at a loop is impossible. This proves the theorem.

The statement concerns the right and left corner modules U and V, not
only their dimensions. It does not apply when either contains a regular
zero or infinity parameter, a nonregular summand, or a module over a
different complementary corner. Those are genuine ways to leave its
hypotheses; they are not assertions that a counterexample exists there.

## Canonical implications

- Retain Claim 23's nonproperness conclusion with the corrected
  smoothness-and-Hochschild argument; its nonproperness conclusion holds
  for split basic algebras in every characteristic.
- Record the arbitrary-pairing regular-bridge theorem as Claim 98.
- A further refutation construction must retain infinitely many nonzero
  bridge Tor groups. Merely changing the marked corner or the two pairings
  while keeping the nonzero regular quantum-exterior bridges cannot work.
- The Extension Conjecture and the campaign goal remain unresolved. No
  bounded computation is used as evidence for this theorem.
