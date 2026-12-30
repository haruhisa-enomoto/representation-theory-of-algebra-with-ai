# A sharper all-rank target: signed defect cancellation

The latest test produced both progress and an important correction. A tempting strengthening—equality of the entire distribution of boundary violations—is false already for hereditary type (D_4). However, exactly the alternating combination needed for OP still agrees in every rank.

This indicates that the final argument should be a **signed cancellation**, not a bijection preserving every local defect statistic. That is substantially weaker than the long-pivot unique-source/unique-sink theorem and avoids several of its hardest requirements.

I do not yet have the final cancellation involution, so this is not a complete proof. But the remaining statement is now quite precise.

---

## 1. Boundary violations

Let (\mathcal B) be a representation-finite abelian category, and put

[
s=|\operatorname{Sim}\mathcal B|,
\qquad
\Omega
======

\operatorname{ind}\mathcal B
\setminus
\operatorname{ind}\operatorname{Inj}\mathcal B.
]

For (R\subseteq\Omega), define

[
\mathcal I_R
============

\operatorname{add}
\bigl(\operatorname{Inj}\mathcal B\cup R\bigr)
]

and

[
\mathcal P_R
============

\operatorname{add}
\bigl(
\operatorname{Proj}\mathcal B\cup\tau^{-1}R
\bigr).
]

Define the quotient-violation set

[
V_Q(R)
======

\left{
X\in\Omega\setminus R
\ \middle|
X\in\operatorname{Fac}\mathcal I_R
\right},
\tag{1.1}
]

and the submodule-violation set

[
V_S(R)
======

\left{
X\in\Omega\setminus R
\ \middle|
\tau^{-1}X\in\operatorname{Sub}\mathcal P_R
\right}.
\tag{1.2}
]

Then

[
\mathcal I_R\text{ is quotient-closed}
\iff
V_Q(R)=\varnothing,
\tag{1.3}
]

and

[
\mathcal P_R\text{ is submodule-closed}
\iff
V_S(R)=\varnothing.
\tag{1.4}
]

Consequently, the two boundary polynomials are

[
Q^\partial_{\mathcal B}(q)
==========================

q^s
\sum_{R\subseteq\Omega}
\mathbf 1_{V_Q(R)=\varnothing},q^{|R|}
\tag{1.5}
]

and

[
S^\partial_{\mathcal B}(q)
==========================

q^s
\sum_{R\subseteq\Omega}
\mathbf 1_{V_S(R)=\varnothing},q^{|R|}.
\tag{1.6}
]

---

## 2. Exact inclusion–exclusion

For every finite set (V),

[
\mathbf 1_{V=\varnothing}
=========================

\sum_{T\subseteq V}(-1)^{|T|}.
\tag{2.1}
]

Therefore

[
Q^\partial_{\mathcal B}(q)
==========================

q^s
\sum_{R\subseteq\Omega}
q^{|R|}
\sum_{T\subseteq V_Q(R)}
(-1)^{|T|},
\tag{2.2}
]

and

[
S^\partial_{\mathcal B}(q)
==========================

q^s
\sum_{R\subseteq\Omega}
q^{|R|}
\sum_{T\subseteq V_S(R)}
(-1)^{|T|}.
\tag{2.3}
]

This gives a completely rank-independent reformulation.

For disjoint (R,T\subseteq\Omega), put

[
X_T=\bigoplus_{X\in T}X.
]

Because (\operatorname{Fac}\mathcal I_R) is additive,

[
T\subseteq V_Q(R)
\iff
X_T\in\operatorname{Fac}\mathcal I_R.
\tag{2.4}
]

Likewise,

[
T\subseteq V_S(R)
\iff
\tau^{-1}X_T
\in
\operatorname{Sub}\mathcal P_R.
\tag{2.5}
]

Define

[
\begin{aligned}
\mathfrak M_Q(k,t)
==================

\biggl{
(R,T)\ \biggm|
& R,T\subseteq\Omega,\quad R\cap T=\varnothing,\
& |R|=k,\quad |T|=t,\
& X_T\in\operatorname{Fac}\mathcal I_R
\biggr},
\end{aligned}
\tag{2.6}
]

and

[
\begin{aligned}
\mathfrak M_S(k,t)
==================

\biggl{
(R,T)\ \biggm|
& R,T\subseteq\Omega,\quad R\cap T=\varnothing,\
& |R|=k,\quad |T|=t,\
& \tau^{-1}X_T\in\operatorname{Sub}\mathcal P_R
\biggr}.
\end{aligned}
\tag{2.7}
]

Then the coefficient difference is exactly

[
\boxed{
[q^{s+k}]
\left(
Q^\partial_{\mathcal B}(q)
--------------------------

S^\partial_{\mathcal B}(q)
\right)
=======

\sum_{t\geq0}
(-1)^t
\left(
|\mathfrak M_Q(k,t)|
--------------------

|\mathfrak M_S(k,t)|
\right).
}
\tag{2.8}
]

