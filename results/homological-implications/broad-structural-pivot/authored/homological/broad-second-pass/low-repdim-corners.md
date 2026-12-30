# Corners of algebras of representation dimension at most three

Constructing author: `/root/homological_candidates`, 2026-09-27.
Status: proved/agent; no independent audit, owner checking, or novelty claim.
This is a proper-range result for AUS-010, not its resolution.

## Target provenance

`threads/auslander-questions/QUESTIONS.md`, AUS-010, records Auslander's
question whether repdim End_A(P) <= repdim A for a finite projective or
injective module P. The original source is AUS-F093, *Representation
dimension of Artin algebras*, PDF page 69, question (a). The owning dossier
records the representation-finite case as known. The current separate
Auslander pool allocation is AUS-014, not AUS-010. No full resolution of
AUS-010 was located in the internal records inspected in this pass.

The result below uses the usual Auslander generator criterion: for a
generator-cogenerator M, gl.dim End_A(M) <= 3 if and only if every finite
A-module X admits a Hom_A(M,-)-exact sequence

    0 -> M_1 -> M_0 -> X -> 0,     M_i in add M.

All modules below are finite left modules over an Artin algebra. The
semisimple normalization of representation dimension is immaterial to the
at-most-three assertion; the sharper representation-finite corner
inequality is an already known input.

## Theorem

If repdim A <= 3 and e is an idempotent of A, then repdim(eAe) <= 3.

## Proof

Write B=eAe and choose an Auslander generator-cogenerator M with the
displayed length-one relative-resolution property. Restriction

    R: mod A -> mod B,       R(X)=eX

is exact. Its right adjoint is

    C(N)=Hom_B(eA,N).

The adjunction counit identifies eC(N) with N: multiplication by e on
C(N) restricts a map to eAe, and Hom_B(B,N)=N.

Given N in mod B, choose a relative resolution

    0 -> M_1 -> M_0 -> C(N) -> 0.

Applying e gives an exact sequence

    0 -> eM_1 -> eM_0 -> N -> 0.

This is Hom_B(eM,-)-exact. Indeed every map eM -> N corresponds by
adjunction to a map M -> C(N). That map lifts to M_0 by the chosen
relative-resolution property. Applying e and the counit gives the
required lift eM -> eM_0. Left exactness of Hom supplies the other terms.
Both eM_i belong to add(eM).

Finally eM is a generator-cogenerator of mod B. Since A is in add M,
eA is in add(eM), and its B-direct summand eAe is B itself. Since DA is
in add M, eDA=D(Ae) is in add(eM); the right B-module Ae contains eAe
as a direct summand, so D(Ae) contains DB. The Auslander criterion now
gives gl.dim End_B(eM) <= 3, as required.

The same argument works over a general Artin base with its standard
finite-length duality; over a field D is the ordinary vector-space dual.

## Consequences and exact remaining issue

Combined with the known finite-type case, this proves the desired
inequality throughout repdim A <= 3. Consequently a counterexample to
AUS-010 must have ambient representation dimension at least four.
In particular, no preprojective, radical-embedding, or other ambient
construction with an established bound three can refute the question.

For larger representation dimension the same argument gives the first
Hom_B(eM,-)-exact step. If K is the next A-kernel, the remaining
restricted sequence need not be Hom_B(eM,-)-exact: a map eM -> eK
corresponds to M -> C(eK), not to M -> K. Thus the missing step is
control of the unit K -> C(eK), rather than exactness of restriction.
No assertion is made that this unit is surjective or that its defect
has bounded relative dimension.

No computation or new source fetch was used. The result is an authored
construction; literature priority has not been screened.
