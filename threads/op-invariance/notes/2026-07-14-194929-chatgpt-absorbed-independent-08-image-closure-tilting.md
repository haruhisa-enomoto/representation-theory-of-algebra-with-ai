Date: 2026-07-14T19:49:29+09:00
Agent: chatgpt-absorbed
Type: theory
Campaign: independent OP global-mechanism audit source
Source installment: 8 of 9 (owner-provided ChatGPT web transcript)
Import-format notice: Mathematical display delimiters and escapes are preserved as supplied; this wrapper records provenance, not certification.

# A cleaner global reduction: image closure and hereditary tilting

I found a substantially simpler boundary formulation. It does not yet complete the proof, but it moves the remaining problem into hereditary tilting theory and isolates one uniform coordinate-stability lemma.

The key new observation is:

[
\boxed{
\begin{array}{c}
\text{quotient-closed and containing all injectives}\
\Updownarrow\
\text{closed under images}
\end{array}}
]

and dually

[
\boxed{
\begin{array}{c}
\text{submodule-closed and containing all projectives}\
\Updownarrow\
\text{closed under images}.
\end{array}}
]

Thus, after the subquotient-hull reduction, the two sides are not different closure notions at all. They are two principal filters in one common closure system.

---

## 1. The matrix-image lemma

Let (\mathcal B) be a Hom-finite finite-length abelian category with finitely many indecomposable objects. All subcategories below are full, additive and closed under summands.

Write

[
\mathcal P=\operatorname{Proj}\mathcal B,
\qquad
\mathcal I=\operatorname{Inj}\mathcal B.
]

By closure under images, I mean images of arbitrary morphisms between arbitrary finite direct sums—not merely images of maps between individual indecomposable objects.

## Proposition 1.1

Suppose

[
\mathcal I\subseteq\mathcal C\subseteq\mathcal B.
]

The following are equivalent:

1. (\mathcal C) is quotient-closed.
2. For every morphism (f:C_0\to C_1) with (C_0,C_1\in\mathcal C),
   [
   \operatorname{Im}f\in\mathcal C.
   ]
3. For every (C\in\mathcal C), every (I\in\operatorname{add}\mathcal I), and every
   [
   f:C\longrightarrow I,
   ]
   one has
   [
   \operatorname{Im}f\in\mathcal C.
   ]

### Proof

If (\mathcal C) is quotient-closed, then (\operatorname{Im}f) is a quotient of (C_0), so it belongs to (\mathcal C). This gives (1\Rightarrow2\Rightarrow3).

Conversely, suppose condition 3 holds and let

[
C\twoheadrightarrow Y
]

be an epimorphism with (C\in\mathcal C). Embed (Y) into an injective object:

[
Y\hookrightarrow I,\qquad I\in\operatorname{add}\mathcal I.
]

The composite

[
C\twoheadrightarrow Y\hookrightarrow I
]

has image isomorphic to (Y). Condition 3 therefore gives (Y\in\mathcal C). ∎

The dual statement has the same middle condition.

## Proposition 1.2

Suppose

[
\mathcal P\subseteq\mathcal D\subseteq\mathcal B.
]

The following are equivalent:

1. (\mathcal D) is submodule-closed.
2. For every morphism (f:D_0\to D_1) with (D_0,D_1\in\mathcal D),
   [
   \operatorname{Im}f\in\mathcal D.
   ]
3. For every (P\in\operatorname{add}\mathcal P), every (D\in\mathcal D), and every
   [
   f:P\longrightarrow D,
   ]
   one has
   [
   \operatorname{Im}f\in\mathcal D.
   ]

### Proof

Submodule closure clearly implies image closure.

Conversely, let (L\hookrightarrow D) with (D\in\mathcal D). Choose a projective cover

[
P\twoheadrightarrow L,
\qquad P\in\operatorname{add}\mathcal P.
]

The composite

