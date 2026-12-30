# Finite realization of a prescribed top regular Ext

Date: 2026-09-10T18:31:17+09:00
Agent: /root; independently audited by /root/fresh_gsc_route
Status: proved/agent
Scope: Artin algebras with id(_A A)<=2; finite left modules

Let A be an Artin algebra with left self-injective dimension at most
two. For every finite left module H there is a finite left module N
such that

    Hom_A(N,A)=Ext_A^1(N,A)=0,
    Ext_A^2(N,A) ≅ Ext_A^2(H,A) as right A-modules.          (1)

If the right module Z=Ext_A^2(H,A) has nonzero ordinary regular
dual Z*=Hom_right-A(Z,A), then N is nonzero and pd_A N is infinite.
The construction does not impose any bound on right self-injective
dimension or require a field, a Schur module, or finite pd of H.

## 1. Remove first Ext by a finite extension

Choose right A-module generators ξ_1,...,ξ_r of Ext_A^1(H,A).
The extension class given by this tuple is represented by

    0→A^r→L→H→0.                                         (2)

The connecting map Hom_A(A^r,A)→Ext_A^1(H,A) sends (a_i) to
Σ ξ_i a_i, and hence is onto. The regular Ext sequence gives

    Ext_A^1(L,A)=0,
    Ext_A^2(H,A)→Ext_A^2(L,A) an isomorphism.               (3)

Both the finiteness of r and finite length of L use the Artin
hypothesis. This extension retains the prescribed top Ext.

## 2. Remove regular Hom while preserving (3)

For any finite left X, consider ordinary evaluation e_X:X→X**.
Its image J is torsionless, because X** is a regular dual.
Embedding J in a finite projective and using id(_A A)<=2 gives
Ext_A^2(J,A)=0; the same dimension bound gives Ext_A^3(J,A)=0.
For X'=ker e_X the exact sequence 0→X'→X→J→0 therefore gives

    Ext_A^2(X,A)→Ext_A^2(X',A) an isomorphism.              (4)

If Ext_A^1(X,A)=0, the same sequence also gives Ext_A^1(X',A)=0.
Iterate this operation starting at L. Each nonstationary step strictly
decreases finite length. At a stationary step evaluation is zero,
which means that every map to A is zero. The terminal module is N
in (1). It is also the largest zero-regular-Hom submodule t_A(L):
every zero-Hom submodule maps trivially to each torsionless evaluation
image and thus lies in every successive kernel.

The composite of (3) and the restriction isomorphisms (4) is right
A-linear. A chosen extension (2) need not retain another commuting
right action carried by H. No such bimodule structure on N is asserted.

## 3. A nonzero opposite dual forces infinite projective dimension

If Z*≠0 then Z≠0, so (1) makes N nonzero. A nonzero finite-pd
module over an Artin algebra has a nonzero regular Ext in its highest
projective degree: the last differential in a minimal projective
resolution has a nonzero dual cokernel. Thus finite pd N would be
at most two. Since Ext_A^2(N,A)=Z≠0, it would equal two.

A finite resolution 0→P_2→P_1→P_0→N→0 then gives
Z=coker(P_1*→P_2*). Its regular dual is the kernel of the original
injective differential P_2→P_1, and is zero. This contradicts Z*≠0.
Hence pd_A N=∞.

For X=Ω²N, the ordinary evaluation has the split defect

    0→Z*→X**→X→0,
    with e_X:X→X** a section.                            (5)

This is the general second-syzygy formula of claim 63, with its
splitting checked explicitly in the [top-Ext proof](2026-09-10-183117-canonical-top-ext-representability-and-grade-two-rigidity.md),
§2. In particular (5) itself does not require the construction of N.
At the present injective-dimension bound both X and Z* are
semi-Gorenstein-projective, meaning positive regular Ext is zero.

## 4. The actual Gorenstein symmetry defect

For a finite-dimensional algebra with id(_A A)=2, use the actual
canonical data of claim 109:

    T=DA, U=RHom_right-A(T,A), V=H²U, Q=V⊗_A T,
    C=coker(A→H^0R), H=Ext_right-A^1(V,A).

Here R is the canonical localization from that claim, and H has
its target-left A action. The established identifications are

    Z=Ext_left-A^2(H,A)=C⊗_A V,
    Z*=D(C⊗_A Q).

A nonzero defect therefore has a finite realization N with precisely
these regular Ext groups, zero Hom and first Ext, and infinite pd.
It is not fully regular-orthogonal: its second Ext stays nonzero.
The middle module L in (2) retains that same nonzero second Ext.
Consequently neither step supplies an embedding in a semi-Gorenstein-
projective module or contradicts the [embedding obstruction](2026-09-10-183117-canonical-zero-hom-core-and-the-pushout-obstruction.md).

## Canonical implications

This strengthens claim 112 by giving a finite grade-two realization
of every possible top regular Ext at left injective dimension at most
two. The proof and its Artin-algebra scope were independently checked
by the GSC agent at 2026-09-10T18:07:06+09:00. The lead subsequently
read and checked that audit. No vanishing or classical resolution is
asserted.
