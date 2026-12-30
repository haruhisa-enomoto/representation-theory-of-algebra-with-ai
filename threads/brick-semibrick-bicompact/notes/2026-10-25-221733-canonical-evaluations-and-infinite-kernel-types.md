# Canonical evaluations and infinite kernel types

Date: 2026-10-25T22:17:33+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

The [reversible tilting model](2026-10-25-215015-reversible-tilting-kernels-and-the-stabilizer-quotient.md)
has an intrinsic extra condition: its epimorphism from a sum of the
fixed semibrick is a minimal right approximation by that semibrick.
Keeping this condition matters. Even over a brick-finite algebra,
submodules of powers of a single faithful rigid brick can have
infinitely many indecomposable types of unbounded dimension. They can
all lie in a brick-finite torsion-free class and be kernels of
epimorphisms onto sums of one ordinary simple.

The example below is a test of a proposed finite-kernel shortcut, not
a counterexample to finite-size uniqueness. Its algebra already
satisfies U.

## 1. The evaluation condition in the tilting model

Keep the left-module notation of the reversible-model note. Thus
H:T -> Y and E:F -> X are the two tilting equivalences, and
W_i=E(S_i) for the ordinary A-simples S_i in F. For
S_m=direct-sum_i S_i^{m_i}, write W_m=E(S_m).

Suppose there is an exact sequence

    0 -> K -> W_m --p--> M -> 0,       K in Y.          (1)

Since X is quotient-closed, M belongs to X. Applying the tensor and
Tor functors gives the exact sequence

    0 -> S_m -> B -> Q -> 0,
    B=Tor_1^Gamma(V,M) in F,
    Q=V tensor_Gamma K in T.                          (2)

Here Tor_1(V,K)=0, V tensor W_m=V tensor M=0, and the right
Gamma-module V has projective dimension at most one. No additional
exactness assumption is needed.

The submodule S_m is the full socle of B if and only if p is a
right add(W)-approximation, where W=direct-sum_i W_i. Indeed the
equivalence E identifies

    Hom_Gamma(W_i,W_m) -> Hom_Gamma(W_i,M)

with

    Hom_A(S_i,S_m) -> Hom_A(S_i,B).                    (3)

Every ordinary simple constituent of soc B belongs to F. Thus all
maps in (3) are surjective exactly when S_m=soc B. They are already
injective, since Hom_Gamma(W_i,K)=0. In particular, the canonical
presentation has

    m_i=dim_k Hom_Gamma(W_i,M).                        (4)

It is right minimal: an endomorphism h of W_m satisfying ph=p
induces the identity on all Hom(W_i,W_m), and hence h is the identity
because End(W_m) is a product of full matrix algebras. For fixed M,
this presentation, and therefore its kernel, is unique up to
isomorphism. Conversely, (1) together with the approximation condition
recovers exactly the full-socle modules in the reversible model.

Thus the relevant kernels are more restricted than arbitrary members
of Y intersect Sub(W). The following construction shows that the
broader intersection need not have a finite additive generator.

## 2. An existing brick-finite algebra and its fixed brick

For this example switch to finite right modules, over an algebraically
closed field k of arbitrary characteristic. Use the algebra A_0 and
faithful rigid brick B from
[the singular E6 contraction](2026-09-05-125216-faithful-brick-finite-singular-contraction.md).
The inherited proof shows that A_0 is a nineteen-dimensional quotient
of the Dynkin E6 preprojective algebra and is brick-finite. Its
brick-finiteness and the assertions about B are used at their recorded
proved/agent status, without an independent audit.

There are vertices 0,...,5, arrows

    a:0->2, c:0->4, u:1->0, b:2->0,
    v:3->2, d:4->0, w:5->4,

and traversal-order relations

    ab+cd=ba=bc=da=dc=0.

Use bases

    B_0=<x,y,t>,    B_1=<p,q>,    B_2=<e_2,f_2>,
    B_3=<l_3>,      B_4=<e_4,f_4>, B_5=<l_5>.

The nonzero actions are

    xa=e_2, ya=f_2, xc=-e_4, yc=f_4,
    pu=x, qu=y, f_2b=t, f_4d=-t,
    l_3v=-e_2-f_2, l_5w=-f_4.                         (5)

The [earlier representation-infinite family](../../brick-conjectures/notes/2026-10-04-162803-the-singular-e6-contraction-is-representation-infinite.md)
was constructed by /root/brick_nogap_search and integrated with an
unfolded-configuration argument by Codex /root. The construction below
extends that type of family to arbitrary sizes and locates it inside
Sub(B), with all morphisms described explicitly.

## 3. Submodules indexed by one arbitrary matrix

