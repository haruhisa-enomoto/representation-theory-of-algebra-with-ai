# Smooth homotopy pushouts and an obstruction to properness

Date: 2026-11-19T13:31:21+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked. Any field.

Let T=kQ, E=k^{Q_0}, I1,I2 admissible ideals, and B_i=T/I_i split
finite dimensional of finite global dimension. Form K=B1 *_T^L B2 as
an augmented E-algebra. For a bimodule of an algebra C write tr(C)=C/[C,C],
and tr_T(I) for the image of an ideal in tr(T). We have a surjection

  HH_1(K) -> (tr_T(I1) intersect tr_T(I2)) / tr_T(I1 I2)
           = tr(T/I1 I2) / E.

Indeed choose nonnegative relative semifree resolutions R_i of B_i
over T, with all added generators in degrees at least one. Start by
adjoining degree-one arrows killing generators of I_i; kill successive
syzygies by generators in successively higher degrees. A cofibrant model
of K is R=R1 *_T R2 (T is free over E). Its degree-zero algebra is T.
In the chain-level space of cyclic words C=R/[R,R]_graded, C_1 splits
according to the color i of its unique degree-one generator; write
h=h1+h2. For a cycle define theta(h)=[d h1] mod tr_T(I1 I2). This
lies in the intersection since d h2=-d h1 cyclically. Degree-two
boundaries are harmless: pure-color chains give zero by d^2=0, and
the only mixed chains are words with one degree-one letter of each
color. Applying d, projecting to color 1 and applying d again replaces
the two letters by their respective relations, hence gives an element
of tr_T(I1 I2) (cyclically rotate if necessary). Conversely each cyclic
trace in the intersection has degree-one preimages on both sides by
definition of the ideals, so their difference proves surjectivity.
In fact this map of H_1(C) is an isomorphism: all products from I1 I2
are attained modulo commutators by such mixed two-letter words, after
which an element of the kernel is a sum of pure-side cycles. On either
side H_1(C_i)=0, by the surjection below and HH_1(B_i)=0.

The zero-bar projection from the Hochschild complex to C induces a
surjection on degree-one homology. If a degree-one representative h
is a cycle cyclically, its ordinary differential in R0=T is a sum
of commutators; add a Hochschild one-bar of degree-zero entries in T
to cancel that sum. The internal differential on the correction is
zero. The zero-bar projection, being a chain map modulo commutators,
takes the resulting cycle to the prescribed class. This argument uses
no characteristic restrictions or cyclic-homology comparison.
Use the ordinary normalized Hochschild complex over k here, or its
E-relative version after retaining diagonal representatives. If B_i
has finite global dimension, its Hochschild homology is E in degree
zero and zero in higher degrees by the smooth proper connective
motive theorem and base change in [the connective Hochschild note](2026-11-19-130653-low-hochschild-groups-of-connective-sources.md). Thus tr_T(I_i) consists
of all positive path traces. The same theorem rules out smooth
proper K whenever tr(T/I1 I2) contains a positive trace. In particular
every directed cycle of length 1, 2 or 3 rules out properness when K
is smooth, because I1 I2 is contained in the fourth arrow power.
The sum of cyclic rotations identifies a single necklace class in
tr(T); a single representative remains nonzero in every characteristic.

## An explicit smooth negative generator matrix

Use two vertices with 3 arrows a from 1 to 2 and 7 arrows b from
2 to 1. In a word encoding a total order on the ten arrows, order
arrows of either kind by their occurrence. For each order kill exactly
the adjacent composable inversions. The quotient B has as basis the
strictly increasing paths. Its Peirce matrix G is the product in order
of the elementary matrices I+E_ij for the successive arrows i->j.
There is a finite semifree resolution over T: for every strictly
decreasing composable chain of length l>=2 adjoin a generator in
degree l-1. Its differential is the signed sum over cuts into two
nonempty chains (the usual cobar boundary). For a fixed expanded
word, increasing adjacent positions are compulsory cuts and decreasing
positions optional cuts. The chain complex of all partitions of that
word is a tensor product of a contractible two-term complex for
each optional position. Thus the homology is exactly the space of
increasing words in degree zero. This also proves finite global
dimension by smoothness and separability. The free amalgam R of the
two models is smooth: for the free tensor algebra, universal
one-forms are free as a graded bimodule on the generators, with a
finite semifree filtration by homological degree; the diagonal is the
cone of the universal derivation sequence. This remains valid after any
automorphism of T preserving the augmentation and primitive idempotents
is applied to the second differential.

If R were proper, Euler additivity in the augmentation sequence gives
its inverse homology Euler matrix equal to

    G1^(-1) + G2^(-1) - (I - [Q_1]).

Indeed each generator of positive degree contributes once, and the
shared degree-zero arrows are counted once after subtracting the last
matrix. Filtering the augmentation ideal by final generator degree
uses only finite generator count and does not require finite-dimensional
R_0. Take the orders

    abbabbbbba,    babbbbabab.

Multiplying the ten elementary matrices in reverse with negative
off-diagonal entries gives respectively the inverses
[[20,-27],[-17,23]] and [[31,-17],[-51,28]]. Hence the putative
inverse is [[50,-41],[-61,50]], determinant -1. Every possible twist
of the relation presentation by a vertex-preserving automorphism as
above retains this generator determinant. Yet every such K is
nonproper: all 21 elementary length-two necklaces survive in
tr(T/I1 I2), so HH_1(K) has dimension at least 21. This proves a
uniform obstruction even for arbitrary inhomogeneous twists. For
example on the second side take a0↦a0+a1 b5 a2, fixing all other
generators and indexing occurrences from zero. The new ideal contains
b1 a0+b1 a1 b5 a2, whose two terms separately are absent from the
ideal (the longer word survives on the original side and is fixed).
Thus the ordinary length grading of the original presentation is lost.

## Passing the trace obstruction at girth four

On an oriented four-cycle with slot multiplicities (4,1,2,3), use
the following two total orders. Every numeral is its slot index
and arrows in any slot have the same occurrence order on both sides.

    3 1 0 0 2 2 0 3 3 0
    3 3 0 0 0 3 1 0 2 2

All consecutive 0,1 slot pairs are relations on the first side,
and all consecutive 2,3 pairs are relations on the second. Each
positive cyclic path can therefore be rotated into I1 I2. Thus
tr(T/I1 I2)/E=0 exactly, at all lengths. The same elementary
matrix calculation now gives

   [[1,-4,5,0],[0,1,-1,0],[8,-6,1,-2],[-3,9,-6,1]], det=-1.

This candidate passes the trace test but properness still fails:
the strictly positive path-length grading extends to the two models by
using expanded length. Were homology proper, the weighted augmentation
identity would give a polynomial inverse to its Euler matrix, forcing
constant determinant 1, contrary to the matrix above at t=1.
Moreover every path of length 5 uses all four types of consecutive
slot pairs, so vanishes on either side. Nonlinear additions to arrows
must have length >=5 by cyclic support and hence vanish on both sides.
Linear changes within arrow spaces preserve the length grading.
