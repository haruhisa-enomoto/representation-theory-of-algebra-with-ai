Date: 2026-07-25 13:01:52 JST
Agent: claude
Type: sharpening of a recorded fixture; partly redundant
Strand: structural

# Collective generation is not a nuisance — it is what makes OP true

> **CORRECTION, added after reading the claim catalog.**  Two of the three things
> this note presents as findings were already on record.  (a) That collective
> generation is essential is the campaign's **standing regression fixture**: peak
> `A_3` gives 24 under collective generation and 26 under the single-module
> criterion, a number pinned in `lib/python/subcat/test_qpa_lattice.py` and cited
> in claims 111 and 131.  (b) The conclusion that no rigid mechanism can prove OP
> is **claim 77**, reached there by a stronger route (graded intertwiners, cover
> profiles, chain counts, perpendicular supports, killed-Green kernels), and
> claim 93 adds that no permutation of `ind A` identifies the two families at
> all.  What is actually new here is only (c): the single-generation counts fail
> OP **chirally**, with the collapse criterion `naive_Q = R_Q` iff all tops are
> simple and `naive_S = R_S` iff all socles are simple, exchanged by `D`.  Read
> the note as a sharpening of the standing fixture, not as a new obstruction.


Short version: drop collective generation and **OP becomes false**.  So any
approach that models `L_Q(A)` as the down-sets of a partial order on `ind A` is
dead on arrival, and the smallest witness is peak `A_3`.

This closes the route that claim 135 opened the door to, and it does so in the
direction that is actually useful: it says where the content of OP lives.

## The route being closed

Claim 135 proves OP for Nakayama algebras, and the reason it works is step 2
there: every indecomposable is uniserial, hence has simple top, so a surjection
from a direct sum already restricts to a surjection from one summand.  Collective
generation collapses to single generation, `L_Q` becomes the down-sets of a
partial order, and the count factors.

The obvious hope is that the collapse is a technical convenience — that one
could count down-sets of the two natural orders on `ind A`,

```text
Fac-order:  Y <= X   iff   X is a quotient of Y,
Sub-order:  Y <= X   iff   X is a submodule of Y,
```

get profiles `naive_Q` and `naive_S`, prove `naive_Q = naive_S` by some
poset-theoretic symmetry, and then repair the difference between naive and true
counts afterwards.  Both halves of that hope fail, and the first one fails
badly.

## What is measured

Down-sets of the Fac-order are exactly the closed sets of the Horn system whose
premises are all **singletons**; likewise for Sub.  So `naive_Q`, `naive_S`,
`R_Q` and `R_S` all come out of one profiler, differing only in the rule set —
`R_Q` uses the true minimal premises, `naive_Q` only the singleton ones.

## Result 1 — naive OP is false

Peak `A_3`, six indecomposables:

```text
R_Q     = R_S = 1, 3, 5, 6, 5, 3, 1        (24)      <- true, and op-symmetric
naive_Q =       1, 3, 5, 6, 6, 4, 1        (26)
naive_S =       1, 3, 5, 6, 5, 3, 1        (24)
```

`naive_Q != naive_S`.  The 26 is the campaign's standing regression number: it
is what the wrong, single-module criterion counts, and the two extra sets are
exactly the ones that forget `M[1,2] + M[2,3] ->> M[1,3]`.

In the census: **28 of 58 algebras fail naive OP**, while true OP holds in all
58.  Failure is not marginal or sporadic — it is the norm as soon as the algebra
is not uniserial, and it appears already at `|ind A| = 6`.

## Result 2 — the mechanism, and why it is op-asymmetric

Confirmed on all 58 algebras, with no exception:

```text
naive_Q = R_Q   <==>   every indecomposable has simple top,
naive_S = R_S   <==>   every indecomposable has simple socle.
```

The forward implications are claim 135's step 2 and its dual.  The converses are
what the census pins.

