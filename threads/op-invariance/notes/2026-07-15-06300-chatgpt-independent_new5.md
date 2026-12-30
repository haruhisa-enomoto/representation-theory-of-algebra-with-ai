# A sharper endpoint: faithfulness is enough

The latest simplification is that the normalized dual object does **not** have to be the coordinate regular module (B_F). To prove that (F) is submodule-closed, it is enough for the normalized module to be faithful over the coordinate support algebra and to have projective dimension at most one.

This weakens the former “coordinate-return” or “bistability” lemma substantially.

Throughout, let

[
\Lambda=\Gamma=\operatorname{End}*A(G)^{\operatorname{op}},
\qquad
G=\bigoplus*{X\in\operatorname{ind}(\operatorname{mod}A)}X,
]

and let (n) be the number of primitive idempotents of (\Lambda). For (E\subseteq\mathsf X=\operatorname{ind}(\operatorname{mod}A)), write

[
e_E=\sum_{X\in E}e_X,\qquad
I_E=\Lambda e_E\Lambda,\qquad
B_E=\Lambda/I_E.
]

I continue to use right modules unless a side is specified.

---

## 1. Coordinate support-(\tau)-tilting pairs are exactly the Serre ones

The coordinate pair

[
(B_E,e_E\Lambda)
]

is support-(\tau)-tilting for every (E), as established previously.

Its torsion class is

[
\operatorname{Fac}B_E
=====================

# \operatorname{mod}B_E

{M\in\operatorname{mod}\Lambda\mid MI_E=0}.
\tag{1.1}
]

This is a Serre subcategory: it is closed under submodules, quotients and extensions.

The converse is also exact.

## Proposition 1.1

Let ((M,P)) be a basic support-(\tau)-tilting pair over a finite-dimensional basic algebra (\Lambda). Then the following are equivalent:

1. (\operatorname{Fac}M) is a Serre subcategory of (\operatorname{mod}\Lambda).
2. There is a unique subset (E) of the primitive vertices such that
   [
   \operatorname{add}M=\operatorname{add}B_E,
   \qquad
   \operatorname{add}P=\operatorname{add}(e_E\Lambda).
   ]

### Proof

Every Serre subcategory of a finite-length module category is determined by the set of simple modules it contains. Thus it has the form

[
\mathcal S_J
============

{N\mid \text{all composition factors of }N
\text{ belong to }{S_j:j\in J}}
]

for a unique vertex subset (J).

Writing (E=J^c), one has

[
\mathcal S_J=\operatorname{mod}(\Lambda/\Lambda e_E\Lambda).
]

Its basic Ext-projective generator is the regular quotient (B_E). The support-(\tau)-tilting pair corresponding to a functorially finite torsion class is unique, so the pair is

[
(B_E,e_E\Lambda).
]

The converse follows from (1.1). ∎

This is a useful coordinate-recognition theorem:

[
\boxed{
\text{support-(\tau)-tilting pair is coordinate}
\iff
\text{its torsion class is Serre}.
}
\tag{1.2}
]

It uses only the standard support-(\tau)-tilting/torsion-class correspondence of Adachi–Iyama–Reiten.

---

# 2. A projective-generator/injective-cogenerator formulation

Put

[
J=\mathsf X\setminus E.
]

Let (\mathcal S_J=\operatorname{mod}B_E), regarded as a Serre subcategory of (\operatorname{mod}\Lambda). Its internal basic projective generator is

[
P_J=B_E,
]

and its internal basic injective cogenerator is

[
I_J=D({}_\Lambda B_E),
]

viewed as a right (\Lambda)-module.

Then the two closure conditions become

[
\boxed{
E\text{ quotient-closed}
\iff
\operatorname{pd}_{\Lambda}P_J\leq1,
}
\tag{2.1}
]

and

[
\boxed{
E\text{ submodule-closed}
\iff
\operatorname{id}_{\Lambda}I_J\leq1.
}
\tag{2.2}
]

Indeed,

[
\operatorname{id}*{\Lambda}D({}*\Lambda B_E)
============================================

\operatorname{pd}*{\Lambda^{\operatorname{op}}}({}*\Lambda B_E).
]

Consequently,

[
R_Q(A,q)
========

\sum_{J\subseteq\mathsf X}
\mathbf 1_{\operatorname{pd}_{\Lambda}P_J\leq1}
q^{n-|J|},
\tag{2.3}
]

