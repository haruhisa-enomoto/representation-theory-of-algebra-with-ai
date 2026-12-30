Date: 2026-07-14T19:49:28+09:00
Agent: chatgpt-absorbed
Type: theory
Campaign: independent OP global-mechanism audit source
Source installment: 7 of 9 (owner-provided ChatGPT web transcript)
Import-format notice: Mathematical display delimiters and escapes are preserved as supplied; this wrapper records provenance, not certification.

# A rank-independent reduction to one boundary pivot

I pushed the global route further. There is still one missing pivot theorem, but the problem now admits an exact induction on the number of indecomposables. It does not require proving coefficients successively.

There is also an important correction: the previously proposed equality of derived thick subcategories is too strong. The required operation must include a mutation.

---

## 1. Plain derived straightening is already false for (A_2)

Let

[
A=k(1\longrightarrow2)
]

with indecomposables ordered as

[
X_0=S_1,\qquad X_1=P_1,\qquad X_2=S_2.
]

Its Auslander algebra is

[
\Gamma
======

k(0\longrightarrow1\longrightarrow2)/
(\text{length-two path}),
]

up to the harmless choice of opposite convention. Its Cartan matrix is

[
C=
\begin{pmatrix}
1&0&0\
1&1&0\
0&1&1
\end{pmatrix}.
]

The subcategory

[
\mathcal C=\operatorname{add}{S_1,P_1}
]

is quotient-closed. The corresponding coordinate quotient is the simple projective right module

[
B_{\mathcal C}
==============

\Gamma/\Gamma(e_0+e_1)\Gamma
\simeq e_2\Gamma.
]

Therefore

[
R\operatorname{Hom}*\Gamma(B*{\mathcal C},\Gamma)
\simeq \Gamma e_2.
]

As a left module,

[
[\Gamma e_2]
============

[{}*\Gamma S_1]+[{}*\Gamma S_2]
]

in (K_0(\Gamma\text{-mod})): this is the last row of (C).

Hence

[
K_0!\left(
R\operatorname{Hom}*\Gamma
(\operatorname{thick}B*{\mathcal C},\Gamma)
\right)
 =======

\mathbb Z\bigl([S_1]+[S_2]\bigr).
]

This is not a coordinate rank-one subgroup

[
\mathbb Z[S_i].
]

Consequently, there is no subset (F) with one surviving vertex such that

[
R\operatorname{Hom}*\Gamma
(\operatorname{thick}B*{\mathcal C},\Gamma)
===========================================

\operatorname{thick}B_F.
]

Thus the earlier proposed equality

[
\mathbf D_\Gamma(\operatorname{thick}B_E)
=========================================

\operatorname{thick}B_{E^\dagger}
]

cannot be the final theorem. The dual subcategory must first be mutated through its perpendicular or Bongartz complement. This is exactly what the low-corank mesh pivots were doing implicitly.

---

# 2. The subquotient hull of a quotient-closed subcategory

Let (\mathcal A) be any Hom-finite finite-length abelian category having only finitely many indecomposable objects.

For an additive subcategory (\mathcal C), write

[
\operatorname{Sub}\mathcal C
]

for the additive subcategory formed by all subobjects of finite direct sums of objects in (\mathcal C), and define (\operatorname{Fac}\mathcal C) dually.

## Proposition 2.1

If (\mathcal C) is quotient-closed, then

[
\mathcal B=\operatorname{Sub}\mathcal C
]

is closed under both subobjects and quotients.

### Proof

Closure under subobjects is built into the definition.

Let (L\in\mathcal B), so that

[
L\hookrightarrow C
]

for some (C\in\operatorname{add}\mathcal C). Suppose

[
L\twoheadrightarrow N
]

has kernel (K). Then (K\subseteq C), and

[
L/K\hookrightarrow C/K.
]

Since (\mathcal C) is quotient-closed,

[
C/K\in\operatorname{add}\mathcal C.
]

Therefore (N=L/K) lies in (\operatorname{Sub}\mathcal C). ∎

Dually:

## Proposition 2.2

If (\mathcal D) is submodule-closed, then

[
\mathcal B=\operatorname{Fac}\mathcal D
]

