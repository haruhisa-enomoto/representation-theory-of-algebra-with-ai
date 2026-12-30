Date: 2026-07-14T19:49:22+09:00
Agent: chatgpt-absorbed
Type: theory
Campaign: independent OP global-mechanism audit source
Source installment: 1 of 9 (owner-provided ChatGPT web transcript)
Import-format notice: Mathematical display delimiters and escapes are preserved as supplied; this wrapper records provenance, not certification.

# A fresh reduction of the conjecture

I did not obtain a complete proof. I did obtain two exact reformulations, a structural result about both closure systems, and a concrete homological bottleneck. The reductions below are proved; the final “mesh-pivot” step remains conjectural.

Throughout, I interpret “subcategory” as a full additive subcategory closed under isomorphisms and direct summands. Put

[
\mathcal M=\operatorname{mod}A,\qquad
\mathsf X=\operatorname{ind}\mathcal M,\qquad n=|\mathsf X|.
]

## 1. The opposite-algebra formulation

The usual duality

[
D=\operatorname{Hom}_k(-,k):
\operatorname{mod}A\longrightarrow \operatorname{mod}A^{\operatorname{op}}
]

takes epimorphisms to monomorphisms and preserves indecomposability. Consequently,

[
R_S(A,q)=R_Q(A^{\operatorname{op}},q).
]

Thus OP is precisely the assertion

[
\boxed{R_Q(A,q)=R_Q(A^{\operatorname{op}},q).}
]

This observation alone does not solve anything, but it indicates that the relevant symmetry should probably live one categorical level above (\operatorname{mod}A), rather than being a permutation of the individual (A)-modules.

A basic obstruction to reducing the problem to a poset is that quotient generation is genuinely collective:

[
N\in\operatorname{Fac}(\mathcal C)
]

can hold even though no individual (C\in\mathcal C) maps epimorphically to (N).

For example, for (Q:1\to3\leftarrow2), there is an epimorphism

[
P_1\oplus P_2\twoheadrightarrow I_3,
]

although neither (P_1) nor (P_2) individually has (I_3) as a quotient. In this example the quotient-closure rules include

[
P_1\Rightarrow S_1,\quad
P_2\Rightarrow S_2,\quad
I_3\Rightarrow S_1,S_2,\quad
{P_1,P_2}\Rightarrow I_3.
]

The corresponding common polynomial is

[
1+3q+5q^2+6q^3+5q^4+3q^5+q^6.
]

So any proof based only on the binary relation “(X) has (Y) as a quotient” misses essential information.

---

## 2. Quotient-closed means right rejective

For an additive subcategory (\mathcal C), define its trace in (X) by

[
t_{\mathcal C}(X)
=\sum_{\substack{C\in\mathcal C\f:C\to X}}\operatorname{Im}f.
]

Because (A) is representation-finite, this sum can be realized as the image of a map from a finite direct sum of objects of (\mathcal C).

### Proposition 2.1

The following are equivalent:

1. (\mathcal C) is quotient-closed.
2. (t_{\mathcal C}(X)\in\mathcal C) for every (X).
3. The inclusion (\mathcal C\hookrightarrow\mathcal M) has a right adjoint whose counit is a monomorphism.

#### Proof

If (\mathcal C) is quotient-closed, then (t_{\mathcal C}(X)) is a quotient of a finite direct sum of objects of (\mathcal C), hence belongs to (\mathcal C). Every map (C\to X), with (C\in\mathcal C), factors uniquely through

[
t_{\mathcal C}(X)\hookrightarrow X.
]

Thus (t_{\mathcal C}) is the right adjoint.

Conversely, suppose the inclusion has a right adjoint (r) and the counit (rX\to X) is monic. If (C\twoheadrightarrow Y) with (C\in\mathcal C), then that epimorphism factors through (rY\to Y). Hence (rY\to Y) is also epic. It is therefore an isomorphism, so (Y\in\mathcal C). ∎

This is precisely the notion of a **right rejective subcategory**.

Dually, put

[
r_{\mathcal D}(X)
=\bigcap_{\substack{D\in\mathcal D\g:X\to D}}\ker g.
]

Then the canonical map

[
X\twoheadrightarrow X/r_{\mathcal D}(X)
]

is the universal map from (X) to (\mathcal D).

### Proposition 2.2

The following are equivalent:

1. (\mathcal D) is submodule-closed.
2. (X/r_{\mathcal D}(X)\in\mathcal D) for every (X).
3. The inclusion (\mathcal D\hookrightarrow\mathcal M) has a left adjoint whose unit is an epimorphism.

Thus submodule-closed subcategories are exactly the **left rejective subcategories**.