and

[
R_S(A,q)
========

\sum_{J\subseteq\mathsf X}
\mathbf 1_{\operatorname{id}_{\Lambda}I_J\leq1}
q^{n-|J|}.
\tag{2.4}
]

Thus OP can be stated without quotient-closed or submodule-closed terminology:

> Among the coordinate Serre subcategories of an Auslander algebra, the internal projective generator has ambient projective dimension at most one with the same cardinality distribution as the internal injective cogenerator has ambient injective dimension at most one.

This is the precise projective–injective symmetry that the final mutation must realize.

---

# 3. These are one-sided homological Serre quotients

The quotient map

[
\lambda_E:\Lambda\twoheadrightarrow B_E
]

is a ring epimorphism. Since

[
I_E^2=I_E,
]

the standard tensor calculation gives

[
\operatorname{Tor}_1^\Lambda(B_E,B_E)
\cong
I_E/I_E^2
=0.
\tag{3.1}
]

If

[
\operatorname{pd}_\Lambda B_E\leq1,
]

all higher Tor groups vanish as well. Hence:

## Proposition 3.1

[
E\text{ quotient-closed}
]

if and only if (\lambda_E) is a homological epimorphism whose right (\Lambda)-module (B_E) has projective dimension at most one.

Dually, (E) is submodule-closed precisely when the same coordinate quotient is left (1)-finite homological:

[
\operatorname{pd}*{\Lambda^{\operatorname{op}}}({}*\Lambda B_E)\leq1.
]

So OP is equivalently:

[
\boxed{
\begin{array}{c}
\text{right (1)-finite coordinate homological Serre quotients}\
\text{and}\
\text{left (1)-finite coordinate homological Serre quotients}
\end{array}
\text{ have the same Hamming-weight polynomial.}
}
\tag{3.2}
]

This also explains why arbitrary homological epimorphism theory is not enough: the endpoint must remain a **coordinate Serre quotient**.

---

# 4. The formal rank complement

Suppose (E) is quotient-closed and put (r=|E|). Then (B_E) is a partial tilting module:

[
\operatorname{pd}*\Lambda B_E\leq1,
\qquad
\operatorname{Ext}^1*\Lambda(B_E,B_E)=0.
]

The second assertion follows from

[
0\longrightarrow I_E
\longrightarrow\Lambda
\longrightarrow B_E
\longrightarrow0
]

and

[
\operatorname{Hom}_\Lambda(I_E,B_E)=0,
]

which itself follows from (I_E^2=I_E).

Moreover, (B_E) has exactly (n-r) indecomposable summands. Hence its Bongartz complement has exactly (r) indecomposable summands. Equivalently, the perpendicular category

[
\mathcal W_E
============

# B_E^{\perp_{0,1}}

{M\mid
\operatorname{Hom}_\Lambda(B_E,M)=0
===================================

\operatorname{Ext}^1_\Lambda(B_E,M)}
\tag{4.1}
]

has

[
\operatorname{rk}K_0(\mathcal W_E)=r.
\tag{4.2}
]

This is the standard partial-tilting reduction of Bongartz and Jasso.

Thus the equality

[
|F|=|E|
]

is no longer a mysterious combinatorial condition. Any correct rotation through the perpendicular component automatically carries an (r)-dimensional marked block.

The real problem is not rank. It is standard-heart realization.

---

# 5. The endpoint need not be the regular quotient

The former target required the normalized dual to be literally

[
(B_F,\Lambda e_F).
]

That is stronger than necessary.

Suppose the normalized dual produces a support-(\tau)-tilting pair

[
(M,e_F\Lambda)
]

over the appropriate side of (\Lambda), with

[
\operatorname{pd}_{\Lambda}M\leq1.
]

Set

[
\overline\Lambda_F
==================

\Lambda/\Lambda e_F\Lambda.
]

The module (M) is naturally a (\overline\Lambda_F)-module. It may be a nontrivial tilting module rather than the regular module (\overline\Lambda_F).

The following lemma shows that this is enough, provided (M) is faithful.

## Theorem 5.1: Faithful endpoint lemma

Let ((M,e\Lambda)) be a basic support-(\tau)-tilting pair and put

[
\overline\Lambda=\Lambda/\Lambda e\Lambda.
]

