Date: 2026-07-14T19:49:27+09:00
Agent: chatgpt-absorbed
Type: theory
Campaign: independent OP global-mechanism audit source
Source installment: 6 of 9 (owner-provided ChatGPT web transcript)
Import-format notice: Mathematical display delimiters and escapes are preserved as supplied; this wrapper records provenance, not certification.

I pursued the rank-independent route. I do not yet have the final straightening lemma, but the conjecture can now be organized around one global object and one uniform mutation problem. In particular, there is no need in principle to continue with ranks (4,5,\ldots).

# 1. A rank-free support-spectrum formulation

Let

[
\mathcal M=\operatorname{mod}A,\qquad
G=\bigoplus_{X\in\operatorname{ind}\mathcal M}X,
\qquad
n=|\operatorname{ind}\mathcal M|.
]

Choose the module convention for the Auslander algebra (\Gamma) in which

[
U=\operatorname{Hom}_A(A,-)
]

is a right (\Gamma)-module. Thus

[
U(X)=\operatorname{Hom}_A(A,X)\cong X.
]

The module (U) is a minimal faithful projective-injective (\Gamma)-module.

For a (\Gamma)-module (M), write

[
\operatorname{supp}M
====================

{X\in\operatorname{ind}\mathcal M\mid M(X)\neq0}.
]

Define the two support spectra

[
\Sigma_{\leq1}^{\mathrm{pd}}(\Gamma)
====================================

{\operatorname{supp}M\mid
\operatorname{pd}_\Gamma M\leq1},
]

and

[
\Sigma_{\leq1}^{\mathrm{id}}(\Gamma)
====================================

{\operatorname{supp}N\mid
\operatorname{id}_\Gamma N\leq1}.
]

## Theorem 1.1

For the Auslander algebra (\Gamma),

[
\boxed{
q^nR_S(A,q^{-1})
================

\sum_{T\in\Sigma_{\leq1}^{\mathrm{pd}}(\Gamma)}
q^{|T|}
}
\tag{1.1}
]

and

[
\boxed{
q^nR_Q(A,q^{-1})
================

\sum_{T\in\Sigma_{\leq1}^{\mathrm{id}}(\Gamma)}
q^{|T|}.
}
\tag{1.2}
]

Consequently, OP is equivalent to the rank-free statement

[
\boxed{
\sum_{T\in\Sigma_{\leq1}^{\mathrm{pd}}(\Gamma)}q^{|T|}
======================================================

\sum_{T\in\Sigma_{\leq1}^{\mathrm{id}}(\Gamma)}q^{|T|}.
}
\tag{1.3}
]

So the conjecture is a symmetry between the vertex-support spectra of the two homological classes

[
\operatorname{pd}\leq1
\qquad\text{and}\qquad
\operatorname{id}\leq1
]

over an Auslander algebra.

## Proof

We already know that complements of quotient-closed subcategories are supports of quotients of (U), while complements of submodule-closed subcategories are supports of submodules of (U).

It remains to identify those two module classes homologically.

### Submodules of (U)

I claim that

[
\operatorname{Sub}U
===================

{M\mid\operatorname{pd}_\Gamma M\leq1},
\tag{1.4}
]

where (\operatorname{Sub}U) permits embeddings into finite direct sums of (U).

If

[
0\longrightarrow M\longrightarrow U^m\longrightarrow C\longrightarrow0
]

is exact, then (\operatorname{pd}U=0), and

[
\operatorname{gl.dim}\Gamma\leq2
]

gives

[
\operatorname{pd}M
\leq
\max{0,\operatorname{pd}C-1}
\leq1.
]

Conversely, suppose (\operatorname{pd}M\leq1). Every simple submodule (S\subseteq M) also has projective dimension at most one. For an Auslander algebra, such simples are exactly those whose injective envelopes are projective. Therefore the injective envelope (E(M)) is projective-injective, and hence

