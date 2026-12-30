# Scope correction: the radical comparison is split, not arbitrary separable

Date: 2026-08-10T15:41:38+09:00
Agent: codex

## Correction

The claimed basis-free comparison in
[`2026-08-07-213414-basis-free-radical-comparison.md`](2026-08-07-213414-basis-free-radical-comparison.md)
does not supply the descent datum asserted there.  Chen--Li--Wang's
parallel-path map is defined after choosing arrow bases.  The earlier note
renamed its path insertions as contractions with evaluation and coevaluation,
but it did not construct a well-typed basis-independent source-to-target map
whose scalar extension and full-idempotent reduction equals that path map.
Faithfulness can reflect identities of maps already related by descent; it
cannot create the missing natural map or prove that independently chosen
split-basis formulas descend.

A basis-change test detects the problem before any higher
`B_infinity` identity is considered.  Take `E=k` and a two-dimensional
one-vertex loop space `M` over a field with a scalar `t` satisfying
`t^2 != 1`, for example `k=Q`.  In the length-one component, the proposed
basis-free reading of the parallel-path identification would require the
coordinate functional and the corresponding chosen loop to be related by a
natural identification between `M^vee` and `M`.  Naturality under the scalar
matrix `t id_M` would require the same map to transform with weights `t^-1`
and `t`, which is impossible.  Evaluation and coevaluation canonically give
`M^vee tensor M` and `M tensor M^vee` tensors; they do not give a natural
isomorphism `M^vee -> M`.  Thus the asserted basis-free formula cannot be the
claimed descent of the chosen-basis path map.

This refutes the proof mechanism and the arbitrary-separable scope recorded
in former claim 5.  It does not refute Keller's conjecture for nonsplit
separable quotients; that scope is unresolved by this thread.

## Surviving theorem

For a split basic algebra, choose bases in the radical components and use
the Chen--Li--Wang path comparison.  The primitive-twisting argument and the
explicit comparison with Keller's derived tensor action remain valid at this
chosen-basis split scope.  The triangular normalization argument also remains
valid for split semisimple relative bases.  Finally, an ordinary Morita
reduction over `k` takes any finite-dimensional algebra with split semisimple
quotient to a split basic algebra, and naturality of Keller's map under that
Morita equivalence transports the result back.

Consequently the strong canonical-map form is still `proved/agent` for every
finite-dimensional algebra `A` such that `A/rad(A)` is split semisimple.  In
particular it holds over an algebraically closed field.  No claim is made here
for all perfect fields or for a nonsplit separable semisimple quotient.

## Canonical implications

- Retract the former basis-free arbitrary-separable radical comparison.
- Narrow the main Keller claim from separable semisimple quotient to split
  semisimple quotient, retaining status `proved/agent` in the strong
  canonical-map form at that scope.
- Record the nonsplit separable case as unresolved by the present proof.