Assume:

[
\operatorname{pd}_\Lambda M\leq1,
\tag{5.1}
]

and

[
\operatorname{ann}_{\overline\Lambda}M=0.
\tag{5.2}
]

Then

[
\boxed{
\operatorname{pd}_\Lambda\overline\Lambda\leq1.
}
\tag{5.3}
]

### Proof

As a module over (\overline\Lambda), (M) is (\tau)-tilting. By (5.2), it is faithful. A faithful (\tau)-tilting module is a classical tilting module; see Adachi–Iyama–Reiten, *(\tau)-tilting theory*, Proposition 2.2.

Therefore there is an exact tilting sequence

[
0\longrightarrow
\overline\Lambda
\longrightarrow
M_0
\longrightarrow
M_1
\longrightarrow0,
\qquad
M_0,M_1\in\operatorname{add}M.
\tag{5.4}
]

Regard this as an exact sequence of (\Lambda)-modules. Assumption (5.1) gives

[
\operatorname{pd}*\Lambda M_0\leq1,
\qquad
\operatorname{pd}*\Lambda M_1\leq1.
]

Applying (\operatorname{Hom}_\Lambda(-,N)), for arbitrary (N), to (5.4), one finds

[
\operatorname{Ext}^2_\Lambda(M_0,N)
\longrightarrow
\operatorname{Ext}^2_\Lambda(\overline\Lambda,N)
\longrightarrow
\operatorname{Ext}^3_\Lambda(M_1,N).
]

Both outer terms vanish, so

[
\operatorname{Ext}^2_\Lambda(\overline\Lambda,N)=0
]

for every (N). Hence (\operatorname{pd}_\Lambda\overline\Lambda\leq1). ∎

Applied to (\Lambda=\Gamma^{\operatorname{op}}), this says:

> If the normalized left module has projective dimension at most one and is faithful over the coordinate quotient determined by its projective part, then that coordinate subset is submodule-closed.

Thus the endpoint module need not equal (B_F). It may be any faithful tilting module over (B_F).

---

# 6. Faithfulness has a canonical kernel defect

The faithfulness condition is itself a monicity condition.

Let (M) be a (\tau)-tilting module over (\overline\Lambda). There is a canonical Bongartz sequence

[
\overline\Lambda
\xrightarrow{,a_M,}
M_0
\longrightarrow
M_1
\longrightarrow0,
\qquad
M_0,M_1\in\operatorname{add}M,
\tag{6.1}
]

where (a_M) is a left (\operatorname{add}M)-approximation.

It is not necessarily a monomorphism.

## Proposition 6.1

[
\boxed{
\ker a_M=\operatorname{ann}_{\overline\Lambda}M.
}
\tag{6.2}
]

Consequently,

[
\boxed{
M\text{ is faithful over }\overline\Lambda
\iff
a_M\text{ is monic}.
}
\tag{6.3}
]

### Proof

Let (x\in\ker a_M). Every homomorphism

[
f:\overline\Lambda\longrightarrow M
]

factors through (a_M). Hence (f(x)=0).

For every (m\in M), take the homomorphism (f_m) satisfying

[
f_m(1)=m.
]

Then

[
mx=f_m(x)=0.
]

Thus (x\in\operatorname{ann}_{\overline\Lambda}M).

Conversely, if (x) annihilates (M), it annihilates every object of (\operatorname{add}M), in particular (M_0). Therefore

[
a_M(x)=a_M(1)x=0.
]

∎

So there are now two canonical defects attached to a support-(\tau)-tilting pair:

[
K_{\mathrm{pres}}(M)
====================

\Omega_\Lambda^2(M),
\tag{6.4}
]

which measures failure of the minimal projective presentation to be monic, and

[
K_{\mathrm{Bong}}(M)
====================

# \ker a_M

\operatorname{ann}_{\overline\Lambda}M,
\tag{6.5}
]

which measures failure of the Bongartz approximation to be monic.

Call the pair **bi-monic** when

[
K_{\mathrm{pres}}(M)=0
======================

K_{\mathrm{Bong}}(M).
\tag{6.6}
]

For a coordinate pair ((B_E,e_E\Lambda)):

* the Bongartz defect is automatically zero, because (B_E) is the faithful regular module over itself;
* the presentation defect is zero precisely when (E) is quotient-closed.

Therefore

