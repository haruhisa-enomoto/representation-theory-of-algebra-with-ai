# A more promising pivot: Hom matrices and principal pivots

I made a useful change of direction. The Hom-dimension matrix appears to remember considerably more of quotient and submodule closure than expected.

The result is not yet a full proof, because one numerical sufficiency lemma and one matrix reciprocity lemma remain. However, both are concrete, rank-independent statements. They replace the previous derived coordinate-normalization problem.

Let

[
\mathcal M=\operatorname{mod}A,\qquad
\mathsf X={X_1,\dots ,X_n}
=\operatorname{ind}\mathcal M,
]

and define the Hom matrix

[
H=(h_{ij})*{1\leq i,j\leq n},
\qquad
h*{ij}=\dim_k\operatorname{Hom}_A(X_i,X_j).
\tag{1}
]

This is, up to transpose convention, the Cartan matrix of the Auslander algebra. In particular,

[
H\in\operatorname{GL}_n(\mathbb Z).
]

For (E\subseteq\mathsf X), reorder the objects so that (E) comes first and write

[
H=
\begin{pmatrix}
A&B\
C&D
\end{pmatrix},
\qquad
A=H_{E,E}.
\tag{2}
]

Whenever (A) is invertible, put

[
U_E=A^{-1}B,
\tag{3}
]

[
V_E=A^{-T}C^T,
\tag{4}
]

and

[
S_E=D-CA^{-1}B.
\tag{5}
]

The matrix (S_E) is the principal Schur complement of (H_{E,E}).

---

## 1. What quotient closure forces numerically

### Theorem 1

If (E) is quotient-closed, then:

[
\det H_{E,E}=\pm1,
\tag{6}
]

[
U_E\in M_{|E|\times(n-|E|)}(\mathbb Z_{\geq0}),
\tag{7}
]

and

[
S_E\in M_{n-|E|}(\mathbb Z_{\geq0}).
\tag{8}
]

More precisely, for (Y\notin E), the column

[
(U_E)_{\bullet,Y}
]

is the multiplicity vector of the trace object (t_E(Y)):

[
t_E(Y)
\cong
\bigoplus_{X\in E}X^{(U_E)_{X,Y}}.
\tag{9}
]

Also, (S_E) is the Hom matrix of the additive quotient category

[
\mathcal M/[E]
]

on the surviving objects.

### Proof

Let

[
T_E=\bigoplus_{X\in E}X.
]

Because (\operatorname{add}E) is quotient-closed, it is closed under cokernels of its internal morphisms. The usual representable-functor argument then gives

[
\operatorname{gl.dim}\operatorname{End}_A(T_E)\leq2
]

on the appropriate side. Its Cartan matrix is (H_{E,E}), up to transpose. Finite global dimension implies that the Cartan matrix is unimodular, proving (6).

For (Y\in\mathcal M), quotient closure implies

[
t_E(Y)\in\operatorname{add}E.
]

Write its multiplicity vector as (u_Y). Since the trace inclusion is the universal map from (\operatorname{add}E) to (Y),

[
\operatorname{Hom}_A(X,t_EY)
\cong
\operatorname{Hom}_A(X,Y)
\qquad(X\in E).
]

Therefore

[
H_{E,E}u_Y=H_{E,Y},
]

and hence

[
u_Y=H_{E,E}^{-1}H_{E,Y}.
]

This proves (7) and (9).

Now take surviving objects (X,Y\notin E). Every map (X\to Y) factoring through (E) has image in (t_E(Y)), and conversely every map (X\to t_E(Y)) gives such a factorization. Because

[
t_E(Y)\hookrightarrow Y
]

is monic,

[
[E](X,Y)\cong\operatorname{Hom}_A(X,t_E(Y)).
]

Thus

[
\begin{aligned}
\dim_k\operatorname{Hom}*{\mathcal M/[E]}(X,Y)
&=
h*{XY}
------

\dim_k\operatorname{Hom}*A(X,t_E(Y))\
&=
h*{XY}
------

H_{X,E}H_{E,E}^{-1}H_{E,Y}.
\end{aligned}
]

These are exactly the entries of (S_E), proving (8). ∎

---

