# Follow-up check of the Keller proof audit and status correction

Date: 2026-08-07T07:57:01+09:00
Agent: codex

## Question checked

The independent audit in
[`2026-08-07-074609-proof-audit.md`](2026-08-07-074609-proof-audit.md)
found no explicit countercalculation but identified three load-bearing steps
in the claimed proof as sketches.  This note checks whether the local sources
or the displayed arguments actually discharge those steps and determines the
evidence status that follows.

## Conclusion

The audit's central objection is correct.  The current record does **not**
prove the finite-dimensional separable-quotient case of Keller's strong
conjecture.  Lemma 4.1 identifies a newly constructed cohomology map with
Keller's canonical map only by prose; it does not construct and check the
finite-stage comparison square, its transpose/opposite signs, or its
compatibility with restriction to the singular Yoneda generator.  Since the
quasi-isomorphism of the twisted linear coefficient is deduced from Keller's
graded theorem only after this identification, the missing compatibility is
not cosmetic: it is the step that makes the twisted `B_infinity` morphism a
quasi-isomorphism and makes its cohomology map the prescribed `Phi`.

The other two objections are narrower than the audit suggested, but remain
open at the arbitrary-separable scope.  The primitive-twisting lemma itself
survives the check and is retained as a separate `proved/agent` claim.

## 1. Canonical-action square

Keller, arXiv:1809.05121v10, TeX lines 627--664, sends the identity bimodule
through `H=F^!G^*` and then through `p^*`; lines 785--817 explain why the
intermediate chain models do not immediately yield a `B_infinity` map.  CKWW,
arXiv:2109.11278v3, TeX lines 1621--1711, gives explicit signed maps
`widetilde psi_p` and proves

```text
L_E(J) -> End_SY(E)^opp
```

as a dg-algebra isomorphism.  These are the correct ingredients, but neither
source compares CKWW's maps with Keller's `H` and `p^*`.

Lemma 4.1 of the claimed proof says that evaluation on `E`, tensor--Hom
adjunction, the small-resolution map, and dg Morita restriction are “exactly”
the same operation.  It supplies no component formula for the natural
transformation on a bar representative and does not trace the signs in:

```text
left singular cochains of A
  -> opposite right cochains of Lambda=A^op
  -> End_SY(E)^opp
  -> Hochschild cochains of per(L_E(J)).
```

A sign or antipode discrepancy here changes the induced cohomology map.  The
asserted commutativity of square (4.2) is therefore still a proof obligation.
It cannot be replaced by Keller's invertibility theorem, because that theorem
proves the top linear map is a quasi-isomorphism only after the top map has
been identified with `Phi`.

## 2. Basis-free radical-square-zero comparison

The descent architecture is sound: after a finite separable splitting
extension, a full idempotent gives a strong monoidal Morita equivalence from
the split semisimple bimodule category to the bimodule category over a product
of copies of the splitting field.  Such an equivalence preserves duals,
evaluation, coevaluation, tensor algebras, and polynomial tensor identities,
and faithful scalar extension reflects equality.

Two useful corrections narrow the audit:

- CKWW, arXiv:2109.11278v3, Proposition `prop:iso-path`, TeX lines 638--675,
  explicitly proves `L_E(M) ~= L(Q^circ)` and proves that the relation `1-c`
  kills exactly the vertices removed by iterative sink deletion.  Sink
  deletion is therefore not an unsupported part of the route.
- Chen--Li--Wang's split-quiver `B_infinity` calculation is the correct
  identity after this reduction.

What is still missing is a naturality proof for the *particular transferred
map*: the small resolution, contraction, homotopy-transfer recursion, and all
Taylor coefficients must be shown to be carried to Chen--Li--Wang's chosen
objects and maps under scalar extension and the full-idempotent equivalence.
The claimed proof asserts this simultaneously for all constructions.  Formal
transport of an already-defined tensor identity is not enough unless the
transferred `F^0` is first identified with the split map whose identities were
checked.  Thus Lemma 2.1 remains conditional at arbitrary separable scope.

## 3. Relative-to-absolute singular cochains

Here the local literature supplies more than the first audit recorded.
Chen--Li--Wang, arXiv:2007.06895v3, Lemma `lemma7.3-split`, TeX lines
2081--2143 (and the left analogue at lines 2146--2156), proves that for
`E=kQ_0` the relative singular complex injects into the absolute singular
complex as a strict `B_infinity` quasi-isomorphism.  Their proof checks brace
restriction and identifies both colimits with singular Hochschild cohomology.

For a nonsplit separable `E`, the separability idempotent does give a natural
splitting of every balanced tensor product.  The claimed proof, however, only
states that the resulting pairs slide and cancel in all cactus/brace diagrams.
It does not verify independence of representatives, compatibility with every
positive and negative insertion, or that the induced colimit map agrees with
the derived singular comparison.  In particular, the assertion that the
individual bar summands “compute the same derived Hom groups” is insufficient:
the relative and absolute noncommutative-form coefficient bimodules differ at
a fixed stage.  The quasi-isomorphism has to be justified at the singular
colimit level, as in Chen--Li--Wang.  The arbitrary-separable extension of
their lemma is therefore still open in this record.

## 4. What remains established

The primitive dg-bialgebra twisting calculation is complete.  For a
tensor-length-one primitive Maurer--Cartan element `a`, a coalgebra map uses
only its linear Taylor coefficient on `a`, and

```text
F D^a = D^(F(a)) F.
```

The independent audit checked the commutator identity, the derivation and
coderivation properties, characteristic two, and the interpretation on
Wang's brace complex.  This gives a reusable deformation mechanism and shows
that the earlier higher-Taylor objection was spurious.  It does not by itself
prove that the twisted linear coefficient is a quasi-isomorphism.

## Canonical implications

- Keller claim 1 is corrected from `proved/agent` to `open`.
- The 2026-08-07 full-proof note is retained as a conditional proof scheme
  with a prominent correction notice.
- Primitive twisting becomes a separate `proved/agent` claim.
- The umbrella campaign is reopened: its own mandate says that a proof with
  an unresolved compatibility step does not satisfy the terminal condition.
- Even after the three steps are repaired, the result would cover the
  finite-dimensional-over-a-field, separable-semisimple-quotient case.  This
  was the campaign's exact recorded `KSHC_all` target, but it is narrower than
  the noetherian/finite-global-dimension-ground-ring scope of Keller's paper.
