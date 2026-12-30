Date: 2026-07-14T19:49:24+09:00
Agent: chatgpt-absorbed
Type: theory
Campaign: independent OP global-mechanism audit source
Source installment: 2 of 9 (owner-provided ChatGPT web transcript)
Import-format notice: Mathematical display delimiters and escapes are preserved as supplied; this wrapper records provenance, not certification.

# Further progress: the mesh obstruction collapses to a socle condition

I pushed the Auslander-algebra route further. I still do not have the final boundary-pivot lemma, so this is not yet a complete proof of OP. However, the homological condition can be reduced much more sharply than the earlier (\operatorname{Ext}^2)-mesh formulation.

The main new point is:

[
\boxed{\text{Over an Auslander algebra, projective dimension }\leq1
\text{ is detected entirely by the socle.}}
]

Consequently, OP becomes a left-right equality for explicit radical-colon conditions on coordinate ideals. This removes most of the homological complexity and isolates the only part where a nontrivial pivot is needed.

---

## 1. Conventions

Put

[
G=\bigoplus_{X\in\operatorname{ind}(\operatorname{mod}A)}X,
\qquad
\Gamma=\operatorname{End}_A(G).
]

I use right (\Gamma)-modules

[
P_X=\operatorname{Hom}_A(G,X)=e_X\Gamma.
]

For a subset (E\subseteq\operatorname{ind}(\operatorname{mod}A)), write

[
e_E=\sum_{X\in E}e_X,\qquad
I_E=\Gamma e_E\Gamma,\qquad
B_E=\Gamma/I_E.
]

With this convention,

[
E\text{ is quotient-closed}
\quad\Longleftrightarrow\quad
(I_E)*\Gamma\text{ is projective}
\quad\Longleftrightarrow\quad
\operatorname{pd}*\Gamma B_E\leq1.
\tag{1.1}
]

Dually,

[
E\text{ is submodule-closed}
\quad\Longleftrightarrow\quad
{}*\Gamma I_E\text{ is projective}
\quad\Longleftrightarrow\quad
\operatorname{pd}*{\Gamma^{\operatorname{op}}}B_E\leq1.
\tag{1.2}
]

The Auslander algebra satisfies

[
\operatorname{gl.dim}\Gamma\leq2,
\qquad
\operatorname{dom.dim}\Gamma\geq2.
]

---

# 2. The socle criterion

For (X\in\operatorname{ind}(\operatorname{mod}A)), let

[
S_X=\operatorname{top}(P_X)
]

be the corresponding simple right (\Gamma)-module.

## Proposition 2.1

For an indecomposable (A)-module (X),

[
\operatorname{pd}_\Gamma S_X\leq1
\quad\Longleftrightarrow\quad
X\text{ is projective over }A.
\tag{2.1}
]

Moreover, the injective envelope (I_\Gamma(S_X)) is projective if and only if (X) is projective.

### Proof

If (X) is nonprojective, its almost split sequence

[
0\longrightarrow \tau X
\longrightarrow E_X
\longrightarrow X
\longrightarrow0
]

gives the minimal projective resolution

[
0\longrightarrow P_{\tau X}
\longrightarrow P_{E_X}
\longrightarrow P_X
\longrightarrow S_X
\longrightarrow0.
]

Hence (\operatorname{pd}S_X=2).

If (X) is projective, every nonisomorphism into (X) factors through

[
\operatorname{rad}X\hookrightarrow X,
]

and therefore

[
0\longrightarrow P_{\operatorname{rad}X}
\longrightarrow P_X
\longrightarrow S_X
\longrightarrow0
]

is a projective resolution. Thus (\operatorname{pd}S_X\leq1).

The injective envelope of (S_X) is

[
I_\Gamma(S_X)=D\operatorname{Hom}_A(X,G).
]

If (X) is projective, Nakayama duality gives

[
D\operatorname{Hom}_A(X,G)
\cong
\operatorname{Hom}*A(G,\nu X)
=P*{\nu X},
]

