# Removing projective summands from the detecting module

Date: 2026-12-20T12:46:41+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a finite field k. Fix a
complete hereditary pair (C,V) in finite left modules, with basic
core T. Write

    h = (|T|−s(A))/2,         u_c(Y) = Σ_X c_X dim_k Hom_A(X,Y).

Say that the relations persist on a summand-closed class D inside C
if for any finite list of tests and any finite set of indecomposables
to avoid, every sufficiently large finite list B of allowed
indecomposables of D under inclusion admits a space of rational rows c
of dimension at least h satisfying

    Σ_{X∈B} c_X [X] = 0 in ℚ ⊗ K₀(C),
    u_c(Y) = 0 on B and on the prescribed tests.

**Theorem.** Suppose h>0. Take any finite H in C with T in add H.
The relations persist on the class of X in C satisfying

    every nonzero element of Ext¹_A(H,X) stays nonzero
    under pushout along some map X→H.                            (1)

Equivalently these X are the kernels of epimorphic right add H-
approximations of objects in C. No projective summands of H are
required beyond any that are in the core.

In particular, for any M in C take H=T⊕M. Then every nonzero
element of Ext¹_A(T⊕M,X) must be detected by a map X→M on this
class, since Ext¹_A(T⊕M,T)=0. For rigid M this forces
Ext¹_A(M,X)=0 while still testing the extensions from T.

For the equivalence, a kernel as stated has the detection property
by the long exact sequence. Conversely, take a left add H-approximation
X→H₀ including a relative injective embedding into add T as a component.
It is monic with cokernel in C by extension closure. The detection
property gives injectivity of Ext¹(H,X)→Ext¹(H,H₀), making the
epimorphism onto the cokernel a right approximation.

## A restriction on simple quotients

First suppose U in C contains both A and T up to additive closure.
Write Ω_U Y for the kernel of a minimal right add U-approximation of
any module Y, and D_U for the kernels allowing redundant summands and
taking Y in C. By
[claim 81](2026-12-16-101142-persistent-hom-relations-on-relative-syzygies.md)
the relations persist on D_U.

Let S range over the simples for which

* Hom(T,S)=0,
* every map U→S factors through a projective.

We claim that the relations persist on the part of D_U having no
such simple quotient.

Write b(Y) for the minimum number of copies of U whose sum admits a
right add U-approximation to Y. For each n only finitely many Y up to
isomorphism satisfy b(Y)≤n since they are quotients of Uⁿ and k is finite.
Let C(Y)→Y be a special precover with kernel V_Y. Use the list of
summands of Ω_U C(Y) for b(Y)≤n together with U. These lists exhaust
D_U up to summands, using identity precovers on C. Thus for n large
they accommodate the starting list for persistence, including arbitrary
extra tests. We impose u_c(U)=0 and exclude the summands of U from the
support.

For clarity, include any excluded vertices as tests with zero coefficients
when needed. This is legitimate by the finite coefficient tests of
[claim 79](2026-12-16-065356-extensions-and-support-of-hom-relations.md).
One can also use persistence with the exclusions from the start and
add the excluded vertices back with coefficient zero.

For each Y there is a sequence

    0 → Ω_U V_Y → D(Y) → Ω_U Y → 0,                              (2)

where D(Y) is Ω_U C(Y) up to summands in add U. Indeed lift the
approximation of Y to C(Y), possible by orthogonality, and add the
approximation of V_Y. This is a right approximation of C(Y), and
taking kernels gives (2). We have Ω_U V_Y in V, since a core
epimorphism to V_Y with kernel in V is a right add U-approximation.
Thus u_c(Ω_U Y)=0 for b(Y)≤n by (2) and the class equation, which
forces vanishing on V.

For any epimorphism a:Ω_U Y→S to one of the indicated simples we also
have u_c(ker a)=0. In fact, writing U_Y→Y for the minimal approximation,
form Y′=U_Y/ker a. Then U_Y→Y′ is still a right add U-approximation.
For a map U→Y′ lift its projection to Y first. The difference maps to
S and lifts through a by the second hypothesis on S. Consequently
b(Y′)≤b(Y), and ker a is Ω_U Y′ up to summands in add U. This proves
the extra vanishing.

