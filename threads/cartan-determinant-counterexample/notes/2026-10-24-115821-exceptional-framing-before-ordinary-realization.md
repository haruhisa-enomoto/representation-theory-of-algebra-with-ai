# Exceptional framing before ordinary realization

Date: 2026-10-24T11:58:21+09:00
Agent: /root/graded_realization; record prepared by /root
Status: proved/agent for Sections1--4; conditional architecture and open
hinges in Sections5--6. Not independently audited or owner-checked.
The earlier finite computations are recorded separately in
[the completed GF(3) pilot](../../../results/cartan-determinant-counterexample/2026-10-24-coupled-socle-recurrence-gf3.md).

The construction changes the dg category before asking for an ordinary
tilting generator. It therefore need not retain the negative Hochschild
cohomology obstruction of a fixed Green dg model. It does retain its
Euler determinant. There are two distinct missing inputs for a CDC
counterexample: an actual negative-orientation source category, and an
ordinary realization of its enlarged category.

## 1. A finite exceptional framing

Let k be a field. Let G be a finite-dimensional split graded algebra with
zero differential, supported in cohomological degrees[-1,0]. Write

    E=product_i k e_i,  G^0=E direct_sum J,
    J=rad G^0,         V=G^(-1).

Assume G is homologically smooth. Regard its projectives X_i as the objects
of a dg category, and set G_ij=RHom(X_i,X_j). Define a larger dg category T
by adjoining objects F_i with

    RHom(F_i,F_j)=delta_ij k,
    RHom(F_i,X_j)=G_ij,
    RHom(X_i,F_j)=0.

The composition G_jl tensor G_ij -> G_il gives the nontrivial action.
The map u_i:F_i->X_i is the degree-zero map represented by1_(X_i).
This is a strict finite-dimensional upper triangular dg category.

T is smooth and proper. Properness follows directly from finite dimension.
For smoothness, it is the gluing of G and E along a perfect bimodule:
each E-component is a representable G-module. The exact source input is
Orlov, *Smooth and proper noncommutative schemes and gluing of DG
categories*, arXiv:1402.7364v5, local source
references/items/arxiv/1402.7364v5/source/arxiv-source.tex,
lines1731--1753 (the smooth-gluing criterion).

In the generator order (X_i,F_i), its Euler matrix is block triangular,
with diagonal blocks chi_G and I. Therefore

    det chi_T = det chi_G.                                  (1)

No sign square has been introduced. For an actual coherent involution on G,
one may instead attach free paired exceptional objects and the corresponding
paired bimodules. Both involution-sector determinants are preserved. This
equivariant variant presupposes the coherent involution; it does not lift a
mere lattice involution.

## 2. The framing removes every negative Hochschild class in amplitude one

The normalized Hochschild cochains of G in arity p and internal degree q
have total degree p+q. Since every input has degree<=0 and every output
has degree>=-1, a nonzero cochain has q>=-1. Consequently a negative-total-
degree cochain can occur only for p=0 and total degree-1. Thus

    HH^n(G)=0 for n<-1,
    HH^(-1)(G)=the graded-central elements of V.              (2)

Every such central element is diagonal with respect to the idempotents.

For a triangular dg gluing along M there is an exact triangle

    C^*(T) -> C^*(G) direct_sum C^*(E)
           -> RHom_(G--E)(M,M) -> C^*(T)[1].                (3)

Here is the bar-complex justification needed for this application. Restrict
a Hochschild cochain to the two diagonal categories. A remaining composable
string contains precisely one off-diagonal M input, because no morphism
crosses back from the old category to the new one. These strings give the
two-sided bar resolution of M, with the Hochschild degree shifted by one.
The connecting map is the difference of the two characteristic actions.
This gives (3), without asserting additivity of Hochschild cohomology.

In our framing,

    RHom_(G--E)(M,M) ~= direct_sum_i e_i G e_i,

because the E-components of M are projective G-modules. This target is
concentrated in degrees[-1,0]. Its degree-1 characteristic map sends a
graded-central z to its diagonal components(e_i z e_i). It is injective.
The long exact sequence of (3), together with (2), therefore gives

    HH^n(T)=0 for every n<0.                               (4)

This is an actual removal of the invariant obstructing ordinary tilting
for some fixed Green categories. It is not a claim that (4) suffices for
ordinary realization.

For a general perfect framing M over an ordinary finite-global-dimension
algebra B, the exact sufficient condition extracted from (3) is:

    HH^n(G) -> Ext^n_(G--B)(M,M)
    is an isomorphism for n<=-2 and injective for n=-1.       (5)

The lower-degree surjectivity in (5) is essential. Injecting just one
negative central class can create a new negative class through the preceding
cokernel. No finite termination statement for such general framings is
claimed here.

## 3. Explicit cone generators isolate the remaining ordinary defect

Put Y_i=Cone(u_i) and P_i=F_i[1]. Let P denote the direct sum of all P_i
and Y_i. This is a classical generator of Perf(T): from F_i and Y_i one
recovers X_i by the defining triangle.

