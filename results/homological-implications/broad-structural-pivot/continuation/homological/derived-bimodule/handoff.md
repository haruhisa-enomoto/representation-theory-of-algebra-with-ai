# Diagonal Gorenstein-projectivity: bounded inverse-dualizing pass

Constructing agent: `/root/homological_candidates`, 2026-09-27.
Status: unresolved; no new conjecture theorem or counterexample.
No independent audit, canonical edit, computation, or source fetch.

## Exact existing target and internal state

Cruz--Marczinzik, arXiv:2508.18398v2,
`source/Bimodules_and_dominant_dimension.tex:1303--1307`, formally conjectures
that derived equivalence of finite-dimensional k-algebras preserves
Gorenstein-projectivity of the diagonal over the enveloping algebra.
It is also entry in the existing ninth-campaign paper pool.

This target is not internally settled. It already has substantial work in
HI150, the September10 canonical-corner note, the September11 diagonal-GP
transport note, and the September11 finite-tilting-test note. Its older
allocation in CLASSICAL-CAMPAIGN.md belongs to the same owning thread;
root explicitly allowed this new bounded pass. The separate gendo-symmetric
bimodule-injective-dimension question from the same paper was refuted
earlier, but is a different statement.

The existing source screen in the September11 finite-tilting-test note
confirmed v2 and found no settlement among two correctly identified
Semantic Scholar citing works; OpenAlex exact-title resolution failed.
This prior evidence is reused, not represented as a new September27
complete forward screen. No new provider job was started.

## Supplied established boundary

The following are existing authored results, read for scope and used as
inputs without rechecking their proofs:

* A is diagonal GP iff domdim A is infinite and Ext_A^i(DA,A)=0 for i>0.
* Standard derived equivalence transports finite diagonal Gorenstein
  projective dimension, but not automatically dimension zero.
* Put V=Hom_A(DA,A). For a tilting complex T of left projectives with
  B=End(T)^op, the missing condition is exactly

      H^i Hom_A^bullet(T,V tensor_A T)=0  for i>0.

* The monoidal equivalence of derived bimodule categories sends
  RHom_A(DA,A) to RHom_B(DB,B). The case in which the former is the
  bimodule unit A is already proved, including gendo-symmetric inputs
  of infinite dominant dimension.
* An explicit canonical one-step tilting module gives diagonal-GP B
  precisely when A's projective-injective core is Nakayama-stable.
* Finite-order invertible bimodules do not in general retain degree-zero
  concentration after derived transport. The repository already has a
  three-vertex counterexample to that proposed abstract shortcut.

No part of this list is a newly established result of the present pass.

## New attempted mechanism: the Nakayama counit

Let nu=DA tensor_A^L - and Rnu=RHom_A(DA,-) on the unbounded derived
category. The attempt was to use the canonical evaluation

    epsilon: nu(V) -> A,       V=Rnu(A),

rather than treating V as an arbitrary bimodule. This requires extra
information which the diagonal-GP hypothesis does not presently supply.

Here is the precise conditional observation. If V is perfect as a left
A-complex, the cone C of epsilon satisfies Rnu(C)=0. To see this,
the adjunction unit P -> Rnu(nu(P)) is an isomorphism for every perfect
P: it is so for A because RHom_A(DA,DA)=A in degree zero, and then
extends over shifts, finite cones and direct summands. Applying the
triangle identity at V shows that Rnu(epsilon) is inverse to this
unit. Thus it is an isomorphism, and Rnu(C)=0.

This observation does not prove C=0. The injective cogenerator DA
detects objects through Hom(-,DA), but that is the opposite Hom
direction from RHom(DA,-). No general conservativity statement in the
needed direction is available here. Moreover the original input does
not establish perfectness of V, so without that extra condition even
the stated annihilation of C has not been deduced.

Accordingly no assertion is made that the evaluation is invertible,
that V is an invertible bimodule, or that the unit condition holds.
Forcing a one-sided split complete diagonal coresolution would instead
reach the already recorded selfinjectivity boundary (HI140); it would
not supply a separate weak categorical transfer argument.

## Stop

The current pass found no additional canonical rigidity that forces
positive cohomology of the transported inverse-dualizing object to
vanish. Derived biduality and bounded GP representatives are already
available and do not by themselves imply this heart-concentration
statement. A proof would need a genuinely new property of the canonical
V or a different transfer argument. No general Nakayama or Gorenstein
bimodule conjecture has been asserted under another name.

No new finite example can refute this target merely by exhibiting a
positive jump of finite diagonal GP dimension: the source must itself
have dimension zero. No such source or counterexample was constructed.
