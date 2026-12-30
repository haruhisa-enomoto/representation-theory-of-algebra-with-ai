# Enomoto's conjecture for strongly simply connected algebras

Date: 2026-08-11T13:40:20+09:00

Agent: codex

Status: proved/literature

## Statement

Let `A` be a finite-dimensional algebra over an algebraically closed field.
If `A` is strongly simply connected, then Enomoto's infinite-semibrick
conjecture holds for `A`.

## Literature transfer

Thomas Brüstle, *Classification of representation-finite algebras and their
modules*, in *Handbook of Tilting Theory*, states that every strongly simply
connected algebra admits a preprojective Auslander--Reiten component
(printed page 26; focused derivative
`references/derived/text/handbook-tilting-bruestle-ssc.txt`, lines 788--794
after removal of extraction NUL bytes; source PDF page 35).

Mousavand--Paquette, *Hom-orthogonal modules and brick-Brauer--Thrall
conjectures*, arXiv:2407.20877v2, prove the brick-Brauer--Thrall and
infinite-semibrick implications for every algebra whose Auslander--Reiten
quiver has a generalized standard component, explicitly including algebras
with a preprojective component (source lines 800--809, as already audited in
Claim 6).

Combining the two statements proves the claim.  No assumption on radical
length, representation type, or tameness is needed beyond strong simple
connectedness.

## Relation to the radical-cube-zero residue

Suppose the normal form in Claim 69 is triangular.  If it is strongly simply
connected, the theorem above closes Enomoto immediately.  Hence any
triangular counterexample in that normal form must fail strong simple
connectedness.  Equivalently, some full convex subcategory fails the
separation condition, or has nonzero first Hochschild cohomology.  Thus the
multiplicity-free off-diagonal residue of Claim 70 must carry a genuine
covering/fundamental-group obstruction; a strongly simply connected matrix
problem cannot survive.

## Canonical implications

- Enomoto's conjecture holds for every strongly simply connected algebra over
  an algebraically closed field.
- A triangular minimal counterexample cannot be strongly simply connected.
- For a triangular radical-cube-zero survivor of Claims 69--70, the next
  structural target is the first nontrivial convex fundamental cycle, not a
  strongly simply connected incidence tensor.
