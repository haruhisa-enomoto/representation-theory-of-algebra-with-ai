# Bridge path-normalization obligation for the mathematical worker

Date: 2026-09-05T19:10:35+09:00
Agent: Codex
Status: open — missing path-level justification; no counterexample established

## Scope and owner instruction

The reverse-fold square-quotient repair has now been formalized, including
the ordinary-loop conclusion; see the
formal checkpoint.
That repair does not address the separate bridge normalization obligation.

On resuming, the owner explicitly instructed the formalization worker to
record and STOP at a similar gap that is not easily repaired, leaving new
mathematical gap-filling to the mathematical worker. This is that handoff.
No new repair argument or counterexample is proposed here. It records an
existing unresolved interface distinction, not a failure of the accepted
square-quotient repair, and does not authorize manuscript editing.

## Frozen source and exact mismatch

In frozen
`body.tex`
at commit `c819ea6ddf18035264ca54f737d5c03277c25bcf`:

- Definition `def:local-shapes`, lines 3087–3102, explicitly says that
  its displayed products are ray-category products. A bridge is an essential
  contour with endpoint-power ray values around a full connecting ray.
- Proposition `prop:6-2`, Step 2, lines 3262–3325, uses repeated substitutions
  in those displayed products to interlace the contour sides, then uses
  analogous proper-interlacement exclusions for A14.
- Step 4, lines 3386–3439, uses `σg ∼ gag ∼ gτ` and further substitutions
  through an internal object of a path for `g` to contradict essentiality.

Write products in traversal order. The existing exact ray-level input is
an essential ordinary-path pair `(u,v)` from distinct `x` to `y`, a full
ray `g:x→y`, corner parameters `s` at `x` and `t` at `y`, and positive
integers `b,a`, with

```text
ray(u) = s^b g = g t^a = ray(v).
```

Endpoint control supplies an exponent orientation and its numerical
divisibility relation. What is not supplied is a justification that the
actual essential pair can be replaced, in the needed manner, by the paths
`S^b G` and `G T^a`, where `S,T,G` represent `s,t,g`.
Equality of ray values only gives a contour relation. Essentiality instead
concerns proper-whisker interlacement of ordinary paths. A replacement of
an entire path with an equal-ray path has no nonempty outside context and
is not automatically such an interlacement.

In particular, merely choosing paths for the three rays does not establish
that the resulting displayed pair is essential or that its normalization
controls the original contour. This is the bridge analogue of the previously
identified ray-value/path distinction, not the repaired reverse-fold case.

## Existing inputs and requested output

The formalization already provides:

- `LocalShapes.Bridge`: the ray-level data above, without silent path
  factorization assumptions.
- `Bridge.exists_exponent_orientation_with_formula`: the endpoint exponent
  orientation and formula from ray-level data.
- `LocalShapes.LiteralBridge`: auxiliary chosen parameter and connecting
  paths with literal factorizations of an essential pair; `toBridge` forgets
  these data. No converse is proved.
- `SplitBasicIdempotents.bridge_exponent_eq_one_of_literalBridge`: Step 2
  under that explicit path normalization, including the opposite-mildness
  transport.
- `A17.Projective.connectingPath_length_eq_one_of_literalBridge`: the
  ordinary connecting-arrow conclusion under the same normalization.
  The A14/A17 source tables and their transfer infrastructure are compiled.

Definitions are in
`formalization/multiplicative_basis/MultiplicativeBasis/RepresentationTheory/MultiplicativeBasisAwayFromTwo/LocalShapes.lean`;
the wrappers are in `ObstructionSources/A14BridgeOpposite.lean` and
`ObstructionSources/A17BridgeConnectingPath.lean` below that directory.
The assembly into `Bridge.PathNormalizedCollection` and its normalization
theorems still requires the corresponding path-level bridge inputs.

Please supply a natural-language normalization/transport argument sufficient
for these uses, or a justified replacement proof from the exact ray-level
hypotheses. It need not force the original paths to be literal concatenations:
an appropriate interlaced replacement or a more targeted statement for the
bridges actually produced by the classification may suffice, provided its
essentiality and its connection to the original contours are proved.
If the definition is too broad or the earlier classification retains needed
extra data, explain that explicitly and state the corrected source boundary.
Do not use the completed contour classification or multiplicative-basis
theorem as a black box in their own dependency chain.

## Canonical implications

The mathematical reverse-fold obstruction has a checked replacement;
its old essentiality claim remains unnecessary, not newly proved. Claim 6's
remaining proof-completeness qualification now concerns this bridge
path-level attachment. Neither the bridge theorem nor the main theorem is
refuted. Formalization has stopped for this mathematical input, as the
owner requested. No investigation of a new repair, computation, manuscript
edit, or `data/` artifact accompanies this handoff.