Now the point.  Those two hypotheses are **exchanged by `op`**: `D` carries
simple tops to simple socles.  So the two sides of OP degrade under
single-generation in *opposite* circumstances, and `naive_Q` and `naive_S` have
no reason to agree — and, in 28 of 58 cases, do not.  Peak `A_3` is the clean
illustration: all its indecomposables have simple socle but `M[1,3]` has top
`S_1 + S_3`, so the Sub side collapses correctly (`naive_S = 24 = R_S`) while the
Fac side overcounts (`naive_Q = 26 != 24`).  Its opposite, `A_3` valley, is the
mirror image.  The algebras where both collapse are exactly the ones where every
indecomposable is uniserial — claim 135's scope, and there naive OP holds
trivially because it *is* OP.

## Consequence for the campaign

`L_Q(A)` is a closure system that is **not** the down-set lattice of any order
on `ind A`, and its failure to be one is op-asymmetric.  Therefore:

- No argument that replaces `Fac(add C)` by a binary relation on `ind A` can
  prove OP.  This retires the poset/order-theoretic route in general, not just
  the particular symmetry one might have hoped for.
- The op-symmetry of `R_Q` and `R_S` is created by the *collective* rules — the
  minimal premises of size `>= 2`.  Those are precisely the rules that encode
  the AR-mesh structure (a module with top `S_1 + S_3` is generated by a pair of
  modules meeting it along a mesh).  Any real proof of OP has to use them.
- It also explains, retrospectively, why claim 134's length-partition formula
  looked so convincing: it is exactly the formula for the down-set count of a
  disjoint union of chains, i.e. it is the *naive* answer, and it is correct
  exactly on the algebras where the naive answer is the true one.  Claim 135
  makes that precise; both counterexamples to 134 contain an indecomposable with
  non-simple top.

The positive reading is that the difficulty is now localized.  OP is not a
statement about two orders on `ind A`; it is a statement about two Horn systems
whose higher-arity rules come from the mesh.  Claim 133's step 1 already says
those systems are local, and claim 128(i) says each rule is anchored at one
indecomposable and involves only the finitely many `Y` with `Hom(Y,X) != 0`.  A
proof of OP has to exhibit the symmetry at the level of the higher-arity rules.

## Evidence

`experiments/op-invariance/single_generation_op_probe.py`, output
`data/op-invariance/single_generation_op_probe.json`.

Engine: the Rust QPA port through `subcat.qpa_lattice` (indecomposables by
knitting the AR quiver) and `subcat.qpa_horn` (minimal Horn premises, then the
Rust `delete-layer-par` profiler).  Field `GF(3)`.

Scope: 58 algebras and their opposites — eight named controls plus every
connected quiver on two and three vertices with `|Q_0| - 1` to `|Q_0| + 1`
arrows, up to isomorphism of quivers, at `rad^2 = 0` and `rad^3 = 0`, with
`|ind A| <= 16`.  10 cases skipped as representation-infinite or past the cap;
the skipped set is recorded in the JSON.  76.7 s.

- `op_holds_everywhere`: true (58/58)
- `naive_op_holds_everywhere`: **false**, 28/58 failures
- `collapse_mechanism_confirmed`: true (58/58) — `naive_Q = R_Q` iff all tops
  are simple, `naive_S = R_S` iff all socles are simple

## Next, and one route that is already dead

The natural follow-up — look for a permutation of `ind A` carrying the Fac-rule
system to the Sub-rule system — is **already excluded, and must not be re-run**.
Hereditary `A3` admits no permutation identifying the Q and S closed families at
all (`notes/2026-07-11-1634-hall-coideal-antipode-obstruction.md`), and a valid
seven-vertex mesh specimen admits no vertex permutation exchanging the two
families (claim 93, and
`notes/2026-07-16-131023-codex-hom-order-and-valid-mesh-reciprocity-synchronization.md`).
Since a permutation matching the rule systems would induce one on the closed
families, the probe is dead before it starts.  Recording it here because the
result above makes the higher-arity rules look like fresh territory, and they
are not: they are the same territory in new coordinates.

So the constraint from claim 93 stands unchanged and now applies one level down:
whatever acts on the arity-`>= 2` premises must be **signed, parity-mixing, or
configuration-dependent**, not a matching.  The live carrier remains claim 1130's
bounded-harmonic gate tensor with its rank-two endpoint defect and Shapley
current; what this note contributes is that the defect cannot be pushed down to
a binary relation, so the current has to be built at the level of the mesh-
generated rules themselves.