so it is projective-injective. Conversely, if (I_\Gamma(S_X)) is projective, then (S_X) embeds into a projective. Since (\operatorname{gl.dim}\Gamma\leq2), this implies (\operatorname{pd}S_X\leq1), hence (X) is projective. ∎

The preceding statement extends from simples to arbitrary modules.

## Theorem 2.2: Socle detection

For every finite-dimensional right (\Gamma)-module (M),

[
\boxed{
\operatorname{pd}_\Gamma M\leq1
\quad\Longleftrightarrow\quad
\operatorname{soc}M
\in
\operatorname{add}{S_P\mid P\in\operatorname{ind}\operatorname{proj}A}.
}
\tag{2.2}
]

Dually, for every left (\Gamma)-module (N),

[
\boxed{
\operatorname{pd}*{\Gamma^{\operatorname{op}}}N\leq1
\quad\Longleftrightarrow\quad
\operatorname{soc}{}*\Gamma N
\in
\operatorname{add}{{}_\Gamma S_I\mid I\in\operatorname{ind}\operatorname{inj}A}.
}
\tag{2.3}
]

### Proof

Assume (\operatorname{pd}M\leq1), and let (S\subseteq M) be simple. From

[
0\longrightarrow S\longrightarrow M\longrightarrow M/S\longrightarrow0
]

and (\operatorname{gl.dim}\Gamma\leq2), we obtain

[
\operatorname{pd}S
\leq
\max{\operatorname{pd}M,\operatorname{pd}(M/S)-1}
\leq1.
]

By Proposition 2.1, (S=S_P) for a projective (A)-module (P).

Conversely, suppose every simple in (\operatorname{soc}M) is some (S_P) with (P) projective. Then the injective envelope of (M) is a direct sum of the modules (I_\Gamma(S_P)), all of which are projective-injective. Hence there is an exact sequence

[
0\longrightarrow M\longrightarrow Q\longrightarrow C\longrightarrow0
]

with (Q) projective. Again using (\operatorname{gl.dim}\Gamma\leq2),

[
\operatorname{pd}M
\leq
\max{0,\operatorname{pd}C-1}
\leq1.
]

The left version is the same argument applied to (A^{\operatorname{op}}). Under (D), projective (A^{\operatorname{op}})-modules correspond to injective (A)-modules. ∎

---

# 3. OP as a radical-colon identity

Let

[
J=\operatorname{rad}\Gamma.
]

Let

[
p=\sum_{P\in\operatorname{ind}\operatorname{proj}A}e_P,
\qquad
\iota=\sum_{I\in\operatorname{ind}\operatorname{inj}A}e_I.
]

For a two-sided ideal (I\subseteq\Gamma), define

[
(I:_rJ)={x\in\Gamma\mid xJ\subseteq I},
]

and

[
(I:_lJ)={x\in\Gamma\mid Jx\subseteq I}.
]

Since

[
\operatorname{soc}((\Gamma/I)_\Gamma)
=====================================

\frac{(I:_rJ)}{I},
\tag{3.1}
]

and

[
\operatorname{soc}({}_\Gamma(\Gamma/I))
=======================================

\frac{(I:_lJ)}{I},
\tag{3.2}
]

Theorem 2.2 immediately gives the following.

## Theorem 3.1

For (E\subseteq\operatorname{ind}(\operatorname{mod}A)),

[
\boxed{
E\text{ is quotient-closed}
\quad\Longleftrightarrow\quad
(I_E:_rJ)(1-p)\subseteq I_E.
}
\tag{3.3}
]

Similarly,

[
\boxed{
E\text{ is submodule-closed}
\quad\Longleftrightarrow\quad
(1-\iota)(I_E:_lJ)\subseteq I_E.
}
\tag{3.4}
]

Thus OP is equivalent to the purely multiplicative identity

