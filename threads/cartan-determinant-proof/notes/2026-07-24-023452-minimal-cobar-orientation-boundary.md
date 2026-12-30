# The finite minimal-cobar orientation boundary

Date: 2026-07-24T02:34:52+09:00
Agent: codex, incorporating bounded attacks by internal agents
`mod4_orientation`, `semifree_gs_orientation`, `tau_hochschild_orientation`,
`ainfinity_cyclic_orientation`, `categorical_exterior_orientation`,
`hodge_determinant_orientation`, and `connective_dg_orientation`

## Status

The Cartan determinant conjecture is not proved here.  A broad family of
nearby orientation mechanisms has been reduced to one exact missing
hypothesis:

> the completed cobar dual of the minimal Yoneda `A_infinity` algebra has
> finite-dimensional cohomology concentrated in degree zero.

All purely additive, numerical, Hodge-theoretic, ordinary exterior, and
componentwise cyclic consequences tested below permit or lose the wrong
sign.  This is a durable obstruction map, not evidence that the conjecture
is false.

## 1. Exact minimal-cobar formulation

Let `A` be split basic and of finite global dimension, put `S=A/J`, and let

```text
E=Ext_A^*(S,S)
```

carry its minimal strictly unital `S`-augmented `A_infinity` structure.  If

```text
B_d(i,j)=dim e_i E^d e_j,
P(u)=I+sum_(d>=1)(-u)^d B_d,
```

then `P(1)` is `C(A)^(-1)` up to transpose.

The completed cobar algebra

```text
Gamma=widehat(T)_S(V),       V=(E^(>0))^*[-1],
```

is minimal and quasi-free.  A generator dual to `E^d` has cohomological
degree `1-d` and Ext weight `d`.  Its differential is decomposable and is
dual to the higher products.  Reconstruction gives

```text
H^*(Gamma)=A
```

concentrated in degree zero.  Thus the following statement would imply the
Cartan determinant conjecture:

```text
If Gamma is a finite-generator minimal completed quasi-free DG algebra
over S=k^n and H(Gamma) is finite-dimensional and concentrated in degree
zero, then det P(1)>0.                                  (1.1)
```

The stronger interval statement `det P(u)>0` on `[0,1]` also remains open.

## 2. The exact mod-four target

At finite global dimension `det C(A)=+-1`, so the desired sign is equivalent
to

```text
det C(A)=1 (mod 4).
```

Put

```text
T=sum_d B_d=P(-1),       O=sum_(d odd)B_d.
```

Since `P(1)=T-2O`, first-order determinant expansion modulo four gives

```text
det P(1)
 =det T-2 tr(adj(T)O) (mod 4).                         (2.1)
```

Equivalently, the conjecture is the parity identity

```text
(det T-1)/2 = tr(adj(T)O) (mod 2).                     (2.2)
```

The standard mod-two Euler quadratic form, its symmetrized `Z/4`
enhancement, Arf/Brown data, and the integral Coxeter transformation do not
determine (2.2).  For example, the positive Happel matrix

```text
C_H=[[13,8],[8,5]],       det C_H=1
```

and the negative target

```text
C_N=[[3,4],[4,5]],        det C_N=-1
```

have exact Coxeter transformation `-I` and identical Euler data modulo two
and symmetrized Euler data modulo four.

## 3. A determinant-negative formal Betti table

The numerical conditions forced by both left and right minimal resolutions
do not imply (2.2).  Take

```text
C=[[2,3],[3,4]],       det C=-1,

B_0=[[1,0],[0,1]],
B_1=[[0,2],[2,0]],
B_2=[[5,1],[1,3]],
B_3=[[6,0],[0,5]],
B_4=[[0,4],[4,0]],
B_5=[[4,0],[0,1]].
```

Then

```text
sum_d(-1)^d B_d=[[-4,3],[3,-2]]=C^(-1),
```

and

```text
det P(u)
 =1+4u^2-7u^3+14u^4-32u^5+22u^6-17u^7
   +10u^8+4u^10,
det P(1)=-1.                                           (3.1)
```

There are nonnegative left and right syzygy matrices `X_d,Z_d` satisfying

```text
C B_d=X_d+X_(d+1),
B_d C=Z_d+Z_(d+1),
0<=B_d<=X_d,Z_d,
X_6=Z_6=0.
```

The table has zero diagonal in `B_1`, satisfies the top conditions, and also
satisfies the quadratic-necklace inequality

```text
tr B_2-sum_(i<j)B_1(i,j)B_1(j,i)=8-4=4>=0.
```

The same graded `S`-bimodule is a strictly unital minimal positive
`A_infinity` algebra if all products on positive elements and all higher
products are set to zero.  Every Stasheff identity then holds, but the
degree-zero cohomology of its completed cobar is infinite-dimensional: the
two off-diagonal `Ext^1` spaces give degree-zero generators, arbitrarily long
alternating words survive, and the differential is zero.

Thus (3.1) is not an algebra counterexample.  It proves that finite
dimensionality, strict unitality, minimality, the bare Stasheff identities,
two-sided resolution numerics, and the first necklace inequality do not
imply the sign.