## 2. The dual statement

### Theorem 2

If (E) is submodule-closed, then:

[
\det H_{E,E}=\pm1,
\tag{10}
]

[
V_E\in M_{|E|\times(n-|E|)}(\mathbb Z_{\geq0}),
\tag{11}
]

and again

[
S_E\in M_{n-|E|}(\mathbb Z_{\geq0}).
\tag{12}
]

For (Y\notin E), the column of (V_E) is the multiplicity vector of the reflector

[
\ell_E(Y)=Y/r_E(Y)\in\operatorname{add}E.
\tag{13}
]

The same Schur complement (S_E) is the Hom matrix of (\mathcal M/[E]).

### Proof

The universal epimorphism

[
Y\twoheadrightarrow\ell_E(Y)
]

gives, for (X\in E),

[
\operatorname{Hom}_A(\ell_E(Y),X)
\cong
\operatorname{Hom}_A(Y,X).
]

If (v_Y) is the multiplicity column of (\ell_E(Y)), then

[
v_Y^T H_{E,E}=H_{Y,E},
]

and therefore

[
v_Y=H_{E,E}^{-T}H_{Y,E}^T.
]

This is (11).

A map (X\to Y) factors through (E) precisely when it factors through the universal epimorphism

[
X\twoheadrightarrow\ell_E(X).
]

Precomposition with an epimorphism is injective on Hom spaces, so

[
[E](X,Y)
\cong
\operatorname{Hom}_A(\ell_E(X),Y).
]

The same computation gives

[
\dim_k\operatorname{Hom}_{\mathcal M/[E]}(X,Y)
==============================================

h_{XY}-H_{X,E}H_{E,E}^{-1}H_{E,Y}.
]

Thus the Schur complement is again (S_E). ∎

This is significant: the right and left conditions differ only in which off-diagonal factor of one block (LDU)-decomposition is required to be nonnegative.

Indeed,

[
H=
\begin{pmatrix}
I&0\
CA^{-1}&I
\end{pmatrix}
\begin{pmatrix}
A&0\
0&S_E
\end{pmatrix}
\begin{pmatrix}
I&A^{-1}B\
0&I
\end{pmatrix}.
\tag{14}
]

Quotient closure controls the upper factor (A^{-1}B); submodule closure controls the lower factor (CA^{-1}).

---

# 3. A numerical characterization that appears to be exact

The preceding implications suggest defining

[
\mathcal Q_{\mathrm{num}}(H)
============================

\left{
E\subseteq\mathsf X\ \middle|
\begin{array}{l}
\det H_{E,E}=\pm1,\
H_{E,E}^{-1}H_{E,E^c}\geq0,\
H/H_{E,E}\geq0
\end{array}
\right},
\tag{15}
]

where

[
H/H_{E,E}
=========

## H_{E^c,E^c}

H_{E^c,E}H_{E,E}^{-1}H_{E,E^c}.
]

Dually, define

[
\mathcal S_{\mathrm{num}}(H)
============================

\left{
E\subseteq\mathsf X\ \middle|
\begin{array}{l}
\det H_{E,E}=\pm1,\
H_{E^c,E}H_{E,E}^{-1}\geq0,\
H/H_{E,E}\geq0
\end{array}
\right}.
\tag{16}
]

All inequalities are entrywise.

We have proved

[
{\text{quotient-closed }E}
\subseteq
\mathcal Q_{\mathrm{num}}(H),
\tag{17}
]

and

[
{\text{submodule-closed }E}
\subseteq
\mathcal S_{\mathrm{num}}(H).
\tag{18}
]

The striking experimental finding is that both inclusions were equalities in every exact test carried out.

I checked every subset in the following examples, using exact rational linear algebra:

* hereditary (A_2);
* the fork (1\to3\leftarrow2);
* the radical-square-zero line (1\to2\to3);
* hereditary (D_4), all (2^{12}=4096) subsets;
* the commutative diamond algebra, all (2^{11}=2048) subsets;
* local Nakayama algebras (k[x]/(x^m));
* several cyclic selfinjective Nakayama algebras;
* several linear Nakayama algebras with different Kupisch series.

In every case,