is closed under both subobjects and quotients.

A full additive subcategory closed under both subobjects and quotients is an abelian category with the inherited kernels and cokernels. Since it has finitely many indecomposable objects, it is equivalent to the module category of another representation-finite finite-dimensional algebra.

Call such a subcategory **subquotient-closed**.

---

## 3. The hull identifies the boundary condition

Let

[
\mathcal B=\operatorname{Sub}\mathcal C
]

for quotient-closed (\mathcal C).

Every injective object (I) of the internal abelian category (\mathcal B) belongs to (\mathcal C). Indeed, (I) embeds into an object of (\operatorname{add}\mathcal C), and this embedding splits in (\mathcal B).

Conversely, suppose that (\mathcal B) is subquotient-closed and that

[
\operatorname{Inj}\mathcal B\subseteq\mathcal C\subseteq\mathcal B,
]

where (\mathcal C) is quotient-closed inside (\mathcal B). Every object of (\mathcal B) embeds into an injective object of (\mathcal B), hence

[
\operatorname{Sub}\mathcal C=\mathcal B.
]

Therefore:

[
\boxed{
\operatorname{Sub}\mathcal C=\mathcal B
\iff
\mathcal C\text{ is quotient-closed in }\mathcal B
\text{ and }
\operatorname{Inj}\mathcal B\subseteq\mathcal C.
}
\tag{3.1}
]

Dually,

[
\boxed{
\operatorname{Fac}\mathcal D=\mathcal B
\iff
\mathcal D\text{ is submodule-closed in }\mathcal B
\text{ and }
\operatorname{Proj}\mathcal B\subseteq\mathcal D.
}
\tag{3.2}
]

This gives a unique hull for every closed subcategory.

---

# 4. Möbius reduction to the boundary conjecture

Let (\mathfrak B(\mathcal A)) be the finite poset of subquotient-closed additive subcategories of (\mathcal A).

For (\mathcal B\in\mathfrak B(\mathcal A)), define

[
Q^\partial_{\mathcal B}(q)
==========================

\sum_{\substack{
\mathcal C\subseteq\mathcal B\
\mathcal C\text{ quotient-closed}\
\operatorname{Inj}\mathcal B\subseteq\mathcal C}}
q^{|\operatorname{ind}\mathcal C|}
\tag{4.1}
]

and

[
S^\partial_{\mathcal B}(q)
==========================

\sum_{\substack{
\mathcal D\subseteq\mathcal B\
\mathcal D\text{ submodule-closed}\
\operatorname{Proj}\mathcal B\subseteq\mathcal D}}
q^{|\operatorname{ind}\mathcal D|}.
\tag{4.2}
]

The hull decomposition gives the exact identities

[
\boxed{
R_Q(\mathcal A,q)
=================

\sum_{\mathcal B\in\mathfrak B(\mathcal A)}
Q^\partial_{\mathcal B}(q),
}
\tag{4.3}
]

and

[
\boxed{
R_S(\mathcal A,q)
=================

\sum_{\mathcal B\in\mathfrak B(\mathcal A)}
S^\partial_{\mathcal B}(q).
}
\tag{4.4}
]

This is a zeta transform on the finite poset (\mathfrak B(\mathcal A)). Hence Möbius inversion gives:

## Theorem 4.1: Boundary reduction

The following statements are equivalent.

1. OP holds for every representation-finite algebra.
2. For every finite representation-finite abelian category (\mathcal B),

   [
   \boxed{
   Q^\partial_{\mathcal B}(q)
   ==========================

   S^\partial_{\mathcal B}(q).
   }
   \tag{4.5}
   ]

Thus it is enough to prove the apparently stronger statement:

> The quotient-closed additive cogenerating subcategories and the submodule-closed additive generating subcategories have the same rank polynomial.

This is a genuine induction on the number of indecomposables. Once the boundary identity is proved for (\mathcal B), all proper subquotient hulls have already been handled.

---

# 5. All boundary candidates lie in one Boolean cube

Fix a finite abelian category (\mathcal B), and put

[
n=|\operatorname{ind}\mathcal B|,
\qquad
s=|\operatorname{Sim}\mathcal B|.
]