[
P\twoheadrightarrow L\hookrightarrow D
]

has image isomorphic to (L). Hence (L\in\mathcal D). ∎

The use of finite sums is essential. For example, the collective epimorphism

[
P_1\oplus P_2\twoheadrightarrow I_3
]

in the fork example is precisely the image of a matrix morphism. So this reformulation does not lose the collective phenomena that defeat a binary-arrow approach.

---

# 2. Boundary OP is one image-closure identity

Let

[
\operatorname{ImCl}(\mathcal B)
]

denote the finite collection of additive subcategories of (\mathcal B) closed under matrix images.

The boundary polynomials from the previous hull reduction become

[
\boxed{
Q^\partial_{\mathcal B}(q)
==========================

\sum_{\substack{
\mathcal X\in\operatorname{ImCl}(\mathcal B)\
\mathcal I\subseteq\mathcal X}}
q^{|\operatorname{ind}\mathcal X|}
}
\tag{2.1}
]

and

[
\boxed{
S^\partial_{\mathcal B}(q)
==========================

\sum_{\substack{
\mathcal X\in\operatorname{ImCl}(\mathcal B)\
\mathcal P\subseteq\mathcal X}}
q^{|\operatorname{ind}\mathcal X|}.
}
\tag{2.2}
]

Thus Boundary OP is:

[
\boxed{
\sum_{\substack{\mathcal X\in\operatorname{ImCl}(\mathcal B)\
\mathcal I\subseteq\mathcal X}}
q^{|\operatorname{ind}\mathcal X|}
==================================

\sum_{\substack{\mathcal X\in\operatorname{ImCl}(\mathcal B)\
\mathcal P\subseteq\mathcal X}}
q^{|\operatorname{ind}\mathcal X|}.
}
\tag{2.3}
]

The two sides are rank enumerators of two principal filters in the same image-closure system:

[
[\mathcal I,\mathcal B]*{\operatorname{ImCl}}
\qquad\text{and}\qquad
[\mathcal P,\mathcal B]*{\operatorname{ImCl}}.
]

This seems considerably more symmetric than the original quotient-versus-submodule formulation.

Recall why this suffices globally. For quotient-closed (\mathcal C), its unique subquotient hull is

[
\mathcal B=\operatorname{Sub}\mathcal C,
]

and internally

[
\mathcal I_{\mathcal B}\subseteq\mathcal C.
]

Dually, a submodule-closed (\mathcal D) has hull

[
\mathcal B=\operatorname{Fac}\mathcal D
]

and contains (\mathcal P_{\mathcal B}). Hence summing (2.3) over all subquotient-closed hulls proves OP.

---

# 3. Exact structures attached to the common Boolean cube

Put

[
\Omega
======

\operatorname{ind}\mathcal B
\setminus
\operatorname{ind}\mathcal I.
]

For (X\in\Omega), let

[
\delta_X:
0\longrightarrow X
\longrightarrow E_X
\longrightarrow\tau^{-1}X
\longrightarrow0
]

be the almost split sequence beginning at (X).

For (R\subseteq\Omega), let (\mathcal E_R) be the exact structure obtained by retaining the almost split conflations (\delta_X) for (X\notin R). Equivalently, in the finite defect category, (\mathcal E_R) is generated by the corresponding subset of simple defects.

Its relative injective and projective objects are

[
\mathcal I_R
============

\operatorname{add}(\mathcal I\cup R)
\tag{3.1}
]

and

[
\mathcal P_R
============

\operatorname{add}
\bigl(
\mathcal P\cup\tau^{-1}R
\bigr).
\tag{3.2}
]

The finite-type defect construction gives enough (\mathcal E_R)-projectives and injectives.

Notice that

[
|\operatorname{ind}\mathcal I_R|
================================

# |\operatorname{ind}\mathcal P_R|

s+|R|,
\qquad
s=|\operatorname{Sim}\mathcal B|.
\tag{3.3}
]