## 4. Convergence and Golod--Shafarevich do not reach a root

For the underlying tensor words put

```text
V_chi(u)=sum_(d>=1)(-1)^(d-1)u^d B_d,
V_abs(u)=sum_(d>=1)u^d B_d.
```

Formally,

```text
P(u)^(-1)=(I-V_chi(u))^(-1).
```

If `det P(u_0)=0` for `u_0>0`, then `1` is an eigenvalue of
`V_chi(u_0)`, and

```text
1<=rho(V_chi(u_0))
 <=rho(|V_chi(u_0)|)
 <=rho(V_abs(u_0)).                                    (4.1)
```

Hence the unsigned tensor-word series cannot converge at a candidate zero.
Absolute convergence proves invertibility only in the region where the
ordinary Neumann series already proves it.

Writing the cobar differential as

```text
d=d_2+d_3+d_4+...,
```

the term dual to `m_n` raises Ext weight by `n-2`.  If `T_u` scales a word
of weight `w` by `u^w`, then

```text
T_u d_n=u^(n-2)d_n T_u.                                (4.2)
```

Thus `T_u` is not a chain map when an essential higher product is present.
The weighted word supertrace cannot be moved to the finite-dimensional
homology by Euler--Poincare.

Standard Golod--Shafarevich inequalities use a nonnegative word grading and
one-stage kernel terms.  They do not apply to the alternating homological
weight in `P(u)`.  Anick's equality theorem similarly requires a strongly
free/inert attachment; final acyclicity after higher syzygy cells does not
make the first attachment inert.  Relevant exact source boundaries are
Etingof--Eu,
`references/items/arxiv/math-0512287v1/source/arxiv-source.tex`, lines
218--255; Ershov,
`references/items/arxiv/1206.0490v1/source/arxiv-source.tex`, lines
827--887 and 1233--1312; and
`references/derived/text/anick-noncommutative-graded-hilbert.txt`, lines
453--490 and 531--683.

Minimality is indispensable.  The finite-dimensional square-zero DG algebra

```text
F_N=k direct-sum I,
I^2=0,       I^1=k^N,       I^2=k^N,
d:I^1->I^2 is the identity
```

is quasi-isomorphic to `k`, smooth and proper, but has weighted Euler
polynomial

```text
1-Nu+Nu^2.
```

For `N=5` it has two roots in `(0,1)`.  Likewise,

```text
Gamma_N=T(x_1,...,x_N,y_1,...,y_N),
|x_i|=0, |y_i|=-1,       d(y_i)=x_i,
```

is a finite-generator semifree DG algebra quasi-isomorphic to `k` with the
same denominator.  Both examples have a linear differential and are
nonminimal; their minimal model is just `k`.

## 5. Smooth Hodge and motive data package but do not orient

For an ordinary finite-global-dimension algebra, Hochschild homology is
already concentrated in degree zero.  Under the Chern character, the Mukai
pairing on primitive projective classes satisfies

```text
<[e_i],[e_j]>
 =tr_A(L(e_i)R(e_j))
 =dim e_i A e_j.
```

Its Gram matrix is therefore `C(A)` itself, up to transpose.  Hodge-to-de
Rham degeneration and Hirzebruch--Riemann--Roch recover nondegeneracy, not
the sign.  See Shklyarov,
`references/items/arxiv/0710.1937v3/source/arxiv-source.tex`, lines
1684--1703 and 2033--2098, and Minamoto,
`references/items/arxiv/2602.19026v1/source/mukai-pairing.tex`, lines
3573--3648, 3773--3800, and 4685--4748.

This boundary is sharp.  Orlov's generalized Green DG algebras realize every
matrix in `SL_n(Z)` as the Euler matrix of a finite-dimensional smooth,
proper, `S=k^n`-split zero-differential DG algebra with all radical
generators in strictly positive degrees and `H^0=S`.  Indeed,

```text
X_(K_ij[d])=I+(-1)^d e_ij,
```

and positive even or odd `d` realizes the two elementary signs.  Elementary
matrices generate `SL_n(Z)`, and twisted products multiply the Euler
matrices.  See
`references/items/arxiv/2305.19799v2/source/arxiv-source.tex`, lines
1506--1516 and 1809--1871.

Choosing all realizing arrow degrees strictly negative instead gives the
same Euler matrices in the nonpositive connective convention.
Raedschelders--Stevenson then identify their noncommutative Chow motives:

```text
U(R) ~= U(S) ~= U(k)^(direct-sum n).
```

See
`references/items/arxiv/1903.02849v4/source/proper-connective-dgas_-_journal_revision_2.tex`,
lines 1064--1127.  Consequently, the smooth/proper DG hypotheses, strict
minimality, unit-type motive, Hodge degeneration, and matrix-positivity or
triangularity proposals do not narrow the Euler matrix below `SL_n(Z)`.
This does not rule out an orientation mechanism specific to ordinary
degree-zero algebras.

## 6. Exterior categorification gives a super determinant