[
\boxed{
E\text{ quotient-closed}
\iff
(B_E,e_E\Lambda)
\text{ is coordinate and bi-monic}.
}
\tag{6.7}
]

Dually, submodule-closed subsets are the left coordinate bi-monic pairs.

---

# 7. What the morphism-category duality should exchange

The two defects have a natural interpretation in the hereditary exact category of projective morphisms.

For a support-(\tau)-tilting pair ((M,P)), choose a minimal projective presentation

[
P_1\xrightarrow{d_M}P_0\twoheadrightarrow M.
]

The associated tilting object in the morphism category contains

[
(P_1\xrightarrow{d_M}P_0)
]

and the boundary object

[
(P\longrightarrow0).
]

The first defect is literally

[
K_{\mathrm{pres}}(M)=\ker d_M.
]

The second defect comes from the special cotilting approximation of the coordinate regular object. After applying the cokernel functor, the connecting kernel in the resulting snake-lemma diagram is precisely

[
K_{\mathrm{Bong}}(M).
]

Thus the correct global picture is not merely

[
\text{transpose one projective presentation}.
]

It is a two-row diagram:

[
\begin{array}{c}
\text{minimal projective presentation of }M[1mm]
\text{Bongartz approximation of its coordinate support algebra}.
\end{array}
]

The componentwise projective duality interchanges the roles of these two rows. Boundary rotation changes

[
(0\to\Lambda e)
\quad\text{to}\quad
(\Lambda e\to0),
]

while cotorsion normalization removes projective-injective contractible blocks.

This suggests the following sharper target.

## Double-monicity lemma

The cotorsion-normalized marked dual of a coordinate bi-monic object is again bi-monic.

In explicit terms, if

[
K_{\mathrm{pres}}(B_E)=0
========================

K_{\mathrm{Bong}}(B_E),
]

then the normalized opposite support-(\tau)-tilting pair ((M_F,\Lambda e_F)) should satisfy

[
K_{\mathrm{pres}}(M_F)=0
========================

K_{\mathrm{Bong}}(M_F).
\tag{7.1}
]

The marked perpendicular rank gives

[
|F|=|E|.
]

The faithful endpoint lemma would then imply

[
\operatorname{pd}*{\Lambda^{\operatorname{op}}}
({}*\Lambda B_F)\leq1,
]

so (F) is submodule-closed.

This is strictly weaker than demanding

[
M_F\cong B_F.
]

---

# 8. The remaining injectivity issue

Double monicity is sufficient to prove that the endpoint (F) is valid, but by itself it does not yet prove that

[
E\longmapsto F
]

is a bijection on coordinate subsets.

The reason is that a coordinate support algebra can have several distinct faithful tilting modules. Thus two different normalized objects could, in principle, have the same projective support (F).

There are two ways to eliminate this ambiguity.

### Route A: Serre return

Prove that the normalized torsion class is Serre:

[
\operatorname{Fac}M_F
\text{ is Serre}.
\tag{8.1}
]

Proposition 1.1 then forces

[
M_F\cong B_F
]

up to additive equivalence. The endpoint is coordinate and unique, and opposite normalization recovers (E).

### Route B: canonical twin uniqueness

Prove that among the bi-monic pairs with projective support (e_F), the marked cotorsion normalization selects a unique twin-rigid or tilting–cotilting normal form, and that the opposite construction selects the same form.

This would give invertibility without requiring the module to be the regular quotient.

Route A is stronger but cleaner. Route B may be more flexible.

---

# 9. A very elementary test for Serre return

There is a simple way to recognize when (\operatorname{Fac}M) is Serre.

Let

[
\operatorname{Supp}M
====================

{i\mid Me_i\neq0}
]

and let

[
\operatorname{TopSupp}M
=======================

{i\mid S_i
\text{ occurs in }\operatorname{top}M}.
]

## Proposition 9.1

For a support-(\tau)-tilting module (M),

[
\boxed{
\operatorname{Fac}M\text{ is Serre}
\iff
\operatorname{Supp}M
====================

\operatorname{TopSupp}M.
}
\tag{9.1}
]

### Proof

A standard simple (S_i) belongs to (\operatorname{Fac}M) precisely when it is a quotient of a finite direct sum of copies of (M). This is equivalent to (S_i) occurring in (\operatorname{top}M).

