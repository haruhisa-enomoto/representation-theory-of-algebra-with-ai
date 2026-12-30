# The ordinary-algebra realization of socle extensions and its length corner

Date: 2026-11-12T02:10:11+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## Purpose

The full socle-extension matrix problem can be realized inside the module
category of a finite-dimensional triangular algebra. This makes available
ordinary-algebra language without grading away any part of the extension
functor. It does not reduce no-gap to the ordinary no-gap problem for that
auxiliary algebra: projectivity and marked-surjectivity restrict the permitted
modules, and their original lengths are measured by a corner.

The corner restriction is a genuine obstruction, not merely a missing
formal check. For the Kronecker algebra, it sends an indecomposable of
length 2n to n copies of a length-two module, for every n. The zero-weight
vertices discarded by the corner retain the parameter that enforces locality.

The realization below is another exact description of the existing problem,
not a resolution or a reduction to a known terminal class. Its use is to
specify the conditions that a successful auxiliary-algebra argument must keep.

## 1. A full subcategory of a triangular algebra

Work over an algebraically closed field in arbitrary characteristic and use
the setting of [Claim 33](2026-11-11-230925-socle-ideal-subspace-realization.md).
Assume B=A/I is representation-finite. Let G be the direct sum of one
representative of every indecomposable B-module. Set

    Γ=End_B(G),        W=F(G),        V=H(G)⊂W.

The covariant functors F,H make W,V left Γ-modules. For Q∈mod B put
P_Q=Hom_B(G,Q), a projective right Γ-module. The evaluation maps give
natural isomorphisms

    P_Q⊗_Γ W ≅ F(Q),           P_Q⊗_Γ V ≅ H(Q).             (1)

For G itself these are the usual Γ⊗_ΓW≅W and Γ⊗_ΓV≅V. They extend
to all Q by direct sums and summands, since mod B=add G. Also P_Q is
flat, so the second tensor product embeds in the first.

Form the finite-dimensional algebra

    Λ = [ Γ  W ]
        [ 0  k ].

A right Λ-module is a triple (X,T,q), where X is a right Γ-module,
T is a k-space and q:X⊗_ΓW→T is linear. Its morphisms (b,a) satisfy
a q=q′(b⊗1). Let C be the full subcategory of these modules satisfying

    X is projective over Γ,       q(X⊗_ΓV)=T.                (2)

Conditions (2) are preserved by direct sums and direct summands. Thus
indecomposability in C is the same as indecomposability in mod Λ.

The subspace category in Claim 33 is equivalent to C. Send (Q,U) to
(P_Q,F(Q)/U,q), using (1) for the quotient map q. Conversely every
projective X is P_Q for a unique Q up to isomorphism, and (2) makes q
surjective, with an allowed kernel U. A map of subspace objects induces
a unique a because q is onto. This gives full faithfulness as well as
essential surjectivity.

Combining this equivalence with Claim 33 gives a full, essentially
surjective additive functor mod A→C with square-zero kernel. Consequently
it preserves and reflects isomorphism classes and indecomposability.
In particular A representation-infinite implies Λ representation-infinite.
It does not imply that arbitrary indecomposable Λ-modules satisfy (2).

## 2. Original length is measured on a corner

Because B is basic, its regular left module is a direct summand of G.
Let p∈Γ be the corresponding projection, and put ε=diag(p,1)∈Λ.
Then

    P_Q p ≅ Hom_B(B,Q),

whose dimension is l_B(Q). Therefore the A-module corresponding to
(P_Q,T,q) has length

    l_A(M)=l_B(Q)+dim T=dim(P_Qp)+dim T
          =dim((P_Q,T,q)ε).                               (3)

Thus its length is the sum of the coordinates at the vertices selected
by ε, each with coefficient one. The other Γ-vertices have coefficient
zero. This is generally different from ordinary Λ-length.

The corner algebra has the form

    εΛε = [ pΓp  pW ] ≅ [ Bᵒᵖ  F(B) ]
          [  0    k ]   [  0      k  ].

Here F(B)=H(B) is one-dimensional, supported at the projective Bf attached
to the right endpoint of u=euf. Indeed Bf has projective presentation
0→S→Af→Bf→0, and Ext¹_A(Bf,S)≅k; the other B-projectives are also
A-projective and give zero. The radical acts trivially on F(B).

Corner restriction therefore retains the B-module Q and the map induced
by the socle ideal, from its f-top to T. In general it loses the extra
coordinates of F/H≅D Ext¹_B(−,S). Those coordinates need not be irrelevant
to indecomposability. Equation (3) is only a length statement. It asserts
neither fullness nor preservation of indecomposability by corner restriction.
The composite functor from mod A to the corner is additive; exactness is
not asserted.

## 3. Arbitrarily large failure of indecomposability at the corner

Take A to be the Kronecker path algebra, with arrows α,β:x→y, and
I=kα. Then B is the A₂ path algebra with its single arrow β:x→y.
Write P_x for its length-two projective. The additive generator is

    G=S_x⊕P_x⊕S_y,

and p selects P_x⊕S_y=B. The functor values are

    F(S_x)=k², H(S_x)=k;
    F(P_x)=H(P_x)=k;
    F(S_y)=H(S_y)=0.

The two coordinates at S_x record the extensions along α and β; H is
the α-coordinate. Naturality along P_x→S_x maps F(P_x) onto that line.

For n≥1 let M_n have spaces kⁿ at x and y, with α=1 and β=J_n(0).
Its endomorphism ring is k[J_n(0)], hence local, so M_n is indecomposable
of length 2n. Its canonical socle-ideal sequence has

    IM_n=S_y^n,             M_n/IM_n=S_x^n.

The corresponding object of C has X=P_(S_x)^n, T=kⁿ, and extension
matrix q=(1,J_n(0)). All of J_n is retained in mod Λ, whose endomorphism
ring on this object is again k[J_n(0)]. In this case the square-zero
kernel in Claim 33 is zero because Hom_A(S_x,S_y)=0.

The corner εΛε is the path algebra of the fork

    y ← x → z,

where z is the new vertex for T. Corner restriction of this object has
spaces kⁿ at x and z, zero at y, and identity on x→z. It is therefore
the direct sum of n copies of the length-two representation on x→z.
For every n>1 it is decomposable, although its length is still 2n.

On endomorphism rings the restriction is the inclusion

    k[J_n(0)] → M_n(k).

It is injective, but the target contains many new idempotents. Thus even
a zero kernel is no help: the missing property is fullness. The coordinate
of X at the nonprojective B-module S_x has weight zero in (3), but it
cannot be discarded when controlling endomorphisms. In this example the
ordinary Λ-length is 3n, whereas the original A-length is 2n.

## Consequence for the campaign

The ordinary algebra Λ is a legitimate framework for the full matrix
problem. Any proposed use of its AR components, tilting or root vectors
must nevertheless establish both conditions (2) for the chosen modules
and control their length (3). Passing to εΛε to turn (3) into ordinary
length is not an indecomposability-preserving shortcut.

This leaves open whether appropriate auxiliary-algebra operations can
retain (2) and the needed locality. It supplies no universal extraction
or consecutive-length theorem beyond the existing claims. Keep Claim 33
unchanged and record this precise transfer obstruction in the ledger.
The general independent-proof campaign remains active and unresolved.

No numerical computation, new `data/` output, manuscript edit or independent
audit was used. The proof uses Claim 33, the elementary equivalence
add G≅proj End_B(G), tensor evaluation and the displayed Jordan pencil.
