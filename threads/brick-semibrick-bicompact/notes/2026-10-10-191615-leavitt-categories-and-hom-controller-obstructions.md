# Leavitt categories without endofinite objects, and the missing Hom control

Date: 2026-10-10T19:16:15+09:00
Agent: pi / openai / gpt-6-astra
Status: proved/agent; not independently audited or owner-checked

## Scope and conclusions

The owner clarified that the ARC constructions were optional inspiration,
not required starting algebras. This note develops a different construction
mechanism for the Asai counterexample campaign. All modules are right modules
over a stated field k. Finite modules belong to mod A; Mod A also allows
infinite-dimensional modules.

There are two reusable results.

1. The five-dimensional three-arrow Kronecker algebra already has a nonzero
   constructible definable subcategory containing no nonzero finite-dimensional
   or endofinite module. It even contains an explicit countably infinite brick.
   Thus constructibility and absence of endofinite objects alone cannot rule
   out the infinite category in Claim 96.
2. The standard three-layer quadratic homogenization of a finitely presented
   algebra with r independent relations has a different obstruction: every
   nonzero localized module has injective dimension exactly two, with
   Ext^2 from the source simple equal to r copies of its underlying vector
   space. For the Leavitt algebra this gives an explicit 29-dimensional
   example with r=5. This localization cannot be the Ext-injective part of a
   faithful torsion-free class over the displayed finite-dimensional algebra.

The natural matched and genuinely unmatched Hom controllers are computed
explicitly. They do not give an Asai counterexample. An infinite closed-point
semibrick proves that the proposed compact torsion classes are not cocompact,
over every field. None of this refutes a target conjecture.

## 1. A five-dimensional algebra and its Leavitt category

Let K be the path algebra of

    u --a,b,c--> v.

A representation is X=(V,W;A,B,C), with maps V->W. Put

    rho_X: V direct-sum V -> W,   (s,t) |-> A(s)+B(t).

Let L_K be the full subcategory of Mod K in which C and rho_X are
isomorphisms. This subcategory is nonzero. Take V=W with basis e_n for
n>=0 and define

    A(e_n)=e_(2n),    B(e_n)=e_(2n+1),    C(e_n)=e_n.           (1)

The even and odd basis vectors show that rho_X is an isomorphism.

Identifying W with V using C, write y_1=A, y_2=B. The two components
x_1,x_2 of rho_X^{-1} satisfy, in right-action order,

    y_i x_j = delta_ij,          x_1 y_1+x_2 y_2=1.           (2)

Conversely (2) makes the row map (y_1,y_2) invertible. Morphisms commuting
with the forward maps also commute with their inverses. Hence L_K is
exactly equivalent to the module category of the algebra presented by (2),
the Leavitt algebra of module type (1,2). The construction (1) proves its
nonzeroness without a simplicity theorem or a classification of its modules.

Here endofinite means finite composition length over the module's own
endomorphism ring. If X in L_K were endofinite and E=End_K(X), the two
vertex spaces would have finite E-length. The maps C and rho_X are E-linear,
so

    length_E V = length_E W = 2 length_E V.

Both spaces must vanish. In particular L_K has no nonzero finite-dimensional
objects, over any field and in any characteristic. This is a length argument,
not a trace argument requiring characteristic zero.

The module (1) has End_K(X)=k. Indeed an endomorphism is one operator on V
commuting with A and B. Since A(e_0)=e_0, its value at e_0 is fixed by A.
A finitely supported vector fixed by A is a scalar multiple of e_0: a largest
positive index in its support would double. Every e_n is obtained from e_0
by a word in A,B, so the endomorphism is scalar everywhere. This infinite
brick is **not** a generic brick, because it is not endofinite.

## 2. Explicit finite controllers

Let M_c, M_rho, N_c, N_rho have the following dimension vectors and row-action
matrices. Omitted arrow matrices are zero.

    M_c: (1,2),   a=(1,0), b=(0,1).

    M_rho: (2,5),
        a = [1 0 0 0 0;  0 0 0 1 0],
        b = [0 1 0 0 0; -1 0 0 0 0],
        c = [0 0 1 0 0;  0 0 0 0 1].

    N_c: (2,1),   a=(1,0)^T, b=(0,1)^T.

    N_rho: (1,1), c=1.

There are exact projective presentations

    0 -> P_v --c--> P_u -> M_c -> 0,
    0 -> P_v --(a,b)--> P_u^2 -> M_rho -> 0.                (3)

For any X, including infinite X, these identify

    Hom(M_c,X)   = ker C,       Ext^1(M_c,X)   = coker C,
    Hom(M_rho,X) = ker rho_X,   Ext^1(M_rho,X) = coker rho_X. (4)