Thus Boundary OP, and hence full OP, follows from a signed cancellation on these marked factorization configurations.

---

## 3. The stronger defect-distribution identity is false

It was natural to conjecture the stronger identity

[
\sum_{R\subseteq\Omega}
u^{|R|}v^{|V_Q(R)|}
\stackrel{?}{=}
\sum_{R\subseteq\Omega}
u^{|R|}v^{|V_S(R)|}.
\tag{3.1}
]

This held in all of the earlier examples, including:

* linearly oriented (A_n);
* several asymmetric Nakayama algebras;
* the fork algebra;
* the commutative diamond algebra.

But it fails for hereditary type (D_4).

Take the quiver

[
\xymatrix{
&1\
0\ar[ur]\ar[r]\ar[dr]&2\
&3
}
]

with the central vertex (0) a source.

Write (C_J) for the thin representation supported on

[
{0}\cup J,
\qquad J\subseteq{1,2,3},
]

and let (H) denote the highest-root indecomposable with dimension vector

[
(2,1,1,1).
]

Then

[
\operatorname{Proj}\mathcal B
=============================

{C_{123},S_1,S_2,S_3},
]

[
\operatorname{Inj}\mathcal B
============================

{C,C_1,C_2,C_3},
]

and

[
\Omega
======

{S_1,S_2,S_3,C_{12},C_{13},C_{23},C_{123},H}.
]

The inverse AR translation is

[
\begin{aligned}
\tau^{-1}S_1&=C_{23},&
\tau^{-1}S_2&=C_{13},&
\tau^{-1}S_3&=C_{12},\
\tau^{-1}C_{12}&=C_3,&
\tau^{-1}C_{13}&=C_2,&
\tau^{-1}C_{23}&=C_1,\
\tau^{-1}C_{123}&=H,&
\tau^{-1}H&=C.
\end{aligned}
\tag{3.2}
]

A direct exact calculation using all Hom-spaces—including the two-dimensional central space of (H)—gives the same zero-violation enumerator on both sides:

[
\boxed{
1+7u+18u^2+25u^3+23u^4+16u^5+9u^6+4u^7+u^8.
}
\tag{3.3}
]

So Boundary OP holds in every rank for this (D_4) example.

However, if

[
D_Q(u,v)
========

\sum_{R\subseteq\Omega}
u^{|R|}v^{|V_Q(R)|},
\qquad
D_S(u,v)
========

\sum_{R\subseteq\Omega}
u^{|R|}v^{|V_S(R)|},
]

then

[
\boxed{
D_Q(u,v)-D_S(u,v)
=================

uv(u+1)(u+v)(v-1)
\bigl(3u^2+2uv+2u+v\bigr).
}
\tag{3.4}
]

Thus

[
D_Q(u,0)=D_S(u,0),
]

which is precisely the desired zero-violation equality, but

[
D_Q(u,v)\neq D_S(u,v)
]

in general.

This rules out several over-strong strategies:

* preserving the number of violations;
* preserving the size of the minimal closure basis;
* bijecting marked configurations separately for every (t);
* using a fixed permutation of the boundary vertices;
* requiring every local pivot to stay inside the hereditary locus.

The (D_4) example says that different defect multiplicities must cancel with alternating signs.

---

## 4. The correct signed object

Introduce a sign on the disjoint union

[
\mathfrak M(k)
==============

\biggl(
\coprod_{t\geq0}{Q}\times\mathfrak M_Q(k,t)
\biggr)
\sqcup
\biggl(
\coprod_{t\geq0}{S}\times\mathfrak M_S(k,t)
\biggr)
]

by

[
\operatorname{sgn}(Q,R,T)=(-1)^{|T|},
]

[
\operatorname{sgn}(S,R,T)=-(-1)^{|T|}.
\tag{4.1}
]

Then

[
[q^{s+k}]
\left(
Q^\partial_{\mathcal B}(q)
--------------------------

S^\partial_{\mathcal B}(q)
\right)
=======

\sum_{\xi\in\mathfrak M(k)}
\operatorname{sgn}(\xi).
\tag{4.2}
]

Therefore a sufficient all-rank theorem is:

## Signed block-cancellation lemma

For every (k), there is a fixed-point-free involution

[
\Theta_k:\mathfrak M(k)\longrightarrow\mathfrak M(k)
]

such that

[
\operatorname{sgn}(\Theta_k\xi)
===============================

-\operatorname{sgn}(\xi).
\tag{4.3}
]

The involution must preserve (|R|=k), but it is allowed to act in either of two ways:

1. move from the quotient side to the submodule side while preserving the parity of (|T|); or
2. remain on the same side while changing the parity of (|T|).

That second possibility is exactly what was missing from the USO and marked-bijection approaches. It permits surplus kernel summands and noncoordinate Schur complements to cancel internally instead of forcing them to become a new boundary subset.