Let C be an n by n matrix over k, with n>=1. Define N(C) as a
submodule of B^n. At every vertex other than 1 take the full space
of B^n. At vertex 1 take the graph of C:

    N(C)_1={(z,Cz):z in k^n} subset (B^n)_1=k^n+k^n.

There are no arrows into vertex 1, and the whole space at its outgoing
target 0 is retained. Hence this is a submodule. Using z as the
coordinate at vertex 1, its u-map is

    z |-> (z,Cz,0) in N(C)_0=k^n+k^n+k^n.             (6)

All other arrow maps are the n-fold versions of (5). In particular

    dim-vector N(C)=(3n,n,2n,n,2n,n),
    B^n/N(C) is isomorphic to S_1^n.                  (7)

For matrices C of size n and D of size m, every map N(C) -> N(D)
is determined uniquely by a pair (P,L), where

    P:k^n -> k^m,     PC=DP,
    L:k^n -> k^m      is arbitrary.                   (8)

Its maps at vertices 1,3,5 are P, its maps at 2,4 are P direct-sum P,
and at vertex 0 it is

    (x,y,t) |-> (Px, Py, L(y-Cx)+Pt).                 (9)

To derive this, the common kernel of a and c forces the t-space to
map into the t-space. The arrows b and d make the induced maps on
the x,y quotient upper triangular and identify the y-diagonal block
with the t-block. The arrow w kills the upper off-diagonal block;
v equates the two diagonal blocks. Only arbitrary maps from the x,y
spaces into the t-space remain. Commutativity with (6) gives PC=DP
and says that these last maps vanish on the graph of C, yielding
precisely L(y-Cx). Conversely (8)--(9) commute with every arrow.

For composable pairs the formula is

    (Q,H) composed with (P,L)=(QP,HP+QL).              (10)

Consequently

    0 -> J_n -> End_A0(N(C)) -> Cent(C) -> 0            (11)

is a split extension of algebras, where J_n is the vector space
Mat_n(k) with zero multiplication. Here Cent(C) is the matrix
centralizer, and the splitting is P |-> (P,0).
Moreover N(C) and N(D) are isomorphic exactly when n=m and C,D are
similar: an isomorphism in (9) forces P invertible, and (8) then
gives similarity; the converse uses (P,0).

Take C to be the single Jordan block J_n(lambda). Its centralizer is
the local algebra k[z]/(z^n). Since the kernel in (11) is nilpotent,
End_A0(N(J_n(lambda))) is local, and N(J_n(lambda)) is indecomposable.
It has dimension 10n and endomorphism dimension n^2+n. Distinct lambda
give nonisomorphic modules. This proves both infinitely many types
in each of these dimensions and unbounded dimensions of indecomposables
in Sub(B). For n=1 all endomorphism rings are the dual numbers.

## 4. The finite torsion-free boundary and the lost approximation

All these modules lie in

    Y_0=B^perp={N:Hom_A0(B,N)=0}.                     (12)

Indeed composing a map B -> N(C) with N(C) -> B^n gives a column
of scalar endomorphisms of B. If its scalar column is z, the image
of q at vertex 1 has coordinates (0,z). Membership in the graph of
C forces z=0. Thus the map is zero. The class Y_0 is torsion-free
and has finitely many bricks because A_0 itself is brick-finite.

Together, (7) and (12) give kernels of

    0 -> N(C) -> B^n -> S_1^n -> 0                    (13)

inside one fixed brick-finite torsion-free class. The framing module
B is a singleton semibrick. When n=1, even the quotient S_1 is a
fixed brick, while the kernels have infinitely many isomorphism types.

However (13) is not a right add(B)-approximation. From (5),

    dim Hom_A0(B,S_1)=2,

whereas the source B^n provides only n dimensions in
Hom_A0(B,B^n). The target Hom_A0(B,S_1^n) has dimension 2n. A
canonical right add(B)-approximation of S_1^n therefore uses B^{2n}.
Its kernel is fixed up to isomorphism, in agreement with Section 1.

Thus the example rules out finiteness of Y intersect Sub(W) from
brick-finiteness of Y and the semibrick property of W alone. It does
not refute a finite-type assertion for the narrower, canonically
approximating kernels of Claim 156, and no such assertion is proved
here. A dimension bound for the selected faithful brick family remains
open.

## Canonical implications

Add the submodule mechanism to Claim 39's existing example and the
minimal-right-approximation characterization to Claim 156. Record in
ACTIVE.md that an unrestricted finite additive list for Y intersect
Sub(W) is unavailable; any narrower list must use the canonical
evaluation condition or further hypotheses. The example and its
morphism formulas are symbolic in every characteristic. No new
computational certificate, data/ artifact, manuscript edit, or
independent audit was produced.