[
\boxed{
E\text{ quotient-closed}
\iff
E\in\mathcal Q_{\mathrm{num}}(H),
}
\tag{19}
]

and

[
\boxed{
E\text{ submodule-closed}
\iff
E\in\mathcal S_{\mathrm{num}}(H).
}
\tag{20}
]

In particular, the criterion also worked in examples with non-Schur indecomposables and singular principal Hom submatrices.

I do not yet have a proof of the reverse implications in (19)–(20). That is now the first central lemma.

---

# 4. The missing numerical-to-categorical step

Suppose (E\in\mathcal Q_{\mathrm{num}}(H)), and let (Y\notin E). Define the candidate trace object

[
T_Y
===

\bigoplus_{X\in E}
X^{(H_{E,E}^{-1}H_{E,Y})_X}.
\tag{21}
]

The numerical conditions give

[
\dim\operatorname{Hom}_A(X,T_Y)
===============================

\dim\operatorname{Hom}_A(X,Y)
\qquad(X\in E),
\tag{22}
]

and

[
\dim\operatorname{Hom}_A(Z,T_Y)
\leq
\dim\operatorname{Hom}_A(Z,Y)
\qquad(Z\in\mathsf X).
\tag{23}
]

If one can prove the existence of a monomorphism

[
T_Y\hookrightarrow Y,
\tag{24}
]

then (22) makes it a right (\operatorname{add}E)-approximation. It follows that

[
t_E(Y)\cong T_Y\in\operatorname{add}E,
]

and (E) is quotient-closed.

So the missing assertion is:

## Unimodular approximation lemma

If (H_{E,E}) is unimodular and the vectors in (22)–(23) are nonnegative, then the corresponding right (\operatorname{add}E)-approximation is a monomorphism.

The dual assertion would give submodule closure.

Ordinary Hom inequalities are not sufficient. For example, over (k[x]/(x^2)),

[
\dim\operatorname{Hom}(Z,P)
\leq
\dim\operatorname{Hom}(Z,S\oplus S)
]

for every indecomposable (Z), although (P) does not embed in (S\oplus S). The crucial additional condition appears to be the unimodular approximation block (H_{E,E}), together with the exact equality (22).

---

# 5. Why Auslander–Reiten meshes may prove the lemma

Let

[
K=H^{-1}.
]

The columns of (K) have a precise AR interpretation.

If (X) is nonprojective and

[
0\longrightarrow\tau X
\longrightarrow M_X
\longrightarrow X
\longrightarrow0
]

is its almost split sequence, then

[
K_{\bullet,X}
=============

[X]+[\tau X]-[M_X]
\tag{25}
]

in the split Grothendieck group.

For projective (X),

[
K_{\bullet,X}
=============

[X]-[\operatorname{rad}X].
\tag{26}
]

Now set

[
w_Y=[Y]-[T_Y].
]

Equations (22)–(23) say

[
Hw_Y=
\begin{pmatrix}
0\
(S_E)_{\bullet,Y}
\end{pmatrix}
\geq0.
\tag{27}
]

Therefore

[
w_Y
===

K
\begin{pmatrix}
0\
(S_E)_{\bullet,Y}
\end{pmatrix}.
\tag{28}
]

Thus the virtual difference

[
[Y]-[T_Y]
]

is a nonnegative integral combination of AR-mesh relation columns rooted outside (E).

The desired monomorphism (24) should follow by “knitting” those mesh relations in an order that produces an actual short exact sequence

[
0\longrightarrow T_Y
\longrightarrow Y
\longrightarrow C_Y
\longrightarrow0.
\tag{29}
]

This gives a very concrete next target:

> A nonnegative combination of AR-mesh columns, vanishing on the approximation vertices (E), can be ordered into an actual approximation monomorphism.

The dual ordering gives the epimorphism needed on the submodule side.

This is much narrower than the earlier arbitrary Schur-complement coordinate problem.

---

# 6. The resulting pure matrix version of OP

Assuming the numerical characterization (19)–(20), OP becomes

