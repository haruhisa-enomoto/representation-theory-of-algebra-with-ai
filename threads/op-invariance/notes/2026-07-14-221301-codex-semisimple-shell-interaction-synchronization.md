Date: 2026-07-14T22:13:01+09:00
Agent: codex
Type: synthesis
Strand: marked-ideal-factors
Campaign: semisimple-shell-interaction
Related strands: cotilting-factors, factor-tau-ladders, op-induction

# Semisimple shell interaction: synchronization checkpoint

## Scope and coverage

This checkpoint closes the exact semisimple-shell subcampaign mandated in
`2026-07-14-215556-codex-semisimple-shell-interaction-subcampaign-mandate.md`.
It consolidates:

- `2026-07-14-220043-codex-semisimple-coatom-shell-charge-theorem.md`;
- `2026-07-14-220226-codex-shell-charge-wall-cardinality-addendum.md`;
- `2026-07-14-220256-codex-semisimple-exact-factor-fubini-and-iteration.md`;
- `2026-07-14-221004-codex-two-simple-shell-cocycle-and-cooperative-counterexample.md`;
- the certificate, verifier, and result summary named below.

The concurrent one-sided closed-factor investigation is not covered by this
checkpoint and remains a later program strand.

## Consolidated theorem package

Let `R=add(S_1+...+S_r)` be semisimple and let
`E_R=(mod A)/[R]` carry its canonical `R`-conflation exact structure.

1. The surviving new projective and injective shells are precisely the
   external translates `pi(tau^-S_i)` and `pi(tau S_i)`.  They remain
   indecomposable and distinct in the ideal quotient and do not overlap the
   corresponding old wall.
2. If `p` and `i` count killed projective and injective simples and `e`
   counts internal tau edges on the killed packet, then

   ```text
   |Pnew| = r-i-e,       |Inew| = r-p-e,
   |Pnew|-|Inew| = p-i.
   ```

   Internal cycles and periodic loops are included in `e`.
3. At factor size `m`, the degree-`m-1` ambient-relative corrections are
   `|Pnew|` and `|Inew|`.  The full projective and injective walls both have
   cardinality `t+r-p-i-e`, where `t` is the number of simple `A`-modules.
   The whole families satisfy

   ```text
   Qamb=Dfl=RR iff Pnew is empty,
   Samb=Infl=LR iff Inew is empty.
   ```

4. Successive relative-conflation refinement satisfies a Fubini lemma and
   gives the simultaneous semisimple exact factor in every order.  This does
   not follow by literally reapplying the module-category theorem to an
   intermediate quotient: the remaining simple is admissibly closed but can
   fail closure under categorical monos or epis already in hereditary `A2`.
5. Correction profiles must be transported to a common final factor.  On
   that ground their wall increments satisfy the exact cocycle square, but
   individual increments are context-dependent.  For fixed `D`, every
   old-undetected outsider `X` has a shell support

   ```text
   H_X(D)={Q : Hom(Q,X) is nonzero in the final further quotient}.
   ```

   A shell subset accepts `D` exactly when it meets every `H_X(D)`.  Thus the
   exact interaction state is the transversal hypergraph, not a list of
   scalar one-shell corrections.
6. Naive unrestricted stage summation is minimally false in hereditary
   `A2`: killing `S` first records the shell `T=tau^-S`, but the final packet
   also kills `T` and has zero correction.  After common-factor transport the
   cocycle is order-independent.
7. Surviving shells genuinely cooperate below the coatom layer.  In mixed
   hereditary `A4`, the certified pair has interaction

   ```text
   q+4q^2+4q^3+4q^4+2q^5+q^6,
   ```

   with a rank-one state requiring both shells.  The outward `D4` control has
   the symmetric nonzero interaction recorded in the certificate.  Every
   pair interaction has zero coatom coefficient.

The coatom/charge formulas extend to a general killed `R` that is both
submodule- and quotient-closed, with all indecomposable projectives and
injectives in `R` replacing projective and injective simples.

## Verification and evidence status

The permanent interaction artifacts are:

```text
experiments/op-invariance/two_simple_shell_interaction.py
data/op-invariance/two_simple_shell_interaction.json
results/op-invariance/two_simple_shell_interaction.md
```

The coordinator independently reran

```text
uv run python experiments/op-invariance/two_simple_shell_interaction.py
```

and obtained `PASS` for the `A2` warning, all two-simple packets in the three
`A3` controls, both hereditary `A4` controls, and outward `D4`, including the
fresh FAC-Horn comparisons.  The coordinator also independently reproved the
coatom lemma, the partial-permutation shell-charge count, the
relative-conflation correction argument, the common-factor cocycle, and the
transversal-hypergraph criterion.

```text
independently reproved: codex coordinator 2026-07-14
```

The universal statements are therefore `proved/agent`; the displayed
finite witnesses are additionally `verified-computationally` on their exact
stated scope.

## Program consequence

The semisimple exact target is saturated.  Exact categorical confluence is
true, while scalar shell independence is false for two independent reasons:
shell death and cooperative visibility.  The retained recursive state is
now precise: original old walls, transported labelled shells, and the
shell-deficiency transversal hypergraph in the common final factor.

The next active program discriminator is the one-sided closed-factor regime,
where `0`-kernels or `0`-cokernels are available on only one hand.  It asks
whether relative exact closure can then separate from intrinsic rejectivity
in a realizable factor, and what marked state detects the gap.  This is not a
resumption of full OP or corank five.

## Proposed ledger changes

- Add the semisimple shell-charge, balanced-wall, and family-equality package
  as a durable claim.
- Add the exact-iteration, common-factor cocycle, transversal-hypergraph, and
  certified `A2`/`A4` interaction package as a durable claim.
- Replace O9's completed semisimple target by the one-sided closed-factor
  exact-closure/rejectivity discriminator, retaining general shell-hypergraph
  restrictions as a secondary opportunity.
- Add adversarial warnings against literal reapplication of the module
  theorem and against summing scalar corrections on changing factor grounds.