There are exactly (s) indecomposable projectives and (s) indecomposable injectives. Put

[
\Omega
======

\operatorname{ind}\mathcal B
\setminus
\operatorname{ind}\operatorname{Inj}\mathcal B.
]

Then

[
|\Omega|=n-s.
]

Auslander–Reiten translation gives a bijection

[
\tau^{-1}:
\Omega
\longrightarrow
\operatorname{ind}\mathcal B
\setminus
\operatorname{ind}\operatorname{Proj}\mathcal B.
\tag{5.1}
]

For (R\subseteq\Omega), define

[
\mathcal C_R
============

\operatorname{add}
\bigl(
\operatorname{ind}\operatorname{Inj}\mathcal B
\cup R
\bigr)
\tag{5.2}
]

and

[
\mathcal D_R
============

\operatorname{add}
\bigl(
\operatorname{ind}\operatorname{Proj}\mathcal B
\cup\tau^{-1}R
\bigr).
\tag{5.3}
]

Then

[
|\operatorname{ind}\mathcal C_R|
================================

# s+|R|

|\operatorname{ind}\mathcal D_R|.
\tag{5.4}
]

Every boundary candidate occurs uniquely in this way. Consequently,

[
\boxed{
Q^\partial_{\mathcal B}(q)
==========================

q^s
\sum_{R\subseteq\Omega}
\mathbf 1_{\mathcal C_R\text{ quotient-closed}}
q^{|R|},
}
\tag{5.5}
]

and

[
\boxed{
S^\partial_{\mathcal B}(q)
==========================

q^s
\sum_{R\subseteq\Omega}
\mathbf 1_{\mathcal D_R\text{ submodule-closed}}
q^{|R|}.
}
\tag{5.6}
]

Hence the entire boundary conjecture concerns two Boolean predicates on the same cube (2^\Omega), with exactly the same Hamming-weight statistic.

This is already a rank-independent formulation.

---

# 6. Interpretation by exact structures

There is an even more symmetric interpretation of the same Boolean cube.

For every noninjective (X\in\Omega), write the almost split sequence beginning at (X) as

[
\delta_X:
\qquad
0\longrightarrow X
\longrightarrow E_X
\longrightarrow\tau^{-1}X
\longrightarrow0.
\tag{6.1}
]

Because (\mathcal B) is of finite representation type, ambient sub-exact structures on its underlying additive category are determined by subsets of the almost split sequences. One way to see this is through contravariant defects:

* the defect category is a finite-length category;
* its simple objects are the defects of the almost split sequences;
* a sub-exact structure corresponds to a Serre subcategory of the defect category;
* such a Serre subcategory is determined by its subset of simple objects.

For (R\subseteq\Omega), let (\mathcal E_R) be the exact structure generated by

[
{\delta_X\mid X\in\Omega\setminus R}.
\tag{6.2}
]

Then

[
\boxed{
\operatorname{Inj}(\mathcal B,\mathcal E_R)
===========================================

\mathcal C_R,
}
\tag{6.3}
]

and

[
\boxed{
\operatorname{Proj}(\mathcal B,\mathcal E_R)
============================================

\mathcal D_R.
}
\tag{6.4}
]

Indeed, removing (\delta_X) makes (X) relatively injective, while it simultaneously makes its endpoint (\tau^{-1}X) relatively projective.

Therefore the boundary conjecture becomes:

## Exact-structure form of Boundary OP

Among the (2^{n-s}) exact structures (\mathcal E_R),

[
\boxed{
\sum_{\substack{R\subseteq\Omega\
\operatorname{Inj}(\mathcal E_R)
\text{ quotient-closed}}}
q^{|R|}
 =======

\sum_{\substack{R\subseteq\Omega\
\operatorname{Proj}(\mathcal E_R)
\text{ submodule-closed}}}
q^{|R|}.
}
\tag{6.5}
]

This is particularly attractive because the two sides are now properties of the injective and projective objects of the **same exact structures**.

No ranks are being treated separately.

---

# 7. Why ordinary (\tau^{-1}) is not the required bijection

The preceding formulation might suggest that