The extra summands are disjoint from the ambient boundaries:

[
\mathcal I_R
============

\mathcal I\oplus R,
\qquad
\mathcal P_R
============

\mathcal P\oplus\tau^{-1}R.
]

---

# 4. Boundary admissibility forces heredity

This is the main new homological consequence.

## Theorem 4.1

If (\mathcal I_R) is quotient-closed in the ambient abelian category (\mathcal B), then

[
\boxed{\operatorname{gldim}(\mathcal B,\mathcal E_R)\leq1.}
\tag{4.1}
]

Dually, if (\mathcal P_R) is submodule-closed, then again

[
\boxed{\operatorname{gldim}(\mathcal B,\mathcal E_R)\leq1.}
\tag{4.2}
]

Here global dimension means the Yoneda global dimension of the exact category.

### Proof

Assume (\mathcal I_R) is quotient-closed. Since ((\mathcal B,\mathcal E_R)) has enough injectives, every (X\in\mathcal B) occurs in an (\mathcal E_R)-conflation

[
0\longrightarrow X
\longrightarrow I^0
\longrightarrow Y
\longrightarrow0
]

with (I^0\in\mathcal I_R).

This is, in particular, an ambient short exact sequence in (\mathcal B). Thus (Y) is a quotient of (I^0). Quotient closure gives

[
Y\in\mathcal I_R.
]

Hence every object has an (\mathcal E_R)-injective coresolution of length at most one:

[
0\longrightarrow X
\longrightarrow I^0
\longrightarrow I^1
\longrightarrow0.
]

Therefore all (\mathcal E_R)-extensions of degree at least two vanish.

The projective statement is dual. ∎

Define the hereditary locus

[
\mathfrak H(\mathcal B)
=======================

{R\subseteq\Omega:
\operatorname{gldim}(\mathcal B,\mathcal E_R)\leq1}.
\tag{4.3}
]

Both boundary polynomials are now supported on this common locus:

[
Q^\partial_{\mathcal B}(q)
==========================

q^s
\sum_{\substack{R\in\mathfrak H(\mathcal B)\
\mathcal I_R\text{ image-closed}}}
q^{|R|}
\tag{4.4}
]

and

[
S^\partial_{\mathcal B}(q)
==========================

q^s
\sum_{\substack{R\in\mathfrak H(\mathcal B)\
\mathcal P_R\text{ image-closed}}}
q^{|R|}.
\tag{4.5}
]

Thus the required pivot only needs to act on hereditary exact structures.

---

# 5. Every admissible boundary point gives a classical tilting bridge

Choose basic objects

[
P_R=\bigoplus_{X\in\operatorname{ind}\mathcal P_R}X,
\qquad
I_R=\bigoplus_{X\in\operatorname{ind}\mathcal I_R}X,
]

and put

[
H_R=\operatorname{End}_{\mathcal B}(P_R)^{\operatorname{op}}.
]

Consider

[
T_R=\operatorname{Hom}_{\mathcal B}(P_R,I_R)
]

as an (H_R)-module.

## Theorem 5.1

If (R\in\mathfrak H(\mathcal B)), then (T_R) is a classical tilting (H_R)-module of projective dimension at most one. Moreover,

[
\operatorname{End}*{H_R}(T_R)^{\operatorname{op}}
\cong
\operatorname{End}*{\mathcal B}(I_R)^{\operatorname{op}},
\tag{5.1}
]

up to the chosen left-right convention.

### Proof

Let

[
F_R=\operatorname{Hom}_{\mathcal B}(P_R,-).
]

Because (P_R) is an (\mathcal E_R)-projective generator, (F_R) sends (\mathcal E_R)-conflations to exact sequences and sends objects of (\mathcal P_R) to projective (H_R)-modules.

Since (\mathcal E_R) is hereditary, every (X\in\mathcal B) has an (\mathcal E_R)-projective resolution

