# No nonzero Euler-zero fixed coefficient in the normalized Kronecker interface

Date: 2026-10-10T01:50:12+09:00
Agent: /root/adjoint_construction; record assembled by /root
Status: `proved/agent`; not independently audited or owner-checked.

Provenance: the minimum-width proof is due to /root/adjoint_construction,
building on the joint root/adjoint development of common-coefficient
powers, recurrence normalization and Fitting cones.

## 1. Statement and exact scope

Let A be the ordinary r-arrow Kronecker algebra over any field, r>=3,
with arrows from vertex0 to vertex1. Write P_0,P_1 for the source
and sink projectives and q for the point module with arrow tuple
(1,0,...,0). Let

    H:D^b(mod A)→D^b(mod A)

be a perfect-bimodule functor. Assume H(q)=0, and put B=H(P_1).
The resolution of q identifies H(P_0) with B^(r-1). Thus H has the
normalized common-coefficient form described below.

**Theorem.** If [B]=0 in K0(A) and H(B) is isomorphic to B, then B=0.

There is no restriction on the number of cohomology degrees, the
number of recurrent cycles, the endomorphism rings or the number of
indecomposable coefficient types. In particular arbitrary nonbrick
and decomposable cohomology modules are allowed. All actual derived
endomorphisms defining the normalized functor are covered.

The theorem excludes the proposed finite system

    B!=0,       [B]=0,       H(q)=0,       H(P_1)=B,       H(B)=B.

It does not exclude a general zero-K0 functor with a fixed object.
It also does not exclude a fixed object of a normalized H when that
object is unrelated to the common projective-image coefficient B.
Neither an eventual counit nor a GSC statement follows from this
obstruction. Nonhereditary sources and functors without this common
coefficient normalization remain outside its scope.

## 2. Actual matrix cones, including all powers

The point-module resolution is

    0→P_1^(r-1) --(a_2,...,a_r)→ P_0→q→0.

Since H(q)=0, use its image to identify H(P_0)=B^(r-1). The images
of a_2,...,a_r are then the component inclusions, while the image of
a_1 is a column of actual endomorphisms u_1,...,u_(r-1) of B.
For an ordinary module M with dimension vector(a,b) and arrow matrices
M_j, its standard hereditary projective presentation gives

    H(M)=Cone(Phi_M:B^a→B^b),
    Phi_M=1 tensor M_1 - sum_(j=2)^r u_(j-1) tensor M_j.       (1)

Indeed, applying H to

    0→P_1^(ra)→P_0^a direct_sum P_1^b→M→0

produces (r-1)a invertible identity blocks; cancelling them leaves
the map in (1). These are actual cone isomorphisms. No off-diagonal
Ext component of any u_i is discarded.

Assume temporarily that B!=0 and H(B)=B. Every positive power H^p
has the same coefficient B, since H^p(P_1)=H^(p-1)(B)=B; it still
kills q. Therefore every H^p satisfies its own actual version of (1)
with the SAME two objects B^a,B^b. Its endomorphisms may differ.

Moreover H_*=0: the classes of H(P_0) and H(P_1) are multiples of
[B]=0, and the projective classes generate K0(A).

## 3. Normalize the finite recurrence graph

Because A is hereditary and Hom-finite, its bounded derived category
is Krull–Schmidt and every indecomposable is a shift of an ordinary
indecomposable module. Write

    B=direct_sum_i X_i^(m_i),       X_i=C_i[-d_i],       m_i>0,

with pairwise nonisomorphic X_i. The equation H(B)=B means that every
indecomposable summand of H(X_i) belongs to this same finite list.
Let M_(j,i) be its multiplicity. Then the positive integer vector m
satisfies m=M m.

Here is the elementary cycle argument. Along any directed cycle,

    m_j >= M_(j,i) m_i.

Multiplying around the cycle forces all its edge weights to be1;
the inequalities then force all its vertex multiplicities to agree.
Equality leaves no positive contribution from any other incoming
edge at a cyclic vertex. Thus recurrent components are permutation
cycles with no outside incoming edge. The remaining graph is acyclic,
and its vertices are killed by some uniform power of H. There must
be at least one recurrent component, because a nilpotent matrix has
no nonzero fixed vector.

Choose p large enough to kill every transient vertex, and divisible
by every recurrent cycle length. Put F=H^p. Then F(B)=B and its
coefficient in (1) remains B. For each recurrent shifted type X_i,

    F(X_i)=X_i direct_sum T_i,

where T_i is a sum of transient shifted types and F(T_i)=0. In
particular

    F²(X_i)=F(X_i)!=0.                                      (2)

Since F commutes with suspension, (2) holds equally for the ordinary
module C_i. Every transient ordinary module is killed by F.
No coherent natural isomorphism F²→F is asserted or needed; these
are object isomorphisms on the displayed finite list.

