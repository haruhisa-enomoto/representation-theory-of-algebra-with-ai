# Representation-directed pivot: a Bruhat-interval model

Directedness does appear to simplify the problem in a genuinely new way. The evidence points to a statement much stronger than OP:

> For a connected representation-directed algebra (A), the common polynomial should be the reversed rank polynomial of a principal Bruhat interval.

More precisely, let

[
N=\left|\operatorname{ind}(\operatorname{mod}A)\right|.
]

The new conjectural formula is

[
\boxed{
R_Q(A,q)=R_S(A,q)
=================

q^N\sum_{u\leq w_A}q^{-\ell(u)}
}
\tag{1}
]

for a suitable element (w_A) of the finite Weyl group determined by the Dynkin tree class of the directed Auslander–Reiten quiver.

I will call (1) the **directed Bruhat formula**.

This is not another equivalent formulation of OP. It predicts the polynomial explicitly up to one Coxeter-group element, gives a rank-preserving nonlinear bijection, and imposes strong extra restrictions on the coefficients. It is independently falsifiable.

I have not yet proved the realization of (w_A) for every representation-directed algebra. But the formula is now proved in a substantial directed subclass, matches all directed examples tested, and reduces the general directed case to one local mesh–Bruhat lemma.

---

## 1. Why a Bruhat interval proves OP immediately

Let ((W,S)) be a finite Coxeter system and let (w\in W) have length (N). Write

[
P_{[e,w]}(t)=\sum_{u\leq w}t^{\ell(u)}.
]

Bruhat inversion gives a length-preserving isomorphism

[
[e,w]\longrightarrow[e,w^{-1}],
\qquad
u\longmapsto u^{-1}.
\tag{2}
]

Consequently,

[
P_{[e,w]}(t)=P_{[e,w^{-1}]}(t).
\tag{3}
]

The AR quiver of (A^{\operatorname{op}}) reverses the directed mesh window. Under the reduced-word model, this replaces the word for (w_A) by its reverse, hence replaces (w_A) by (w_A^{-1}). Therefore (1) would give

[
\begin{aligned}
R_S(A,q)
&=R_Q(A^{\operatorname{op}},q)\
&=q^N P_{[e,w_A^{-1}]}(q^{-1})\
&=q^N P_{[e,w_A]}(q^{-1})\
&=R_Q(A,q).
\end{aligned}
\tag{4}
]

No permutation of the indecomposable (A)-modules occurs.

---

# 2. The nonlinear bijection is supplied by sorting subwords

Fix a reduced expression

[
\mathbf w=s_{i_1}s_{i_2}\cdots s_{i_N}
\tag{5}
]

of (w).

For each (u\leq w), the subword property gives at least one reduced subword of (\mathbf w) representing (u). Among these supports there is:

* a lexicographically first support (L_{\mathbf w}(u));
* a lexicographically last support (R_{\mathbf w}(u)).

Both have cardinality

[
|L_{\mathbf w}(u)|
==================

# |R_{\mathbf w}(u)|

\ell(u).
\tag{6}
]

Taking complements gives two families

[
\mathcal F_L(\mathbf w)
=======================

\left{
[N]\setminus L_{\mathbf w}(u)
\mid u\leq w
\right},
\tag{7}
]

and

[
\mathcal F_R(\mathbf w)
=======================

\left{
[N]\setminus R_{\mathbf w}(u)
\mid u\leq w
\right}.
\tag{8}
]

They have the same cardinality enumerator:

[
\sum_{E\in\mathcal F_L(\mathbf w)}q^{|E|}
=========================================

# \sum_{u\leq w}q^{N-\ell(u)}

\sum_{E\in\mathcal F_R(\mathbf w)}q^{|E|}.
\tag{9}
]

The bijection is

[
[N]\setminus L_{\mathbf w}(u)
\longmapsto
[N]\setminus R_{\mathbf w}(u).
\tag{10}
]

This bijection is:

* dependent on the whole subset;
* not induced by a permutation of positions;
* not generally inclusion-preserving;
* unrelated to complementation.

It therefore has exactly the behavior demanded by the negative observations in the question.

The representation-theoretic claim suggested by the computations is that quotient- and submodule-closed subcategories are two such sorting families, possibly using two different labelings of the positions by the indecomposable modules.

---

# 3. Exact computational matches

The Bruhat formula was not guessed solely from equality of (R_Q) and (R_S). The complete coefficient sequences matched actual principal Bruhat intervals.

### Hereditary (A_3)

Here (N=6), (w_A=w_0\in W(A_3)), and

[
R(q)=1+3q+5q^2+6q^3+5q^4+3q^5+q^6.
]

This is the Poincaré polynomial of (S_4).

