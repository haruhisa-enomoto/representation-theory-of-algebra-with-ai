# Demonet counterexample constructions

Status: dormant (last work 2026-12-07; parent campaign `brick-semibrick-bicompact` paused by owner 2026-12-29; no counterexample known here).
[Claims](CLAIMS.md) · Coordination · [Parent implication network](../brick-semibrick-bicompact/LEDGER.md)

## Scope and owner direction

Owner direction (2026-11-22, after discussion of moving missing weights in a family of algebra laws): “OK make a new thread about counterexample route, make coordination file, then begin attack.”

Interpretation (agent): seek a finite-dimensional algebra over an algebraically closed field that is E-finite but brick-infinite. Begin with geometric generic fibres; alternative counterexample constructions are in scope. This does not reassign the parent network's equivalence results or authorize paper edits.

## Conventions and starting point

A brick is a finite-dimensional module whose endomorphism ring is a division ring. E-finite means that every integral projective class is represented by a two-term presilting complex. Work with labelled split basic algebras; transport of weights requires fixed projective labels. A candidate over the algebraic closure of a function field is eligible. Always specify the module side for explicit matrices.

In a family on an irreducible curve with fixed radical block dimensions, coverage of each specified weight is open, whereas brick-infinitude of the geometric fibre is closed ([brick-semibrick-bicompact:24](../brick-semibrick-bicompact/notes/2026-11-22-100531-generic-algebras-and-uniform-missing-weights.md), proved/agent). Thus two special fibres with disjoint missing-weight sets certify E-finiteness at the geometric generic point. A Zariski-dense set of brick-infinite fibres would independently certify brick-infinitude there. Two special fibres alone do not certify it. Rank at most two is excluded by [brick-semibrick-bicompact:1](../brick-semibrick-bicompact/CLAIMS.md#1-rank-two-and-purely-transcendental-extension).

## Monomial candidates

Owner direction (2026-11-22, after the pendant-path case): “Attack all monomial algebras”

Interpretation (agent): target the unrestricted finite-dimensional monomial case of Demonet, not only a specified quiver or relation length.

A [path-image and kernel test](notes/2026-11-22-140018-path-images-kernels-and-local-radicals-of-monomial-bricks.md) forces an unbounded sequence of bricks in any candidate either to use unbounded basic local configuration size or, at bounded basic size, to have quadratic radical dimension among the local endomorphism algebras. In the coordinate case two strictly nested path masks must both have proportional multiplicity. It remains open how to extend these local maps to a global nonscalar endomorphism. Minimality among monomial quotients already implies minimality among all quotients for a candidate.

A [local cut at a quadratic zero relation](notes/2026-11-22-134006-cutting-a-pendant-path-at-a-monomial-zero-relation.md) rules out monomial counterexamples whose exterior is a forest and whose zero-composition vertex carries only a pendant path. It also gives a five-vertex non-biserial minimal brick-infinite example; its faithful brick family comes from four lines in a plane. Two independent arms at the zero-composition vertex are not covered by the one-flag argument.

## Current family map and next test

A [nine-dimensional connected curve](notes/2026-11-22-125315-moving-spokes-and-a-common-real-hole.md) realizes two brick-infinite fibres with disjoint missing integral weights, but all other fibres are brick-finite. For a rank-three counterexample the test fibres must retain a common **real** irrational hole. Finite lists of fibres with only rational-polyhedral missing pieces cannot accomplish the proposed simultaneous coverage and density.

[Bounded stabilizing weights](notes/2026-11-22-125418-covered-weights-bound-stable-sizes-in-resonant-fibres.md) exclude growing simple modules on fixed projective localization charts as a resonance mechanism. The characteristic-zero endomorphism curve on the regular quantum exterior module and three successive cyclic orbit modules also has at most finitely many brick-infinite points. Neither test rules out all resonance constructions.

The common-ray test has been realized by five labelled hereditary algebras and, on a positive rational slice, by special fibres of one flat eight-label family. The common missing ray there is irrational. On ordering the column labels the generic algebra is brick-finite. With incomparable columns it has an integral hole of support four. The remaining construction problem is to retain a common missing ray in the generic fibre while covering the full integral lattice. [The hereditary tests](notes/2026-12-07-001002-common-irrational-holes-in-labelled-hereditary-fans.md) and [the flat families](notes/2026-12-07-001002-five-prescribed-fans-on-a-balanced-slice-of-flat-algebra-families.md). On the density side, a positive proportion of parameters over growing finite extensions cannot have equal-class zero-Hom witnesses of size polynomial in the extension degree if the generic fibre is E-finite. Sparse resonances and larger witnesses survive this test. [Witness heights and specialization](notes/2026-11-26-211514-missing-weight-height-and-frobenius-period-witnesses.md). In characteristic zero, the same semistable dimension vector at a generic rational weight must occur on every special fibre. The first two hereditary tests have disjoint semistable supports near their common missing ray, so their dimension data exclude retention of that ray by an E-finite generic fibre. [Specialization of semistable dimensions](notes/2026-12-07-010434-specialization-of-semistable-dimensions-excludes-common-holes.md). A primitive generic stable brick has a stable specialization of the same dimension on every fibre. One quasi-tilted special fibre excludes a characteristic-zero generic counterexample, by upper semicontinuity of the second Betti and Bass numbers. [Stable specializations](notes/2026-12-07-013612-determinant-valuations-and-stable-specializations-of-one-brick.md) and [homological specialization](notes/2026-12-07-013612-unobstructed-bricks-persist-and-stable-specializations-retain-large-second-betti-numbers.md). No family satisfying both tests is currently known here.