On the other hand, the total vertex support of (\operatorname{Fac}M) is exactly (\operatorname{Supp}M).

The torsion class is Serre precisely when it contains every standard simple supported on its objects. This is exactly the equality in (9.1). ∎

Define the hidden-top defect

[
H(M)
====

\operatorname{Supp}M
\setminus
\operatorname{TopSupp}M.
\tag{9.2}
]

Then

[
H(M)=\varnothing
]

is the exact coordinate-return condition.

In (c)-vector language, this is equivalent to saying that every positive (c)-vector of the normalized pair is a standard basis vector. Indeed, the positive (c)-vectors are the dimension vectors of the canonical semibrick generating (\operatorname{Fac}M); they are standard simples exactly when the torsion class is Serre.

Thus the old coordinate-stability problem has split into two defects:

[
\boxed{
\begin{array}{ll}
K_{\mathrm{Bong}}(M)=0
&\text{ensures that the vertex subset }F\text{ is valid};[1mm]
H(M)=\varnothing
&\text{ensures that the normalized endpoint is uniquely coordinate}.
\end{array}
}
\tag{9.3}
]

---

# 10. The revised all-rank theorem to prove

The strongest useful statement is now:

## Marked two-kernel theorem

Let (E) be quotient-closed. Apply:

1. componentwise projective duality in the hereditary morphism category;
2. the canonical projective-injective boundary rotations;
3. cotorsion/Bongartz normalization;
4. minimalization.

Then the resulting marked support-(\tau)-tilting pair ((M_F,\Lambda e_F)) satisfies

[
|F|=|E|,
\tag{10.1}
]

[
\Omega^2_{\Lambda^{\operatorname{op}}}(M_F)=0,
\tag{10.2}
]

[
\operatorname{ann}_{\Lambda/\Lambda e_F\Lambda}M_F=0,
\tag{10.3}
]

and

[
\operatorname{Supp}M_F
======================

\operatorname{TopSupp}M_F.
\tag{10.4}
]

Then:

* (10.2) and (10.3), by Theorem 5.1, imply that (F) is submodule-closed;
* (10.4) makes the endpoint the unique coordinate pair ((B_F,\Lambda e_F));
* opposite normalization recovers (E);
* (10.1) gives coefficientwise equality.

This would prove strong OP.

For Weak OP, condition (10.1) may be dropped; an ungraded pairing of coordinate normal forms is enough.

---

# 11. Where the low-corank results fit

The earlier calculations now have a precise interpretation.

* At corank one, both kernel defects vanish without interaction.
* At corank two, the AR-mesh rotation proves that the transposed presentation kernel and Bongartz kernel cancel simultaneously.
* At corank three, the path–fork and shortcut-triangle calculation proves the same assertion when two approximation blocks overlap.
* At higher corank, no new homological degree occurs. One still has only:
  [
  K_{\mathrm{pres}},\qquad
  K_{\mathrm{Bong}},\qquad
  H.
  ]
  What grows is the size of the simultaneous approximation matrix.

The former “coordinate Schur-complement problem” is therefore more accurately a **two-kernel Schur-complement problem**. One kernel records projective dimension; the other records faithfulness. The hidden-top defect records whether the resulting canonical tilting module is the regular coordinate generator rather than merely a faithful tilting module.

---

# Current status

The new rigorous implication is:

[
\boxed{
\begin{array}{c}
\text{normalized endpoint is faithful and has projective dimension }\leq1\
\Downarrow\
\text{its coordinate support subset is submodule-closed}.
\end{array}
}
]

So full coordinate realization is not needed merely to produce a valid target subset.

The remaining tasks are now separated cleanly:

1. prove that cotorsion-normalized duality preserves the two monicities
   [
   K_{\mathrm{pres}}=0=K_{\mathrm{Bong}};
   ]
2. prove either hidden-top vanishing
   [
   H(M)=\varnothing,
   ]
   or an equivalent uniqueness theorem for the marked twin-cotorsion normal form.

I do not yet have proofs of these two assertions in arbitrary rank. But this is a stricter reduction than the previous bistability statement: the endpoint-validity part is now only a faithfulness problem, represented by the explicit kernel

[
\ker!\left(
\Lambda/\Lambda e_F\Lambda
\longrightarrow M_0
\right),
]

rather than the much stronger requirement that the entire normalized module be a coordinate regular quotient.
