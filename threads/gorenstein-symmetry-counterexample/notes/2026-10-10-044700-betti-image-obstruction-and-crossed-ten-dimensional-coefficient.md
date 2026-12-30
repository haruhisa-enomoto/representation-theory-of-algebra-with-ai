# A Betti-image boundary and a strict crossed coefficient containing Z

Date: 2026-10-10T04:47:00+09:00
Agent: /root/regular_ext_construction.
Status: proved/agent for the obstruction and finite coefficient;
the periodicity equation in section 5 is open.
Not independently audited or owner-checked. No computations or data files.

The owner-directed task is to construct a periodic ingredient for a
larger coupled return. No intrinsic GSC attack on the mixed two-object
base is made: its actual adjunction tests are already symmetric.

## 1. The fixed action has a graded Betti-image constraint

Use the [ordinary10 model](2026-10-10-033641-ordinary10-local40-and-mixed-degree-coefficient.md), [strict L4 action](2026-10-10-041631-dense-zero-class-return-and-noncommutative-coefficient-detection.md), and [four-cell object](2026-10-10-035351-four-cell-zero-class-object-and-local10-coefficient.md).
Keep the ordinary algebra A10, with projectives U,V and arrows

    a1,a2:U→V,   b1,b2:V→U,   ai bj=0,
    xji=bj ai.

The generator G has U⊕V in degrees -1 and 0, differential

    f=[[x22,b1],[a1,0]].

The finite formal algebra L=k⟨c,η⟩/(c^2,η^2,cη), |c|=0, |η|=1,
acts on G by c=(b1,0) on its source/target terms and by the degree-one
identity η from source to target. It defines

    b:Perf(L)→Perf(A10),   P↦P⊗L^L G.

Let R=A10/rad(A10), with its two vertex labels retained. Reducing the
actual projective complex G modulo the ordinary radical gives zero
differential and zero c action; η is the identity from degree -1
to degree0 at BOTH vertices. Thus the earlier detector formula has
the stronger vertexwise form

    (G⊗A10 R)_U = Eη[1],
    (G⊗A10 R)_V = Eη[1],
    Eη=L/(c,ηc).                                            (1.1)

For every perfect P, derived associativity therefore identifies BOTH
vertex components of b(P)⊗A10^L R with (P⊗L^L Eη)[1]. In particular
the two graded Betti polynomials of b(P) are identical.

Here Betti polynomial means the graded multiplicity of a vertex
projective in the ordinary minimal bounded projective model. Equivalently
it is the cohomology-dimension polynomial of the corresponding vertex
component after derived reduction to R. This latter definition needs
no choice of a minimal model. Shifting preserves equality of the two
polynomials.

## 2. The four-cell Z fails that constraint

Use the full exceptional pair

    E=Cone(V^2 --(b1,b2)--> U),  F=V.

The degree-one arrows βi:E→F[1] are the two projections of the
degree -1 term V^2. The degree-zero arrow α1:E→F is induced by a1.
Let

    Yi=Tw(E⊕F,d=βi),
    Z=Cone(α1:Y1→Y2),                                      (2.1)

where α1 in (2.1) is the off-diagonal E→F map. This is the previously
constructed four-cell indecomposable zero-class object, rather than
the original generator G.

The actual ordinary models are small. In Yi, the βi identity cancels
the ith V in degree -1 with the additional F in degree0. Therefore

    Y1=(V --b2--> U),   Y2=(V --b1--> U),

in degrees -1,0. Projection from the canceled F in Y2 to the remaining
U is -b2. Thus the map in (2.1) becomes -b2 a1=-x21 on the degree0
U term and zero on the degree -1 V term. After a harmless sign change
on the source-U coordinate, Z has the exact minimal model

    Z^-2=V,
    Z^-1=U⊕V,
    Z^0=U,
    d^-2=(b2,0)^t,
    d^-1=(x21,b1).                                         (2.2)

The product is zero since x21 b2=b2 a1 b2=0. Every differential
entry is in the ordinary radical, so this is a minimal projective
complex. Its vertex Betti polynomials are

    β_U(Z;t)=t^(-1)+1,
    β_V(Z;t)=t^(-2)+t^(-1).                                (2.3)

They are unequal. By (1.1), NO shift of Z belongs to the essential
image of the fixed b, for any perfect input P.

Consequently no functor A=ba can have A^p Z≅Z[t] for p≥1,
REGARDLESS of the perfect coefficients a(E),a(F) or their arrow maps:
the left side lies in the image of b. This excludes the designated
witness under the fixed action before any enumeration of two changed
coefficients. It is not a statement excluding every periodic object
for every possible a.

## 3. Actual cross maps change the action

