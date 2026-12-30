# Rigid module orbits and the boundary of the character argument

Date: 2026-09-08T19:07:06+09:00
Agent: codex /root/gsc_n2; independently audited by /root
Status: proved/agent

All algebras below are basic finite-dimensional C-algebras; modules are right
modules. Paths are multiplied in their traversal order. Write |U| for the
number of nonisomorphic indecomposable summands of U, without multiplicity.

## 1. Exact characters of a module orbit

Write U = direct-sum_j U_j^{m_j}, with U_1,...,U_t pairwise nonisomorphic
indecomposables. Let d_i=dim Ue_i, let s be the number of i with d_i>0, and set

    G = product_{d_i>0} GL(d_i),
    H = Aut_A(U),
    O = G/H.

The semisimple quotient of End_A(U) is product_j M_{m_j}(C), so H is connected
and its character group is Z^t, with basis the determinants of these blocks.
The character group of G is Z^s. Let D be the s-by-t matrix whose j-th column
is the dimension vector of U_j restricted to the support of U. Restriction
of characters is the map

    D^T : Z^s -> Z^t.

Indeed, GL(m_j) acts at vertex i on C^{m_j} tensor U_je_i; the determinant
exponent is dim U_je_i, not m_j dim U_je_i. Multiplicities do not change D.

Since G is a product of general linear groups, its coordinate ring is a
polynomial ring with determinants inverted, and Pic(G)=0. The exact
homogeneous-space formula therefore gives

    O(O)^x / C^x = ker D^T,
    Pic(O) = coker D^T.                                      (1)

Here O(O)^x denotes invertible global regular functions. In particular,

    rank Pic(O) - rank(O(O)^x/C^x) = |U| - |supp(U)|.          (2)

There is no rigidity hypothesis in (1) or (2). For a sincere module,
|supp(U)|=n(A), and Boundedness becomes the corresponding rank inequality.
For a nonsincere module, the right side differs from |U|-n(A) by
n(A)-|supp(U)|; omitting this support guard is incorrect.

If Ext_A^1(U,U)=0, the usual tangent-space description of module
deformations shows that O is a smooth open subset of its representation
variety component. Thus Pic(O) can obstruct factoriality of that component.
However, positive self-Ext vanishing alone does not make Pic(O) vanish.

Primary source for (1): Mikhail Borovoi and Joost van Hamel, *Extended
equivariant Picard complexes and homogeneous spaces*, arXiv:1010.3414v3,
local source `references/items/arxiv/1010.3414v3/source/arxiv-source.tex`.
Lines 2009--2039 identify UPic(G/H) with the character restriction complex;
lines 788--804 identify its cohomology with units modulo constants and Pic.
Lines 1952--1996 give the associated-line-bundle identification and identify
the character map as restriction. The source assumes characteristic zero
(line 519), which is why this note uses C throughout. These results apply
to the connected groups G and H above.

## 2. A projective module with Picard rank one

Let A=CQ/J^2 for the oriented two-cycle

    1 --a--> 2 --b--> 1,

and take U=A=P_1 direct-sum P_2. Both projectives have dimension vector
(1,1), so U has dimension vector (2,2) and

    D = [ 1  1 ]
        [ 1  1 ].

Consequently (1) gives

    Pic(O) = Z,
    O(O)^x/C^x = Z.

The Picard generator may be the class of the first stabilizer determinant;
the second is its negative. The unit character is det(g_1)/det(g_2).
Every positive self-Ext of U vanishes because U is projective, and
pd_A U=0. Thus even finite projective dimension together with all positive
self-Ext vanishing does not imply Pic(O)=0, even after tensoring with Q.

For a direct geometric description, points of O have two rank-one maps
a,b between two two-dimensional spaces, with ab=ba=0. Choose the lines
ker(a)=im(b) and ker(b)=im(a), then choose the two nonzero induced maps
between the corresponding one-dimensional quotients and subspaces. This
is a (C^x)^2-torsor over P^1 times P^1, of dimension four.

The representation component containing U is not factorial. Its affine
normalization is not factorial either: normalization is an isomorphism
over the smooth open orbit, whereas every open subset of a factorial
normal affine variety has trivial divisor class group and hence trivial
Picard group. This does not assert failure of local factoriality.

Products of r copies of this algebra, with U the regular module, give
Picard rank r and unit rank r. Thus no absolute small bound for the
Picard rank follows from self-orthogonality, even for regular modules.

## 3. Every fixed finite Ext cutoff permits an actual count violation

For m>=3 let A_m be the radical-square-zero algebra of the oriented
m-cycle, and put U=A_m direct-sum S_1. These cyclic Nakayama algebras are
self-injective, and

    Omega S_i = S_{i+1}, with indices modulo m.

The minimal simple resolution has one projective at each step, and its
Hom complex into S_1 has zero differentials. Hence

    Ext^r(S_1,S_1) = C if m divides r, and 0 otherwise.

Cross Ext involving A_m vanishes: it is projective in the first argument
and injective in the second. Therefore

    Ext^r(U,U)=0 for 1<=r<m,
    Ext^m(U,U)=C,
    |U|=m+1>m=n(A_m).                                      (3)

The columns of D are e_i+e_{i+1} for the projectives and e_1 for S_1.
These columns generate Z^m: starting with e_1, successive subtraction
from e_i+e_{i+1} gives all the standard basis vectors. Thus D has full
row rank and a unimodular maximal minor. Formula (1) yields

    Pic(O)=Z,  O(O)^x/C^x=0.

For the explicit Ext^1+Ext^2 test take m=3. Here U has dimension vector
(3,2,2), and the character restriction matrix is the transpose of

    D = [ 1  0  1  1 ]
        [ 1  1  0  0 ]
        [ 0  1  1  0 ].