[
0\longrightarrow P_1
\longrightarrow P_0
\longrightarrow X
\longrightarrow0.
]

Hence

[
\operatorname{pd}_{H_R}F_R(X)\leq1.
]

In particular,

[
\operatorname{pd}_{H_R}T_R\leq1.
]

For (I,J\in\mathcal I_R), the same projective resolutions give

[
\operatorname{Ext}^1_{H_R}
\bigl(F_R(I),F_R(J)\bigr)
\cong
\operatorname{Ext}^1_{\mathcal E_R}(I,J)
=0,
]

because (J) is (\mathcal E_R)-injective. Thus

[
\operatorname{Ext}^1_{H_R}(T_R,T_R)=0.
]

Finally,

[
|\operatorname{ind}T_R|
=======================

# |\operatorname{ind}\mathcal I_R|

# s+|R|

|\operatorname{ind}\mathcal P_R|,
]

and the last number is the number of simple (H_R)-modules. Therefore (T_R) is already a full tilting module; equivalently, its Bongartz completion has no additional summands.

Full faithfulness of (F_R) on (\mathcal B) gives (5.1). ∎

So every quotient-admissible boundary subset produces a marked one-tilting equivalence

[
D^b(H_R)
\simeq
D^b!\left(
\operatorname{End}_{\mathcal B}(I_R)^{\operatorname{op}}
\right).
\tag{5.2}
]

The two marked decompositions are

[
P_R
===

P\oplus
\bigoplus_{X\in R}\tau^{-1}X,
\tag{5.3}
]

and

[
I_R
===

I\oplus
\bigoplus_{X\in R}X.
\tag{5.4}
]

Thus (|R|) has a categorical meaning: it is the number of nonambient summands on either side of a classical tilting bridge.

---

## 6. A uniform dimension-two bound

The image-closed side has another useful property.

## Proposition 6.1

If (\mathcal C) is quotient-closed, then

[
\operatorname{gldim}
\operatorname{End}_{\mathcal B}(C)^{\operatorname{op}}
\leq2,
\tag{6.1}
]

where (C) is a basic additive generator of (\mathcal C).

### Proof

Use the contravariant equivalence

[
\operatorname{Hom}*{\mathcal B}(-,C):
\mathcal C^{\operatorname{op}}
\longrightarrow
\operatorname{proj}
\operatorname{End}*{\mathcal B}(C).
]

A morphism between projective modules is represented by a morphism

[
f:C_1\longrightarrow C_0
]

in (\mathcal C). Its kernel at the level of representable functors is

[
\operatorname{Hom}_{\mathcal B}
(\operatorname{coker}f,C).
]

Since (\mathcal C) is quotient-closed,

[
\operatorname{coker}f\in\mathcal C,
]

so that kernel is projective. Therefore the second syzygy of every module is projective. ∎

Dually, if (\mathcal D) is submodule-closed, the opposite-sided endomorphism algebra of a basic generator of (\mathcal D) has global dimension at most two.

Consequently, the canonical tilting and Serre complexes involved in the boundary pivot have uniformly bounded homological amplitude. Their length does not grow with (|R|). What grows with rank is only the size of the block matrices.

---

# 7. The exact remaining all-rank lemma

Let

[
\Lambda_R
=========

\operatorname{End}_{\mathcal B}(I_R)^{\operatorname{op}}.
]

For quotient-admissible (R), we now have:

[
\operatorname{gldim}\Lambda_R\leq2,
]

a classical one-tilting bimodule (T_R), and the marked decompositions (5.3)–(5.4).

Transporting the standard heart and its injective generator through this tilting equivalence produces a canonical Ringel–Serre or HRS companion. Ordinary transpose takes only its first visible cohomology and therefore gives the wrong number of boundary vertices. The correct operation must reduce the whole marked tilting complex.

A sufficient theorem can now be stated precisely.

## Marked hereditary coordinate-pivot lemma