## 4. All coefficient modules are balanced

If C_i is transient, F(C_i)=0. Write its dimension vector as(a_i,b_i).
Formula (1) for F identifies B^(a_i) with B^(b_i). Since B!=0 has
finite total cohomology dimension, a_i=b_i.

If C_i is recurrent, F(C_i) is C_i plus shifts of transient modules.
Since F_*=0, its K0 class is zero. The transient classes are already
balanced, and therefore C_i is balanced as well.

Thus every C_i has dimension vector(d_i',d_i'). In particular, for
each recurrent C_i its actual normalized image is an ENDOMORPHISM
cone

    F(C_i)=Cone(phi_i:B^(d_i')→B^(d_i')).                    (3)

This square-map conclusion is where the zero-K0 hypothesis matters.

## 5. Fitting decomposition in the actual derived endomorphism ring

For any finite power X=B^d, the algebra End(X) is finite dimensional.
Given an endomorphism phi of X, factor its minimal polynomial as
t^e g(t), with g(0)!=0. The Chinese remainder idempotents, evaluated
at phi, split X into phi-stable summands

    X=N direct_sum I,

such that phi_N is nilpotent and phi_I is invertible. If one factor
is absent, the corresponding summand is zero. Idempotents split in
this Krull–Schmidt derived category. The summand N belongs to add(B):
it is a direct sum of the X_j, with multiplicities.

Consequently

    Cone(phi)=Cone(phi_N).

Apply the exact functor F. It preserves the direct-sum decomposition,
the invertible summand and nilpotence, so

    F(Cone(phi))=Cone(F(phi_N):F(N)→F(N)).                    (4)

This argument uses the actual finite-dimensional End(B^d), including
its Ext entries. It does not replace phi by its diagonal action on
cohomology and does not assume that the coefficient splits as a
bimodule functor.

For a nonzero bounded complex Y with lowest cohomology degree a and
highest b, a nilpotent endomorphism has cone with exact lowest degree
a-1 and exact highest degree b. At degree a the induced map has
nonzero kernel; at degree b it has nonzero cokernel. Hence, defining

    width(Y)=b-a,

we have

    width(Cone(nilpotent endomorphism of Y))=width(Y)+1.      (5)

## 6. The minimum-width contradiction

Among the finitely many recurrent ordinary modules C_i, choose one
for which the nonzero object F(C_i) has minimum width w. Formula (3)
expresses this object as Cone(phi_i) for an endomorphism of B^d.
Take its Fitting nilpotent summand N as in Section5.

By (2) and (4),

    F(C_i)=F²(C_i)=Cone(F(phi_i,N):F(N)→F(N)).                (6)

In particular F(N)!=0. As N belongs to add(B), it is a direct sum
of shifted coefficient modules X_j. F kills its transient summands.
Every surviving summand of F(N) has the form

    F(X_j)=F(C_j)[-d_j]

for recurrent j. Each has width at least w. Shifting preserves width,
and the cohomology of a direct sum does not cancel. It follows that

    width(F(N)) >= w.

The endomorphism in (6) is nilpotent. Therefore (5) gives

    width(F(C_i)) = width(F(N))+1 >= w+1,

contradicting the choice width(F(C_i))=w. The assumption B!=0 is
impossible, proving the theorem.

## 7. Shifted periodic coefficients and the remaining boundary

The same theorem rules out a nonzero periodic coefficient even up to
suspension. Suppose H^p(B)=B[t] for some p>=1 and integer t, while
[B]=0 and H(q)=0. Define

    G=H^p[-t],       C=G(P_1)=H^(p-1)(B)[-t].

Then C!=0, [C]=0, G(q)=0 and

    G(C)=H^(p-1)(H^p(B))[-2t]=C.

The theorem applied to G gives a contradiction. Thus no nonzero
common coefficient has a finite period up to shift under this
normalized zero-K0 functor.

This closes the finite normalized FIXED-COEFFICIENT interface, not
the entire zero-K0 wild-functor problem. Possible fixed objects not
equal to the common coefficient are not covered. Nor does it address
functors with genuinely different projective-image objects, a
nonhereditary source, the70-dimensional two-vertex dg coefficient, or
the campaign's other ordinary enlargement and phantom-return routes.

The earlier two-cohomology-degree proof is developmental evidence and
an immediate special case; no separate weaker milestone is needed.
No computation, canonical edit, or `data/` file was produced. There
is no remaining job or matrix search in this closed interface.

## Canonical implications

Claim38 closes the normalized Euler-zero fixed-coefficient interface for
arbitrary width and recurrent types. The weaker two- and three-level
restrictions are no longer the current boundary. General zero-K0 functors
and nonhereditary sources remain open. No GSC refutation follows.
