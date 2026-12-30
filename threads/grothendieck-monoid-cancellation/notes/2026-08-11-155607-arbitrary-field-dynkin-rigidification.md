# Dynkin cancellativity over an arbitrary field by rigidification

Date: 2026-08-11T15:56:07+09:00
Agent: codex
Type: strengthened family theorem
Campaign: grothendieck-monoid-cancellation
Status: proved/agent

## Statement

Let `k` be any field, let `Q` be a possibly disconnected Dynkin quiver, and
let `E` be a full additive subcategory of `rep_k Q` closed under direct
summands and extensions. Then the ambient dimension-vector map induces an
isomorphism

`M(E) -> { dim X : X in E }`.

In particular, the Grothendieck monoid of every torsion class and every
torsion-free class in `rep_k Q` is cancellative.

This removes the algebraically closed hypothesis from the earlier
minimal-degeneration proof and subsumes the separate arbitrary-field type-`A`
theorem.

## Arbitrary-field Dynkin input

For `A=kQ`, the arbitrary-field version of the finite-type hereditary theory
gives the following facts.

1. `A` is representation-finite.
2. Every indecomposable `A`-module `U` is exceptional:
   `Ext_A^1(U,U)=0` and `End_A(U)=k`.
3. An indecomposable `A`-module is uniquely determined by its dimension vector.
4. If `0 -> V -> W -> U -> 0` is nonsplit, then
   `dim_k End_A(W) < dim_k End_A(U direct-sum V)`.

For (1)--(3), see Auslander--Reiten--Smaloe, Chapter VIII, Theorem 5.5,
the paragraph beginning Section 6, Lemma 6.1, and Theorem 6.3(b). The
endomorphism assertion in (2) uses that `A` is elementary, so the constant
`r` in Lemma 6.1 is one. Assertion (4) is their Chapter VIII, Lemma 3.2.

## A unique rigid module in every realized dimension

Call a module `R` rigid when `Ext_A^1(R,R)=0`. For every dimension vector `d`
realized by an `A`-module, there is exactly one rigid module `R_d` of dimension
`d`, up to isomorphism.

Existence follows already from the rigidification process in the next section,
applied to the whole module category. For clarity, it can also be seen by
choosing, among the finitely many modules of dimension `d`, one with minimal
endomorphism dimension and applying the same nonsplit-extension reduction.

For uniqueness, let `R` and `R'` be rigid modules of dimension `d`, and extend
scalars to an algebraic closure `K` of `k`. Hom and Ext commute with this field
extension, so `R_K` and `R'_K` remain rigid. A rigid representation has an open
orbit in `Rep_K(Q,d)` by Voigt's lemma. This representation variety is an
affine space, hence irreducible, so its two open orbits must be equal:

`R_K isomorphic-to R'_K`.                                    (1)

It remains to descend this isomorphism. If `U` is an indecomposable
`A`-module, then

`End_{KQ}(U_K)=End_A(U) tensor_k K=K`.

Thus `U_K` remains indecomposable. Decompose `R` and `R'` into indecomposables
over `k`. After scalar extension, (1) and Krull--Schmidt show that the two
decompositions have the same multiset of indecomposable dimension vectors.
Over `k`, each such dimension vector determines a unique indecomposable.
Therefore `R` and `R'` are already isomorphic.

## Rigidification inside an extension-closed subcategory

Take `X in E`. If `X` is not rigid, write it as a direct sum of indecomposables.
Every indecomposable has vanishing self-extension, so there is a decomposition

`X=U direct-sum V`

with `Ext_A^1(U,V) != 0`. Choose a nonsplit exact sequence

`0 -> V -> X' -> U -> 0`.                                   (2)

Both `U` and `V` belong to `E` by direct-summand closure, and therefore `X'`
belongs to `E` by extension closure. Relation (2) gives

`[X]=[U]+[V]=[X'] in M(E)`,                                  (3)

while the arbitrary-field endomorphism inequality gives

`dim_k End_A(X') < dim_k End_A(X)`.                          (4)

Repeat whenever the current module is not rigid. The nonnegative integer in
(4) strictly decreases, so the process terminates at a rigid module. Dimension
vectors and monoid classes are preserved at every step. By uniqueness of the
rigid module of that dimension, the endpoint is `R_dim X`. In particular,

`R_dim X in E` and `[X]=[R_dim X] in M(E)`.                  (5)

If `X,Y in E` have the same dimension vector `d`, equation (5) gives

`[X]=[R_d]=[Y]`.

This proves injectivity of the dimension-vector map. Surjectivity onto the
realized dimension vectors is tautological.

## Literature audit and visual check

The book source is M. Auslander, I. Reiten, and S. O. Smaloe,
*Representation Theory of Artin Algebras*, Cambridge Studies in Advanced
Mathematics 36, Cambridge University Press, 1995.

Checkable locations in the local page-delimited extraction
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`
are:

- lines 13608--13665: Chapter VIII, Lemma 3.2, the strict endomorphism
  inequality for a nonsplit extension;
- lines 14621--14661: Theorem 5.5 and the statement that finite-type
  hereditary indecomposables are determined by their composition factors;
- lines 14662--14704: Lemma 6.1, including self-extension vanishing and the
  elementary case `r=1`;
- lines 14745--14755: Theorem 6.3(b), the positive-root/dimension-vector
  classification over an arbitrary field.

These statements were visually checked on PDF pages 284--285 and 304--307
(published pages 274--275 and 294--297), rendered under
`references/derived/pages/ars-dynkin-arbitrary-field-audit/`.

The open-orbit implication used in the descent step is Voigt's lemma as
recalled in Bobinski--Schroer, *Algebras with irreducible module varieties I*,
arXiv:1709.05841v1, local TeX
`references/items/arxiv/1709.05841v1/source/arxiv-source.tex`, lines 643--652.

## Consequences for the campaign

- All Dynkin path algebras are settled over every field, not only type `A`.
- For a split representation-finite radical-square-zero algebra over any
  field, Morita reduction gives a basic presentation `A=kQ/R_Q^2`, and the
  cut-quiver proof in
  `2026-08-11-152928-radical-square-zero-cancellativity.md` now works without
  a field restriction. The nonsplit non-elementary species case is not claimed
  here.
- The universal representation-finite bound-algebra question remains open.

## Canonical implications

- Replace the separate type-`A` and algebraically closed Dynkin catalog claims
  by this stronger arbitrary-field Dynkin claim.
- Strengthen the radical-square-zero claim to arbitrary fields for split basic
  algebras, while retaining the all-algebras algebraically closed statement by
  Morita reduction.
- Remove non-algebraically-closed Dynkin descent from the active obstruction
  list; nonsplit species and general bound algebras remain outside the proof.
