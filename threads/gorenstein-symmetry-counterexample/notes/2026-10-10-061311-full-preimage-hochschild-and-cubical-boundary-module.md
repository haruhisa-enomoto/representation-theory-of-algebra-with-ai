# Full-preimage Hochschild cohomology and the cubical boundary module

Date: 2026-10-10T06:13:11+09:00
Agent: /root (recording)
Constructing agent: /root/cotilting_construction
Evidence: proved/agent for the category-specific deductions; the standard
Hochschild gluing triangle is identified below in a versioned primary source.
Not independently audited or owner-checked. No QPA computation is used.

## 1. Fix the full category, not a chosen ordinary direct sum

Work over k=Q. Let A=A25, let B0 be its [admissible exceptional block](2026-10-10-023119-ordinary1383-exceptional-block-and-self-return.md),
and let T be the fixed tilting generator of B0 with ordinary derived end
algebra B=C1383. In particular RHom_A(T,T) is concentrated in degree0.
Put C=H^4, H=k(1->2->3), I=P2^4, Gamma=A tensor C, and

    a=Id_A tensor(DI tensor_C^L -),
    D_full=a^(-1)(B0).

All categories below are the standard small dg enhancements of perfect
derived categories, closed under shifts, cones and direct summands.
The inverse image is taken as a full idempotent-complete admissible
subcategory. Its Hochschild invariant is Hochschild COHOMOLOGY HH^*,
not Hochschild homology.

Let K be any of the established ordinary80-summand tilting generators
of ker(a_C), and write R=End_C(K). There is a two-block semiorthogonal
description of D_full with generators

    A tensor K,    T tensor I.

Indeed a^R(X)=X tensor I is fully faithful and a_C(K)=0. Thus
RHom(A tensor K,T tensor I)=0. The opposite off-diagonal bimodule is

    U=RHom_A(T,A) tensor V,   V=Hom_C(I,K).                 (1)

Since I is projective, V is an ordinary left R-module: its left action
is postcomposition on Hom(I,K). If B=End(T)^op, then RHom_A(T,A) has
its natural left B and right A actions, and U is correspondingly a
left(A^op tensor R), right B^op module. These conventions give precisely
the two diagonal ordinary algebras End(A tensor K)=A^op tensor R and
End(T)=B^op. Reversing every convention gives the same cohomology.

## 2. The gluing coefficient has no negative self-Ext

Put P=RHom_A(T,A). The embedding Perf(B)->Perf(A) represented by T is
fully faithful. Tensor-Hom adjunction gives

    RHom_(A-B)(T,T)
      =RHom_(B-B)(B,RHom_A(T,T))
      =C^*(B).

Duality over A on perfect complexes identifies the endomorphism complex
of P with that of T (up to the harmless opposite multiplication). Thus

    RHom_(B-A)(P,P) = C^*(B)                              (2)

as complexes. This can also be obtained from the fully faithful bimodule
action theorem cited in section5. It is essential here that B is the
actual derived tilting end algebra, not the larger ordinary chain-end
algebra of the fixed representative T.

All algebras are finite-dimensional over a field and the modules are
perfect. The tensor-product derived Hom identity therefore gives

    RHom(U,U)=C^*(B) tensor RHom_R(V,V).                    (3)

B is an ordinary algebra, so HH^q(B)=0 for q<0. V is an ordinary module
over the ordinary algebra R, so Ext_R^q(V,V)=0 for q<0. By Kunneth,
the right side of(3) has no negative cohomology.

The two-block Hochschild cochain triangle is

    C^*(D_full) -> C^*(A^op tensor R) direct_sum C^*(B^op)
               -> RHom(U,U) -> C^*(D_full)[1].             (4)

Both diagonal terms have zero negative cohomology. For n<0, the long
exact sequence identifies HH^n(D_full) with H^(n-1)RHom(U,U), and hence

    HH^n(D_full)=0  for every n<0.                        (5)

This is a result about the full category with all80 kernel words. The
negative-Hochschild obstruction from the earlier138-dimensional gluing
does not apply here. Vanishing(5) does not assert that an ordinary
tilting generator exists.

## 3. A concrete ordinary model of the full kernel

For one H factor put p=P1, u=S2, j=I2. The module p direct_sum u
direct_sum j is an ordinary tilting H-module. Its Hom quiver is
p->j<-u, with one-dimensional arrows. Tensor four copies and omit only
j^4. This gives another ordinary80-summand kernel tilting generator

    K_square=direct_sum_{w in{p,u,j}^4, w!=j^4} w.

Its module dimension is6^4-2^4=1280. Every word except j^4 is killed
by a_C; a_C(j^4)=k[4]. The full81-word tensor tilting generator and
the vanishing RHom(j^4,K_square)=0 show that K_square generates the
entire kernel, not just a proper piece of it.

Identify a word with a nonempty face of the4-cube: p and u specify a
fixed0 or1 coordinate, while j means the coordinate is free. Omitting
j^4 omits the whole4-cube. The ordinary ring

    R_square=End_C(K_square)

is the incidence algebra of its proper nonempty faces. It has80 vertices
and dimension

    16*1 + 32*3 + 24*9 + 8*27 = 544.