This already puts OP into established Auslander–Iyama territory: it asks for equality between the cardinality distributions of the right and left rejective subcategories of (\operatorname{mod}A).

---

## 3. The Auslander-algebra formulation

Let

[
G=\bigoplus_{X\in\mathsf X}X,\qquad
\Gamma=\operatorname{End}_A(G)^{\operatorname{op}}.
]

This is the Auslander algebra of (A). For a subcategory (\mathcal C), let (e_{\mathcal C}) be the sum of the primitive idempotents corresponding to its indecomposable objects, and put

[
I_{\mathcal C}=\Gamma e_{\mathcal C}\Gamma.
]

Categorically, (I_{\mathcal C}) is the ideal of all morphisms in (\mathcal M) factoring through (\mathcal C).

Indeed, for fixed (X),

[
I_{\mathcal C}(-,X)
={f:-\to X\mid f\text{ factors through }\mathcal C}.
]

When (\mathcal C) is quotient-closed,

[
I_{\mathcal C}(-,X)
\cong\operatorname{Hom}*A(-,t*{\mathcal C}X),
]

so this functor is projective. Dually, submodule closure says that the same ideal is projective in the other category variable. This is the standard rejective-ideal correspondence.

Fixing the above convention for (\Gamma), one obtains

[
\begin{aligned}
\mathcal C\text{ quotient-closed}
&\Longleftrightarrow I_{\mathcal C}
\text{ is projective on the right side},\
\mathcal C\text{ submodule-closed}
&\Longleftrightarrow I_{\mathcal C}
\text{ is projective on the left side}.
\end{aligned}
]

Switching the convention (\Gamma\leftrightarrow\Gamma^{\operatorname{op}}) merely interchanges the words “right” and “left.”

Now put

[
B_{\mathcal C}=\Gamma/I_{\mathcal C}.
]

From

[
0\longrightarrow I_{\mathcal C}
\longrightarrow\Gamma
\longrightarrow B_{\mathcal C}
\longrightarrow0
]

we obtain

[
I_{\mathcal C}\text{ projective on a given side}
\quad\Longleftrightarrow\quad
\operatorname{pd}B_{\mathcal C}\leq1
]

on that side. Therefore OP is equivalent to the following purely ring-theoretic statement.

### Auslander idempotent-quotient formulation

For every Auslander algebra (\Gamma),

[
\boxed{
\sum_{\substack{e=\text{sum of primitive idempotents}\
\operatorname{pd}(\Gamma/\Gamma e\Gamma)_{\Gamma}\leq1}}
q^{|e|}
 =======

\sum_{\substack{e=\text{sum of primitive idempotents}\
\operatorname{pd}{}_{\Gamma}(\Gamma/\Gamma e\Gamma)\leq1}}
q^{|e|}.
}
\tag{3.1}
]

Here (|e|) is the number of primitive summands of (e).

This seems to me the sharpest algebraic form of OP. It says that, among the coordinate idempotent quotients of an Auslander algebra, projective dimension at most one has a left-right symmetric cardinality distribution.

Crucially, one must use that (\Gamma) is an Auslander algebra:

[
\operatorname{gl.dim}\Gamma\leq2,\qquad
\operatorname{dom.dim}\Gamma\geq2.
]

A general left-right theorem for arbitrary idempotent ideals would be much too strong.

---

## 4. A projective-injective functor and support antimatroids

There is another exact reformulation which is more combinatorial.

Consider the covariant functor

[
U=\operatorname{Hom}_A(A,-)
]

on (\mathcal M). This is projective because it is representable. It is also injective, since

[
U\cong D\operatorname{Hom}_A(-,DA).
]

Thus (U) is a distinguished projective-injective module over the category algebra of (\mathcal M), equivalently over a suitable opposite of (\Gamma).

For a finite-dimensional functor (F), define

[
\operatorname{supp}F
={X\in\mathsf X\mid F(X)\neq0}.
]

Let

[
\mathsf{QuotSupp}(U)
={\operatorname{supp}Q\mid U\twoheadrightarrow Q},
]

where only distinct supports are counted, and define
(\mathsf{SubSupp}(U)) analogously.

### Proposition 4.1

Complementation gives bijections

[
\begin{aligned}
{\text{quotient-closed }\mathcal C}
&\longleftrightarrow\mathsf{QuotSupp}(U),\
{\text{submodule-closed }\mathcal D}
&\longleftrightarrow\mathsf{SubSupp}(U).
\end{aligned}
]

More precisely,

[
\mathcal C\longmapsto\mathsf X\setminus\operatorname{ind}\mathcal C.
]

