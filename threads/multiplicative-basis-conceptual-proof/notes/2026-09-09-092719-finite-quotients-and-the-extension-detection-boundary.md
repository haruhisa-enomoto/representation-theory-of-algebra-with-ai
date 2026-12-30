Date: 2026-09-09T09:27:19+09:00
Agent: Codex

# A finite-quotient extension reduction

Status: proved/agent; independently audited after the scope clarifications below. Let A be a basic finite-dimensional distributive minimal
representation-infinite algebra over an algebraically closed field k. Work
with finite-dimensional right modules, in every characteristic. Fix a complete
system 1=e_1+...+e_n of pairwise orthogonal primitive idempotents. Minimal means every proper
quotient by a nonzero ideal is representation-finite.

## Finite ideal lattice

For e,f from this fixed system, put C=eAf, with its natural eAe-fAf bimodule
structure. The corner map from two-sided ideals of A to subbimodules of C,
I -> eIf, preserves sums and intersections and is surjective. Indeed, for a
subbimodule L of C, the ideal ALA has e(ALA)f=(eAe)L(fAf)=L. Consequently the
subbimodule lattice of C is distributive.

The algebra Lambda=eAe tensor (fAf)^op is local with residue k: the sum of
the two endpoint radicals is nilpotent and its quotient is k. Any finite
Lambda-module with a distributive submodule lattice is uniserial. To see
this, suppose submodules N1,N2 are incomparable. In (N1+N2)/(N1 intersect N2)
their two nonzero images form a direct sum. Each contains the unique simple
Lambda-module, so this quotient contains a submodule isomorphic to k^2.
The three distinct lines k(1,0), k(0,1), k(1,1) violate distributivity, a
contradiction. Thus all submodules are comparable. They have distinct
lengths, so C has only dim_k C+1 subbimodules.

Every ideal decomposes as the direct sum of its primitive corner components.
There are consequently finitely many ideals, at most

product_(1<=i,j<=n) (dim_k e_i A e_j+1).

The set of nonfaithful indecomposable A-modules, up to isomorphism, is finite:
each is annihilated by one of the finitely many nonzero ideals, and each
corresponding proper quotient is representation-finite.

## A single finite quotient controlling all objects by extensions

A is connected: otherwise its proper product factors are all representation-
finite, contradicting representation infinity of A. It has a nonzero radical
J. Choose m maximal with J^m nonzero; m>=1 and J^(m+1)=0. Any nonzero primitive
corner of J^m contains a line I=ku with u=euf. Since J kills J^m on both sides,
this line is a two-sided ideal. In particular JI=IJ=0 and I^2=0. Put B=A/I;
this is representation-finite.

For any finite-dimensional right A-module M, MI is a semisimple module supported at f, hence
MI is a direct sum of copies of S_f. The quotient M/MI is annihilated by I.
Thus every M has the canonical sequence

0 -> MI -> M -> M/MI -> 0.

After choosing MI isomorphic to S_f^r and writing N=M/MI, this has the form
0 -> S_f^r -> M -> N -> 0, where N is a B-module. If W_1,...,W_s represent the finitely many indecomposable
B-modules, then N is a finite direct sum of these W_j. Consequently every finite-dimensional
A-module is obtained among A-module extensions, in Ext_A^1(N,S_f^r), of finite direct sums from this fixed
finite list by copies of S_f. For a faithful M, r is positive.

This assertion is only surjectivity on objects from a finite-endpoint
extension problem. It does not say all such extensions have the displayed
submodule equal to MI, that arbitrary A-maps preserve an arbitrarily chosen
extension submodule, or that equivalence of extensions is isomorphism of
middle terms. For the canonical submodule MI, preservation is functorial.

The unresolved detection step asks for indecomposable U,V, potentially
assembled from this finite list and its extensions, with Hom(U,V)=0 and a
two-dimensional quotient of Ext^1(V,U) by the endpoint radicals. Infinity of
the whole extension problem does not by itself isolate two classes for a
single pair. No such inference is made here.

The proof above uses finite-dimensional local algebra, elementary ideal
lattices, and minimality only. It imports no representation-type
classification, no-gap theorem, BT theorem, normalization, or covering result.

The [independent audit](2026-09-09-092719-independent-audit-of-the-finite-quotient-reduction.md) required the explicit finite-dimensional scope and fixed primitive system supplied above. It also verifies the canonical-filtration caveat.