[
\mathcal C_R\longmapsto\mathcal D_R
]

works pointwise. It does not.

Consider

[
\Lambda
 =======

k\left(
0\xrightarrow{a}1\xrightarrow{b}2
\right)/(ba).
]

Its indecomposables are

[
S_0,\quad S_1,\quad S_2,\quad M_{01},\quad M_{12},
]

where (M_{01}) and (M_{12}) are the two arrow modules.

The projective objects are

[
M_{01},\quad M_{12},\quad S_2,
]

and the injective objects are

[
S_0,\quad M_{01},\quad M_{12}.
]

The AR translation satisfies

[
\tau S_0=S_1,\qquad
\tau S_1=S_2.
\tag{7.1}
]

Now let

[
\mathcal C
==========

\operatorname{add}
{S_0,S_1,M_{01},M_{12}}
=======================

\operatorname{mod}\Lambda\setminus{S_2}.
]

This is quotient-closed and contains every injective. It corresponds to

[
R={S_1}.
]

The pointwise AR candidate is

[
\mathcal D_R
============

\operatorname{add}
{S_0,S_2,M_{01},M_{12}}
=======================

\operatorname{mod}\Lambda\setminus{S_1}.
]

But this is not submodule-closed, because

[
S_1\hookrightarrow M_{01}.
]

The correct rank-four submodule-closed generating category is

[
\mathcal D
==========

# \operatorname{mod}\Lambda\setminus{S_0}

\operatorname{add}
{S_1,S_2,M_{01},M_{12}},
]

which corresponds to

[
R^\dagger={S_2}.
]

Thus the required pivot on the Boolean cube is

[
{S_1}\longmapsto{S_2}.
]

This is one more AR step than the naive relative projective–injective correspondence. It is exactly the phenomenon seen earlier in path–fork corrections: the first transpose can create a new boundary violation, and that violation must itself be pivoted.

---

# 8. A smaller support-spectrum problem

The boundary reduction can also be written using two canonical modules on the stable and costable categories.

Let (P) be a basic projective generator of (\mathcal B), and put

[
U=\operatorname{Hom}_{\mathcal B}(P,-).
]

## 8.1 The quotient-boundary module

Define

[
V_{\mathcal B}
==============

U/[\operatorname{Inj}\mathcal B](P,-).
\tag{8.1}
]

Thus

[
V_{\mathcal B}(X)
=================

\frac{\operatorname{Hom}_{\mathcal B}(P,X)}
{[\operatorname{Inj}\mathcal B](P,X)}.
\tag{8.2}
]

It vanishes on injectives and factors through the costable category

[
\overline{\mathcal B}
=====================

\mathcal B/[\operatorname{Inj}\mathcal B].
]

For

[
\mathcal C_R=\operatorname{Inj}\mathcal B\cup R,
]

one has

[
U/[\mathcal C_R](P,-)
\cong
V_{\mathcal B}/[R].
]

Hence quotient-closed boundary subcategories correspond exactly to distinct quotient supports of (V_{\mathcal B}).

---

## 8.2 The submodule-boundary module

Define

[
r_{\operatorname{Proj}}(X)
==========================

\bigcap_{\substack{P'\in\operatorname{Proj}\mathcal B\
f:X\to P'}}
\ker f
\tag{8.3}
]

and

[
W_{\mathcal B}(X)
=================

\operatorname{Hom}*{\mathcal B}
\bigl(P,r*{\operatorname{Proj}}(X)\bigr).
\tag{8.4}
]

Equivalently,

[
W_{\mathcal B}(X)
=================

\left{
u\in U(X)\ \middle|
f u=0
\text{ for every }f:X\to P',
\ P'\text{ projective}
\right}.
\tag{8.5}
]

This is the largest subfunctor of (U) which vanishes on all projectives. It factors through the stable category

[
\underline{\mathcal B}
======================

\mathcal B/[\operatorname{Proj}\mathcal B].
]

Submodule-closed boundary subcategories correspond exactly to distinct submodule supports of (W_{\mathcal B}).

If

[
\mathsf{QuotSupp}(V_{\mathcal B})
]

and

[
\mathsf{SubSupp}(W_{\mathcal B})
]