In its cokernel the relations are p_1+p_3+s=0, p_1+p_2=0,
p_2+p_3=0, giving a free generator p_1, with p_2=-p_1, p_3=p_1,
and s=-2p_1. The module is rigid and has an open smooth orbit, but its
first missing self-Ext is Ext^3. Increasing m defeats every proposed
uniform finite cutoff in place of all-degree self-orthogonality.
These examples have infinite projective dimension because of S_1.

## 4. What the resolution-space method really proves in length two

This section gives a concrete valid mechanism, namely another proof of
the known pd<=1 summand bound. It also isolates what has to change in
longer resolutions.

Let 0 -> P^{-1} --d--> P^0 -> U -> 0 be a minimal projective resolution
of a rigid module of projective dimension at most one. Regard d as a
point of the affine vector space C=Hom_A(P^{-1},P^0). The group

    G_P=Aut_A(P^{-1}) times Aut_A(P^0)

acts by change of basis. Its orbit tangent map is

    (b_1,b_0) |-> b_0 d - d b_1.

Its cokernel is Hom_K(P,P[1])=Ext_A^1(U,U), so the orbit is open in C.
Its stabilizer is the unit group of the chain-endomorphism algebra F.
The map F -> End_A(U) is surjective by comparison of projective
resolutions. Its kernel consists of null-homotopic endomorphisms. Each
component of such an endomorphism is radical because d is minimal;
the kernel is therefore nilpotent. Thus s(F)=|U|.

The orbit has Pic=0, since it is open in affine space. Character
restriction then gives

    |U| <= |P^{-1}|+|P^0|.

Here |P^i| counts distinct projective types in that one term. The
minimality and tangent surjectivity also show that P^{-1} and P^0
share no indecomposable projective type: a map that is the identity
between two copies of a shared projective would survive modulo the
radical, whereas every b_0d-db_1 is radical. Hence

    |P^{-1}|+|P^0| <= n(A).

This proves the desired bound in this case. Its two inputs are an
unconstrained affine differential space and the exclusion of repeated
projective types across the two terms.

## 5. An injective module already defeats the repeated-term reduction

Let A=CQ/(ab), where Q is the oriented two-cycle in Section 2. The
projectives have the following bases:

    P_1: e_1,a;
    P_2: e_2,b,ba.

The first injective is I_1=P_2/soc(P_2), and I_2=P_2. The module I_1 has
minimal projective resolution

    0 -> P_1 --b--> P_2 --ba--> P_2 -> I_1 -> 0.             (4)

Here each path denotes left multiplication, defining a homomorphism
of right modules. The first map is injective with image span(b,ba);
the second map has kernel span(b,ba) and image span(ba). Thus (4) is
exact. Applying Hom(-,S_1) shows Ext^2(I_1,S_1)=C, so pd I_1=2.

Take U=DA=I_1 direct-sum P_2. It is self-orthogonal in every positive
degree because it is injective. Its minimal projective resolution has
terms

    P^{-2}=P_1,  P^{-1}=P_2,  P^0=P_2^2.

Thus there are three projective-position character generators, even
though n(A)=2. Minimality does not exclude the repetition of P_2
in adjacent degrees of a longer rigid resolution.

In fact its resolution component is factorial. A pair of differentials
on these fixed terms has the form

    d^{-2}=c b,
    d^{-1}=(x_1 id+y_1 ba, x_2 id+y_2 ba)^T.

The complex equations are c x_1=c x_2=0. The irreducible component
containing the resolution (4) plus the stalk P_2 is the affine space

    x_1=x_2=0, with coordinates (c,y_1,y_2).

The orbit is c!=0 and (y_1,y_2)!=(0,0), hence is isomorphic to
C^x times (C^2 minus {0}). In particular Pic of this resolution orbit
is zero and its unit rank is one. Thus the factoriality condition
used in the two-term argument holds here; it only bounds |U| by the
three projective positions.

More explicitly, relative to the summands I_1,P_2, the restriction
matrix from the three projective-position determinant characters is
the transpose of

    B = [ 1  0 ]   (P_1 in degree -2)
        [ 1  0 ]   (P_2 in degree -1)
        [ 1  1 ]   (P_2 in degree  0).

This map is surjective, with rank-one kernel. The alternating
characters indexed by projective types restrict, in this example,
to the identity matrix: the P_1 character is the first row and
the P_2 character is the third row minus the second. But the
surjectivity, or even sufficient rank, of these alternating
characters does not follow from Picard vanishing for the full
projective-position group. That is the precise unsupported reduction.

## 6. Boundary of this approach

The original module-orbit formula records dimension vectors. It is
compatible with arbitrarily large Picard groups for projective
modules and therefore supplies no Picard-vanishing theorem under
all-positive self-Ext vanishing. Its rank-balance restatement has no
extra homological content by itself.

The resolution-space replacement records projective Betti vectors
degree by degree. It supplies an actual proof for pd<=1, but even
an injective module of pd=2 can have repeated projective types in
different degrees, while its resolution component is still affine
and factorial. Passing from all degree-specific determinant
characters to the n(A) alternating determinant characters needs
a new argument. No such argument is proved here, and the examples
do not refute Boundedness or its finite-projective-dimension case.

## Canonical implications

The open-orbit lemma of claim 69 cannot be applied to arbitrary
self-orthogonal-module orbits by asserting that their Picard groups
vanish. Even projective modules refute that assertion. Factoriality
of a resolution component also does not, by itself, compress the
projective-position character count to the algebra rank. These examples
are exact obstructions to the stated proof substitutes, not Boundedness
counterexamples.