#### Proof on the quotient side

For (\mathcal C), define

[
Q_{\mathcal C}
==============

U/[\mathcal C](A,-),
]

where ([\mathcal C](A,X)) consists of maps (A\to X) which factor through an object of (\mathcal C).

For an indecomposable (X),

[
Q_{\mathcal C}(X)=0
\quad\Longleftrightarrow\quad
\operatorname{Hom}_A(A,X)=[\mathcal C](A,X).
]

The latter condition is equivalent to (X\in\operatorname{Fac}\mathcal C). Indeed:

* If (C'\twoheadrightarrow X) with (C'\in\mathcal C), every (A\to X) lifts through (C') because (A) is projective.
* Conversely, choose finitely many maps (A\to X) whose direct sum is epic. If all factor through (\mathcal C), their direct sum gives an epimorphism from an object of (\mathcal C) to (X).

Therefore

[
\operatorname{supp}Q_{\mathcal C}
=\mathsf X\setminus\operatorname{Fac}\mathcal C.
]

This is exactly (\mathsf X\setminus\mathcal C) precisely when (\mathcal C) is quotient-closed.

Conversely, given (U\twoheadrightarrow Q), let

[
\mathcal C={X\in\mathsf X\mid Q(X)=0}.
]

Naturality forces every map factoring through (\mathcal C) into the kernel, so (Q_{\mathcal C}\twoheadrightarrow Q). Hence (Q_{\mathcal C}) is nonzero at every (X\notin\mathcal C), proving (\operatorname{Fac}\mathcal C=\mathcal C). ∎

The submodule statement is the dual argument using

[
D U=\operatorname{Hom}_A(-,DA)
]

and the fact that (DA) is an injective cogenerator.

Consequently,

[
q^nR_Q(A,q^{-1})
=\sum_{T\in\mathsf{QuotSupp}(U)}q^{|T|},
\tag{4.1}
]

and

[
q^nR_S(A,q^{-1})
=\sum_{T\in\mathsf{SubSupp}(U)}q^{|T|}.
\tag{4.2}
]

So OP is exactly:

> The distinct supports of quotient objects and subobjects of this special projective-injective functor (U) have the same cardinality enumerator.

### Proposition 4.2: Both support systems are antimatroids

For any finite-length module (V) over any finite-dimensional algebra,

[
{\operatorname{supp}W\mid W\subseteq V}
]

is an antimatroid. The same is true of the supports of quotients of (V).

Recall that an antimatroid is a family containing (\varnothing), closed under unions, and satisfying accessibility: every nonempty feasible set has an element whose removal remains feasible.

#### Proof

For subobjects, if (W_1,W_2\subseteq V), then

[
\operatorname{supp}(W_1+W_2)
=\operatorname{supp}W_1\cup\operatorname{supp}W_2.
]

For accessibility, fix a support (S), and choose a submodule (W\subseteq V) of minimal length among all submodules with support (S). Choose a maximal proper submodule (W'\subset W). Then (W/W') is simple, hence supported at one primitive vertex (x). If (\operatorname{supp}W'=S), this contradicts minimality. Therefore

[
\operatorname{supp}W'=S\setminus{x}.
]

For quotients, given (V\twoheadrightarrow Q_1,Q_2), the image of

[
V\longrightarrow Q_1\oplus Q_2
]

is a quotient of (V) with support
(\operatorname{supp}Q_1\cup\operatorname{supp}Q_2). Accessibility follows by choosing a quotient of minimal length with a given support and then quotienting it by a simple submodule. ∎

It follows that the quotient-closed and submodule-closed subcategories are both finite **convex geometries**, obtained by taking complements of these antimatroids.

This explains several features of the problem:

* Both sides possess accessibility and canonical greedy orders.
* Their lattices are meet-distributive, but there is no reason for the two lattices to be isomorphic.
* A bijection, if constructed by a greedy procedure, can depend on the whole subcategory rather than on a fixed permutation of (\mathsf X).

---

## 5. Why projective-injective duality by itself is insufficient

One might hope that the statement follows for every projective-injective module (U). That is false coefficientwise.

Let (P) be the bounded poset

[
0<a<b<1,\qquad 0<a<c<1,
]

with (b) and (c) incomparable, and let (\Lambda=kP) be its incidence algebra. The thin representation (U), with one-dimensional vector space at every vertex and identity maps, is simultaneously

[
U=P_0=I_1.
]

Thus (U) is sincere, projective and injective.

Its submodule supports are the upper sets of (P), while its quotient supports are the lower sets. The lower-set enumerator is

[
1+t+t^2+2t^3+t^4+t^5,
]

whereas the upper-set enumerator is

[
1+t+2t^2+t^3+t^4+t^5.
]

They have the same total number, seven, but different coefficient distributions.

Therefore the strong conjecture cannot follow merely from:

* projectivity of (U);
* injectivity of (U);
* sincerity of (U); or
* abstract subobject/quotient duality.

The special Auslander structure of (U=\operatorname{Hom}_A(A,-)), and ultimately the abelian category (\operatorname{mod}A) from which it comes, must enter the proof.

---

## 6. A concrete map from the quotient side to the submodule side

The rejective description produces a natural, although not bijective, bridge.

For quotient-closed (\mathcal C), define

[
F_{\mathcal C}(X)=X/t_{\mathcal C}(X)
]

and

[
\Phi(\mathcal C)
=\operatorname{add}{F_{\mathcal C}(X)\mid X\in\mathcal M}.
]

### Proposition 6.1

(\Phi(\mathcal C)) is submodule-closed.

#### Proof

Let

[
L\hookrightarrow F_{\mathcal C}(X)
]

be a submodule, and let (E\subseteq X) be its inverse image under
(X\twoheadrightarrow F_{\mathcal C}(X)). Then

[
t_{\mathcal C}(X)\subseteq E.
]

Any map (C\to E), with (C\in\mathcal C), composed with (E\hookrightarrow X), has image in (t_{\mathcal C}(X)). Conversely, (t_{\mathcal C}(X)\in\mathcal C) and is a submodule of (E). Hence

[
t_{\mathcal C}(E)=t_{\mathcal C}(X).
]

It follows that

[
L\cong E/t_{\mathcal C}(E)=F_{\mathcal C}(E).
]

The same argument works for submodules of finite direct sums. ∎

Dually, if (\mathcal D) is submodule-closed, the kernels of the universal epimorphisms

[
X\twoheadrightarrow X/r_{\mathcal D}(X)
]

generate a quotient-closed subcategory.

This does not prove OP: (\Phi) can collapse objects or change cardinality. For the fork (1\to3\leftarrow2),

[
\mathcal C=\operatorname{add}{S_1,P_1}
]

has two indecomposables, whereas

[
\Phi(\mathcal C)
=\operatorname{add}{S_2,S_3,P_2}
]

has three. Nevertheless, this map may be useful for an induction because it converts every right-rejective layer into a left-rejective one by taking canonical cokernels.

---

## 7. A linear-polymatroid formulation

Let (\Lambda) be the category algebra acting on (U), with primitive idempotents (e_X), (X\in\mathsf X). For each (X), let

[
L_X=\Lambda e_XU
]

be the submodule of (U) generated by its component at (X). Define

[
\rho_Q(E)=
\dim_k\sum_{X\in E}L_X,\qquad E\subseteq\mathsf X.
]

This is a representable polymatroid rank function. Moreover,

[
Y\in\operatorname{Fac}(E)
\quad\Longleftrightarrow\quad
L_Y\subseteq\sum_{X\in E}L_X
\quad\Longleftrightarrow\quad
\rho_Q(E\cup{Y})=\rho_Q(E).
]

Therefore:

[
\boxed{\text{The quotient-closed subcategories are exactly the flats of }\rho_Q.}
]

Applying the same construction to (DU) over (\Lambda^{\operatorname{op}}) produces a rank function (\rho_S) whose flats are the submodule-closed subcategories.

For any polymatroid rank function (\rho), the cardinality enumerator of its flats has the inclusion-exclusion formula

[
\operatorname{Flat}_{\rho}(q)
=============================

\sum_{\substack{E\subseteq B\subseteq\mathsf X\
\rho(E)=\rho(B)}}
(-1)^{|B|-|E|}q^{|E|}.
\tag{7.1}
]

Indeed, for fixed (E), the inner sum over (B) is

[
\sum_{E\subseteq B\subseteq\operatorname{cl}_{\rho}(E)}
(-1)^{|B|-|E|},
]

which is one if (E) is a flat and zero otherwise.

Thus OP is equivalent to equality of the two signed spanning-pair enumerators

[
\sum_{\substack{E\subseteq B\\rho_Q(E)=\rho_Q(B)}}
(-1)^{|B|-|E|}q^{|E|}
=====================

\sum_{\substack{E\subseteq B\\rho_S(E)=\rho_S(B)}}
(-1)^{|B|-|E|}q^{|E|}.
\tag{7.2}
]

This formulation offers an important alternative to a direct bijection between closed subcategories: one could instead construct a weight-preserving, sign-reversing cancellation on the nonflat pairs. Such a proof would not produce a permutation of indecomposables or an isomorphism of lattices.

---

## 8. Where the Auslander–Reiten structure enters

For

[
B_E=\Gamma/\Gamma e_E\Gamma,
]

the right-hand condition in (3.1) is equivalent to

[
\operatorname{Ext}^2_\Gamma(B_E,S_X)=0
\qquad\text{for every simple }S_X,
\tag{8.1}
]

and the left condition has the analogous form over (\Gamma^{\operatorname{op}}).

Because (\Gamma) is an Auslander algebra, these (\operatorname{Ext}^2)-groups are controlled by the Auslander–Reiten meshes of (\operatorname{mod}A). If

[
0\longrightarrow\tau X
\longrightarrow E_X
\longrightarrow X
\longrightarrow0
]

is an almost split sequence, then the corresponding simple functor has the projective resolution

[
0\longrightarrow
\operatorname{Hom}_A(-,\tau X)
\longrightarrow
\operatorname{Hom}_A(-,E_X)
\longrightarrow
\operatorname{Hom}_A(-,X)
\longrightarrow S_X
\longrightarrow0.
\tag{8.2}
]

The left-side resolutions are the covariant versions of these same mesh complexes. Thus the right and left obstructions in (3.1) are not unrelated: they are calculated from the same collection of almost split sequences, viewed from opposite ends.

The difficulty is that transposing a mesh complex does not send a coordinate quotient

[
\Gamma/\Gamma e_E\Gamma
]

to another coordinate quotient with a fixed vertex permutation. Gaussian elimination changes pivots depending on (E). This appears to be exactly why a global permutation fails.

### The remaining mesh-pivot problem

A sufficient result would be the following.

Fix an ordering of (\mathsf X). For every subset (E), perform canonical elimination on the AR-mesh defect complex calculating

[
\Omega^2(B_E)_{\mathrm{right}}.
]

Use its pivot data to produce a subset (E^\dagger). Prove:

[
|E^\dagger|=|E|,
]

and

[
\Omega^2(B_E)*{\mathrm{right}}=0
\quad\Longleftrightarrow\quad
\Omega^2(B*{E^\dagger})_{\mathrm{left}}=0,
]

with elimination on the transposed mesh complex recovering (E).

Such a construction would be:

* nonlinear in (E), so it would not come from a permutation of (\mathsf X);
* insensitive to lattice order, so it would not give a lattice isomorphism;
* cardinality-preserving but not complementing, so it would not imply palindromicity.

An alternative, and possibly more attainable, target is to use mesh pivoting to prove the signed identity (7.2) directly. Then no bijection of closed sets is required. For Weak OP, one evaluates at (q=1), so the pivot cancellation is allowed to mix the cardinalities (|E|); this may make the weak conjecture substantially easier than the coefficientwise statement.

---

## Assessment

The most useful exact reduction is

[
\boxed{
\text{OP}
\iff
\text{left-right cardinality symmetry for the idempotent quotients }
\Gamma/\Gamma e\Gamma
\text{ of an Auslander algebra with projective dimension }\leq1.
}
]

Equivalently,

[
\boxed{
\text{OP}
\iff
\text{the quotient-support and subobject-support antimatroids of }
U=\operatorname{Hom}_A(A,-)
\text{ have the same }f\text{-vector}.
}
]

The projective-injective property of (U) alone is not enough. What remains to be exploited is the two-step AR-mesh resolution forced by

[
\operatorname{gl.dim}\Gamma\leq2,\qquad
\operatorname{dom.dim}\Gamma\geq2.
]

My strongest candidate for a proof is therefore not a direct map (\mathcal C\mapsto\mathcal D), but an **active-pivot or sign-reversing elimination on the Auslander–Reiten mesh complexes**. It is naturally subset-dependent and is compatible with all three negative observations in the question. I have not proved that pivot lemma, so this is not yet a proof of OP or Weak OP; the reductions and propositions preceding it are complete.

### Standard background references

M. Auslander, “Coherent functors,” in *Proceedings of the Conference on Categorical Algebra, La Jolla 1965*, Springer, 1966.

M. Auslander, I. Reiten and S. O. Smalø, *Representation Theory of Artin Algebras*, Cambridge Studies in Advanced Mathematics 36, 1995.

O. Iyama, *Rejective subcategories of Artin algebras and orders*, for the rejective-subcategory framework.

P. H. Edelman and R. E. Jamison, “The theory of convex geometries,” *Geometriae Dedicata* 19 (1985), 247–270.

## Proposed ledger changes

- None directly. This source installment requires coordinator audit; consolidate only through the later audit and synchronization package.