Applying RHom to F_i->X_i->Y_i gives

    RHom(Y_i,X_j)=0,
    RHom(Y_i,F_j)=delta_ij k[-1],
    RHom(Y_i,Y_j)=delta_ij k,
    RHom(F_i,Y_j)=(G/E)_ij.

The first identity uses the identity map G_ij->G_ij induced by u_i.
The remaining identities follow from the same triangles. After shifting F,
the only nonzero cohomology of RHom(P,P) is

    degree0:
        Hom(P_i,P_j)=delta_ij k,
        Hom(Y_i,Y_j)=delta_ij k,
        Hom(Y_i,P_j)=delta_ij k,
        Hom(P_i,Y_j)=V_ij;
    degree1:
        Hom(P_i,Y_j[1])=J_ij.                              (6)

In particular there is no negative self-Hom, and the entire remaining
positive self-Hom is the ordinary radical J of the source G^0. This is a
specified finite bimodule defect, not an unspecified absence of a heart.
The higher products on (6) have not been discarded: they retain the
multiplication and module-action data of G.

## 4. A complete ordinary realization when G^0 is semisimple

If J=0, (6) proves that P is tilting. Then

    B=End_T(P)

is finite dimensional and Perf(B)~=Perf(T). Smoothness of T transports to
B. Since B is split and finite dimensional, tensoring a finite perfect
diagonal resolution with a simple proves finite projective dimension of
every simple; hence B has finite global dimension.

More explicitly, B is a radical-square-zero algebra on the2n objects P_i,Y_i.
Its arrows are the maps Y_i->P_i and a basis of V_ij from P_i to Y_j.
The compositions of two such arrows vanish. A possibly nonzero composition
could only be a scalar endomorphism of P_i or Y_i; a nonzero scalar would
make P_i and Y_i isomorphic, contrary to their independent K_0 classes
[F_i] and[X_i]-[F_i]. All other degree-zero Hom groups between equal types
are zero.

This gives a concrete finite multi-stage construction

    G -> exceptional framing T -> cone generator P -> ordinary B,

preserving the Euler determinant. The radical-square-zero algebra B has
finite global dimension only when its quiver is acyclic, so its Cartan
determinant is1. Thus this completed special case cannot supply a negative
source. Its value is the explicit realization mechanism and the exact
location J of the defect in the general case.

## 5. A larger framing algebra with a precise unresolved finite-window test

For a nonpositive finite graded G with zero differential and finite-global-
dimension G^0, define

    W_N=direct_sum_(r=0)^N G[r],
    B_N=H^0 End_G(W_N).

The degree ordering makes B_N triangular, with N+1 diagonal blocks G^0.
Hence it is an ordinary finite-dimensional algebra of finite global
dimension. Choose N odd. Ordinary unimodularity, which gives det C(G^0)=+1
or-1 without choosing the sign, yields

    det C(B_N)=det C(G^0)^(N+1)=1.                           (7)

The canonical evaluation bimodule M_N has finite-dimensional cohomology.
Since G and B_N are smooth, it is perfect over their tensor-product algebra.
Gluing along M_N therefore again preserves smoothness, properness, and the
Euler sign. This differs from the closed full-rank pretilting compiler:
B_N is a framing component, and the ambient dg category is enlarged.

The first concrete unresolved test is whether some finite window satisfies
the characteristic-map condition(5), possibly after a finite collection of
compatible window attachments. Neither large N nor smoothness alone has
been shown to remove boundary cokernels. A computation of only a negative
central class would not establish this condition.

Even if(5) holds, an ordinary tilting generator is still required. In the
amplitude-one construction, (6) identifies this next problem explicitly:
replace the finite J-valued positive self-Hom by compatible cones while
retaining the full higher products and generation. Finite projective
resolutions over G^0 do not by themselves prove that this process terminates
or that no new self-Ext appears. This is the ordinary-realization hinge.

## 6. Negative input and comparison with the closed compilers

The repository's generalized Green constructions realize ordinary Euler
determinant+1. The six-object descent targets have two negative involution
sectors, but no actual coherent involution has been supplied on those
categories. A negative lattice or an odd permutation matrix is not such
an input. The present architecture does not repair that missing source.

For a counterexample, one must supply either a smooth proper source with
an actual Euler determinant-1 basis, or a coherent paired source with the
two negative sectors needed for quadratic descent. Thereafter, positive-
determinant framing preserves the desired sign and may remove obstructions
to ordinary realization. The construction never asserts that exceptional
gluings beginning from a semisimple category create a negative sign.

It also does not contradict the old Green HH obstruction: a Morita change
inside Perf(G) retains HH(G), whereas the framing replaces Perf(G) by the
larger category Perf(T). Nor is a bounded finite-length heart enough;
the explicit nonzero degree1 group J in (6) remains visible despite the
available finite objects and cones. The target is now split into an actual
negative source, a finite compatible framing, and an ordinary cone generator.
Only the displayed amplitude-one stages have been completed.
