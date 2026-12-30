# Relative projectives and injectives are functorially finite

Date: 2026-09-12T00:26:24+09:00
Agent: /root
Status: proved/agent; AUS-036 remains unresolved

Let A be a finite-dimensional algebra over an arbitrary field k. All
modules in mod A are finite right modules. Let C be full, additive,
summand-closed, extension-closed and functorially finite in mod A.
Write P=P(C) and I=I(C) for its relative projectives and injectives,
defined using ambient Ext¹. The inherited exact category C has enough
projectives and injectives, as checked in the
[earlier existence argument](2026-09-11-213816-beilinson-rigid-approximations-and-unbounded-finite-counts.md).

**Theorem.** Both P and I are functorially finite in mod A.
Consequently AUS-036 over each field is equivalent to the assertion
that every full additive summand-closed functorially finite rigid
subcategory of mod A has finitely many indecomposable isomorphism
classes. Here rigid means Ext¹_A(R,R)=0.

The new point is covariant finiteness of P and, dually,
contravariant finiteness of I. This does not establish finite type.

## The almost split pairing

We first give the required duality explicitly, including its stable
ideal. Suppose X∈C is indecomposable and not relatively projective.
There is an almost split conflation

```
ξ: 0 → T ─a→ E ─p→ X → 0
```

in C. This is Auslander–Smalø's Theorem 2.4, with their definition of
having almost split sequences: every indecomposable non-Ext-projective
is the last term of such a sequence. The exact source match is recorded
below. Set

```
underline Hom_C(X,Y) = Hom_A(X,Y) / [P](X,Y),
```

where [P] consists of maps factoring through an object of P. Choose a
k-linear functional φ:Ext¹_A(X,T)→k with φ(ξ)≠0. For Y∈C, the pairing

```
underline Hom_C(X,Y) × Ext¹_A(Y,T) → k,
                         (f,η) ↦ φ(f*η)
```

is well defined, natural in Y, and nondegenerate on both sides.

For the second factor, represent a nonzero η by
0→T→E_η→Y→0. Its first map is not a section, so factors through
a:T→E. The induced map v:X→Y gives a morphism from ξ to η
which is the identity on T. Thus v*η=ξ, and the pairing is nonzero.

For the first factor, take f:X→Y which does not factor through P.
Choose a relative projective deflation P_Y→Y with kernel Z∈C,
and let ζ∈Ext¹_A(Y,Z) be its class. If f*ζ were zero, f would
lift to P_Y, contrary to the choice of f. The pullback sequence
0→Z→E'→X→0 therefore has a nonsplit deflation. Since E'∈C,
the right almost split map p gives a factorization E'→E→X.
Restriction to the kernels gives α:Z→T, and the resulting
morphism of sequences, with identity on X, yields

```
α_*(f*ζ) = ξ.
```

Take η=α_*ζ. Pullback and pushout commute, so f*η=ξ.
This proves nondegeneracy. Finite-dimensionality now gives a natural
isomorphism of covariant functors on C,

```
underline Hom_C(X,−) ≅ D Ext¹_A(−,T)|_C,       D=Hom_k(−,k).       (1)
```

This argument does not identify the relative translate with the
ambient translate and does not replace [P] by the ambient projective
ideal. No assumption that End(X)/rad End(X)=k is needed.

## Finite presentation produces the missing approximation

By Auslander–Smalø's Theorem 2.3, C is a dualizing k-variety.
In particular, its categories of finitely presented covariant and
contravariant functors are abelian, and pointwise D interchanges
them. These facts can also be obtained by taking two approximations
of an ambient kernel or cokernel and restricting finite presentations.

Choose a relative injective conflation 0→T→I_T→Z_T→0 in C.
Its long exact sequence gives a finite presentation

```
Hom_C(−,I_T) → Hom_C(−,Z_T) → Ext¹_A(−,T)|_C → 0.
```

Thus the right side of (1) is finitely presented as a covariant
functor. The same holds for underline Hom_C(X,−). For relatively
projective X that functor is zero; finite direct sums give the
assertion for every X∈C.

It follows that the kernel in

```
0 → [P](X,−) → Hom_C(X,−) → underline Hom_C(X,−) → 0
```

is finitely presented, hence finitely generated. Choose an epimorphism
from a finite sum of covariant representables onto this kernel.
By Yoneda it is specified by finitely many maps f_j:X→Y_j in [P].
Factor each f_j as X→P_j→Y_j with P_j∈P. The combined map

```
u_X: X → ⊕_j P_j
```