Now allow an arbitrary finite enlargement by the desired objects.
Suppose a row has a support member admitting a quotient S as above.
On the support choose a nonzero map X→S killed on precomposition
by every radical map into X from that support. Such a map exists by
nilpotence of the radical of the endomorphism ring of the sum of the
support. Since X is neither an added vertex nor in add U, extend this
map by zero to D(Y) containing X for some b(Y)≤n. It descends along
(2) to an epimorphism a:Ω_U Y→S, since V consists of T-generated
modules. The kernel of the map from D(Y) is therefore an extension
of ker a by Ω_U V_Y, so u_c vanishes on it. Yet the difference of
u_c on D(Y) and on that kernel equals

    c_X dim_k(End(X)/rad),

by the radical condition. This is impossible. Discarding the vertices
with forbidden simple quotients proves the claimed persistence, since
the argument works for every indicated enlargement.

## A single source

For the original H take the triangular algebra

    Γ = ( A  A )
        ( 0  k ).

A module has an old part M, a vector space W at the new source s,
and a linear map β:W→M, using the underlying k-space on the right.
Let R(M)=(M,M,id). This is an exact fully faithful right adjoint to
restriction to the old part. Let I be the simple at s and P the
projective at s, with old part A and marker sending 1 to 1.

The class C′ of modules with old part in C is contravariantly finite
resolving, with core generated by T′=R(T)⊕I. This is the Ext case of
[corner transport](2026-10-21-070234-tor-relative-corner-transport-and-defect-preserving-enlargement.md). One can also pull back R of a special
precover along the unit map to get a special C′-precover. Relative
injective embeddings are obtained from the old ones by adjunction and
adding copies of I to separate the kernel of the marker. Thus the
excess parameter is still h.

Apply the preceding restriction to

    U = Γ ⊕ R(H) ⊕ I.

All old simples satisfy its two hypotheses, since R(H) and I are
generated at s. Consequently support modules can be required to be
generated at s. Equivalently their marker images generate the old part
over A. Exclude the projectives and I. An indecomposable X remaining
in this class has Hom_Γ(X,Γ)=0. Maps to old projectives vanish by
generation. A nonzero map to P would be onto at s, hence a split
epimorphism.

Since X belongs to D_U, extensions in Ext¹_Γ(I,X) are detected by
maps X→U. But all such maps have zero component to Γ, and
Ext¹_Γ(I,R(H)⊕I)=0 by the adjunction and injectivity of I. Hence
Ext¹_Γ(I,X)=0. The sequence with middle P, quotient I and kernel
the old regular module identifies this group with coker β_X.
Thus β_X is surjective. Its kernel splits off as copies of I, so
X=R(M) up to isomorphism.

For such X the detection of Ext¹_Γ(R(H),X) by U is precisely (1).
In fact only maps to R(H) can detect these extensions and

    Ext¹_Γ(R(H),R(M)) ≅ Ext¹_A(H,M)

naturally by exact adjunction. Conversely, any M satisfying (1)
gives R(M) in D_U by applying R to the epimorphic approximation
in the first paragraph. It is generated at s. Hence every enlargement
by the required old objects is permitted upstairs.

Restriction gives the class equation on C and full faithfulness
gives the Hom equations, using R also for each prescribed old test.
Finite exclusions transfer in the same way. If any excluded upstairs
objects have allowed old partners, one can initially avoid those
partners and add them back with coefficients zero, having included
them as tests. This proves the theorem.

## Canonical implications

For positive excess over a finite field one may use the core as the
fixed part of a test for detecting extensions by pushout. For instance,
with G the sum of the special precovers of the simples one may require
that all nonzero classes of Ext¹(G,X) be detected by maps to G alone.
The resulting detection does not imply their vanishing when G has
self-extensions.
