# Finite partial-mirror resolutions and their target-transfer boundary

Date: 2026-10-09T21:19:00+09:00
Agent: /root/regular_ext_construction
Status: proved/agent

These constructing arguments have not been independently audited or
owner-checked. The Gorenstein-symmetry counterexample goal remains open.

## Construction and statement

Let C be finite-dimensional, e an idempotent, E=eCe, P=eC, and

    S=T(C)=C semidirect DC,       R=End_S(S direct_sum P).

Inflate P through S->C, and use composition multiplication in R.
Let a and f denote the R-idempotents selecting S and P, respectively.
Write N=D(Ce)=eDC as a right C-module.

Assume there is an exact sequence of right C-modules

    0 -> P_d -> ... -> P_0 -> N -> 0,                (H)

where every P_i belongs to add(eC). Then

    id(_R R) <= 2d+2.                               (F)

This controls every injective right R-module, hence every simple
left-module Ext test, without a bound-limited computation.

However, if E is Iwanaga--Gorenstein, both regular injective dimensions
of R are finite. Since (H) already implies id(_E E)<=d, a counterexample
produced under (H) would require E itself to be a GSC counterexample.
Thus this sufficient finite-side criterion cannot produce asymmetry
using only the exterior of the idempotent e.

This does NOT prove that (H) is necessary for finite id(_R R), or that
all partial mirrors satisfy GSC. Partial mirrors outside (H) remain open.

## The four blocks and canonical maps

The blocks are

    aRa=S,   aRf=DCe,   fRa=eC,   fRf=E.             (1)

Here Hom_S(eC,S)=DCe: a map is determined by an element of S e
annihilated on the right by DC. That annihilator is precisely DCe,
because DC is faithful as a left C-module. The top-left pairing is
multiplication DCe tensor_E eC -> DC, and the reverse pairing is zero.

There is a quotient homomorphism pi:R->C taking the C part of the
top-left S-entry and killing the other blocks. Let j denote inflation
through pi on either side, with its side clear from the module.

Since S is symmetric, aR and Ra are projective-injective on their
respective sides. The projective-injective right R-module

    Q = e aR

has block components (eS,eDCe).

Right multiplication by the element e in fRa=eC gives an injection
of left R-modules Rf -> Ra e. Its top block is DCe -> S e and its
bottom block is E -> eCe=E, the identity. Thus

    0 -> Rf -> Ra e -> j(Ce) -> 0.                   (2)

Dualizing and using symmetry of S gives

    0 -> jN -> Q -> D(Rf) -> 0.                      (3)

The other injective summand D(Ra) is projective-injective. Consequently

    id(_R R)<infinity iff pd_R(jN)<infinity.          (4)

Equation (4), with the specified ordinary R-module jN, is an exact
criterion for every partial mirror, independent of (H).

## Finite projective resolutions under (H)

Applying the exact functor (-)e to (H) gives a right E-projective
resolution of Ne=eDCe=DE. Therefore pd_E DE<=d.

The evaluation maps

    (P_i e) tensor_E eC -> P_i

are isomorphisms because P_i is in add(eC). Thus tensoring the
resulting E-projective resolution of DE with eC recovers (H). In
particular the canonical map, not merely an abstract isomorphism, is

    DE tensor_E^L eC -> eDC=N,                       (5)

an isomorphism in the derived category, with Tor_i^E(DE,eC)=0 for i>0.

The quotient Q->jP has kernel K with components

    K=(eDC,eDCe)=(N,DE).

Its map from the f component to the a component is multiplication
DE tensor_E eC -> N; the reverse action is zero because (DC)^2=0.
By (5), this identifies K with DE tensor_E fR. The E-projective
resolution above, tensored with fR, is exact: its a component is (H)
and its f component is the E-projective resolution of DE. It is an
R-projective resolution, since fR is projective as a right R-module.
Thus pd_R K<=d. The exact sequence

    0 -> K -> Q -> jP -> 0

gives pd_R jP<=d+1. Inflating (H) through pi is exact, and every
inflated P_i has projective dimension at most d+1. Standard dimension
shifting gives pd_R jN<=2d+1. Now (3) gives

    pd_R D(Rf)<=2d+2,

which proves (F), including the full dual regular module.

## Why the easy finite-side criterion transfers the GSC target

Assume now E is Iwanaga--Gorenstein. Dualize (5). The evaluation
identification D(DE)=E gives the canonical product-induced map

    Ce -> RHom_(left E)(eC,E),                       (6)

an isomorphism in the derived category. In particular eC is
Ext-orthogonal to E in positive degrees.

Use the standard duality for finite Gorenstein-projective modules over
an Iwanaga--Gorenstein algebra: a finite module Ext-orthogonal to the
regular module is Gorenstein-projective; its E-dual is Gorenstein-
projective and canonical biduality is an isomorphism. Equivalently,
one may use derived biduality by the dualizing complex E. Applied to
(6), it gives the canonical identification

    eC -> RHom_(right E)(Ce,E).                      (7)

After k-duality, (7) is the canonical evaluation

    Ce tensor_E^L DE -> D(eC).                       (8)

It is an isomorphism, so its positive Tor groups vanish. Choose a
finite projective resolution of DE as a LEFT E-module; this exists
because E is Iwanaga--Gorenstein. Tensoring it with Ce yields a finite
left C-projective resolution of D(eC), with all terms in add(Ce).
This is exactly hypothesis (H) for C^op and e.

The finite-side result therefore applies to

    R'=End_(S^op)(S^op direct_sum Ce)

and gives id(_R' R')<infinity.

It remains to compare R' with R^op; they are not asserted to be
isomorphic. Dualizing the ordinary exact sequence

    0 -> eDC -> eS -> eC -> 0

gives

    0 -> D(eC) -> S e -> Ce -> 0.                    (9)

Over the symmetric algebra S^op this is an add(S^op)-split sequence:
the surjection is a right projective approximation, and the injection
is a left projective approximation because projectives are injective.
The relatively split sequence theorem of Hu--Xi makes R' derived
equivalent to End_(S^op)(S^op direct_sum D(eC))=R^op. A local exact
statement is Chen--Koenig, arXiv:1506.03337v1, source
`arxiv-source.tex`, lines 474--500, attributing the theorem to Hu--Xi.

Finite left regular injective dimension is invariant under this
standard derived equivalence. Categorically it means that the
perfect category is contained in the bounded homotopy category of
injectives; a standard derived equivalence preserves both categories.
Hence id(_(R^op) R^op)<infinity, namely id(R_R)<infinity.

Since pd_E DE<infinity already follows from (H), GSC(E) would make
E Iwanaga--Gorenstein and thus force both finite sides of R. Exterior
choices of C therefore do not create a new counterexample under (H).

## Provenance and remaining opening

This extends the full-mirror calculation in homological-implications,
note 2026-09-18-215655-gendo-symmetric-hosts-for-finitistic-wakamatsu-
and-symmetry.md. That note treats e=1. No novelty claim is made for
partial mirrors or the standard relative-split derived equivalence.

The precise unclosed possibility is (4) without (H): a partial mirror
whose ordinary R-module jD(Ce) has finite R-projective dimension even
though D(Ce) has no finite C-projective resolution using only eC.
Such a resolution must use the extra symmetric projectives to remove
a defect that does not descend to the e-corner. The faithful-bridge
lemma does not prohibit those resolutions.

No algebra-engine computation or data/ file was used for this result.
