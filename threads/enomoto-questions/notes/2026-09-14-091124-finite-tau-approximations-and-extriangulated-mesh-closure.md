# Finite τ-category approximations and extriangulated mesh closure

Date: 2026-09-14T09:11:24+09:00
Agent: /root
Status: proved/agent; not owner-checked

## Scope and conclusions

Let C be a Hom-finite k-linear Krull–Schmidt additive category, over any
field k, with finitely many indecomposable isomorphism classes. Assume C is
a τ-category in Iyama's sense. Its valued AR τ-quiver, retaining both
valuations and its intrinsic partial translations, determines the source
of every minimal right add M-approximation and the target of every minimal
left approximation, with all summand multiplicities. Strictness is not
required. Neither a kernel nor an extriangulated structure is needed.

If C additionally has an extriangulated structure induced by an
extension-closed full summand-closed embedding into a Hom-finite k-linear
Krull–Schmidt triangulated category, its extension- and summand-closed
supports are determined by its τ-quiver together with its extriangulated
projective marks. The ambient triangulated category may have infinitely
many indecomposables. The proof of this second conclusion also establishes
an AR mesh-weight criterion for finite embedded extriangulated categories
without the τ-category hypothesis, when their actual extriangulated AR
triangles are supplied.

These are two distinct kinds of input. The additive τ-category does not
by itself specify which complexes are conflations.

## 1. Correction of the three-projective comparison

Let Q be 1→2→3, let A=kQ and B=kQ/(ab), where ab is the path from 1 to 3,
and use right projectives P_i=e_iA or e_iB. The categories proj A and proj B
have the same ordinary irreducible-arrow graph P₃→P₂→P₁. With their split
exact structures, every object is extriangulated projective and injective,
so their extriangulated AR translations are empty.

Their intrinsic τ-category translation graphs are different. In proj A
all right sink maps are monomorphisms in the additive category, so their
right τ-sequences have zero left term. In proj B there is a τ-sequence

```text
P₃ → P₂ → P₁,
τ⁺P₁=P₃.
```

The composite vanishes precisely because of ab=0. The first map is left
almost split, and applying representables gives the required weak-kernel
sequence. The other right boundary sequences and the dual left sequences
are read directly from the chain. Both categories are τ-categories.

Thus the minimal right add P₃-approximation of P₁ has source P₃ for A
and source zero for B, but this is not a counterexample for the τ-quiver
input. The translation records the difference. The earlier conversational
negative answer used the extriangulated AR graph, not the intended τ graph.

Finiteness of an extriangulated category alone does not make its underlying
additive category a τ-category. For example, give proj k[x]/(x³) its split
exact structure. There is one indecomposable P. Its minimal sink sequence
starts P --x²--> P --x--> P. The map x² is not left almost split, since
x does not factor through it. Thus this finite category is not a
τ-category, although it is extension-closed in Kᵇ(proj k[x]/(x³)).
The positive theorem explicitly assumes τ-category structure.

## 2. Approximation sources as functor Ext¹

Write h_U=C(−,U), h^U=C(U,−), and S_U=h_U/rad h_U. Initially suppose
End(U)/rad End(U)=k for every indecomposable U. Let X be indecomposable
outside add M, let f:E→X be its minimal right add M-approximation, and put

```text
Q=C/[add M],
F=Q(−,X), inflated to mod C.
```

The finite functor category mod C is equivalent to modules over a
finite-dimensional algebra. Every map through add M factors through f,
so h_E→h_X→F→0 is a minimal projective presentation. In particular,

```text
[E:T] = dim_k Ext¹_mod C(F,S_T).                         (1)
```

For an indecomposable T write its left τ-sequence as

```text
T → V → Y,       V=θ⁻T,  Y=τ⁻T,
```

allowing Y=0 at the left boundary. The defining covariant representable
sequence is exact. Dualizing over k gives the start of an injective
resolution

```text
0 → S_T → D h^T → D h^V → D h^Y → … .
```

This is only the displayed beginning, not an assertion that the resolution
ends at D h^Y. Set v(U)=dim_k F(U), and s(Y)=dim_k(soc F)(Y), with
v(0)=s(0)=0. Applying Hom(F,−) and using Hom(F,D h^U)=D F(U) yields

```text
dim Ext¹(F,S_T)
  = v(V) − rank(F(Y)→F(V)) − rank(F(V)→F(T)).
```

If Y≠0, V→Y is right almost split, so the first rank is v(Y)−s(Y).
If Y=0, both terms are zero. The map T→V is left almost split, so the
image F(V)→F(T) is rad Q(T,X). Its cokernel has dimension δ_(T,X),
since X is outside add M. This remains valid if T or Y is killed in Q.
Consequently,

```text
[E:T] = δ_(T,X) + v(θ⁻T) − v(T) − v(τ⁻T) + s(τ⁻T).     (2)
```

There is no kernel or cone in this formula. If X belongs to add M use its
identity approximation. Direct sums handle arbitrary X; their minimality
follows from direct sums of projective covers. The opposite τ-category
proves the dual statement for minimal left approximations.

## 3. Every term in the formula is graph-computable