For I=P2^4, each component Hom_C(I,w) is one-dimensional, and all
incidence maps are nonzero; choose the factorwise bases so that they
are identity maps. Thus

    V_square=Hom_C(I,K_square)

is exactly the constant representation of that face poset, of dimension80.
This is a tilting change of the original kernel model, so the derived
self-Hom of this module is the same intrinsic coefficient as in(3).

## 4. Its explicit minimal resolution and immutable degree-three class

For a proper face f write P_f=R_square e_f, the left projective supported
on faces containing f. Orient the cube in the usual product orientation.
The cellular incidence maps give the exact projective resolution

    0 -> direct_sum_{8 facets} P_f
      -> direct_sum_{24 squares} P_f
      -> direct_sum_{32 edges} P_f
      -> direct_sum_{16 vertices} P_f
      -> V_square -> 0.                                  (6)

To check exactness, evaluate at any proper face y. The resulting complex
is precisely the augmented cellular chain complex of the contractible
cube y. Every nonzero map between different projective summands lies
in the radical, so(6) is minimal. The total vector-space dimensions of
its projective terms, from degree0 through3, are240,224,72,8.

Applying Hom(-,V_square) gives the cellular cochain complex of the
boundary of the4-cube, which is a3-sphere. Consequently

    Ext_R^q(V,V)=k for q=0,3, and0 otherwise.              (7)

The incidence algebra has global dimension at most3 by the finite
chain bar resolution. Equation(7) then proves pd(V)=id(V)=3.
In particular no derived equivalence obtained by mutating the kernel
tilting generator can turn V, or any shift of V, into a projective or
injective ordinary module: its nonzero degree-three self-Ext is
invariant under that equivalence.

The same argument works with n tensor factors. The full kernel is the
proper nonempty face poset of the n-cube; the coefficient is its constant
module, and Ext(V,V) is the cohomology of S^(n-1). For n>=2 it has a
nonzero self-Ext in degree n-1, preventing projective or injective
placement in any equivalent kernel heart. This is a coefficient
obstruction, not an obstruction to a tilting generator of the whole
two-block gluing.

For n=4, equations(3) and(7) refine the gluing self-Hom to
C^*(B) tensor(k direct_sum k[-3]) as a complex. No negative term occurs.

## 5. Source and scope of the Hochschild triangle

The versioned primary source is Yang Han and Xukun Wang,
“Lax functoriality of Hochschild cochain complex”, arXiv:2509.14620v2,
9 October2025, [version2](https://arxiv.org/abs/2509.14620v2). The identity and
version were checked against arXiv on10 October2026. The local TeX is
`references/items/arxiv/2509.14620v2/source/Lax-2025-10-9-H.tex`.

The derived bimodule Hom model C(X,X') is defined in lines503-546;
the fully faithful bimodule action quasi-isomorphism is stated in
lines551-553, crediting Keller's Section4.4. The upper triangular
Hochschild cochain decomposition and its actual differential appear
in lines756-783, and the homotopy-bicartesian triangle(4) is the lemma
in lines802-815, crediting Keller's Section4.5. The triangle is not
an assertion of additivity of Hochschild cohomology. Its off-diagonal
term is retained and computed in(3).

The new deductions here are the precise full-preimage gluing(1), the
vanishing(5), and the cubical ordinary coefficient/resolution(6)-(7).
They do not use the earlier local-repair failures as a nonexistence
argument. Whether a different simultaneous ordinary tilting construction
exists for D_full remains open.

## 6. Serre duality of the boundary coefficient

The boundary coefficient is spherical in the full sense, not only in
its self-Ext dimensions. For each proper face f, apply Hom(-,P_f) to
(6). The resulting cellular cochains are supported on faces containing
f. They compute the relative cohomology of the boundary sphere modulo
the subcomplex of faces not containing f. The latter is the closed
complement of an open star, a ball. This relative cohomology is k in
degree3 and zero elsewhere. The orientation gives compatible generators
for every f, with the induced incidence maps the constant ones.
More explicitly, for f contained in g the map P_g→P_f induces inclusion
of the cochains supported on cofaces of g into those supported on cofaces
of f. Normalize top cohomology by the same oriented sum of facet
coordinates. This trace kills coboundaries, is nonzero on every relative
star, and is preserved by the inclusions. Thus the complete right-R
incidence action is the identity in these bases. Consequently

    RHom_R(V,R)=D V[-3],  S_R(V)=V[3].

Together with(7), V is a3-spherical perfect R-module. In n dimensions
(n>=2), the identical argument gives S_R(V)=V[n-1] and the usual
(n-1)-spherical coefficient. This observation still does not make V
projective or injective. A spherical twist changes it to a shift; it
does not eliminate its top self-Ext or the embedding amplitude of T.

## Canonical implications

The full preimage has no negative Hochschild cohomology, so that
particular obstruction to ordinary tilting is absent. The complete
kernel instead has an ordinary cubical-boundary coefficient with
nonzero self-Ext³, preventing its placement as a projective or injective
under any kernel derived equivalence. Neither statement decides
ordinary tilting of the whole preimage or supplies a finite regular side.