[
\boxed{
\sum_{\substack{E\subseteq\mathsf X\
H_{E,E}^{-1}H_{E,E^c}\geq0\
H/H_{E,E}\geq0}}
q^{|E|}
=======

\sum_{\substack{E\subseteq\mathsf X\
H_{E^c,E}H_{E,E}^{-1}\geq0\
H/H_{E,E}\geq0}}
q^{|E|},
}
\tag{30}
]

with unimodularity included on both sides.

The right-hand family for (H) is the left-hand family for (H^T). Thus OP would follow from

[
\boxed{
Q_{\mathrm{num}}(H,q)=Q_{\mathrm{num}}(H^T,q)
}
\tag{31}
]

for Hom matrices of representation-finite module categories.

This is a genuine principal-pivot reciprocity statement.

---

# 7. The AR-mesh form of the matrix conditions

Let (C=E^c). Block inversion gives

[
K_{C,C}=S_E^{-1}.
\tag{32}
]

It also gives

[
U_E
===

-K_{E,C}(K_{C,C})^{-1},
\tag{33}
]

and

[
CA^{-1}
=======

-(K_{C,C})^{-1}K_{C,E}.
\tag{34}
]

Therefore quotient-numerical admissibility becomes

[
(K_{C,C})^{-1}\geq0
\tag{35}
]

and

[
-K_{E,C}(K_{C,C})^{-1}\geq0.
\tag{36}
]

Submodule-numerical admissibility becomes

[
(K_{C,C})^{-1}\geq0
\tag{37}
]

and

[
-(K_{C,C})^{-1}K_{C,E}\geq0.
\tag{38}
]

So both sides use the same Green matrix

[
(K_{C,C})^{-1}.
]

They differ only by whether the boundary mesh incidence is applied on the left or on the right.

This is exactly the shape one would expect for a reversible AR-mesh pivot.

---

# 8. Why an arbitrary (P)-matrix theorem is insufficient

The matrix reciprocity in (31) is false for arbitrary nonnegative unimodular matrices—even when every principal minor is positive.

For example, take

[
M=
\begin{pmatrix}
6&9&5\
0&1&0\
1&0&1
\end{pmatrix}.
\tag{39}
]

It has determinant (1), and all its principal minors are positive. Nevertheless, the two numerical polynomials are

[
1+2q+q^2+q^3
]

and

[
1+2q+2q^2+q^3.
]

Thus ordinary (P)-matrix or linear-complementarity theory cannot prove OP by itself.

Conversely, the Hom matrix of a representation-finite category need not be a (P)-matrix. For the selfinjective radical-square-zero Nakayama algebra on the two-cycle, the corner indexed by its two projectives is

[
\begin{pmatrix}
1&1\
1&1
\end{pmatrix},
]

which is singular.

What is special is not generic positivity of principal minors. It is the AR-mesh form (25)–(26) of (H^{-1}).

Closed subsets always avoid the bad corners: Theorems 1–2 show that their principal Hom matrices are unimodular.

---

# 9. The full composition-level version

The Hom matrix is only the scalar shadow of a more intrinsic matrix problem.

Let (\mathcal B) be one of the subquotient hulls from the earlier reduction. Let (P) be a basic projective generator and (I) a basic injective cogenerator.

Every object (X\in\mathcal B) is the image of a matrix morphism

[
P^a\longrightarrow I^b:
\tag{40}
]

take a projective cover (P^a\twoheadrightarrow X), an injective envelope (X\hookrightarrow I^b), and compose.

The relevant matrix bimodule is

[
\mathbb M=\operatorname{Hom}_{\mathcal B}(P,I),
\tag{41}
]

which is naturally the dual of the endomorphism algebra of (P), up to the side convention.

### Proposition 9.1

An additive subcategory (\mathcal C) containing all injectives is quotient-closed if and only if its indecomposable image types are closed under postcomposition

[
P^a\xrightarrow{m}I^b
\xrightarrow{\alpha}I^c.
\tag{42}
]

An additive subcategory (\mathcal D) containing all projectives is submodule-closed if and only if its image types are closed under precomposition

[
P^c\xrightarrow{\beta}P^a
\xrightarrow{m}I^b.
\tag{43}
]

### Reason

For the quotient side, every map (X\to I^c) extends across the embedding (X\hookrightarrow I^b), because (I^c) is injective. Thus every quotient of (X) can be represented as the image of a postcomposition.