[
E(M)\in\operatorname{add}U.
]

Thus (M\hookrightarrow U^m).

### Quotients of (U)

Dualizing (1.4) gives

[
\operatorname{Fac}U
===================

{N\mid\operatorname{id}_\Gamma N\leq1}.
\tag{1.5}
]

Finally, passing from (U^m) to one copy of (U) does not change the possible supports.

If (M\subseteq U^m), take the images of (M) under the (m) coordinate projections (U^m\to U). Their sum is a submodule of (U) with the same support as (M).

If (U^m\twoheadrightarrow N), write the map using components (f_j:U\to N). The image of

[
U\longrightarrow N^m,
\qquad
u\longmapsto(f_1(u),\ldots,f_m(u))
]

is a quotient of (U) with the same support as (N). ∎

This is the cleanest all-rank formulation I have found so far.

---

# 2. One canonical submodule and quotient for every subset

Fix primitive idempotents (e_X) indexed by the indecomposable (A)-modules. For

[
T\subseteq\operatorname{ind}\mathcal M,
]

put

[
e_{T^c}=\sum_{X\notin T}e_X,
\qquad
I_T=\Gamma e_{T^c}\Gamma.
]

Define

[
K_T=\operatorname{ann}_U(I_T)
=============================

{u\in U\mid uI_T=0},
\tag{2.1}
]

and

[
Q_T=U/UI_T.
\tag{2.2}
]

Then (K_T) is the largest submodule of (U) supported inside (T), while (Q_T) is the largest quotient of (U) supported inside (T).

## Proposition 2.1

[
\boxed{
T\in\Sigma_{\leq1}^{\mathrm{pd}}(\Gamma)
\iff
\operatorname{supp}K_T=T,
}
\tag{2.3}
]

and

[
\boxed{
T\in\Sigma_{\leq1}^{\mathrm{id}}(\Gamma)
\iff
\operatorname{supp}Q_T=T.
}
\tag{2.4}
]

### Proof

Suppose (M\subseteq U^m) has support (T). As in the preceding proof, the sum of its coordinate images is a submodule (W\subseteq U) with support (T). Since (W) is annihilated by (I_T),

[
W\subseteq K_T.
]

Hence (K_T) is nonzero at every vertex in (T).

The converse follows by taking (M=K_T). The quotient statement is dual. ∎

Thus every subset (T) is tested by one canonical object, not by an existential search over all modules.

---

# 3. Every rank is controlled by one action tensor

The conditions in Proposition 2.1 are kernels and cokernels of two flattenings of the same multiplication tensor

[
U\otimes_k\Gamma\longrightarrow U.
]

Fix (i\in T). Define

[
\alpha_{T,i}:
Ue_i
\longrightarrow
\bigoplus_{j\notin T}
\operatorname{Hom}_k(e_i\Gamma e_j,Ue_j)
\tag{3.1}
]

by

[
\alpha_{T,i}(u)(a)=ua.
]

Then

[
\ker\alpha_{T,i}=K_Te_i.
\tag{3.2}
]

Also define

[
\beta_{T,i}:
\bigoplus_{j\notin T}
Ue_j\otimes_k e_j\Gamma e_i
\longrightarrow
Ue_i
\tag{3.3}
]

by multiplication:

[
u\otimes a\longmapsto ua.
]

Then

[
\operatorname{coker}\beta_{T,i}=Q_Te_i.
\tag{3.4}
]

Therefore

[
T\in\Sigma_{\leq1}^{\mathrm{pd}}(\Gamma)
\iff
\ker\alpha_{T,i}\neq0
\quad\text{for every }i\in T,
\tag{3.5}
]

while

[
T\in\Sigma_{\leq1}^{\mathrm{id}}(\Gamma)
\iff
\operatorname{coker}\beta_{T,i}\neq0
\quad\text{for every }i\in T.
\tag{3.6}
]

Moreover,