Thus L_K is the simultaneous zero category of Hom(M_c+M_rho,-) and
Ext^1(M_c+M_rho,-). These are coherent functors, so it is constructible
and definable in precisely the finite-equation sense used in Claim 96.
Constructible here is a property of a definable module category, not an
assertion about a single finite-dimensional representation variety.

The right controllers give

    Hom(X,N_c)   = D(coker C),
    Hom(X,N_rho) = D(coker rho_X),                           (5)

where D=Hom_k(-,k). For example a map X->N_c is determined by a functional
on W vanishing on im C; its two source coordinates are then obtained by
composing with A,B. A map X->N_rho is determined by a functional vanishing
on im A+im B. This proves (5) directly, without applying finite-dimensional
Auslander--Reiten duality to infinite modules.

The cross-Hom matrix, with the displayed row and column orders, is

                   N_c    N_rho
    M_c             2       0
    M_rho           3       2.                              (6)

Equations (4)--(5) prove (6) over every field. The verification program
checks it separately over Q, F_2 and F_3.

## 3. Genuinely different controllers still miss one of the two conditions

For finite modules M,N, the Asai construction criterion requires both

    Hom(M,N)=0,
    {X in mod K : Hom(M,X)=0=Hom(X,N)}=0.                   (7)

These imply M^perp=F(N): for a nonzero X in M^perp there is a nonzero
map X->N, its image is in Sub N, and its kernel remains in M^perp.
Induction on dimension gives the required filtration.

The two off-diagonal choices in (6) test genuinely different projective
maps, rather than repeating the matched-presentation test.

- For (M_rho,N_c), common vanishing says rho_X is injective and C is
  surjective. Finite dimensions give 2 dim V<=dim W<=dim V, so X=0.
  But Hom(M_rho,N_c) has dimension three. In fact N_c is a quotient of
  M_rho: use diag(1,-1) at u and the functional (1,0,0,0,0)^T at v.
  Thus the torsion-free correction of N_c with respect to T(M_rho) is
  zero, and destroys the covering condition in (7).
- For (M_c,N_rho), cross-Hom does vanish. But common vanishing merely
  asks C to be injective and rho_X to be surjective. There are infinitely
  many nonzero finite common-zero objects, described below.

Taking both controllers on each side gives the nonzero Leavitt category
with no finite points, but its cross-Hom dimension is seven. The missing
cross-Hom condition cannot be replaced by finite-point-freeness.

## 4. An all-field obstruction to finite right Hom generation

For a monic irreducible polynomial f in k[z], let V_f=k[z]/(f), with
T_f multiplication by z. Define

    P_f=(V_f,V_f^2; A(s)=(s,0), B(s)=(0,s), C(s)=(s,T_f(s))). (8)

Then C is injective and rho is an isomorphism. Also

    End_K(P_f)=k[z]/(f),       Hom_K(P_f,P_g)=0 for f!=g.     (9)

Indeed the A,B equations force the map at v to be the direct sum of two
copies of its map at u; the remaining equation is exactly commutation
with T_f,T_g. There are infinitely many monic irreducible polynomials over
every field, so (8) is an infinite semibrick. This includes closed points
of unbounded degree when k is finite.

For any finite N=(U,W;A,B,C) with rho_N injective, only finitely many f have
Hom(P_f,N)!=0. More precisely, the sum of the degrees of those distinct f
is at most dim_k U.

To prove this, B is injective and im A intersect im B=0. Define the subspace
and partial linear operator

    U_0={s in U : C(s)-A(s) belongs to im B},
    L:U_0->U,   B(L(s))=C(s)-A(s).

A map P_f->N is determined by h:V_f->U satisfying h(V_f) subset U_0 and
L h=h T_f. Its kernel is T_f-stable, so a nonzero h is injective. For any
finite selection of distinct f with such a map, the sum of their images
lies in U_0 and is L-stable. It is a sum of pairwise nonisomorphic simple
k[z]-modules, hence their direct sum. The degree bound follows.

Consequently neither

    M_rho^perp   nor   (M_c direct-sum M_rho)^perp             (10)

is F(N) for a finite N. If it were, N itself would satisfy rho_N injective,
while every P_f would belong to F(N). Membership would require
Hom(P_f,N)!=0: otherwise the submodule- and extension-closed class P_f^perp
would contain N and hence F(N), but could not contain P_f. This contradicts
the preceding finite bound.

This proves failure of cocompactness, not merely failure of a particular
proposed right generator. It does not rely on there being infinitely many
k-rational parameters.

## 5. General injective-dimension obstruction for quadratic homogenization

Let

    R=k<x_1,...,x_m>/(f_1,...,f_r),

where r>=1, the polynomials have degree at most two, and they are linearly
independent as elements of the free algebra. Assume R is nonzero. Define a
three-layer finite-dimensional algebra A_R, with vertices 0,1,2 and arrows

    t_i,x_(1,i),...,x_(m,i): i-1 -> i,     i=1,2.

