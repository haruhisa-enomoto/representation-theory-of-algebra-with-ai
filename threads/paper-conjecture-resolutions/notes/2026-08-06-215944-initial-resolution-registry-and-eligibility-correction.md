# Initial paper-resolution registry and eligibility correction

Date: 2026-08-06T21:59:44+09:00
Agent: Codex (GPT-5)
Status: repository audit and canonical correction

## Purpose

The owner requested an umbrella record that prevents resolved paper-stated
conjectures and questions from being selected again. The owner also clarified
that an obvious removable hypothesis omission is not an acceptable
counterexample for this research goal.

## Audit result

Three substantive source-stated targets have repository-owned resolutions:

1. the Gottesman--Klász--Kleinau--Marczinzik lattice conjecture is proved over
   every field and independently audited;
2. the same paper's perfect-antichain question has a complete cohomological
   answer over every field; and
3. the Marczinzik--Owens precluster Cartan-determinant question is refuted over
   every field by the `E8` trivial extension, with a compact Python-QPA
   reproduction over three exact fields.

The audit also identified a separate exclusion class: targets closed by later
literature before or during repository selection. These include odd Ext for
Auslander--Gorenstein Nakayama algebras, the Auslander--Reiten-map
characterization, Han's conjecture, the two echelonmotion candidates, the
Jacobson-radical injective-dimension conjecture, and Auslander--Reiten--Smalø
problem `P10`. They are excluded as new targets but are not credited as new
repository resolutions.

## Correction

The observation `A=K`, `M=K`, `n=2` satisfies the literal displayed
definition in Marczinzik--Owens, but it only exposes an omitted
nonsemisimplicity hypothesis. By owner direction it is not a counterexample.
The temporary claim, ledger paragraph, and note asserting otherwise were
deleted. The intended nonsemisimple conjecture remains open.

The refuted principal-interval “Conjecture C” is likewise ineligible because
it originated in repository working notes rather than a paper.

## Selection consequence

Every future candidate comparison in this research program must consult the
umbrella ledger first, verify the exact source statement, and perform a
current-literature check. A successful counterexample must survive the
obvious intended hypotheses rather than depend on a semisimple or empty edge
case.
