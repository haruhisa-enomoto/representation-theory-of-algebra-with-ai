# From dimension symmetry to counting: finite cases and a transport obstruction

Date: 2026-10-08T22:10:17+09:00
Agent: /root

The owner asked about the direction from dimension symmetry to counting.
The full implication remains unproved. This note assembles the precise
finite-dimensional cases and proves why the preceding classical tilting
restriction cannot move an infinite-pd counting defect into those cases.
The deductions have status proved/agent, without independent audit or
owner check. No independence or novelty claim is made.

## Scope and the established positive implication

Fix a field k. All algebras are finite-dimensional over k and all modules
are finite. Write Dsym for universal dimension symmetry for dualizing exact
categories with finite exact generators P,I, equivalently tilting for
every good Wakamatsu module of finite projective dimension. Write Cnt for
universal resolving PIC. The k-duality is written D_k to avoid ambiguity.

For a fixed dualizing E, Dsym gives |P|=|I| whenever either pd_E I or
id_E P is finite: symmetry makes both finite, and the Morita image of I
is then a classical tilting module. This is resolving-pic:9, using the
exact WTC mechanism already present in Enomoto's 2023 paper.

For a good Wakamatsu bimodule _A T_B, where B=End_A(T)^op, Dsym gives
|T|_A=s(A) if any one of the following dimensions is finite:

```text
pd_A T,       id_A T,       pd_(B^op) T,       id_(B^op) T;
id(_A A),     id(A_A),      id(_B B),          id(B_B).          (1)
```

Here the B^op subscripts refer to the right B-module T. The first row
concerns the module on the two bimodule sides. The second concerns the
regular modules of the two algebras.

For completeness, goodness passes to D_k T over A^op by ordinary duality
of the complete hereditary pair. The good bimodule dual D_k T over B
also exists by the original good-module dictionary; dualizing it gives
T over B^op. Faithful balance gives

```text
|T|_A = s(B),       |T|_(B^op) = s(A).
```

Apply Dsym to T or its dual on the appropriate side. A finite projective
dimension makes that good module tilting, so the tilting count gives
s(A)=s(B). A finite injective dimension becomes a finite projective
dimension under D_k. This proves the first row of (1).

For the second row, the earlier bridge uses both exact categories of a
complete hereditary pair (C,V) with core add T. Their generators are
(A,T) and (T,D_k A), respectively. Finite id(_A A) supplies finite
id_C A; finite id(A_A) supplies finite pd_V(D_k A). Dsym then gives
counting. The same proof over B with its good module D_k T handles the
remaining two dimensions. Full details for the A-side are in the
[earlier bridge](2026-10-08-212724-counting-dimension-bridges.md#dimension-symmetry-and-finite-regular-injective-dimension).

Thus, conditional on Dsym, every good-module counting counterexample
has all eight dimensions in (1) infinite. For every resolving realization
C with core add T it also has pd_C T=id_C A=infinity. This describes the
remaining case; it does not show that such a counterexample exists or
prove that Dsym and Cnt are independent.

## Classical tilting restriction preserves the obstruction

Use the construction of resolving-pic:13. Let (C,V) have core add T,
and let S be a classical tilting A-module in ^perp T. Set

```text
H = C intersect S^perp,
R = End_A(S)^op,
U = Hom_A(S,T),
e = pd_A S.
```

H is dualizing with projective generator S and injective cogenerator T,
and U is good over R. No finite-pd assumption on T is made.

**Proposition.** With dimensions in the extended nonnegative integers,

```text
pd_R U ≤ pd_A T ≤ pd_R U + e.                                (2)
```

In particular pd_R U is finite if and only if pd_A T is finite.
Moreover the numerical defect is preserved:

```text
|U|_R - s(R) = |T|_A - s(A).                                 (3)
```

**Proof.** H has enough projectives add S, and
Ext_A^{>0}(S,Y)=0 for every Y in H. Its inclusion in mod A therefore
preserves all higher Ext groups. Explicitly, dimension shift along an
S-resolution of X in H on both sides, using the ambient vanishing for
its projective terms; Ext^1_H agrees with Ext^1_A because H is full and
extension-closed. Hence

```text
Ext_H^n(X,Y) = Ext_A^n(X,Y),   X,Y in H, n≥1.
```

If pd_A T=n is finite, this gives pd_H T≤n. The exact Morita embedding
Hom_A(S,-) has resolving image in mod R and preserves projective
dimensions, so pd_R U=pd_H T≤n.

Conversely, if pd_R U=m is finite, its projective resolution lifts to
a length-m S-resolution of T in H. Each term has ambient projective
dimension at most e. The usual dimension inequalities give pd_A T≤e+m.
The infinite cases follow as well, proving (2) and the finiteness equivalence.

For (3), full faithfulness and preservation of direct summands give
|U|_R=|T|_A. Classical tilting gives |S|_A=s(A), while
s(R)=|S|_A. Subtract. QED.

Consequently, even iterating the classical tilting restrictions of claim 13
cannot turn an infinite-pd counting defect into a finite-pd good module.
If Dsym holds, the transported category H also has id_H S=infinity:
finite id_H S would force finite pd_H T, contradicting (2).

This is a limitation of this specific construction. It does not exclude
a different exact-category realization, a construction not preserving
projective-dimension finiteness, or a direct numerical argument.

## What remains necessary for the full reverse implication

For E with pd_E I=id_E P=infinity, the dimension-symmetry assertion on
that E is compatible with any numerical count; its two finiteness
conditions are both false. A universal implication Dsym => Cnt would
therefore need an additional argument, for example a construction that
transfers a nonzero counting defect to a failure of dimension symmetry
in another dualizing exact category.

The last note's tilting construction does not provide that transfer, by
(2). Nor does taking E^op: this only exchanges two infinite dimensions
and reverses the numerical defect. These observations do not establish
logical nonimplication. The current conclusion is a positive theorem in
the cases (1) and an unresolved case where all these dimensions are infinite.

## Sources and canonical implications

The exact WTC/dimension mechanism and its consequence over
Iwanaga–Gorenstein algebras are already in Haruhisa Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting modules*,
arXiv:2301.13498v2, https://arxiv.org/abs/2301.13498v2, local source
`references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
lines 937–988. The goodness-restricted deductions use resolving-pic:3, 8
and 9. The construction used in (2) is proved in the
[tilting-restriction note](2026-10-08-220048-tilting-completions-and-frobenius-reduction.md).
The elementary Ext and resolution proof above establishes the transport
bound directly, without an additional derived-equivalence input.

Extend claim 13 with (2) and (3), and make the all-infinite boundary explicit
in the framework. No full conjecture is resolved. No computation, manuscript
edit or data/ output was produced.