denote the two support families, then:

## Theorem 8.1

[
\boxed{
Q^\partial_{\mathcal B}(q)
==========================

q^n
\sum_{T\in\mathsf{QuotSupp}(V_{\mathcal B})}
q^{-|T|},
}
\tag{8.6}
]

and

[
\boxed{
S^\partial_{\mathcal B}(q)
==========================

q^n
\sum_{T\in\mathsf{SubSupp}(W_{\mathcal B})}
q^{-|T|}.
}
\tag{8.7}
]

Therefore Boundary OP is precisely

[
\boxed{
\sum_{T\in\mathsf{QuotSupp}(V_{\mathcal B})}z^{|T|}
===================================================

\sum_{T\in\mathsf{SubSupp}(W_{\mathcal B})}z^{|T|}.
}
\tag{8.8}
]

The important point is that (V_{\mathcal B}) and (W_{\mathcal B}) live on only

[
n-s
]

vertices. This is the first reduction which strictly decreases the ground set. The price is that one must retain the two boundary modules, not merely the stable category.

The radical-square-zero example above shows why: the costable category alone forgets the quotient

[
M_{12}\twoheadrightarrow S_1

]

coming from an injective object, while (V_{\mathcal B}) remembers it.

---

# 9. What remains of the relative-Serre construction

There is also a rigorous useful fact about the relative-Serre companion.

Let (\mathcal C) be quotient-closed, and let

[
t_{\mathcal C}:\mathcal B\longrightarrow\mathcal C
]

be the trace right adjoint. Let

[
i_{\mathcal C}:K^b(\mathcal C)\longrightarrow K^b(\mathcal B)
]

be inclusion, and define

[
j_{\mathcal C}
==============

\mathbb S_{\mathcal B}
i_{\mathcal C}
\mathbb S_{\mathcal C}^{-1}.
]

Then

[
t_{\mathcal C}\dashv j_{\mathcal C}
]

at the homotopy level.

## Proposition 9.1

For every (Y\in\mathcal C), the object (j_{\mathcal C}Y), viewed under

[
K^b(\mathcal B)
\simeq
K^b(\operatorname{proj}\Gamma_{\mathcal B}),
]

has cohomology concentrated in degree zero. Hence it is represented by a finite-projective-dimension (\Gamma_{\mathcal B})-module (J_{\mathcal C}(Y)).

Moreover,

[
J_{\mathcal C}(Y)(X)
\cong
\operatorname{Hom}*{\mathcal C}
(t*{\mathcal C}X,Y),
\tag{9.1}
]

and

[
\operatorname{Ext}^m_{\Gamma_{\mathcal B}}
\bigl(J_{\mathcal C}(Y),J_{\mathcal C}(Z)\bigr)
=0
\qquad(m>0).
\tag{9.2}
]

### Proof

For a stalk object (X\in\mathcal B),

[
\begin{aligned}
\operatorname{Hom}*{K^b(\mathcal B)}
(X,j*{\mathcal C}Y[m])
&\cong
\operatorname{Hom}*{K^b(\mathcal C)}
(t*{\mathcal C}X,Y[m]).
\end{aligned}
]

The right-hand side is zero for (m\neq0). Since the stalk objects (X) correspond to all indecomposable projective (\Gamma_{\mathcal B})-modules, this forces all cohomology of (j_{\mathcal C}Y) outside degree zero to vanish.

Full faithfulness of (j_{\mathcal C}) gives (9.2). ∎

Thus

[
J_{\mathcal C}
==============

\bigoplus_{Y\in\operatorname{ind}\mathcal C}
J_{\mathcal C}(Y)
]

is a canonical basic partial tilting module, generally of projective dimension at most two, with exactly

[
|\operatorname{ind}\mathcal C|
]

indecomposable summands.

It need not be projective. That is precisely why ordinary relative Serre does not directly produce a stalk subcategory of (\mathcal B).

---

# 10. The corrected all-rank pivot theorem

The remaining theorem can now be stated in three equivalent-looking forms.

## 10.1 Boolean-cube form

Construct a weight-preserving bijection