[
\boxed{
\sum_{\substack{E\subseteq\operatorname{ind}(\operatorname{mod}A)\
(I_E:_rJ)(1-p)\subseteq I_E}}
q^{|E|}
 =======

\sum_{\substack{E\subseteq\operatorname{ind}(\operatorname{mod}A)\
(1-\iota)(I_E:_lJ)\subseteq I_E}}
q^{|E|}.
}
\tag{3.5}
]

This formulation has several advantages:

1. It involves only multiplication by the radical of the Auslander algebra.
2. It avoids calculating any (\operatorname{Ext}^2)-groups.
3. A failure is witnessed by a single socle element, rather than by an arbitrary exact sequence.
4. The only asymmetry is at the projective and injective boundaries of the Auslander–Reiten quiver.

An explicit right-hand obstruction is an element

[
x\in\Gamma\setminus I_E
]

such that

[
xJ\subseteq I_E
]

and whose right vertex is not an (A)-projective vertex. Such an (x+I_E) is a “terminal morphism modulo ([E])” supported at a forbidden boundary. The left obstruction is exactly the transposed notion.

---

# 4. A second exact reformulation using annihilators

Let (Q_R) be the direct sum of all indecomposable projective-injective right (\Gamma)-modules. Then Theorem 2.2 gives

[
{M_\Gamma\mid\operatorname{pd}M\leq1}
=====================================

\operatorname{Sub}Q_R.
\tag{4.1}
]

Indeed, every module of projective dimension at most one embeds in its projective-injective envelope, and every submodule of a projective module has projective dimension at most one because (\operatorname{gl.dim}\Gamma\leq2).

Dually,

[
{{}*\Gamma N\mid\operatorname{pd}*{\Gamma^{\operatorname{op}}}N\leq1}
=====================================================================

\operatorname{Sub}Q_L,
\tag{4.2}
]

where (Q_L) is the minimal faithful projective-injective left module.

Consequently,

[
E\text{ quotient-closed}
\quad\Longleftrightarrow\quad
B_E\hookrightarrow Q_R^m
\quad\text{for some }m.
\tag{4.3}
]

Composing the quotient (\Gamma\twoheadrightarrow B_E) with such an embedding shows that

[
I_E=\operatorname{ann}_r(w_1,\dots,w_m)
\tag{4.4}
]

for some tuple ((w_1,\dots,w_m)\in Q_R^m). Conversely, such an annihilator realization gives an embedding of (B_E) in (Q_R^m).

Thus

[
\boxed{
E\text{ quotient-closed}
\iff
I_E\text{ is a coordinate two-sided right annihilator in }Q_R.
}
\tag{4.5}
]

Dually,

[
\boxed{
E\text{ submodule-closed}
\iff
I_E\text{ is a coordinate two-sided left annihilator in }Q_L.
}
\tag{4.6}
]

The modules (Q_R) and (Q_L) are dual. More concretely, one can take

[
Q_R\simeq\operatorname{Hom}_A(G,DA),
\qquad
Q_L\simeq\operatorname{Hom}_A(A,G),
]

and there is a natural perfect pairing between them.

So OP is now a coordinate-annihilator symmetry for the Morita–Tachikawa bimodule of the Auslander algebra.

The difficulty is very precise: orthogonal complementation gives a clean left-right duality on arbitrary annihilator subspaces, but it does not preserve the property “generated by a subset of primitive vertices.” Turning the orthogonal subspace back into coordinate form is exactly where subset-dependent Gaussian pivoting is required.

---

# 5. Exact-sequence Horn rules reduce to simple kernels and cokernels

There is also a useful reduction directly in (\operatorname{mod}A).

## Proposition 5.1

An additive subcategory (\mathcal C) is quotient-closed if and only if it has the following property:

> Whenever
> [
> 0\longrightarrow S\longrightarrow M\longrightarrow N\longrightarrow0
> ]
> is exact, (S) is simple, and (M\in\mathcal C), then (N\in\mathcal C).

Dually, (\mathcal D) is submodule-closed if and only if

> Whenever
> [
> 0\longrightarrow L\longrightarrow M\longrightarrow S\longrightarrow0
> ]
> is exact, (S) is simple, and (M\in\mathcal D), then (L\in\mathcal D).