[
D\beta_{T,i}^{,U}
\cong
\alpha_{T,i}^{,DU}.
\tag{3.7}
]

Thus OP is exactly a zero-pattern reciprocity between the kernel blocks and cokernel blocks of one action tensor.

This is genuinely independent of rank. Rank (r) simply means restricting the same tensor to (r) retained primitive blocks.

---

# 4. A useful obstruction: projective-injective duality alone fails

The preceding formulation raises the tempting possibility that the support-spectrum equality might hold for every projective-injective module over every algebra of global dimension two. That is false—even for the ungraded count.

Consider

[
\Lambda
 =======

k\left(
1\xrightarrow{a}2\xrightarrow{b}3\xrightarrow{c}4
\right)/(ba).
\tag{4.1}
]

Let

[
U=P_1\oplus P_2.
]

As a quiver representation,

[
U:
\qquad
k
\xrightarrow{\binom10}
k^2
\xrightarrow{(0\ \ 1)}
k
\xrightarrow{1}
k.
\tag{4.2}
]

Here

[
P_1\simeq I_2,
\qquad
P_2\simeq I_4,
]

so (U) is faithful, projective and injective.

The possible submodule supports of (U) are

[
\begin{aligned}
&\varnothing,\quad
{2},\quad
{1,2},\quad
{4},\quad
{2,4},\
&{1,2,4},\quad
{3,4},\quad
{2,3,4},\quad
{1,2,3,4}.
\end{aligned}
]

Their polynomial is

[
1+2q+3q^2+2q^3+q^4.
\tag{4.3}
]

The possible quotient supports are

[
\begin{aligned}
&\varnothing,\quad
{1},\quad
{2},\quad
{1,2},\
&{2,3},\quad
{1,2,3},\quad
{2,3,4},\quad
{1,2,3,4},
\end{aligned}
]

with polynomial

[
1+2q+2q^2+2q^3+q^4.
\tag{4.4}
]

Thus even the total numbers differ:

[
9\neq8.
]

This algebra has

[
\operatorname{gl.dim}\Lambda=2
]

but

[
\operatorname{dom.dim}\Lambda=1.
]

For example, the injective envelope of (P_4=S_4) is the projective-injective (P_2), but the next injective in its resolution is not projective.

So the conjecture cannot be proved from any of the following alone:

[
U\text{ projective-injective},\qquad
U\text{ faithful},\qquad
\operatorname{gl.dim}\Gamma\leq2.
]

The second projective-injective term supplied by

[
\operatorname{dom.dim}\Gamma\geq2
]

is indispensable.

---

# 5. The dominant-dimension-two complex

For an Auslander algebra there is a minimal injective resolution

[
0\longrightarrow
\Gamma
\longrightarrow
U^0
\xrightarrow{d}
U^1
\xrightarrow{h}
I^2
\longrightarrow0,
\tag{5.1}
]

where

[
U^0,U^1\in\operatorname{add}U.
]

This is the extra structure absent in the preceding counterexample.

Let

[
B_E=\Gamma/\Gamma e_E\Gamma.
]

Applying (\operatorname{Hom}_\Gamma(B_E,-)) to (5.1) gives one fixed complex

[
\operatorname{Hom}(B_E,U^0)
\longrightarrow
\operatorname{Hom}(B_E,U^1)
\longrightarrow
\operatorname{Hom}(B_E,I^2).
\tag{5.2}
]

Its last cohomology is

[
\operatorname{Ext}^2_\Gamma(B_E,\Gamma).
]

Because (\operatorname{gl.dim}\Gamma\leq2),

[
\operatorname{pd}*\Gamma B_E\leq1
\iff
\operatorname{Ext}^2*\Gamma(B_E,\Gamma)=0.
\tag{5.3}
]

For completeness, if a minimal projective resolution of (B_E) has a nonzero second projective (P_2), then after applying (\operatorname{Hom}_\Gamma(-,\Gamma)), the image in (P_2^*) lies in its radical. Hence the second (\operatorname{Ext}) group has a nonzero top.