is a left P-approximation: every map X→P' with P'∈P belongs to
[P](X,P'), so is a sum of maps factoring through the f_j and hence
factors through u_X. Composing a left C-approximation of an arbitrary
finite A-module with u_X proves that P is covariantly finite in mod A.

For completeness, the other direction uses no almost split sequence.
Compose a right C-approximation C_M→M with a relative projective
deflation P_M→C_M. Every map P'→C_M lifts through that deflation,
because its kernel is in C and Ext¹_A(P',C)=0. This gives a right
P-approximation of M. Dualizing the entire argument proves both
approximation properties for I. ∎

## Reduction to rigid subcategories

Both P(C) and I(C) are rigid. If every functorially finite rigid
subcategory has finite type, the theorem therefore answers both
parts of AUS-036. Conversely, a full additive summand-closed rigid
subcategory R is extension-closed, with every inherited exact
sequence split and P(R)=I(R)=R. Applying AUS-036 to a functorially
finite R gives its finite type. This proves the stated equivalence.

In particular, a negative answer to either relative finiteness
assertion would already supply a counterexample whose inherited
exact structure is split, with both relative families infinite.
This reduction does not prove that such an R exists or that it cannot
exist. The imported CE result remains stronger only within its
cokernel-closed scope: its extra closure supplies the finite exact
generator which is still missing here.

## The filtered-colimit closure is definable

We record the consequence without an extra literature assumption.
For any full additive subcategory R⊆mod A, a module M belongs to
lim R if and only if every map U→M from a finite module factors
through an object of R.

The forward direction is finite presentation of U. For the converse,
the category of maps R→M, with R∈R, is filtered: direct sums give
cones over pairs, and a pair of parallel arrows R₁⇉R₂ is equalized
by factoring the induced map from their finite cokernel to M through
an object of R. Its canonical colimit maps isomorphically to M.
Surjectivity follows by applying the factorization condition to A;
relations are killed at a later stage by the same cokernel argument.

Now suppose R is covariantly finite and fix, for every finite U,
a left approximation a_U:U→R_U. The preceding criterion becomes

```
M∈lim R  ⇔  Hom_A(R_U,M) → Hom_A(U,M) is onto for every finite U.  (2)
```

Each condition is vanishing of the coherent functor
coker(Hom_A(R_U,−)→Hom_A(U,−)). Equivalently, it is a finite
system of linear equations asserting that each map from U extends
along a_U. These conditions are preserved by products and filtered
colimits. They are preserved by pure submodules as well: a lift in
the larger module solves a finite linear system with constants in
the pure submodule, so a lift exists there. Thus lim R is definable.
It contains R and is contained in every definable subcategory
containing R, so

```
Def R = lim R.                                                    (3)
```

In particular (3) holds for P(C) and I(C). This removes the
definable-closure membership gap for these families in the
[previous limit argument](2026-09-11-234508-countable-approximation-categories-and-geometric-limits.md).
It does not imply that all these limits split.

## A strengthening of the geometric-limit obstruction

The assumption A∈R in the previous note's Theorem 2 is unnecessary.
Keep its other hypotheses: k is uncountable and algebraically closed,
R is countable and contravariantly finite, K/k is a field extension,
and N∈mod A_K restricts to an object of lim R.

The earlier proof uses A∈R only at its last step. Before that step
it already constructs a map u:Q_K→N with Q∈R such that
Hom_{A_K}(R_K,u) is an isomorphism for every R∈R. By scalar
adjunction, Hom_A(R,u) is an isomorphism. Both restricted modules
belong to lim R, since Q_K is a direct sum of copies of Q over k.
If L=colim R_i is any object of lim R, then

```
Hom_A(L,u) = lim_i Hom_A(R_i,u)
```

is an isomorphism. Take L=N to obtain an inverse on one side,
and L=Q_K for the other side. Hence u is an isomorphism without
requiring A∈R. This proves N≅Q_K in the wider scope.

Combining this strengthening with (3) and rigidity's countability,
neither Def P(C) nor Def I(C) contains an infinite-dimensional
indecomposable which is finite-dimensional over a commutative
extension field of k acting A-linearly. Indeed, a nonzero Q_K
restricts to a direct sum of [K:k] copies of Q. No self-injective
reduction is needed for this consequence. For I(C), use its newly
proved contravariant finiteness.

The remaining generic-module step is existence, together with the
specified commutative field action. An arbitrary endofinite module
is not assumed to have this action. The hypotheses in Krause's
generic-existence theorem remain unproved here; the source comparison
in the previous note still applies after removing the membership gap.

## Sources and checks

Maurice Auslander and Sverre O. Smalø, *Almost split sequences in
subcategories*, Journal of Algebra 69 (1981), 426–454,
DOI 10.1016/0021-8693(81)90214-3:

- Printed p. 429, PDF p. 4: the definition includes almost split
  sequences ending at every indecomposable non-Ext-projective.
- Theorem 2.3, printed pp. 433–434, PDF pp. 8–9: functorially finite
  subcategories are dualizing varieties; the proof explicitly treats
  finite presentations and their duals.
- Theorem 2.4, printed p. 434, PDF p. 9: an extension-closed
  functorially finite subcategory has almost split sequences.

These passages were visually checked against pages rendered with
`tools/render_pdf_pages.py` from the already catalogued source.
The existing reusable text is
`references/derived/text/benson-auslander-smalo-almost-split-sequences-in-subcategories.txt`.
No source original was modified. The pairing, approximation argument,
definability proof and strengthening above are agent proofs; no
independent or owner check, or novelty claim, is asserted.

The newly fetched Fazelpour–Nasr-Isfahani preprint *Finiteness and
purity of subcategories of the module categories*, arXiv:2203.03294v1,
TeX `arxiv-source.tex` lines 608–625, characterizes finite type of a
functorially finite subcategory by pure semisimplicity of its limit
category. Its hypotheses match the newly obtained rigid subcategories,
but the criterion does not supply pure semisimplicity. It is not used
as a finiteness theorem here.

## Canonical implications

Claim 37 records the functorial finiteness theorem, rigid reduction,
and definability consequence. Claim 35 now transports both approximation
properties of both relative families under its field assumptions.
Claim 36 drops the unnecessary A∈R hypothesis and applies to the
definable closures of both relative families without changing algebras.
The earlier assertions that their definable-closure membership or the
second approximation property remained unproved are superseded in
these scopes. AUS-036 and the active full-resolution goal remain open.
No computation or new `data/` artifact is used.