### Proof

Suppose the simple-kernel condition holds, and let

[
M\twoheadrightarrow N
]

have kernel (K). Choose a composition series

[
0=K_0\subset K_1\subset\cdots\subset K_r=K.
]

Set (M_j=M/K_j). Then

[
0\longrightarrow K_j/K_{j-1}
\longrightarrow M_{j-1}
\longrightarrow M_j
\longrightarrow0
]

has simple kernel. Starting from (M_0=M\in\mathcal C), induction gives (M_r=N\in\mathcal C).

The dual argument uses a composition series of the quotient (M/L). ∎

Thus quotient closure is generated by “remove a simple from the socle,” while submodule closure is generated by “remove a simple from the top.”

The collective phenomena do not disappear: a simple submodule may be diagonally embedded in a direct sum, as in

[
P_1\oplus P_2\twoheadrightarrow I_3
]

for the fork quiver. But all such collective behavior is concentrated into elementary simple-kernel operations.

---

# 6. Why dominant dimension is indispensable

The new socle theorem also shows exactly why one must use the full Auslander condition, not merely global dimension two.

Consider the algebra (\Lambda=kQ/I) with

[
0\xrightarrow{a}1,\qquad
0\xrightarrow{b}2,\qquad
2\xrightarrow{c}0,
]

and relations saying that the two paths

[
2\xrightarrow{c}0\xrightarrow{a}1,
\qquad
2\xrightarrow{c}0\xrightarrow{b}2
]

are zero.

Both the right and left global dimensions are two. For

[
I_E=\Lambda e_E\Lambda,
]

the coordinate ideals which are right-projective are

[
\varnothing,\quad
{1},\quad
{2},\quad
{0,2},\quad
{1,2},\quad
{0,1,2}.
]

Hence their polynomial is

[
1+2q+2q^2+q^3.
]

The left-projective coordinate ideals are

[
\varnothing,\quad
{1},\quad
{2},\quad
{1,2},\quad
{0,1,2},
]

with polynomial

[
1+2q+q^2+q^3.
]

Thus global dimension two alone does not give even Weak OP.

This algebra has dominant dimension less than two. In particular, a simple of projective dimension at most one can have a nonprojective injective envelope, so the implication

[
\operatorname{pd}M\leq1
\Longrightarrow
E(M)\text{ projective}
]

fails. That is precisely the point used in Theorem 2.2.

---

# 7. Why the ordinary transpose still fails

For

[
A=k(1\longrightarrow2),
]

write the indecomposables as

[
0=S_1,\qquad 1=P_1,\qquad 2=S_2.
]

The quotient-closed subsets are

[
\varnothing,{0},{2},{0,1},{0,2},{0,1,2},
]

while the submodule-closed subsets are

[
\varnothing,{0},{2},{0,2},{1,2},{0,1,2}.
]

Thus the only nontrivial rank-two move is

[
{0,1}\rightsquigarrow{1,2}.
]

The Auslander algebra is the bound quiver algebra

[
0\longrightarrow1\longrightarrow2,
\qquad
(\text{length-two path})=0.
]

For a quotient-closed (E), the canonical support (\tau)-tilting pair is

[
(B_E,e_E\Gamma).
]

Ordinary transpose or the usual (\tau)-tilting dagger sends its projective part to the projective summands of (B_E). Therefore the number of deleted vertices becomes

[
#{\text{indecomposable projective }\Gamma
\text{-summands of }B_E},
]

not (|E|).

For example, for (E={0,1}), the surviving module (B_E) is itself projective, so ordinary transpose produces a projective part of size one instead of two.

This is the exact reason the naive transpose does not prove OP.

---

# 8. The corrected boundary-pivot statement

The socle reduction shows that the interior AR meshes are not the essential difficulty. At the level of defect complexes, an interior almost split sequence and its transpose match exactly. Rank changes only when a projective or injective boundary summand is minimized.

This suggests the following precise target.

## Boundary-pivot lemma

