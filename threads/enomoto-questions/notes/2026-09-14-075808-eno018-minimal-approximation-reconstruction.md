# Minimal approximation kernels from a finite valued AR graph

Date: 2026-09-14T07:58:08+09:00
Agent: /root
Status: proved/agent; not owner-checked

## Theorem and input

Let A be a representation-finite Artin algebra, with finite left modules,
and let I be its indecomposable isomorphism classes. Its valued
Auslander–Reiten translation graph, retaining both arrow valuations and
projective/injective marks, determines the source and kernel of a minimal
right add M-approximation of every finite module X, with indecomposable
summand multiplicities. The input for M is its summand support and the input
for X is its multiplicity vector. Dually, it determines the target and
cokernel of a minimal left approximation.

No standardness, algebraic-closure, splitness, or characteristic assumption
is needed. The input is assumed realizable as the actual graph of such an
algebra; this is not a graph-realization algorithm.

This answers ENO-018 affirmatively in its intended representation-finite
scope. Minimality is essential when only M and X are specified: adding an
arbitrary zero component to an approximation adds that source summand to
its kernel. For a nonminimal approximation, specifying its source
multiplicities recovers the kernel by the existing mesh formula.

The proof uses the ordinary factor-Hom theorem
[op-invariance:32](../../op-invariance/CLAIMS.md#32-finite-valued-ar-graphs-determine-factor-hom-lengths-and-quotient-closures)
and a further application of Iyama's ladder theorem. It computes a socle
through a transpose of a simple functor, rather than assuming that Hom
lengths alone determine minimal generators.

## 1. Minimal kernels and functor socles

Put C=mod A, K=ind add M and Q=C/[add K]. For X outside K define

```text
F_X = Q(-,X), regarded as a contravariant functor on C.
```

Write h_U=C(-,U), h^U=C(U,-), and let S_T and S^T be the corresponding
contravariant and covariant simple functors at an indecomposable T.
Let f:E→X be a minimal right add M-approximation and L=ker f.
Every map through add M factors through f, so

```text
0 → h_L → h_E → h_X → F_X → 0.                         (1)
```

This is a minimal projective resolution in the finite functor category.
Indeed, h_E→[add M](-,X) is an epimorphism and is right minimal by Yoneda
and right minimality of f; hence it is a projective cover.
The differential h_E→h_X is radical because X is indecomposable outside K.
Thus applying Hom(-,S_T) to (1) kills the differentials. If R is a
commutative Artin base for A and

```text
Δ_T = End_A(T)/rad End_A(T),     d_T = length_R Δ_T,
```

then

```text
length_R Ext²(F_X,S_T) = [L:T] d_T.                    (2)
```

Here and below Ext between functors is taken in the functor category,
and [L:T] means indecomposable summand multiplicity.

Let D be the usual exact Artin R-duality. For noninjective T, write its
almost-split sequence as

```text
0 → T → V → Y → 0,       Y=τ⁻T.
```

Applying covariant representables and dualizing gives an injective
resolution

```text
0 → S_T → D h^T → D h^V → D h^Y → 0.                  (3)
```

The identification D S^T≅S_T is sufficient here; no chosen identification
of division rings is part of the input. The natural isomorphism
Hom(F,D h^U)≅D F(U) yields

```text
Ext²(F_X,S_T) ≅ D ker(F_X(Y) → F_X(V)).                 (4)
```

The map V→Y is right almost split. Consequently the kernel in (4) is
exactly (soc F_X)(Y): it consists of the elements annihilated by every
incoming radical morphism to Y.

If T is injective, its left boundary map T→T/soc T instead gives an
injective resolution of S_T of length at most one. Therefore [L:T]=0.

The quotient functor C→Q sends radicals onto radicals, so this socle is
also the socle of Q(-,X) in the functor category of Q. It vanishes at
vertices in K. We obtain the useful identity

```text
[L:T] d_T = length_R (soc Q(-,X))(τ⁻T)  (T noninjective),
[L:T]     = 0                            (T injective). (5)
```

Thus it remains to compute socles of representables in the finite
τ-category Q. Formula (5) is not yet the reconstruction theorem; the
next section supplies the missing graph-only computation.

## 2. Computing the socle by a reverse ladder

Let θ⁺_Q,τ⁺_Q and θ⁻_Q,τ⁻_Q denote the right and left middle and
translation operators in Q. They are determined by restriction of the
ambient valued graph. Delete K-summands from the middles and translations;
also set a translation to zero whenever its corresponding restricted
middle is zero. Keep the two middle operators distinct.

For surviving Y, let

```text
μ_Y : θ⁺_Q Y → Y
```

be its right almost-split map in Q. Define the covariant functor

```text
T_Y = coker(Q(Y,-) → Q(θ⁺_Q Y,-)).
```

This is the transpose of the contravariant simple at Y, using its
minimal projective presentation. The map μ_Y has a left ladder by the
dual of Iyama I, 3.3(2). The contravariant cokernel of μ_Y is simple,
so the dual of Iyama I, 7.1 applies. Together with the dual of 4.1 it
gives the following actual radical-layer multiplicities of T_Y:

```text
w_0 = [θ⁺_Q Y],
w_1 = (θ⁻_Q w_0 − e_Y)_+,
w_n = (θ⁻_Q w_(n−1) − τ⁻_Q w_(n−2))_+   (n≥2).       (6)
```

The notation e_Y is the unit vector and positive part is coordinatewise.
If θ⁺_Q Y=0 then T_Y=0 and every layer is zero.
Because Q is Artinian and has finitely many vertices, its radical is
nilpotent. Hence (6) terminates and

```text
t_Y(X) := Σ_(n≥0) (w_n)_X
        = length_(End_A X) T_Y(X),                    (7)
```

where End_A X acts by postcomposition. The quotient endomorphism ring
has the same residue division ring as End_A X, so these composition
lengths agree with those computed in Q.

The existing reverse factor ladders also give

```text
G(U,X) = length_(End_A X) Q(U,X)
```

under postcomposition. Evaluate the definition of T_Y at X. The exact
sequence

```text
0 → (soc Q(-,X))(Y) → Q(Y,X)
  → Q(θ⁺_Q Y,X) → T_Y(X) → 0
```

proves that

```text
s_Y(X) := G(Y,X) − Σ_Z [θ⁺_Q Y:Z] G(Z,X) + t_Y(X)     (8)
```

is the composition length of that socle as a left End_A X-module.
All three terms in (8) are now graph-computable.

There is a load-bearing side distinction in Iyama I, 7.1:
the hypothesis is that the *covariant* cokernel Cok H^{a_0}
is semisimple when computing a *right* ladder. Passing to Q^op makes
the required hypothesis exactly the simplicity of the contravariant
cokernel of μ_Y. The original page image was checked to distinguish
the superscript from a subscript.

## 3. Division-ring normalization

The actual numbers d_U need not be supplied. Along an arrow U→V set

```text
r=[θ⁺V:U],       l=[θ⁻U:V].
```

The irreducible-morphism bimodule has R-length both r d_U and l d_V.
Thus choose positive rational weights a_U, one arbitrary common scale
in each connected component, satisfying

```text
r a_U = l a_V.                                          (9)
```

They are uniquely determined up to that scale and are proportional to
the actual d_U. Consistency follows from the hypothesis that the graph
is an actual valued AR graph.

A nonzero socle term in (5) places X and T in the same AR component:
Y and X are connected by a nonzero map, hence by a radical path (or are
equal); the almost-split sequence connects T and Y. Nilpotence of the
ambient categorical radical justifies the radical-path assertion.
Therefore the arbitrary component scales cancel. Combining (5) and (8)
gives the explicit kernel formula

```text
[L:T] = (a_X/a_T) s_(τ⁻T)(X)    if T is noninjective and τ⁻T∉K,
[L:T] = 0                      otherwise.               (10)
```

Zero socle terms contribute zero across components. The expression in
(10) is automatically a nonnegative integer by the preceding proof.
Using unweighted dimensions in (10) would fail in valued Artin scope.

## 4. Recovering the source and the dual answer

The ordinary normalized Hom matrix H and representable mesh matrix B
satisfy HB=1, where

```text
B e_U = e_U−[θ⁺U]+[τU]     (U nonprojective),
B e_P = e_P−[rad P]        (P projective).
```

Let f_X(Z) be the normalized composition length of Q(Z,X) under
precomposition by End_A Z. The existing factor ladder computes f_X.
Taking normalized lengths in (1) gives

```text
H[L] = H[E] − H e_X + f_X,
[E]  = e_X + [L] − B f_X.                              (11)
```

Equations (6), (8), (10), and (11) give a terminating graph-only
algorithm for both the kernel and the approximation source.

For X∈K use its identity approximation. For a decomposable X take the
direct sum of the minimal approximations of its summands, with
multiplicity: their representable projective covers show that this sum
is again minimal. This also covers M=0, giving the zero source and
zero kernel. Reverse the graph and apply Artin module duality to obtain
the minimal left approximation and its cokernel. This proves the theorem.

## 5. Checks and implementation

The maintained implementation is
[finite_ar_reconstruction.py](../../../lib/finite_ar_reconstruction.py).
It takes the four valued middle/translation matrices and uses exact
integers and rational residue weights. It has no ladder coverage cap.

A useful valued check is the right-module category of the triangular
algebra [[k,L],[0,L]], where L/k is a quadratic field extension.
Its indecomposables in AR order are S₂,P₁,I₂,S₁, with residue degrees
2,1,2,1. The right middles along the chain have multiplicities 1,2,1,
the left middles have multiplicities 2,1,2, and
τI₂=S₂, τS₁=P₁. For K={P₁} and X=S₁ the minimal approximation is
the projective cover P₁→S₁ with kernel S₂.
In Q, θ⁺_Q I₂=0 and Q(I₂,S₁) has k-dimension 2. Thus (8) gives 2
and the weight ratio a_(S₁)/a_(S₂)=1/2 gives one copy of S₂ in (10).

These module descriptions can be seen directly: a right module is
(V_k,W_L, V⊗_k L→W), with P₁=(k,L,id) and I₂=(L_k,L,multiplication).
The almost-split sequences are
0→S₂→P₁²→I₂→0 and 0→P₁→I₂→S₁→0.
They also explain why the two valuations cannot be interchanged.
The named test is a mathematical species check; it is not advertised as
a QPA nonsplit computation.

The exact QPA comparison covers 1,180 minimal approximations:
all supports and all indecomposable targets for k[x]/(x⁴), an A₃ fork,
and the two-cycle modulo length-three paths over GF(5), plus 29
explicit supports and all 12 indecomposable targets for an inward D₄
over GF(2). Every source and kernel multiplicity vector agrees.
The targeted unit tests also cover the valued B₂ example, a non-epic
approximation, and disconnected semisimple boundaries.
See the [computation manifest](../../../results/enomoto-questions/eno018-approximation-check.md).
These finite checks support the implementation; the proof above gives
the full Artin statement.

## 6. Source verification and provenance

- Osamu Iyama, *τ-Categories I: Ladders*, Algebras and Representation
  Theory 8 (2005), 297–321, DOI
  [10.1007/s10468-005-0968-5](https://doi.org/10.1007/s10468-005-0968-5).
  The load-bearing inputs are 3.3(2), 4.1, 7.1, and 7.3.
  Local derivative: references/derived/text/iyama-tau-categories-i.txt,
  lines 532–543, 783–852, 1366–1443.
  The original published PDF was visually checked at PDF pages 8,11,18
  (printed pp.304,307,314), especially the side of the semisimple
  cokernel in 7.1. Rendered pages are under
  references/derived/pages/iyama-tau-categories-i/.
  The author's bibliography lists the journal item without an arXiv
  source; the cataloged Benson original was used.
- Osamu Iyama, *τ-Categories II: Nakayama Pairs and Rejective
  Subcategories*, Algebras and Representation Theory 8 (2005), 449–477,
  DOI [10.1007/s10468-005-0969-4](https://doi.org/10.1007/s10468-005-0969-4).
  The quotient τ-category and radical inputs, 1.3(5) and 1.4(2)–(3),
  are inherited from the independently audited op-invariance:32;
  its cited source application was read again.
- Doherty–Faber–Ingalls, *Computing global dimension of endomorphism
  rings via ladders*, [arXiv:1508.06287v2](https://arxiv.org/abs/1508.06287v2),
  source arxiv-source.tex, lines 543–565 and 597–710, supplied a
  related approximation-ladder lead. The present proof does not import
  its Cohen–Macaulay theorem into Artin scope or rely on its displayed
  approximation recursion.
- A forward-citation query for Iyama I through the repository helper
  completed both Semantic Scholar and OpenAlex pagination, returning
  26 deduplicated records. The pertinent approximation-ladder lead above
  was inspected in versioned TeX. This is a discovery check, not a
  claim that this consequence has never appeared elsewhere.

The argument is an agent proof from classical ladder machinery.
There is no novelty claim, owner check, independent-agent audit,
manuscript integration, or Lean formalization in this checkpoint.

## Canonical implications

ENO-018 changes from partial/open to affirmative, proved/agent, at full
representation-finite Artin scope. The primary general reconstruction
claim op-invariance:33 is strengthened, preserving ownership of the
finite-AR package. The Enomoto catalog becomes 28 answered and 29
without a complete answer: 7 negative and 21 affirmative/constructive.
ENO-011 remains unresolved here. This investigation does not resume
the OP counting campaign or authorize manuscript edits.
