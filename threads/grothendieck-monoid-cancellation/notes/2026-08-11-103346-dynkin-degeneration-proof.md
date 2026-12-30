# Cancellativity for extension-closed subcategories of Dynkin quivers

Date: 2026-08-11T10:33:46+09:00
Agent: codex
Type: proof
Campaign: grothendieck-monoid-cancellation
Status: proved/agent

## Statement

Let `Q` be a (possibly disconnected) Dynkin quiver and work over `k=C`. Let
`E` be a full additive subcategory of `rep_C Q` which is closed under direct
summands and extensions, with the exact structure induced from `rep_C Q`.
Then the dimension-vector map induces an isomorphism

`M(E) -> { dim X : X in E }`.

Consequently `M(E)` is cancellative. In particular, this applies to every
torsion class and every torsion-free class of `rep_C Q`, for all simply-laced
Dynkin types `A`, `D`, and `E`.

The conclusion is an agent deduction from the cited minimal-degeneration
theorem; the exact conclusion was not located as a theorem in the literature
checked here. Its evidence status is therefore `proved/agent`.

## Literature input

The only non-elementary input is Bongartz's description of minimal
degenerations of Dynkin-quiver representations. A convenient checkable
restatement is Theorem 2.2 of Cerulli Irelli--Esposito--Fang--Fourier,
*Specialization map for quiver Grassmannians*, arXiv:2206.10281v2; local TeX
`references/items/arxiv/2206.10281v2/source/arxiv-source.tex`, lines 176--215.
It cites Bongartz, *Minimal singularities for representations of Dynkin
quivers*, Comment. Math. Helv. 69 (1994), Theorem 4.

In the notation needed below, if `M <=_deg N` is a minimal degeneration, then
there are modules `U,V,Y,Z` and an exact sequence

`0 -> U -> Y -> V -> 0`                                      (1)

such that

`M = Y direct-sum Z`,  and  `N = U direct-sum V direct-sum Z`. (2)

The cited theorem says more, but (1)--(2) are all that is used.

## Proof

Fix a dimension vector `d` for which `E` contains an object. The representation
variety

`Rep(Q,d) = product_{a in Q_1} Mat_{d_{t(a)} x d_{s(a)}}(C)`

is an affine space, hence irreducible. Since `Q` is Dynkin, it has only finitely
many isomorphism classes of representations of dimension `d`, so `Rep(Q,d)`
is a finite union of base-change orbits. Irreducibility implies that one of
these orbits is dense. It is unique; denote its representation by `G_d`.
Thus `G_d <=_deg X` for every representation `X` of dimension `d`.

Take `X in E` with dimension `d`. Because the degeneration poset is finite,
choose a saturated chain

`G_d=M_0 <_deg M_1 <_deg ... <_deg M_r=X`.                  (3)

We work backward along (3). Suppose `M_{i+1}` belongs to `E`. Apply (1)--(2)
to the minimal degeneration `M_i <_deg M_{i+1}`. Since

`M_{i+1}=U direct-sum V direct-sum Z`

and `E` is closed under direct summands, `U,V,Z` belong to `E`. Since `E` is
extension-closed, (1) implies `Y in E`; hence
`M_i=Y direct-sum Z` also lies in `E`. Moreover, (1) is a conflation in `E`
and gives

`[M_i]=[Y]+[Z]=[U]+[V]+[Z]=[M_{i+1}]` in `M(E)`.            (4)

Starting from `M_r=X`, backward induction proves both that every term of (3)
lies in `E` and that

`[X]=[G_d]` in `M(E)`.                                     (5)

It follows that if `X,Y in E` have the same dimension vector `d`, then

`[X]=[G_d]=[Y]` in `M(E)`.                                 (6)

Every element of `M(E)` is represented by an object of `E`, since addition is
represented by direct sum. Equation (6) therefore says exactly that the
dimension-vector homomorphism is injective. Its image is, by definition,
`{dim X : X in E}`, so it is an isomorphism onto that monoid. The target is a
submonoid of `N^{Q_0}` and is cancellative. This proves the statement.

## Scope and comparison with the type-A proof

- This degeneration proof covers all Dynkin types and every summand-closed
  extension-closed subcategory, but its checked geometric source is formulated
  over `C`.
- The separate type-`A` proof in
  `2026-08-11-101537-type-a-cancellativity.md` works over an arbitrary field.
- No Jordan--Hoelder assertion is being made. Equation (6) identifies objects
  of the same dimension in the Grothendieck monoid, while the dimension monoid
  itself can have nonunique factorizations into relative-simple dimensions.

## Canonical implications

- The campaign is settled positively for torsion(-free) classes of all Dynkin
  path algebras over `C`.
- In fact, torsion theory is not needed inside the Dynkin-hereditary stratum:
  extension closure and closure under summands suffice.
- The universal representation-finite-algebra question remains open because
  representation varieties of bound quiver algebras can be reducible. The
  single generic orbit `G_d`, which is the global meeting point in the proof,
  need not exist across different irreducible components.