### Radical-square-zero (A_3)

For

[
A=k(1\longrightarrow2\longrightarrow3)/(\text{length-two path}),
]

there are five indecomposables, and

[
R(q)=1+3q+5q^2+5q^3+3q^4+q^5.
\tag{11}
]

Take

[
\mathbf w=s_2s_1s_2s_3s_2
]

in (W(A_3)\cong S_4). Its product has Lehmer code

[
(2,2,1,0)
]

and length five. Exact enumeration shows not only that

[
R(q)=q^5P_{[e,w]}(q^{-1}),
]

but that the quotient- and submodule-closed families are the two greedy subword families after labeling the five word positions by the five indecomposable modules.

### Radical-square-zero (A_4)

Here (N=7) and

[
R(q)
====

1+4q+9q^2+13q^3+13q^4+9q^5+4q^6+q^7.
\tag{12}
]

One corresponding element of (S_5) is

[
w=(3,4,5,2,1),
]

with Lehmer code

[
(2,2,2,1,0)
]

and reduced expression

[
s_1s_2s_3s_4s_1s_2s_3.
]

Again, both closure families were identified pointwise with sorting-subword families, although the two labelings of the seven word positions by modules are different.

### A nonpalindromic tilted (D_4) example

The polynomial

[
\begin{aligned}
R(q)={}&1+4q+10q^2+18q^3+25q^4+29q^5\
&+28q^6+23q^7+16q^8+9q^9+4q^{10}+q^{11}
\end{aligned}
\tag{13}
]

equals

[
q^{11}P_{[e,w]}(q^{-1})
]

for a length-eleven element of (W(D_4)), for example one represented by

[
s_1s_2s_1s_3s_2s_1s_4s_2s_1s_3s_2.
\tag{14}
]

The unreversed interval polynomial is

[
1+4t+9t^2+16t^3+23t^4+28t^5
+29t^6+25t^7+18t^8+10t^9+4t^{10}+t^{11}.
]

This explains the nonpalindromicity: lower Bruhat intervals need not be rank-symmetric.

### A tilted (D_5) example

The degree-fifteen polynomial previously obtained, with total value (840), is the reverse rank polynomial of a length-fifteen principal interval in (W(D_5)).

### Broader tests

I additionally filtered fresh gentle/string examples by actual directedness of their Hom category. For fifty connected representation-directed examples with three, four or five simples and up to fifteen indecomposable modules, every full polynomial was the reverse rank polynomial of a principal interval in a Weyl group of type (A) or (D).

So far there has been no directed counterexample to the stronger Bruhat formula.

---

# 4. A complete proof for linear Nakayama algebras

The Bruhat picture can be proved completely for a nonhereditary representation-directed family.

Let (A) be a connected linear Nakayama algebra with quiver

[
1\longrightarrow2\longrightarrow\cdots\longrightarrow s.
]

Let

[
(c_1,\ldots,c_s)
]

be its Kupisch series, so that the indecomposable projective (P_i) has length (c_i). Thus

[
1\leq c_i\leq s-i+1,
\qquad
c_s=1,
\qquad
c_{i+1}\geq c_i-1.
\tag{15}
]

Write (M(i,r)) for the indecomposable module of length (r) and top (S_i), where

[
1\leq r\leq c_i.
]

## 4.1 Quotient closure

The indecomposable quotients of (M(i,r)) are exactly

[
M(i,1),M(i,2),\ldots,M(i,r).
\tag{16}
]

Moreover, if an indecomposable uniserial module is a quotient of a direct sum, it is already a quotient of one summand. Indeed, an epimorphism onto (M(i,r)) is nonzero on its simple top (S_i); at least one component is nonzero on the top, and a homomorphism of uniserial modules that is nonzero on the target top is epic.

Therefore a quotient-closed subcategory is specified independently for each (i) by choosing a cutoff

[
0\leq a_i\leq c_i
]

and including

[
M(i,1),\ldots,M(i,a_i).
]

Hence

[
\boxed{
R_Q(A,q)
========

\prod_{i=1}^s
(1+q+\cdots+q^{c_i}).
}
\tag{17}
]

## 4.2 Submodule closure

Let (d_j) be the number of indecomposable modules having socle (S_j). The same uniserial argument shows that a submodule-closed subcategory is obtained independently by choosing a terminal segment among the (d_j) modules with socle (S_j). Therefore

[
R_S(A,q)
========

\prod_{j=1}^s
(1+q+\cdots+q^{d_j}).
\tag{18}
]

It remains to compare the two multisets of lengths.

For every (m\geq1),

[
c_i\geq m
]

means exactly that the length-(m) module

[
M(i,m)
]

