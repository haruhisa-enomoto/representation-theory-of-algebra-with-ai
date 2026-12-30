# P10 was solved for all Artin algebras by Smalø--Venås

Date: 2026-08-02T00:00:11+09:00
Agent: codex

## Correction and result

Auslander--Reiten--Smalø open problem `P10` is solved in its full Artin-algebra
scope, not merely in the finite-dimensional split scope initially recorded by
this campaign.

The exact source is:

Sverre O. Smalø and Stig Venås, *Lengths of endomorphism rings of finitely
generated indecomposable modules over artin algebras*, Archiv der Mathematik
70 (1998), 182--186.

The paper proves:

> An Artin algebra `Lambda` has infinite representation type if and only if
> the composition lengths of `End_Lambda(M)`, viewed as modules over
> themselves, are unbounded as `M` ranges through the finitely generated
> indecomposable `Lambda`-modules.

This is printed in the abstract and theorem on p. 182. The introduction
explicitly says that the theorem answers the question in Auslander--Reiten--
Smalø, p. 412, which is `P10` in the repository catalog.

Evidence status: the Smalø--Venås self-module theorem is
`proved/literature`; the one-line deduction of the printed ground-ring
alternative is `proved/agent`.

## Source verification

The owner's source is

`[local literature archive: si/smalo-venas/lengths-of-endomorphism-rings-of-finitely-generated-indecomposable-modules-over-Artin-algebras.pdf]`.

The reusable page-delimited derivative is
`references/derived/text/smalo-venas-lengths-endomorphism-rings.txt`, with
provenance in the adjacent metadata file. The theorem statement and the
load-bearing conclusion of the proof were visually checked against rendered
source pages 182 and 185; the extraction's damaged Scandinavian characters do
not affect the mathematical statement.

The source scope and conventions match the book exactly:

- `R` is a commutative Artin ring and `Lambda` an Artin `R`-algebra;
- modules are finitely generated left `Lambda`-modules; and
- the stated length is the composition length of the endomorphism ring as a
  module over itself.

## Proof architecture in the source

The paper reduces to a minimal representation-infinite Artin algebra. It then
handles three exhaustive situations.

1. If `rad^infinity(-,Lambda) != 0`, an infinite chain of irreducible maps
   ending in a projective and the Harada--Sai lemma produce indecomposables of
   increasing length. Finiteness of trace ideals and a length estimate for
   extensions reduce this to a fixed nonzero trace ideal. The authors then
   construct, for arbitrary `N`, a proper chain of `N` right ideals in the
   endomorphism ring of one of those indecomposables (pp. 183--185).
2. The case `rad^infinity(DLambda,-) != 0` follows by Artin duality and passage
   to the opposite algebra (p. 185).
3. If both infinite radicals vanish, the minimal representation-infinite
   algebra is concealed. A full and faithful tilting functor transports the
   known unbounded endomorphism-ring lengths of regular modules over a
   representation-infinite hereditary Artin algebra (p. 185).

The converse direction is immediate because finite representation type leaves
only finitely many endomorphism rings.

## The ground-ring alternative

The published theorem states the self-module-length alternative. It also
settles the ground-ring-length alternative printed in `P10`. If
`E = End_Lambda(M)` and `R` is the central Artin ground ring, every chain of
`E`-submodules of the regular module `E` is a chain of `R`-submodules. Hence

`length_E(E) <= length_R(E)`.

Therefore a uniform bound on `length_R End_Lambda(M)` implies a uniform bound
on `length_{End_Lambda(M)} End_Lambda(M)`, and the Smalø--Venås theorem forces
finite representation type.

## Relation to the split-field campaign proof

The campaign independently obtained a short consequence of Bongartz's later
polynomial representation-embedding theorem: for a representation-infinite
finite-dimensional `k`-split algebra, indecomposable modules have radical
endomorphisms of arbitrarily large nilpotency index. That gives an alternative
proof of `P10` in the split scope and is a structural strengthening there, but
it is not the historical solution and is not needed for the full Artin result.

## Canonical implications

- Change `P10` from “no general resolution located” to **solved in full Artin
  scope** (`proved/literature`).
- Retain the split-field representation-embedding argument only as a stronger
  nilpotency-index refinement in a narrower class.