If this lemma holds, then

[
Q^\partial_{\mathcal B}(q)=S^\partial_{\mathcal B}(q)
]

for every (\mathcal B), and the subquotient-hull decomposition gives

[
R_Q(A,q)=R_S(A,q).
]

---

## 5. Approximation matrices give the candidate involution

For ((R,T)\in\mathfrak M_Q(k,t)), the canonical evaluation morphism is epic:

[
\varepsilon_{R,T}:
\bigoplus_{Y\in\operatorname{ind}\mathcal I_R}
Y\otimes_k
\operatorname{Hom}_{\mathcal B}(Y,X_T)
\longrightarrow
X_T.
\tag{5.1}
]

Replace it by its right-minimal version:

[
0\longrightarrow
K_{R,T}
\longrightarrow
I_{R,T}
\xrightarrow{\varepsilon_{R,T}^{\min}}
X_T
\longrightarrow0,
\qquad
I_{R,T}\in\operatorname{add}\mathcal I_R.
\tag{5.2}
]

The corresponding submodule condition is a left-minimal monomorphism

[
\tau^{-1}X_T
\longrightarrow
P_{R',T'}
\in\operatorname{add}\mathcal P_{R'}.
\tag{5.3}
]

Nakayama pairing and AR duality transpose the factorization matrices in (5.2) and (5.3). At the matrix level, Gaussian pivoting is reversible. There are then two cases.

### Balanced case

If the new part of (K_{R,T}) consists of exactly (t) distinct coordinate indecomposables, the transpose gives an (S)-marked pair. This is the cross-side cancellation

[
(Q,R,T)\longleftrightarrow(S,R',T')
]

with

[
|R'|=|R|,
\qquad
|T'|\equiv |T|\pmod2.
]

The old corank-two mesh rotation and part of the corank-three path–fork calculation are instances of this case.

### Surplus case

If the kernel has an additional indecomposable block, or two pivot routes collide, one should not force the result into an (S)-coordinate configuration. Instead, choose the first surplus block in a fixed radical-compatible order and toggle the corresponding marked defect:

[
(Q,R,T)
\longleftrightarrow
(Q,R,T\triangle{Z}),
\tag{5.4}
]

or dually on the (S)-side.

This changes (|T|) by one and hence reverses the sign. It is the global analogue of the path–fork and shortcut corrections already seen at corank three.

The remaining technical theorem is to show that every unbalanced block admits such a canonical toggle and that applying the same rule again returns to the original configuration.

---

## 6. A chain-complex formulation

For fixed (k), define

[
C_{Q,k}^t
=========

k\bigl[\mathfrak M_Q(k,t)\bigr],
\qquad
C_{S,k}^t
=========

k\bigl[\mathfrak M_S(k,t)\bigr].
\tag{6.1}
]

For fixed (R), the marked subsets (T\subseteq V_Q(R)) form a Boolean simplex. Thus

[
C_{Q,k}^\bullet
===============

\bigoplus_{\substack{R\subseteq\Omega\|R|=k}}
K^\bullet(V_Q(R)),
\tag{6.2}
]

where (K^\bullet(V)) is the augmented Boolean Koszul complex on (V). Its Euler characteristic is

[
\chi K^\bullet(V)
=================

\begin{cases}
1,&V=\varnothing,\
0,&V\neq\varnothing.
\end{cases}
]

Hence

[
\chi(C_{Q,k}^\bullet)
=====================

#{R:|R|=k,\ V_Q(R)=\varnothing},
\tag{6.3}
]

and similarly

[
\chi(C_{S,k}^\bullet)
=====================

#{R:|R|=k,\ V_S(R)=\varnothing}.
\tag{6.4}
]

Thus one can replace an explicit signed involution by a grading-preserving chain homotopy equivalence

[
C_{Q,k}^\bullet
\simeq
C_{S,k}^\bullet.
\tag{6.5}
]

This formulation may be more natural. The Nakayama-transposed approximation matrices should define the chain map, while surplus pivot blocks should supply the contracting homotopies.

---

# Current assessment

The long-pivot USO conjecture was asking for much more than OP requires:

* a normal form for every admissible boundary point;
* heredity throughout every mutation path;
* termination;
* local confluence;
* uniqueness of source and sink.

The (D_4) calculation shows that a more flexible signed mechanism is necessary anyway. The best current target is therefore:

[
\boxed{
\text{construct a radical-compatible signed cancellation on marked
approximation blocks.}
}
]

Its balanced part is ordinary Nakayama transpose. Its unbalanced part toggles the first surplus defect and cancels internally. This mechanism is independent of rank, allows nonhereditary intermediate configurations, and is compatible with the known corank-two and corank-three calculations.

What remains unproved is the involutivity of that surplus-defect toggle for arbitrary approximation matrices. That is now the single local algebraic obstruction to completing this route.
