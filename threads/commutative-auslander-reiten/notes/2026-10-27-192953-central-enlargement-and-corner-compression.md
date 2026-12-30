# Central enlargement followed by corner compression

Date: 2026-10-27T19:29:53+09:00
Agent: /root/dg_realization; promoted by /root.
Status: `proved/agent`, not independently audited or owner-checked.

Let Lambda and S=Lambda direct_sum D Lambda be the recorded rational
triangular and symmetric starting corners. This note proves that no
nonzero commutative corner can be obtained by the following operation:

    R0 in {Lambda,S}
      -> R0 tensor_C B
      -> M_n(R0 tensor_C B)
      -> p M_n(R0 tensor_C B) p,                       (1)

where C is any unital k-subalgebra of Z(R0), B is a nonzero finite
commutative C-algebra, and p is a nonzero idempotent. Here k=Q and
n>=1. This is an enlargement followed by compression, not an
epimorphic replacement of the original corner. The conclusion is
that its resulting corner is still noncommutative; no preservation
claim about the derived quotient defect is needed to exclude (1).

An additional quotient of the compressed corner is outside this
assertion. The [primitive quotient construction](2026-10-27-194223-primitive-quotient-polarization-and-derived-correction.md) gives one such calculation and its separate ring-level exclusion.

## 1. The connecting bimodule contains a free bimodule summand

Use the indexed rational source
[indexed rational witness](../../auslander-reiten-counterexample/notes/2026-10-09-085342-indexed-tachikawa-quivers-over-q.md).
Its accepted construction has

    E=T tensor_k T, H=E tensor_k E^op,
    Q_Y=H tensor_k Y,
    F=ker(U_2 direct_sum U_4 direct_sum Q_Y -> Y),

where Y is nonzero and projective on each E-side. The map Q_Y->Y is
the ordinary action surjection. In addition to the two separate-side
regular summands used earlier, F contains a copy of the free
H-module H as an actual bimodule direct summand.

To prove this, put y=dim_k Y. The module Y is not semisimple as an
H-module. Indeed it is nonzero projective as a left E-module, and E
has no simple projective summand: the two primitive projectives of
T both have nonzero radicals, as is visible in the source path basis,
and the four primitive projectives of E are their tensor products.
Thus rad(E)Y is nonzero, hence rad(H)Y is nonzero.

Choose lifts of a k-basis of Y/rad(H)Y and extend them to a k-basis
of Y. The first t=dim_k(Y/rad(H)Y)<y vectors generate Y over H.
In the resulting free presentation H^y->Y, subtract H-linear
combinations of the first t columns from the remaining columns.
This invertible triangular change of free generators makes all
remaining columns zero. Consequently ker(Q_Y->Y) contains the free
summand H^(y-t), which is nonzero. The same summand is a direct
summand of F: its coordinate is disjoint from the other summands
in the defining surjection.

This is a consequence of the recorded construction, not a numerical
rank calculation on the large bimodule.

## 2. The centers are particularly small

For the triangular algebra Lambda=[[E,0],[F,E]], a central element
has the form diag(a,b), with a,b in Z(E) and

    bf=fa for every f in F.

On the free H summand of F, evaluation at 1 tensor 1 gives

    b tensor 1=1 tensor a.

The only such pairs are a=b=c*1 for c in k, as follows by applying
linear functionals equal to one on 1 to the two tensor factors.
Therefore

    Z(Lambda)=k.                                      (2)

For any finite algebra Lambda, the center of its ordinary trivial
extension is

    Z(Lambda direct_sum D Lambda)
       =Z(Lambda) direct_sum D(Lambda/[Lambda,Lambda]_lin),

where the second denominator is the linear commutator subspace, not
the two-sided commutator ideal. This follows directly by commuting
(a,phi) with (b,psi); central a acts equally on both sides of every
dual functional, and phi must vanish on all commutators. The dual
ideal has square zero. Hence in the present case

    Z(S)=k direct_sum V, V^2=0.                       (3)

In particular every unital k-subalgebra C of either center is local
with residue field k and radical square zero. Restricting the
witness to such a central subalgebra cannot yield an ARC
counterexample, by the recorded short-ring theorem. This assertion
does not require or claim that restriction preserves either Ext
vanishing.

## 3. Every primitive corner of Lambda is noncommutative

Let e,f denote the two primitive vertices of T. The corner eTe
contains x,y,z from the source C-subalgebra, with

    xy=2z, yx=z,

so it is noncommutative. In fTf the source basis contains n and its
dual n*. Formula (4) of the indexed source gives

    n n*=f*, n* n=-f*.

Their commutator is 2f*, nonzero over Q. Thus fTf is also
noncommutative. These assertions persist over every field extension
of Q.

Each primitive corner of Lambda is one of

    (rTr) tensor_k (sTs), r,s in {e,f},                (4)

and therefore contains a noncommutative tensor factor. In
particular every nonzero corner of every matrix algebra M_n(Lambda)
is noncommutative. One way to see the last assertion is to decompose
the corresponding nonzero projective module into indecomposable
projectives: its endomorphism algebra contains a corner isomorphic
to one of (4), up to the harmless opposite convention.

## 4. Central scalar extension cannot remove those corners

First take R0=S and a local factor B_i of B, with residue field
K_i. By (3), rad(C) lies in D Lambda and maps into rad(B_i).
There is a surjection

    S tensor_C B_i -> Lambda tensor_k K_i.             (5)

Its kernel is generated by the image of D Lambda and the central
ideal rad(B_i). The former has square zero, and the latter is
nilpotent. Their sum is nilpotent, since the latter is central.

Now take a nonzero idempotent in a matrix algebra over the left
side of (5). Its image is a nonzero idempotent: a nilpotent ideal
contains no nonzero idempotent. Compression gives a surjection
from its corner onto the corresponding nonzero matrix corner of
Lambda tensor K_i. Section 3 says that target is noncommutative,
so the source corner cannot be commutative.

If B has several local factors, the algebra in (1) decomposes
accordingly, and every nonzero idempotent has a nonzero component
to which the argument applies. For R0=Lambda, equation (2) gives
C=k, and reduction of B_i modulo its radical gives the same
argument with kernel Lambda tensor rad(B_i).

This proves the assertion for all operations (1). It also shows
exactly which additional step would be needed: an operation must
change or quotient the primitive corner algebras themselves, rather
than enlarge their central scalar algebra and select projective
summands.

## Scope and evidence

The source Y and F properties, T multiplication table, and primitive
vertices are used at their recorded constructing status, without
independent audit. The short-ring input is the already checked
Huneke--Sega--Vraciu Theorem 4.1(1), as recorded in canonical note
[the short-ring source record](2026-10-27-151332-all-module-arc-over-graded-short-coefficients.md).

This obstruction concerns the starting corners Lambda and S, not
every algebra occurring later in an endomorphism construction. It
does not exclude noncentral algebra extensions, new dg corner
objects, or a subsequent nonhomological quotient of a compressed
corner. No native computation, large matrix reconstruction, or data output
was used.

## Canonical implications

Central scalar extension, matrix enlargement and idempotent compression
cannot produce a nonzero commutative corner from either of these
recorded starting corners. Their center restriction is also excluded by
the short-ring ARC theorem. Noncentral extensions, dg replacements and
subsequent quotients remain outside this obstruction.