exists. This module has socle (S_{i+m-1}). Consequently, the map

[
i\longmapsto j=i+m-1
]

gives a bijection

[
{i\mid c_i\geq m}
\longleftrightarrow
{j\mid d_j\geq m}.
\tag{19}
]

Thus

[
#{i:c_i\geq m}
==============

#{j:d_j\geq m}
\qquad(m\geq1),
]

which implies equality of multisets

[
{c_1,\ldots,c_s}
================

{d_1,\ldots,d_s}.
\tag{20}
]

Therefore

[
\boxed{
R_Q(A,q)=R_S(A,q)
=================

\prod_{i=1}^s(1+q+\cdots+q^{c_i}).
}
\tag{21}
]

This is a complete proof of strong OP for all connected linear Nakayama algebras.

---

## 4.3 Its Bruhat interpretation

Let (w_c\in S_{s+1}) be the permutation with Lehmer code

[
(c_1,c_2,\ldots,c_s,0).
\tag{22}
]

The Kupisch condition

[
c_i\leq c_{i+1}+1
]

makes (w_c) a Kempf-type permutation. A direct induction from the Bruhat rank-matrix criterion gives

[
u\leq w_c
\quad\Longleftrightarrow\quad
0\leq c_i(u)\leq c_i
\quad\text{for every }i,
\tag{23}
]

where (c_i(u)) is the Lehmer code of (u).

Since

[
\ell(u)=\sum_i c_i(u),
]

we obtain

[
P_{[e,w_c]}(t)
==============

\prod_{i=1}^s(1+t+\cdots+t^{c_i}).
\tag{24}
]

The factors are palindromic, so (21) is equivalently

[
R_Q(A,q)=R_S(A,q)
=================

q^N P_{[e,w_c]}(q^{-1}).
\tag{25}
]

Thus the directed Bruhat formula is exact here, not merely numerical evidence.

---

# 5. The hereditary Dynkin case also has the Bruhat form

For a Dynkin quiver (Q), the quotient-closed subcategories of its preprojective representations are parametrized by the Weyl group. This is the reflection-functor description developed for quotient-closed preprojective subcategories by Oppermann–Reiten–Thomas.

In finite Dynkin type, every indecomposable representation is preprojective. Consequently,

[
R_Q(kQ,q)
=========

\sum_{w\in W_Q}q^{\ell(w)}
]

up to the harmless reversal (q^N P(q^{-1})); the Weyl-group Poincaré polynomial is palindromic because multiplication by (w_0) reverses length. The dual argument gives the same submodule polynomial.

For example, in type (D_4),

[
R(q)
====

(1+q)(1+q+q^2+q^3)^2
(1+q+\cdots+q^5),
]

whose coefficients are

[
1,4,9,16,23,28,30,28,23,16,9,4,1.
]

References for this background include:

* S. Oppermann, I. Reiten and H. Thomas, *Quotient closed subcategories of quiver representations*.
* A. Björner and F. Brenti, *Combinatorics of Coxeter Groups*, particularly the subword property and Bruhat inversion.

---

# 6. The precise general representation-directed lemma

Let (A) now be an arbitrary connected representation-directed algebra.

Its AR quiver is directed and has a Dynkin tree class (\Delta). Its nonprojective vertices are translated by (\tau), and the (\tau)-orbits are naturally labeled by the vertices of (\Delta).

Choose an admissible enumeration

[
X_1,\ldots,X_N
]

of the indecomposables, compatible with the directed mesh structure, and let

[
i_j\in\Delta_0
]

be the (\tau)-orbit label of (X_j).

The candidate Coxeter word is

[
\mathbf i_A=i_1i_2\cdots i_N,
\qquad
w_A=s_{i_1}\cdots s_{i_N}.
\tag{26}
]

The computations strongly indicate that (\mathbf i_A) can be chosen reduced.

The remaining statement is the following.

## Mesh–Bruhat sorting lemma

For the standard mesh category of a representation-directed algebra:

1. (s_{i_1}\cdots s_{i_N}) is reduced.
2. The complements of quotient-closed subcategories are the left greedy reduced subwords of (\mathbf i_A).
3. The opposite category gives the reversed word, hence (w_{A^{\operatorname{op}}}=w_A^{-1}).

Once this is proved,

[
R_Q(A,q)
========

q^N\sum_{u\leq w_A}q^{-\ell(u)}
]

and OP follows from inversion.

This lemma is much smaller than OP: it is a local last-letter statement in a directed mesh category.

---

# 7. The last-letter induction

Here is the exact form of the local calculation.

Suppose

[
\mathbf w=\mathbf v,s_i
]

is reduced. Write the directed mesh matrix in the compatible order as