Let (\Gamma) be an Auslander algebra and let (E) satisfy the right colon condition

[
(I_E:_rJ)(1-p)\subseteq I_E.
]

Form the coordinate quotient (B_E) and its canonical embedding into its injective envelope

[
B_E\hookrightarrow E_\Gamma(B_E),
]

where (E_\Gamma(B_E)) is projective-injective by Theorem 2.2.

Lift this to a map

[
\Gamma\longrightarrow E_\Gamma(B_E)
]

with kernel (I_E). Transpose this map through the canonical projective-injective two-term resolution supplied by

[
\operatorname{dom.dim}\Gamma\geq2.
]

Then perform minimal AR-mesh elimination, always using a fixed total ordering to choose a pivot.

The needed statement is:

1. The reduced left complex is the coordinate complex associated with some subset (F).
2. (F) satisfies
   [
   (1-\iota)(I_F:_lJ)\subseteq I_F.
   ]
3. The number of boundary pivots is preserved:
   [
   |F|=|E|.
   ]
4. Performing the transposed elimination recovers (E).

This would give a rank-preserving bijection

[
E\longmapsto F
]

between quotient-closed and submodule-closed subsets.

The construction is necessarily subset-dependent:

* the injective envelope of (B_E) depends on (E);
* the available AR cancellations depend on which morphisms factor through (E);
* pivot labels change after earlier cancellations.

Hence it does not define a permutation of indecomposable (A)-modules. It also does not preserve inclusion, so it need not give a lattice isomorphism or anti-isomorphism. Finally, it does not use complementation, so it implies no palindromicity.

For Weak OP, one only needs an ungraded boundary cancellation: pivots may change (|E|). For strong OP, the pivot count must be preserved. This cleanly separates the two conjectures.

---

# 9. Some coefficients can already be proved directly

Let

[
n=|\operatorname{ind}(\operatorname{mod}A)|,
\qquad
s=|\operatorname{ind}\operatorname{proj}A|
=|\operatorname{ind}\operatorname{inj}A|.
]

Then on both sides,

[
a_0=a_n=1.
]

Also,

[
a_1=s.
]

Indeed, (\operatorname{add}X) is quotient-closed only if (X) is simple: a nonsimple indecomposable has a proper simple quotient. Conversely, quotients of sums of a simple module are sums of that simple. The submodule argument is dual.

At the other end,

[
a_{n-1}=s
]

on both sides.

For the quotient side, the subcategory containing every indecomposable except (X) is quotient-closed precisely when (X) is projective:

* If (X) is projective and a quotient of a sum of the other indecomposables had (X) as a summand, the epimorphism onto (X) would split, contradicting Krull–Schmidt.
* If (X) is nonprojective, its projective cover is a sum of indecomposable projectives different from (X), and it surjects onto (X).

Dually, the complement of (X) is submodule-closed precisely when (X) is injective.

Therefore OP is already known at the four extremal coefficients:

[
[q^0],\quad[q^1],\quad[q^{n-1}],\quad[q^n].
]

---

# Current assessment

The sharpest form reached so far is

[
\boxed{
R_Q(A,q)=
\sum_{\substack{E\(I_E:_rJ)(1-p)\subseteq I_E}}q^{|E|}
}
]

and

[
\boxed{
R_S(A,q)=
\sum_{\substack{E\(1-\iota)(I_E:_lJ)\subseteq I_E}}q^{|E|}.
}
]

So the conjecture no longer requires comparing all quotient and submodule Horn rules. It asks for a graded left-right symmetry between the coordinate ideals whose quotient regular modules have socle on the appropriate Auslander boundary.

The remaining obstacle is not an arbitrary mesh calculation. It is a boundary-minimalization problem for the projective-injective core of the Auslander algebra. A successful proof should therefore be sought as a corrected transpose—ordinary defect transpose on interior meshes, followed by a canonical projective/injective boundary pivot.

## Proposed ledger changes

- None directly. This source installment requires coordinator audit; consolidate only through the later audit and synchronization package.
