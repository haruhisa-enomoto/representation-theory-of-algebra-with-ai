# Adjoint approximations and finite Hom matrices

Date: 2026-12-12T07:58:46+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work with finite left modules over a split basic finite-dimensional algebra
A. Let (C,V) be a complete hereditary pair with basic core T and suppose
B=End_A(T)^op is split. Write p=s(A), i=s(B), r=(p+i)/2.

Take [exact functorial special approximations](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)

    0 → G → F → Id → 0,      0 → Id → E → H → 0,

where F,H have values in C and G,E have values in V. Write W for the
left adjoint of F. Both W and F take **all** modules into C.

Let M be any basic finite module containing the indecomposable summands
of A and T, with add M stable under F and W. The ordinary Hom matrix

    D_M = (dim Hom_A(M_a,M_b))_(a,b)

on its indecomposable summands has rational corank at least |p−i|/2.
In particular one nonsingular such matrix suffices for PIC for the pair.
Any finite list has a finite closure under these functors and summands.
The bound does not show that there exists a closure with nonsingular
matrix.

## The two adjunctions

For an exact k-linear functor on finite module categories, its value on
the regular module represents it by tensor product and is projective on
the input side. This follows by finite presentations and flatness. Its
left adjoint is tensor with the dual over the input algebra, by the
finite projective dual basis formula. This gives W and likewise G^L,
the left adjoint of G.

Use U=Hom_A(T,E(−)), viewed also as the tensor functor of the
[bimodule trace formula](2026-12-12-065537-trace-pairing-of-bimodules.md).
In particular U is exact and preserves projectives. We have

    X ∈ C    ⇔    U X is projective over B.

Indeed E X≅T ⊗_B U X and E X belongs to add T when X is in C.
Conversely if E X is in add T then X is in C by kernel closure applied
to E X → H X.

The right adjoint U^R of U is exact by projectivity of U(A) over B.
It takes all B-modules into V, since for X in C and any B-module L,

    Ext¹_A(X,U^R L) ≅ Ext¹_B(U X,L) = 0.

Here U takes a projective resolution to a projective resolution.
Consequently F U^R is exact with values in add T, since both outer
terms of the precover sequence on a member of V belong to V and hence
so does the middle term.

An exact functor mod B → mod A with values in add T is represented by
a sum of exterior products T_j ⊗_k e_b B. Indeed its simple columns
are in add T, and rigidity Ext¹_A(T,T)=0 gives uniqueness of the lift
of these columns over B by the radical-layer argument in the first
linked note. Its left adjoint therefore takes all A-modules into
proj B. Applying this to F U^R shows U W takes all modules into proj B,
proving the assertion about W.

For X in C the short exact sequence

    0 → Hom_A(X,G−) → Hom_A(X,F−) → Hom_A(X,−) → 0

is objectwise exact by orthogonality and splits by representability of
the last functor. The first functor is itself exact since G is exact
with values in V. Hence Q X=G^L X is projective and

    W X ≅ X ⊕ Q X,       F X ≅ X ⊕ G X,       G X ∈ add T.

For F use splitting of the special precover of X. These decompositions
are asserted on objects. They imply finite closure by starting with
A,T and the requested finite list and adjoining the F- and W-images
of the whole starting list once.

## Traces on the closed list

Use the symbols F_M and W_M for the multiplicity matrices on the
split group of add M, with inputs in columns. Write g for the split
action of G on add T and q for that of Q on proj A. The preceding
decompositions and the image condition give

    tr F_M − tr W_M = tr g − tr q.

Indeed a summand of M outside C contributes no diagonal entry to either
matrix. To evaluate the right side, F is exact into C, so the two
endomorphisms it induces on G₀(A) and K₀(C) are the two orders of
composition of F_* and inclusion. Their traces agree. On K₀(C) the
trace is r+tr g by the [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
and rectangular trace cyclicity applied to G:C → add T and inclusion.
On G₀(A) it is p+tr q since F is right adjoint to W and W preserves
projectives. The projective-simple Hom pairing gives the transpose
identity directly. We conclude

    tr F_M − tr W_M = p−r = (p−i)/2.

Adjunction gives D_M F_M = W_M^t D_M. The action of F_M on ker D_M
and of W_M on ker D_M^t accounts for the entire trace difference,
since the induced maps on the two quotients are adjoint under a
nondegenerate pairing. Both kernel actions are idempotent. Indeed
F²≅F⊕GF with GF represented by sums of T_j ⊗_k e_a A by the first
linked note. The correction therefore factors through the coordinates
dim Hom_A(Ae_a,−), which vanish on ker D_M. Taking left adjoints
gives W²≅W⊕(GF)^L, with correction depending only on the coordinates
dim Hom_A(−,T_j), which vanish on ker D_M^t. The two kernel traces
are consequently ranks between zero and the corank of D_M. This
proves the bound.

## Canonical implications

Finite closure and the trace identity give a criterion involving only
nonsingularity of an ordinary finite Hom matrix. Finite global dimension
of the endomorphism algebra is unnecessary for this criterion. The
existence of a qualifying list in general remains open.