Therefore all quotient-closed subsets, in every rank, are detected by exactness of coordinate restrictions of the single dominant complex (5.1). The left condition is detected by the corresponding left dominant complex.

This is the matrix complex I was looking for. The unresolved step is a block Gaussian elimination theorem relating the right and left coordinate restrictions.

---

# 6. The partial-tilting interpretation

Suppose (E) is quotient-admissible, so that

[
\operatorname{pd}_\Gamma B_E\leq1.
]

Then (B_E) is a partial tilting module.

Indeed,

[
\operatorname{Ext}^1_\Gamma(B_E,B_E)=0.
\tag{6.1}
]

To see this, put (I_E=\Gamma e_E\Gamma). Since (I_E^2=I_E) and (B_EI_E=0), every map

[
I_E\longrightarrow B_E
]

vanishes: if (x=\sum y_jz_j) with (y_j,z_j\in I_E), then

[
f(x)=\sum f(y_j)z_j=0.
]

Applying (\operatorname{Hom}_\Gamma(-,B_E)) to

[
0\longrightarrow I_E\longrightarrow\Gamma\longrightarrow B_E\longrightarrow0
]

therefore gives (6.1).

The module (B_E) has exactly

[
n-|E|
]

nonisomorphic indecomposable summands. Hence

[
\operatorname{rk}K_0\bigl(\operatorname{thick}B_E\bigr)
=======================================================

n-|E|.
\tag{6.2}
]

Equivalently, its tilting-perpendicular category

[
\mathcal W_E
============

# B_E^{\perp_{0,1}}

{M\mid
\operatorname{Hom}(B_E,M)=0=
\operatorname{Ext}^1(B_E,M)}
\tag{6.3}
]

has Grothendieck rank

[
\operatorname{rk}K_0(\mathcal W_E)=|E|.
\tag{6.4}
]

This identifies the rank (|E|) categorically: it is not merely the size of a chosen subset, but the rank of a perpendicular category.

That observation is important because derived duality automatically preserves it.

---

# 7. The proposed global straightening lemma

Let

[
\mathbf D_\Gamma
================

R\operatorname{Hom}_\Gamma(-,\Gamma)
]

be the perfect duality

[
K^b(\operatorname{proj}\Gamma)
\longrightarrow
K^b(\Gamma\operatorname{-proj})^{\operatorname{op}}.
]

For quotient-admissible (E), the object

[
\mathbf D_\Gamma(B_E)
]

is represented by the two-term complex

[
\Gamma
\longrightarrow
I_E^*.
\tag{7.1}
]

Ordinary transpose takes this complex at face value and therefore fails to preserve the number of deleted vertices. The correction must straighten the entire thick subcategory generated by (7.1), rather than taking one of its cohomology modules too early.

The uniform statement I would now try to prove is the following.

## Coordinate straightening lemma

For every (E) satisfying

[
\operatorname{pd}(B_E)_\Gamma\leq1,
]

there is a unique subset (E^\dagger) such that

[
\operatorname{pd}*{\Gamma^{\operatorname{op}}}B*{E^\dagger}\leq1
\tag{7.2}
]

and

[
\boxed{
\mathbf D_\Gamma
\bigl(\operatorname{thick}B_E\bigr)
===================================

\operatorname{thick}({}*\Gamma B*{E^\dagger}).
}
\tag{7.3}
]

Moreover, applying the same construction on the left recovers (E).

This one lemma would prove strong OP immediately.

Indeed, perfect duality preserves Grothendieck rank, so

[
\begin{aligned}
n-|E|
&=
\operatorname{rk}K_0(\operatorname{thick}B_E)\
&=
\operatorname{rk}K_0(
\operatorname{thick}{}*\Gamma B*{E^\dagger})\
&=
n-|E^\dagger|.
\end{aligned}
]