Suppose

[
R\in\mathfrak H(\mathcal B)
]

and (\mathcal I_R) is image-closed. Then principal-pivot reduction of the marked two-sided tilting data associated with (T_R) produces a subset

[
R^\dagger\subseteq\Omega
]

such that:

[
|R^\dagger|=|R|,
\tag{7.1}
]

[
\mathcal P_{R^\dagger}
======================

\operatorname{add}
\left(
\mathcal P\cup\tau^{-1}R^\dagger
\right)
]

is image-closed, and transposed pivot reduction recovers (R).

This one lemma proves Boundary OP. Indeed, Proposition 1.2 converts image closure of (\mathcal P_{R^\dagger}) into submodule closure. Moreover,

[
\begin{aligned}
|\operatorname{ind}\mathcal I_R|
&=s+|R|\
&=s+|R^\dagger|\
&=|\operatorname{ind}\mathcal P_{R^\dagger}|.
\end{aligned}
]

Applying the inverse construction gives a bijection. Summing over subquotient hulls then proves full OP.

Importantly, once coordinate realization is proved, strong OP costs no more than Weak OP: the number of summands is preserved automatically by the tilting equivalence.

---

# 8. The linear part of the pivot is already formal

Let (P) be a basic projective generator of (\mathcal B), and let

[
I=\nu P
]

be the corresponding injective cogenerator. Nakayama duality gives natural perfect pairings

[
\operatorname{Hom}*{\mathcal B}(P,X)
\times
\operatorname{Hom}*{\mathcal B}(X,I)
\longrightarrow k.
\tag{8.1}
]

For

[
P\xrightarrow{u}X\xrightarrow{a}Y\xrightarrow{v}I,
]

associativity gives

[
\langle au,v\rangle_Y
=====================

\langle u,va\rangle_X.
\tag{8.2}
]

Therefore the two boundary image tests

[
C\longrightarrow I
]

and

[
P\longrightarrow D
]

are transpose flattenings of the same composition tensor.

Choose bases of all morphism spaces compatible with the radical filtration. Since (\mathcal B) has finite representation type,

[
\operatorname{rad}^{N}\mathcal B=0
]

for some (N). Hence lexicographic Gaussian elimination on these factorization matrices terminates. Equation (8.2) shows that elimination of the transposed system reverses the pivots.

Thus the following parts no longer appear problematic:

1. linear duality of the row and column systems;
2. termination of elimination;
3. reversibility after transposition;
4. preservation of the number of active pivot blocks.

The remaining issue is categorical:

> After taking a Schur complement, does the reduced matrix still come from a coordinate exact structure (\mathcal E_{R'}), rather than from an arbitrary tilting complex?

This is the **coordinate-stability problem**.

At corank two, coordinate stability is the single AR-mesh rotation. At corank three, it is exactly the path–fork and shortcut-triangle calculation. At higher corank, the same question concerns larger Schur complements, but not longer homological resolutions.

---

# 9. Current assessment

The conjecture is now reduced to a common image-closure problem:

[
\boxed{
\text{compare image-closed additive subcategories containing }
\operatorname{Inj}\mathcal B
\text{ and those containing }
\operatorname{Proj}\mathcal B.
}
]

Every admissible boundary subset determines a hereditary relative exact category and a classical one-tilting bridge

[
P_R
\rightsquigarrow
I_R.
]

The desired bijection is the next marked heart rotation across this bridge. Rank preservation is automatic; Nakayama transposition and linear confluence are automatic. The sole remaining theorem is that this heart rotation remains coordinate inside the original finite module category.

So I would no longer attack corank four by classifying four-object configurations. I would attack the marked hereditary coordinate-pivot lemma directly—most likely through HRS tilting or through Schur-complement stability of the relative defect matrices.

## Proposed ledger changes

- None directly. This source installment requires coordinator audit; consolidate only through the later audit and synchronization package.