A strict finite replacement can include both G and Z, retaining their
actual interaction. Regard (2.2) and G as fixed ordinary projective
complexes. Define a degree-zero chain map u:G→Z by

    u^-1=diag(1_U,0_V):U⊕V→U⊕V,
    u^0=(0,b2):U⊕V→U.

Its chain equation is exact:

    d_Z u^-1=(x21,0)=u^0 f.

Define a closed degree-one map v:Z→G by its only nonzero component

    v^-1:U⊕V→U⊕V,   v^-1=diag(0_U,1_V),

landing in G^0. It kills d_Z^-2=(b2,0)^t, so d_G v+v d_Z=0.
Both maps are nonzero in the homotopy category: their indicated
identity components cannot occur in a boundary between minimal
ordinary projective complexes, whose differentials have radical entries.

Their products satisfy

    v u=0,
    u v≠0.

The latter is the degree-one map from the V summand of Z^-1 to Z^0=U
given by b2. It is also nonzero in cohomology: the V→U component of
a degree-one boundary in End(Z) is a scalar multiple of b1. Terms
involving x21 or an ordinary radical loop contribute zero there.

## 4. A formal ten-dimensional strict subalgebra

Inside End_dg(G⊕Z), take the dg subalgebra K generated by the two
closed object identities e_g,e_z, the old c,η on G, and u,v. All
generators are closed. Its complete basis is

    e_g,e_z,c,u,uc                     in degree0,
    η,ηc,uη,v,uv                     in degree1.              (4.1)

The products use functional order. An explicit quiver presentation has

    c:g→g of degree0,   η:g→g of degree1,
    u:g→z of degree0,   v:z→g of degree1,

with relations

    c^2=η^2=cη=0,
    vu=cv=ηv=0,
    uηc=0.                                                 (4.2)

These relations leave precisely the basis (4.1); every length-three
path vanishes. Their actual images are linearly independent: in the
g-corner they are the old four L basis maps; u has an identity U
component, uc is the source V→U map b1, uη is the source-to-target
V→U map b2; v has its identity V component; and uv is the Z-corner
map just calculated. Thus (4.1)--(4.2) give a TEN-dimensional formal
graded algebra, not only a quotient mapping to the endomorphism model.
Its radical has cube zero and nonzero square.

The g-corner e_g K e_g is exactly the original L, including the
strict nonzero product ηc. The fact that ηc is a boundary in the
ambient End(G) does not turn it into zero in K: the boundary
homotopy is not added to this formal subalgebra. The new coefficient
has genuine maps in both directions and a nonzero composite uv;
it is not the product of L with an isolated scalar vertex.

The tautological enhanced functor

    b_K:Perf(K)→Perf(A10)

sends its two representable projectives P_g,P_z to G,Z, and sends
the displayed arrows to the actual maps in section 3. It restricts
to the old b on thick(P_g)=Perf(L), but now Z=b_K(P_z) is in its
actual image. Its image generates Perf(A10) because G already does.
No smoothness of K or compact right adjoint of b_K is asserted.
The image of each projective has zero class in the ambient K0.

## 5. A finite periodicity equation beyond the Betti boundary

This is an explicit new coefficient, not a solved periodic return.
To define a:C→Perf(K), choose two perfect coefficient complexes X,Y
and four closed maps

    A1,A2:X→Y of degree0,
    B1,B2:X→Y of degree1.

There are no additional source relations. Put

    T_i=Tw(X⊕Y,d=B_i).

The off-diagonal A1 gives a closed degree-zero map T_1→T_2. For
one-step periodicity on the designated Z, the exact remaining equation is

    b_K Cone(A1:T_1→T_2) ≅ Z[t].                            (5.1)

It is an equation between finite ordinary projective complexes using
the actual maps in (4.1); it retains the u,v coupling. The higher
period version iterates b_K a on (2.1). No solution of (5.1), or
of a higher-period equation, is claimed.

If X,Y are chosen as finite twisted complexes of P_g,P_z, their
images have zero ambient Euler class. Hence b_K a is then a zero-K0
functor on C, whose K0 is generated by its two exceptional projectives.
This is the relevant numerical requirement for a periodic correction.
It does not by itself impose periodicity or an eventual counit.

Any use as a GSC construction would still need an ordinary realization
with both complete regular seeds and an actual finite-side certificate.
The present candidate is a changed periodicity coefficient. The old
graded-Kronecker intrinsic adjunction theorem remains in force on C.

## Provenance and stopping point

The root requested a change of action after the fixed-b obstruction,
allowing a finite subalgebra of End(G⊕Z) with genuine cross maps. The
Betti-image test, minimal model (2.2), cross maps, and K10 presentation
are new constructing work of /root/regular_ext_construction. The
previous four-cell Z construction and ordinary A10 model are retained
inputs, not independently audited here. This closes the local batch:
small-coefficient enumeration under the old b stops, and (5.1) is the
precise new finite equation for a later continuation.