Let `r` be the number of simples, put `R=A^(tensor r)`, let `G=S_r` permute
the factors, and restrict to the sum `p` of tensor idempotents whose labels
are pairwise distinct.  For `D=pRp`, put `T=D#kG`.  If `f_chi` is the
corner idempotent for a one-dimensional character `chi`, then

```text
B=f_chi T f_chi ~= D^G
```

is local and has a `G`-grading

```text
B=direct_sum_(pi in G)B_pi,
dim B_pi=product_i C_(i,pi(i)).
```

Therefore

```text
dim B=perm C,       sdim B=det C
```

when `B_pi` is declared odd for odd `pi`.  Trivial and sign idempotent
corners are isomorphic: the sign occurs on both sides and squares away.
Putting the sign on only one side gives either an alternating tensor space
of the total algebra or, on the free distinct orbit, a bimodule still of
dimension `perm C`.

For the global-dimension-three algebra in claim 4,

```text
C=[[1,0,2],[2,1,4],[0,2,1]],
det C=1,       perm C=17.
```

The distinct corner is a 17-dimensional local nonsemisimple algebra and
therefore has infinite global dimension.  Its natural parity remembers the
determinant only as a legal super-dimension.  Ordinary diagonal quotienting
erases the off-diagonal blocks, while derived recovery restores an
unbounded simple resolution.

Thus the exterior construction gives the exact trichotomy

```text
ordinary corner       -> permanent,
super/2-periodic form -> determinant with legal odd parity,
ordinary quotient     -> determinant data erased.
```

It does not produce an ordinary rank-one finite-global-dimension category.

## 7. The natural squarefree cyclic determinant complex has extra homology

There is nevertheless a finite complex whose Euler characteristic is
exactly the desired determinant.  First shift a class in `E^d` to parity
`d-1`, and then shift each cyclic component once more.  Thus a cyclic word
of length `ell` and total Ext degree `D` has parity

```text
D-ell+1 (mod 2).
```

Let `Det_cyc(E)` be spanned by graded-commutative monomials in these shifted
simple cyclic words whose vertex supports are pairwise disjoint, including
the empty monomial.  Apply the cyclic `A_infinity` bar differential
separately to each cyclic component and extend it by the odd Leibniz rule.
The Stasheff degree rule makes the differential odd, and applying `m_n` to
a simple cyclic word only deletes intermediate vertices, so this is a
well-defined finite complex.  The component shift supplies the
`(-1)^(number of cycles)` factor in the determinant expansion.

The permutation-cycle expansion gives

```text
chi(Det_cyc(E))=det P(1).                              (7.1)
```

The hoped-for one-dimensional even homology theorem is false under the
exact completed-cobar hypothesis.  Happel's two-simple
global-dimension-three algebra has

```text
P(u)=[[1+u^2,-u],[-(2u+u^3),1+u^2]],
det P(u)=1.
```

There is a one-dimensional diagonal `Ext^2` class at each vertex.  Each is
a closed singleton cyclic word, and their two-component product is closed.
The cyclic bar differential preserves component number.  On two vertices,
the two-component sector consists only of the two singleton loops and has
zero differential, so their product is a nonzero even homology class.  The
empty collection supplies another even class; since (7.1) is one, odd
homology is nonzero as well.

Full cyclic Koszul duality can cancel these classes only after
repeated-vertex words and completion are restored.  The resulting full word
complex is infinite at `u=1`; even this actual Happel algebra has
`rho(B_1)=sqrt(2)`.  The squarefree determinant complex is not a homological
summand of that completed object.

Hence ordinary cyclic bar/cobar and mixed-complex coherence do not supply
the missing orientation.  A successful determinant complex must include a
new canonical operation which changes cyclic-component number, remains
finite or determinant-class at `u=1`, and is forced by finite
degree-zero cobar homology.

## 8. Precise surviving problem

The exact unresolved theorem is (1.1), or its endpoint mod-four form (2.2).
Every successful proof must distinguish the genuine Yoneda minimal model
from the determinant-negative square-zero formal model in Section 3.

Equivalently, it must use finite-dimensional, degree-zero completed cobar
homology in a way that is invisible to:

- left/right Betti and syzygy dimensions;
- ordinary Hochschild, periodic-cyclic, and additive motive data;
- absolute tensor-word convergence and standard Golod--Shafarevich bounds;
- smooth/proper connective DG Hodge theory;
- ordinary exterior powers and sign corners; and
- the componentwise cyclic bar differential.

No proof or counterexample is claimed.

## Canonical implications

- The displayed determinant-negative Betti table is an exact formal model
  satisfying all checked numerical and bare `A_infinity` constraints; its
  completed cobar has infinite-dimensional degree-zero cohomology.
- Natural exterior constructions retain the determinant only as
  super-parity, while the finite squarefree cyclic determinant complex has
  unavoidable extra homology even for an actual finite-global-dimension
  algebra.
- Smooth positive generalized Green DG algebras realize every matrix in
  `SL_n(Z)`, so only the determinant component can remain constrained.