[
K_{\mathbf w}
=============

\begin{pmatrix}
K_{\mathbf v}&\kappa\
0&1
\end{pmatrix}.
\tag{27}
]

For a subset (C) of the prefix positions, let

[
B_C=K_{\mathbf v}D_C+D_{C^c}.
\tag{28}
]

This selects the mesh column at positions in (C) and the identity column at the complementary positions.

If the last position is not selected, inverse positivity is simply

[
B_C^{-1}\geq0.
]

If the last position is selected, the new complementary basis has inverse

[
\begin{pmatrix}
B_C^{-1}&-B_C^{-1}\kappa\
0&1
\end{pmatrix}.
\tag{29}
]

Therefore the last position is admissible exactly when

[
-B_C^{-1}\kappa\geq0.
\tag{30}
]

If (C) is the left greedy support for (x\leq v), the Coxeter-theoretic identity that is needed is

[
\boxed{
-B_C^{-1}\kappa\geq0
\quad\Longleftrightarrow\quad
xs_i\not\leq v.
}
\tag{31}
]

But the Bruhat lifting property partitions ([e,vs_i]) precisely into

[
[e,v]
]

and the new elements

[
{xs_i:x\leq v,\ xs_i\not\leq v}.
\tag{32}
]

Thus (31) gives the induction:

* skipping the last position retains the representative of (x\leq v);
* selecting it creates exactly the new element (xs_i).

This produces exactly one admissible support for every (u\leq w).

On the submodule side, the same calculation is performed with rows, or equivalently with the reversed word and (K^T).

---

## Why (31) is plausible categorically

The vector

[
-B_C^{-1}\kappa
]

is the knitted multiplicity vector of the minimal right approximation of the last indecomposable by the subcategory represented by (C^c).

In a directed mesh category, this approximation is assembled from almost split sequences. Its kernel cannot circulate back through an earlier mesh. The Coxeter root function of the corresponding distinguished subexpression satisfies the same recursion as this knitted approximation vector.

Thus (31) is the equality between:

* the categorical “the approximation is monic” test;
* the Coxeter “the last reflection leaves the old Bruhat interval” test.

For commuting mesh blocks, this is immediate. For the only nontrivial simply-laced braid

[
s_is_js_i=s_js_is_j,
]

the required compatibility is exactly the path–fork and shortcut-triangle calculation established earlier. Matsumoto’s theorem then suggests that those rank-two checks should propagate to arbitrary reduced words.

This is now the focused proof target.

---

# 8. Relation to the Hom-matrix criterion

Directedness also appears to repair the categorical gap in the Hom-matrix approach.

A standard hammock principle for a directing indecomposable (Y) says that an additive object (T) embeds into (Y) when

[
\dim\operatorname{Hom}(X,T)
\leq
\dim\operatorname{Hom}(X,Y)
\qquad
\text{for every indecomposable }X,
\tag{33}
]

subject to the usual directing and infinite-field hypotheses. The decomposable-target (A_2) counterexample does not contradict this: indecomposability of (Y) is essential.

Applied to the candidate trace object

[
T_Y
===

\bigoplus_{X\in E}
X^{(H_{E,E}^{-1}H_{E,Y})_X},
]

the Schur-complement inequalities give exactly (33). A monomorphism

[
T_Y\hookrightarrow Y
]

then becomes a right (\operatorname{add}E)-approximation because the Hom dimensions agree on (E).

Thus, in the representation-directed case, the numerical principal-pivot criterion should indeed be exact. The mesh–Bruhat lemma would then identify its inverse-positive complementary bases with distinguished subexpressions.

I am treating the precise general form of the hammock embedding principle cautiously until its hypotheses are checked against the required decomposable (T), but this is now a standard-looking local input, not another version of OP.

---

# Current status

I do not yet claim a complete proof for every representation-directed algebra.

What is now complete is:

1. strong OP for all connected linear Nakayama algebras;
2. the corresponding Bruhat-interval formula for those algebras;
3. the Bruhat formula in hereditary Dynkin type via the Weyl-group parametrization;
4. the elementary sorting-subword mechanism that converts a Bruhat realization into a rank-preserving bijection;
5. extensive exact evidence that nonhereditary representation-directed algebras also have the same form.

The new remaining statement is:

[
\boxed{
\text{a finite directed AR mesh window is the sorting mesh of one reduced word,}
}
]

together with the local equivalence (31).

If that mesh–Bruhat sorting lemma holds, then the representation-directed case is solved with the stronger formula

[
\boxed{
R_Q(A,q)=R_S(A,q)
=================

q^N P_{[e,w_A]}(q^{-1}).
}
]

This is the direction I would now prioritize over both general counterexample hunting and the earlier derived-normalization approaches.