Iyama II, 1.3(5) and 1.4(2)–(3), shows that Q is a τ-category, with
its graph obtained by deleting add M and restricting the left/right middle
and translation operators. Set a translation to zero if the corresponding
restricted middle is zero. Its ordinary ladders determine v.

The quotient socle is computed by the reverse-simple-transpose ladder in
Section 2 of the [ENO-018 proof](2026-09-14-075808-eno018-minimal-approximation-reconstruction.md).
That section uses only τ-category structure. Explicitly, for surviving Y,
let μ_Y:θ⁺_QY→Y be right almost split and let

```text
T_Y=coker(Q(Y,−)→Q(θ⁺_QY,−)),
w_0=[θ⁺_QY],
w_1=(θ⁻_Q w_0−e_Y)_+,
w_n=(θ⁻_Q w_(n−1)−τ⁻_Q w_(n−2))_+   (n≥2).
```

These are the radical-layer multiplicities of T_Y. All layers terminate
because the finite categorical radical is nilpotent. Thus evaluation gives

```text
s(Y)=dim Q(Y,X)−dim Q(θ⁺_QY,X)+Σ_n(w_n)_X.              (3)
```

The simple at a deleted vertex has multiplicity zero. The socle after
inflation to C agrees with this quotient socle, since radicals map onto
radicals. Equations (2)–(3) prove graph reconstruction without standardness.

For an arbitrary field k, put d_U=dim_k(End(U)/rad End(U)). Formula (1)
becomes dim_k Ext¹(F,S_T)=[E:T]d_T. Use the graph-computable normalized
postcomposition lengths G(U,X)=dim_k Q(U,X)/d_X and σ_Y(X)=s(Y)/d_X.
Both are given by the same reverse ladders. The general formula is

```text
[E:T] = δ_(T,X) + (d_X/d_T)·
  (G(θ⁻T,X)−G(T,X)−G(τ⁻T,X)+σ_(τ⁻T)(X)).               (4)
```

Both valuations determine d_X/d_T on a connected component: along an
arrow U→V, with r=[θ⁺V:U] and l=[θ⁻U:V], one has r d_U=l d_V.
Only a common component scale is undetermined. If the parenthesis in (4)
is nonzero, X and T are in the same component. Indeed every contributing
nonzero Hom or socle connects its vertices by a radical path, and every
nonzero τ term is connected to T through its nonzero middle. Thus the
arbitrary component scales cancel. No residue-degree labels are needed.

## 4. Extension closure needs the chosen extriangulated structure

Let H=mod k(1→2), and label its AR sequence U→V→W. The underlying
additive τ-category has quiver U→V→W and τW=U. Give this same additive
category either its usual abelian exact structure or the split exact
structure. For the first, add(U⊕W) is not extension-closed. For the second,
every additive summand-closed subcategory is extension-closed.

Both structures satisfy the owner's embedding condition. The usual one
embeds as the heart in Dᵇ(H). For the split one, use the stalk embedding
H→Kᵇ(H_add), where H_add means the underlying additive category: maps
between stalk complexes and their degree-one shifts vanish, so all such
extensions split. This example changes no τ-category translation at all.
It proves that the τ-quiver alone does not determine extension closure for
an unspecified extriangulated structure.

Supplying which τ meshes are conflations is sufficient in the embedded
finite setting, as proved next. Equivalently, extriangulated projective
marks in addition to the τ-quiver suffice. The marks here must not be
confused with intrinsic τ-projective marks.

## 5. Mesh weights for a finite embedded extriangulated category

Let C be a full extension-closed summand-closed subcategory of a Hom-finite
k-linear Krull–Schmidt triangulated category T, with finitely many
indecomposables. Its inherited extriangulated structure is Hom- and
Ext-finite. It has AR conflations by Zhu–Zhuang's finite-type theorem.
For a support K, the following are equivalent:

```text
add K is extension-closed;

there are rational weights w_U=0 for U∈K and w_U≥1 for U∉K,
with w_A+w_C−w_B≥0 for every AR conflation A→B→C in C.     (5)
```

Weights on objects are additive on direct sums. No τ-category assumption
is needed for (5) if the actual AR conflations are given.

Necessity follows from ambient Hom separation. Put D=add K and suppose D
is extension-closed. It is extension-closed and contravariantly finite in T,
since there are finitely many D-indecomposables and ambient Hom spaces are
finite. For each indecomposable X of C outside D, take the torsion-pair
triangle given by Iyama–Yoshino's Wakamatsu lemma,

```text
D_X → X → Y_X → ΣD_X,       Hom_T(D,Y_X)=0.
```

The map X→Y_X is nonzero, since otherwise X is a summand of D_X.
Let Y be the finite direct sum of these Y_X and set
w_U=dim_k Hom_T(U,Y). These integer weights vanish precisely on K and are
subadditive on every conflation by the exact Hom sequence. This proves
necessity, including the normalization w_U≥1 off K.