Dually, every map (P^c\to X) lifts through (P^a\twoheadrightarrow X), because (P^c) is projective. Thus every submodule of (X) can be represented as the image of a precomposition.

So Boundary OP is precisely row-image closure versus column-image closure in the single dual bimodule (\mathbb M).

The Hom-matrix conditions above are obtained by replacing all composition spaces in this matrix problem by their dimensions.

---

# 10. An exact signed formula

The double-annihilator theorem also yields an exact inclusion–exclusion form that fits the principal-pivot approach.

For any finite closure operator (c),

[
\mathbf1_{c(E)=E}
=================

\sum_{E\subseteq F\subseteq c(E)}
(-1)^{|F|-|E|}.
\tag{44}
]

Since

[
E\subseteq F\subseteq c(E)
\quad\Longleftrightarrow\quad
c(E)=c(F),
]

we get

[
\boxed{
R_Q(A,q)
========

\sum_{\substack{E\subseteq F\
\operatorname{ann}_{\ell}I_E
============================

\operatorname{ann}_{\ell}I_F}}
(-1)^{|F|-|E|}q^{|E|},
}
\tag{45}
]

and

[
\boxed{
R_S(A,q)
========

\sum_{\substack{E\subseteq F\
\operatorname{ann}_{r}I_E
=========================

\operatorname{ann}_{r}I_F}}
(-1)^{|F|-|E|}q^{|E|}.
}
\tag{46}
]

Thus a pointwise bijection is unnecessary. It is enough to construct a transpose-compatible signed cancellation between constant-column-annihilator intervals and constant-row-annihilator intervals.

This is likely the appropriate way to handle block pivots whose intermediate Schur complements are not coordinate.

---

# 11. The two statements that would now prove OP

The attack has reduced to two specific assertions.

## A. Unimodular approximation theorem

For the Hom matrix of a representation-finite module category,

[
\begin{aligned}
E\text{ quotient-closed}
&\iff
H_{E,E}^{-1}H_{E,E^c}\geq0
\text{ and }
H/H_{E,E}\geq0,\
E\text{ submodule-closed}
&\iff
H_{E^c,E}H_{E,E}^{-1}\geq0
\text{ and }
H/H_{E,E}\geq0,
\end{aligned}
\tag{47}
]

with (H_{E,E}) unimodular.

The unproved direction is the AR-mesh knitting step from (28) to (29).

## B. Mesh principal-pivot reciprocity

For every matrix (H) whose inverse is the AR-mesh matrix of a representation-finite category,

[
\sum_{E\in\mathcal Q_{\mathrm{num}}(H)}
q^{|E|}
=======

\sum_{E\in\mathcal S_{\mathrm{num}}(H)}
q^{|E|}.
\tag{48}
]

The natural proof should pivot negative boundary entries through AR meshes. The common Green block

[
(K_{E^c,E^c})^{-1}
]

is retained, and a pivot exchanges one boundary mesh index for one boundary mesh index. Hence cardinality preservation is built into the matrix operation.

The low-corank calculations are exactly the first instances:

* one boundary entry: ordinary mesh rotation;
* two interacting entries: path–fork compensation;
* shortcut overlap: Schur-complement cancellation.

---

## Current assessment

This looks more promising than the previous derived-normalization route for two reasons.

First, the scalar criterion is unexpectedly exact in every substantial test, including the nonpalindromic commutative-diamond example. If the unimodular approximation lemma is true, quotient and submodule closure are determined by the Hom matrix and not by additional choices of relations.

Second, the remaining symmetry is visibly a principal-pivot symmetry of the AR mesh matrix

[
H^{-1},
]

rather than an unspecified mutation of derived objects.

The conjecture is still not proved. The next decisive step is to prove the AR-mesh knitting implication

[
H([Y]-[T_Y])\geq0,\qquad
H_{E,*}([Y]-[T_Y])=0
\quad\Longrightarrow\quad
T_Y\hookrightarrow Y.
]

That would turn the experimentally exact matrix characterization into a theorem and reduce OP completely to the mesh principal-pivot identity.
