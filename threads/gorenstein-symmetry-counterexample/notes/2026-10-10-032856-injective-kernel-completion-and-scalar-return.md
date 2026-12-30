# An ordinary full-preimage completion using injective kernel modules

Date: 2026-10-10T03:28:56+09:00
Agent: /root/cotilting_construction
Status: proved/agent; not independently audited or owner-checked.
No new computation or data output is used.

## 1. General positive construction

Let k be perfect, let A have finite global dimension, and let G be an
ordinary finite left A-module with Ext_A^q(G,G)=0 for q>0. Assume
E=End_A(G)^op has finite global dimension. Then B=thick(G) is an
admissible block of Db(A-mod). No generation of the whole ambient
category is assumed.

Use the path algebra C=k(1->2->3). Its modules

    I=P2=(0,1,1), P1=(1,1,1), U=S2=(0,1,0)

satisfy

    RHom(P1,I)=RHom(U,I)=0,
    RHom(P1,U)=RHom(U,P1)=0,
    RHom(I,P1)=RHom(I,U)=k,

and each is exceptional. For a=DI tensor_C^L -, the kernel is
thick(P1,U), a^R(k)=I, and a S_C a^R=k[1]. The kernel equality follows
either from its quotient triangle or the full exceptional collection
of length three; P1,U generate its two-dimensional-rank orthogonal.

Set A'=A tensor C and consider the ordinary module

    G'=(G tensor I) direct_sum (DA tensor P1)
                         direct_sum (DA tensor U).       (1)

This module is selforthogonal. The kernel summands have no positive
self-Ext because DA is injective and P1,U are exceptional and mutually
orthogonal. All derived Hom from a kernel summand to G tensor I vanish
by the displayed C-orthogonality. In the other direction Kunneth gives

    RHom_(A')(G tensor I, DA tensor P1)=DG,
    RHom_(A')(G tensor I, DA tensor U)=DG,

both concentrated in degree zero. This uses injectivity of DA; using
the projective regular module A instead would leave the generally
nonzero higher groups RHom_A(G,A).

Let b=Id_A tensor a:Db(A')->Db(A). The two kernel summands in(1)
generate ker(b), because DA generates Db(A). The remaining summand
maps to G under b. Therefore

    thick(G')=b^(-1)(B).                                 (2)

This preimage is admissible, so its ordinary endomorphism algebra
E'=End_(A')(G')^op has finite global dimension. This is a full ordinary
preimage construction, with the complete added kernel retained.

Its end algebra has three diagonal blocks E,A,A. There are two
off-diagonal copies of DG from the G summand to the kernel summands,
with the natural actions by pre- and postcomposition; the reverse
blocks and the cross blocks between the two kernel copies are zero.
Thus it is an explicit ordinary triangular two-arm gluing, and

    dim(A')=6 dim(A),
    dim(G')=2 dim(G)+4 dim(A),
    dim(E')=dim(E)+2 dim(A)+2 dim(G).                    (3)

The quotient removing the two kernel blocks is the ordinary algebra E
and is homological, by the same quotient/right-adjoint argument as in
the disk-placement theorem. Equivalently, it follows directly from
the stated triangular gluing and its fully faithful quotient restriction.

## 2. Relation to the concrete placement

For A=Gamma225 and G=H1893, formula(1) gives an ordinary4686-dimensional
selforthogonal module over A' of dimension1350. Its end algebra has
dimension16994 and45 simple modules. This end algebra is distinct from
the previous inflated mirror R16994, which has30 simple modules; the
dimension coincidence is not an identification.

The new quotient has nonzero scalar Serre return:

    b S_(A') b^R=S_A[1].                                (4)

However, composing b with the old line quotient a_old retains its
old zero compression:

    (a_old b) S_(A') (a_old b)^R
        =a_old S_A a_old^R[1]=0.

Thus the positive full-preimage construction does not repair the old
line's overall Serre boundary. It can be iterated, including four times
to obtain the entire tensor-cube preimage when the starting generator
is already an ordinary module. It does not automatically put the
original complex T over A25 into an ordinary full-preimage generator
without that starting-module hypothesis.

## 3. Exact effect on the mirror return

Let L_B be the left projection onto B^perp and set Q=L_B S_A.
For the enlarged block B'=b^(-1)(B), its left projection is
b^R L_B b, so its actual mirror return is

    Q'=b^R L_B b S_(A').

Using(4), for every n>=1 there is an adjunction-compatible identity

    (Q')^n=b^R Q^(n-1) L_B b S_(A')[n-1].               (5)

Because b S_(A') is essentially surjective and b^R is fully faithful,
(5) vanishes precisely when Q^(n-1)L_B=0, equivalently Q^n=0.
Therefore this construction preserves the exact tensor-nilpotence
index of the mirror return. In particular applying it to the placed
block, whose mirror has Q^2=0, again gives Q'^2=0. It does not produce
a growing lifetime or a surviving opposite seed in that case.

## 4. A restriction on keeping only projective-injective auxiliaries

The nonzero scalar return requires a real change in the old disk
mechanism. Here is one precise restriction, not a general auxiliary
impossibility theorem.

Let C be connected of finite global dimension with at least two simple
modules. Let I be a simple indecomposable projective and let
a=DI tensor_C^L -. Suppose every other indecomposable projective is
also injective. Then a S_C a^R=0.

Indeed I is not injective, since a simple projective-injective would
be an isolated block. There is consequently exactly one nonprojective
indecomposable injective. If S_C(I) were that nonprojective injective,
the Serre functor would permute the other projective-injective modules.
Their generated subcategory is admissible here: deleting the simple
projective vertex is a triangular corner of finite global dimension.
Explicitly, restriction to that corner sends every C-projective to a
corner-projective or zero, so finite C-projective resolutions of inflated
corner modules restrict to finite projective resolutions. The generated
subcategory would therefore be Serre-stable,
forcing an orthogonal product decomposition of Db(C), contrary to
connectedness. Hence S_C(I) is one of the other projectives.
The functor a kills those projectives, because I is simple and
Hom(P_j,I)=0 for j different from its vertex. This proves the assertion.

The original radical-square-zero line has exactly this form. The
A3 replacement avoids the restriction because its full kernel contains
the nonprojective module S2. Formula(1) gives a controlled way to use
that module once the starting block generator is ordinary.

## Remaining single-interface problem

These results control the whole new A3 kernel and its ordinary module
structure, rather than omitting it. They do not remove the old disk
defects of the full phantom-return complex. A direct cube construction
over A25 must still either place its entire complex block ordinarily,
or build a single ordinary bimodule factorization whose old-disk images
are killed by the desired return. Neither follows merely from the
nonzero scalar return or from the finite intrinsic adjunction tests.

## Canonical implications

Claim49 supplies an ordinary full-preimage completion using injective
kernel modules. The companion exact-test theorem retains both complete
regular-side tests. Applying it after the disk placement does not change
that construction’s two finite regular dimensions.