For sufficiency, every conflation relation [A]+[C]−[B] is a nonnegative
integral sum of AR-conflation relations. This is the positive statement
in the proof of Zhu–Zhuang's relation-generation theorem. A typed version
of its reduction, specialized to the present embedded situation, is given
below. Thus the inequalities on AR conflations imply the inequality on
every conflation. With A,C in add K one obtains 0≥w_B≥0, forcing B∈add K.
This proves (5), and hence determines the closure poset and the least
extension-and-summand closure of any support by finite rational feasibility.

To read (5) from a τ-quiver, also mark the extriangulated projectives.
For an extriangulated nonprojective C with θ⁺C≠0, its AR conflation has
nonzero middle and agrees with its intrinsic τ-sequence. Therefore impose

```text
w_(τ⁺C)+w_C−w_(θ⁺C) ≥ 0.
```

There is no condition at an extriangulated projective. If an AR conflation
has zero middle, its inequality is automatic for nonnegative weights, so
its possibly invisible actual translation need not be recovered. These
observations prove the assertion about the additional projective marks.

## 6. Positive AR-relation reduction

For a conflation δ:A→B→C write r(δ)=[A]+[C]−[B]. Cancel any split
identity summands at the right endpoint. After cancellation the map B→C
is radical, so each indecomposable summand C_i of C is extriangulated
nonprojective. Indeed, a projective summand would lift its inclusion along
the deflation, giving a split identity summand to cancel.

Take the direct sum of AR conflations T_C→V_C --q--> C ending at the
summands of C. Every component of B→C factors through its corresponding
right almost split map, so there is a morphism from δ to this direct sum
with identity right component. The homotopy pullback gives the conflation

```text
δ': A → B⊕T_C → V_C,
δ'=q*δ,
r(δ)=r(T_C→V_C→C)+r(δ').                              (6)
```

All terms remain in C. The first term on the right is a sum of actual AR
relations, with positive multiplicities. Repeat the cancellation and
reduction for δ'. At each reduction, its extension class is the pullback
of the original δ along one more radical map. Cancellation merely restricts
this map to a summand, up to an isomorphism, so preserves its radical power.
A uniform power of the radical of the finite category C is zero. Hence,
after finitely many reductions, the residual pullback is zero and the
residual conflation splits. Formula (6) expresses r(δ) as a nonnegative
integral sum of AR relations. Positivity, not just subgroup generation,
is essential to the weight argument.

## Sources and audit

- Iyama, *τ-Categories I: Ladders*, Algebr. Represent. Theory 8 (2005),
  297–321, DOI 10.1007/s10468-005-0968-5, 2.1, 2.3, 3.3(2), 4.1,
  7.1 and 7.3. The already audited reverse-ladder use is in the ENO-018
  note. Its Section 2 applies to arbitrary finite τ-categories; its
  abelian kernel interpretation is not used here.
- Iyama, *τ-Categories II: Nakayama Pairs and Rejective Subcategories*,
  ibid. 8 (2005), 449–477, DOI 10.1007/s10468-005-0969-4,
  1.3(5), 1.4(2)–(3). Local derivative
  references/derived/text/iyama-tau-categories-II.txt, lines 380–452,
  confirms quotient radicals and the zero-middle translation rule.
- Iyama–Nakaoka–Palu, *Auslander–Reiten theory in extriangulated
  categories*, arXiv:1805.03776v3, source arxiv-source.tex lines
  2367–2425: τ-category definitions and the distinction between
  intrinsic and extriangulated AR translations. In particular,
  a nonzero-middle AR conflation gives a τ-sequence.
- Iyama–Yoshino, *Mutation in triangulated categories and rigid
  Cohen–Macaulay modules*, arXiv:math/0607736v3, source arxiv-source.tex
  lines 478–525: torsion pairs and the triangulated Wakamatsu lemma,
  without shift closure. Used in the ambient triangulated category.
- Bin Zhu and Xiao Zhuang, *Grothendieck groups in extriangulated
  categories*, Journal of Algebra, DOI 10.1016/j.jalgebra.2021.01.029,
  arXiv:1912.00621v4, source arxiv-source.tex lines 372–383 (hypotheses),
  578–610 (AR existence), 625–630 (radical nilpotence), 670–750
  (relation generation, with positive sums in its proof).
  The source has inconsistent middle-term labels in the reduction:
  at lines 702–707, B⊕M must be B⊕A₁ for the displayed maps to type
  correctly; the subsequent iteration likewise needs the left AR terms.
  Section 6 above gives the typed embedded-category argument. The
  combined result is recorded as proved/agent, not an unchecked quotation
  of the stronger positive formulation.

Forward-citation discovery for Zhu–Zhuang retrieved all 21 OpenAlex records;
Semantic Scholar returned HTTP 429, so combined-provider coverage is
incomplete. This is not a novelty claim. No durable computational census,
new implementation, independent-agent audit or manuscript edit is asserted.

## Canonical implications

The intended finite τ-category approximation question has an affirmative
answer, with primary ownership enomoto-questions:12. The earlier
three-projective comparison does not refute that statement. Extension
closure in a chosen embedded extriangulated structure has the criterion
in claim 13; an unmarked τ-category alone leaves this structure unspecified.
The original Artin and triangulated claims remain separately useful,
especially their actual kernel and fibre conclusions. Original Enomoto
question counts are unchanged.