For each j impose t_1 x_(j,2)-x_(j,1) t_2=0. Homogenize f_l to a
length-two relation by the rules

    1 -> t_1 t_2,   x_j -> x_(j,1) t_2,
    x_j x_h -> x_(j,1) x_(h,2).

The m+r relations are independent. Modulo the m commutation relations,
length-two paths identify with free polynomials of degree at most two,
and the remaining independence is exactly the stated independence of f_l.
There are no paths of length three. Thus

    dim_k A_R = m^2+3m+6-r.

For an R-module V, put G(V)=(V,V,V), let both t_i be identities and use
the R-action on both copies of each x_j. Conversely every A_R-module with
both t_i invertible is of this form, up to the natural identifications.

Let S_0 be the simple at the first vertex and P_i the indecomposable right
projectives. Its minimal projective resolution is

    0 -> P_2^(m+r) -> P_1^(m+1) -> P_0 -> S_0 -> 0.         (11)

The first kernel is generated by the independent defining relations and is
supported at the final vertex; this also proves exactness and minimality.
The other simples have projective dimension at most one. Hence gl.dim A_R<=2.

Apply Hom(-,G(V)) to (11). The last map has domain V^(m+1) and codomain
V^(m+r). Write a domain vector as (h_t,h_1,...,h_m). Its first m components
are

    u_j=h_t x_j-h_j.                                       (12)

In a homogenized f_l component, substitution h_j=h_t x_j-u_j produces
h_t f_l, which vanishes on V, plus a linear expression only in the u_j.
Therefore the image of this last map is the graph of a linear map
V^m->V^r. Its projection onto the first m coordinates is onto, by taking
h_t=0 and h_j=-u_j. It follows that

    Ext^2_(A_R)(S_0,G(V)) is isomorphic to V^r               (13)

as k-vector spaces, including when V is infinite-dimensional. Every
nonzero localized module consequently has injective dimension exactly two.

For a faithful torsion-free class f in mod A_R, the regular module belongs
to f, and so does Omega S_0. An Ext-injective X of its direct-limit closure
must satisfy Ext^1(Omega S_0,X)=Ext^2(S_0,X)=0. Equation (13) therefore
excludes every nonzero localized G(V) from that Ext-injective class.
Equivalently, the Ext^2 condition in the faithful form of Claim 96 is not
optional. A further annihilator quotient can change this calculation; the
statement does not silently identify that quotient with A_R.

## 6. The 29-dimensional Leavitt specialization

Take the four generators x_1,x_2,y_1,y_2 and the five relations (2). They
are independent polynomials of degree at most two. The resulting A_R has
dimension 29. Written in traversal order, its relations are

    t_1 g_2-g_1 t_2=0                         (four choices of g),
    y_(i,1) x_(j,2)-delta_ij t_1 t_2=0         (i,j in {1,2}),
    x_(1,1) y_(1,2)+x_(2,1) y_(2,2)-t_1 t_2=0.

Its t-invertible category is nonzero and has no nonzero endofinite objects,
but (13) is V^5, not zero. This realizes the needed infinite-module
phenomenon without supplying the cotilting compatibility needed by Asai.

The finite verification checks dim A_R=29 and the dimensions of the terms
of (11):

    (1,5,16), (0,5,25), (0,0,9), 0.

It also constructs three finite truncations of the prefix representation,
with vertex dimensions (m,2m,4m), m=1,2,3, and checks all nine relations.
These truncations are not in the localized category: their t maps are not
surjective. Their measured self-Ext dimensions are finite sample data, not
an unrestricted formula or a counterexample certificate.

## Verification and remaining gap

The [finite verification manifest](../../../results/brick-semibrick-bicompact/leavitt-localization-boundaries.md)
records the exact QPA scope over Q, F_2 and F_3. The all-field statements,
infinite-dimensional category, endofiniteness exclusion, closed-point
argument and formula (13) are proved above, not inferred from those checks.

The point-free-category condition is now realized explicitly, even over a
hereditary algebra. What remains missing is its compatibility with two
finite Hom generators and relative Ext-injectivity. The displayed unmatched
controllers fail one of the two required conditions, and the standard
quadratic homogenization fails the faithful Ext-injective condition. These
are obstructions to these specific encodings, not a prohibition on using
Leavitt algebras in a substantially different construction.

The Asai counterexample goal remains open and unachieved. No claim about
ARC algebras is needed for any part of this note.

## Canonical implications

- Record the hereditary constructible category without finite-dimensional or
  endofinite objects. Do not treat constructibility alone as a possible
  general exclusion of the infinite category in Claim 96.
- Record the injective-dimension-two formula for the stated quadratic
  homogenization. Its exact faithful-cotilting limitation must accompany
  the construction.
- The closed-point and Hom-controller calculations belong in this evidence
  note, not as separate catalog milestones. No source conjecture is settled.