[
\rho_{\mathcal B}:
\left{
R\subseteq\Omega\mid
\mathcal C_R\text{ is quotient-closed}
\right}
\longrightarrow
\left{
R\subseteq\Omega\mid
\mathcal D_R\text{ is submodule-closed}
\right}
]

such that

[
|\rho_{\mathcal B}(R)|=|R|.
\tag{10.1}
]

This proves Boundary OP and therefore full OP by Theorem 4.1.

---

## 10.2 Boundary-support form

Prove the single support identity

[
\sum_{T\in\mathsf{QuotSupp}(V_{\mathcal B})}z^{|T|}
===================================================

\sum_{T\in\mathsf{SubSupp}(W_{\mathcal B})}z^{|T|}.
\tag{10.2}
]

This is weaker than constructing (\rho_{\mathcal B}), but sufficient.

---

## 10.3 Bongartz–Serre mutation form

For a quotient-closed (E), let

[
B_E=\Gamma/\Gamma e_E\Gamma.
]

Instead of demanding that

[
R\operatorname{Hom}_\Gamma(B_E,\Gamma)
]

already be coordinate, mutate this partial presilting object through its canonical Bongartz complement. The required statement is:

> The reduced object is a left coordinate quotient (B_F), where (F) is submodule-closed, and the mutation preserves the number of indecomposable summands of the partial object.

Since

[
B_E
]

has (n-|E|) indecomposable summands, the coordinate endpoint (B_F) must satisfy

[
n-|F|=n-|E|,
]

hence

[
|F|=|E|.
]

Inverse mutation would recover (E).

This version avoids the (K_0) obstruction from Section 1 because the mutation changes the embedded thick subcategory; plain derived duality does not.

---

# 11. The concrete next lemma

The most economical next target is now a boundary principal-pivot lemma.

For (R\subseteq\Omega), collect all factorization maps

[
\bigoplus_{Y\in\mathcal C_R}
\operatorname{Hom}(P(X),Y)
\otimes
\operatorname{Hom}(Y,X)
\longrightarrow
\operatorname{Hom}(P(X),X)
\tag{11.1}
]

for (X\notin\mathcal C_R).

The distinguished vector is the projective-cover map

[
\pi_X:P(X)\twoheadrightarrow X.
]

Quotient closure says that (\pi_X) is outside the image for every such (X).

On the other side, collect the transpose factorization maps for

[
X\hookrightarrow I(X).
]

Nakayama pairings identify the two systems after the projective and injective boundary blocks are included. A lexicographic principal-pivot transform should exchange one active AR defect at a time.

The necessary assertions are:

1. Every pivot replaces one AR index by one AR index, so (|R|) is preserved.
2. The process terminates; the radical filtration gives the natural candidate for a decreasing potential.
3. Transposing the factorization system reverses the pivots.
4. The terminal right-normal forms are exactly the quotient-closed (\mathcal C_R).
5. The terminal left-normal forms are exactly the submodule-closed (\mathcal D_R).

The radical-square-zero example performs the pivot

[
{S_1}\rightsquigarrow{S_2}.
]

The codimension-two mesh rotation and the codimension-three path–fork cancellation are exactly the first two nontrivial principal minors of this same global elimination.

For Weak OP, the pivot need not preserve (|R|); a sign-reversing or ungraded cancellation on the Boolean cube is enough. Strong OP is the homogeneous form of the same theorem.

---

# Current position

The conjecture has now been reduced, without reference to individual coefficients, to the following strictly smaller boundary problem:

[
\boxed{
\text{quotient supports of }
V_{\mathcal B}
\text{ and submodule supports of }
W_{\mathcal B}
\text{ have the same }f\text{-vector}.
}
]

Equivalently, it is one weight-preserving pivot theorem on the Boolean cube of exact structures of (\mathcal B).

The earlier derived idea remains relevant, but the correct operation is

[
\text{derived duality}
\quad+\quad
\text{Bongartz/perpendicular mutation},
]

not derived duality alone. This is now the route I would pursue rather than computing (a_4,a_5,\ldots) separately.

## Proposed ledger changes

- None directly. This source installment requires coordinator audit; consolidate only through the later audit and synchronization package.