Therefore

[
|E^\dagger|=|E|.
\tag{7.4}
]

So in this route, the coefficientwise statement costs no more than the weak statement. Rank preservation follows automatically from (K_0); it does not need a separate combinatorial argument.

This is one reason I now believe a categorical proof should prove strong OP directly.

---

# 8. A genuine induction that does not proceed coefficient by coefficient

The coordinate straightening problem admits an induction by rank-one tilting reductions.

Because quotient-closed subsets form a convex geometry, one can choose a chain

[
\varnothing
===========

E_0
\subset E_1
\subset\cdots\subset
E_r=E,
\qquad
|E_j|=j,
\tag{8.1}
]

in which every (E_j) is quotient-closed.

The partial tilting modules

[
B_{E_0},B_{E_1},\ldots,B_{E_r}
]

differ by rank-one silting reductions. Applying (\mathbf D_\Gamma) turns this into a sequence of rank-one mutations on the left.

The required one-step statement is:

> Whenever two adjacent right coordinate partial tilting quotients differ by one primitive vertex, the dual rank-one mutation admits a unique left coordinate realization.

The new left subset need only have cardinality one larger. It need not contain the previous subset: earlier pivot choices may be replaced during Gaussian reduction. Consequently, this induction does not give a lattice homomorphism and is compatible with the known failure of lattice isomorphism and anti-isomorphism.

If the one-step coordinate realization is unique, confluence becomes automatic. Different chains ending at (E) produce the same derived subcategory

[
\mathbf D_\Gamma(\operatorname{thick}B_E),
]

so they must produce the same (E^\dagger). In other words, one does not have to verify all higher path/fork/diamond identities separately; they become shadows of uniqueness in the derived category.

This gives a concrete rank-independent induction:

[
\boxed{
\text{prove one uniform rank-one coordinate-heart mutation lemma,
then iterate.}
}
]

The reduced intermediate algebras need not themselves be Auslander algebras. Therefore the induction must carry the restricted dominant complex (5.1) as part of the data. The stable inductive class should consist of partial-tilting perpendicular categories equipped with that two-term projective-injective complex.

---

# 9. Relation with the low-corank calculations

The earlier corank calculations now have a coherent interpretation.

* Corank one is straightening a one-dimensional perpendicular category.
* Corank two is one nontrivial rank-one mutation, visible as an AR-mesh rotation.
* Corank three is the first time two rank-one mutations overlap; paths, forks and shortcut triangles are the coordinate description of two possible Gaussian elimination orders.
* At higher corank, parallel factorization routes are not new kinds of phenomena. They are larger matrices in the same restricted dominant complex.

So I no longer think that corank four should be treated by classifying all four-object pictures. Its proper role would be to test the rank-one coordinate-realization lemma in the first case where the restricted matrix has a genuinely multidimensional pivot space.

# Current status

The completed new part is the rank-free equivalence

[
\boxed{
\text{OP}
\iff
\text{support spectra of }\operatorname{pd}\leq1
\text{ and }\operatorname{id}\leq1
\text{ modules over }\Gamma
\text{ have the same }f\text{-vector}.
}
]

Every subset is tested canonically by

[
K_T=\operatorname{ann}*U(\Gamma e*{T^c}\Gamma)
]

and

[
Q_T=U/U\Gamma e_{T^c}\Gamma,
]

which are kernel and cokernel blocks of one action tensor.

The explicit four-vertex example shows that projective-injective duality and global dimension two are insufficient; dominant dimension two is precisely the extra global exactness needed.

The remaining all-rank problem is now:

[
\boxed{
\text{straighten the perfect dual of every coordinate partial tilting quotient
to a unique coordinate left quotient.}
}
]

That is one uniform mutation theorem, not an infinite collection of coefficient identities.

## Proposed ledger changes

- None directly. This source installment requires coordinator audit; consolidate only through the later audit and synchronization package.
