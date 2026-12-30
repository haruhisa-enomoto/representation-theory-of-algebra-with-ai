Date: 2026-07-15T12:07:37+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, relative-syzygies, rewriting-confluence

# AR middles give genuine two-complement hull relays

## Outcome

There is a first categorical sufficient theorem for Gate B of the full-hull
relay problem.  It is independent of the unrestricted Johnson connectivity
theorem.

Let two adjacent hereditary equal-hull coordinates be

```text
R=T union {Z},             R'=T union {Y},
C_T=add(Proj B union tau^-T),
Q=tau^-Z,                  L=tau^-Y.
```

Suppose the swap follows one step of the AR translation,

```text
L=tau Q,
```

and the middle term of the almost split sequence ending in `Q` belongs to
`C_T`.  Then the minimal right `C_T`-approximation of `Q` is that right almost
split map, so its kernel is exactly `L`.  Consequently `R->R'` is a genuine
one-object hull-plateau relay.

This theorem proves the two-complement relay for the two lollipop fibers and
for all thirteen nontrivial fixed-rank hull fibers in the loop-with-two-exits
control.  In the latter control the same AR mesh remains available under
thirteen different spectator walls.  The asymmetric Nakayama, commutative
diamond, and both A3 controls have singleton fixed-rank hereditary hull
fibers.

The result is a natural structural subclass, not universal hereditary
connectivity and not OP or weak OP.  Equal hull alone still does not make an
arbitrary Johnson swap legal.

## 1. AR-middle relay theorem

Work in a representation-finite module category over an arbitrary field.
Write

```text
Omega=ind B-Inj B,
P_R=add(Proj B union tau^-R).
```

### Theorem 1.1 (AR-middle adjacent relay)

Let `R,R' subset Omega` be adjacent coordinate sets as above.  Assume:

1. `R` and `R'` are hereditary coordinate states;
2. they have the same full hull
   `(Fac(Inj B union R),Sub(P_R))`;
3. `L=tau Q`;
4. in the almost split sequence

   ```text
   0 -> L -> E_Q -> Q -> 0,                                (1.1)
   ```

   one has `E_Q in C_T`.

Then the minimal right `C_T`-approximation of `Q` has kernel `L`.  In
particular

```text
supp Omega_T(Q)-ind C_T={L},                               (1.2)
```

and `R->R'` is a genuine one-object plateau pivot.

### Proof

The AR bijection sends noninjectives to nonprojectives.  Thus
`Q=tau^-Z` is nonprojective, and (1.1) exists.  Also `Q` does not belong to
`C_T`: it is not ambient projective, and injectivity of `tau^-` together with
`Z notin T` excludes `Q in tau^-T`.

Let `b:E_Q->Q` be the right almost split map in (1.1).  Every morphism
`C->Q`, with `C in C_T`, is a non-retraction.  Indeed, a retraction would make
`Q` a direct summand of `C`, contradicting `Q notin C_T`.  The right almost
split property therefore factors every such morphism through `b`.  Since
`E_Q in C_T`, the map `b` is a right `C_T`-approximation.  A right almost
split map is right minimal, so `b` is the minimal approximation up to
isomorphism.  Its kernel in (1.1) is `L`, proving (1.2).

The object `L` is genuinely new.  It is nonprojective, and `L=tau^-Y` cannot
belong to `tau^-T` because `Y notin T`.  Thus (1.2) is the unique-new-basic-
support condition, not merely a kernel containment.

Finally, equality of quotient hulls puts the removed `Z` in
`Fac(Inj B union R')`; the target is hereditary by hypothesis; and equality
of both hull coordinates makes the move a plateau.  Hence the approximation
kernel construction gives the claimed genuine pivot.  QED

Because `Q=tau^-Z`, condition `L=tau Q` can equivalently be written

```text
L=Z,                    Y=tau Z.                            (1.3)
```

Thus the theorem recognizes a coordinate swap along a tau orbit whose AR
middle has already been installed in the common wall.

### Corollary 1.2 (two-complement fiber)

If a fixed-rank hereditary full-hull fiber has precisely two adjacent states
and they satisfy Theorem 1.1 in one orientation, its genuine plateau-relay
graph is connected.

More generally, every connected spanning graph of AR-middle adjacencies in a
hereditary Johnson layer is a connected subgraph of the genuine relay graph.
This does not assert that the hereditary states themselves are always
connected by such adjacencies.

## 2. Relation to corner amplitude

Theorem 1.1 attacks Gate B after Gate A has supplied hereditary endpoints.
Endpoint heredity is still the corner-amplitude condition

```text
pd_(e_R Gamma e_R)(e_R Gamma)<=1.
```

The new point is that no further approximation computation is required on an
AR-middle adjacency.  The almost split universal property forces the exact
relative syzygy.  This is stronger than merely observing that the other
complement occurs somewhere in a kernel, and it is stable under arbitrary
spectator coordinates whose common wall continues to contain `E_Q`.

It does not prove that adding or exchanging an arbitrary optional Boolean
generator preserves corner amplitude.  Thus unrestricted Johnson
connectivity and legal plateau connectivity remain distinct.

## 3. Exact controls

The paired certificate is

```text
experiments/op-invariance/ar_middle_hull_relay_audit.py
data/op-invariance/ar_middle_hull_relay_audit.json
results/op-invariance/ar_middle_hull_relay_audit.md.
```

It reads the previously certified hereditary masks, recomputes the relevant
loop hulls, obtains the AR middles from QPA, and recomputes right-additive
approximations only on the fifteen nontrivial two-state fibers.  The exact
fixed-rank counts are:

| control | hereditary states | full-hull classes | nontrivial classes | maximum size |
|---|---:|---:|---:|---:|
| asymmetric Nakayama | 11 | 11 | 0 | 1 |
| commutative diamond | 70 | 70 | 0 | 1 |
| A3 line | 7 | 7 | 0 | 1 |
| inward A3 fork | 8 | 8 | 0 | 1 |
| lollipop | 16 | 14 | 2 | 2 |
| loop with two exits | 133 | 120 | 13 | 2 |

### Lollipop

Both nontrivial fibers use

```text
Q=5,        L=6=tau Q,        E_Q=3 direct-sum 4.
```

The common walls for `97->49` and `99->51` contain `3,4`.  The QPA
right-additive approximation carries a cancellable old summand `1`:

```text
source 1 direct-sum 3 direct-sum 4,
kernel 1 direct-sum 6.
```

After minimalization this is exactly (1.1), and in either form the unique new
basic kernel support is `6`.  This independently explains the two previously
certified lollipop relays by the AR-middle theorem.

### Loop with two exits

Every one of its thirteen nontrivial fibers exchanges coordinate `6` for
coordinate `7` and uses

```text
Q=10,       L=6=tau Q,        E_Q=0.
```

The middle `0` is ambient projective, hence lies in every common wall.  QPA
returns the exact sequence with source `0` and kernel `6` in all thirteen
spectator contexts.  Thus all thirteen fibers are genuine relays by one
categorical reason; this is not thirteen unrelated positive instances.

The exact command is

```bash
uv run python experiments/op-invariance/ar_middle_hull_relay_audit.py
```

and compilation plus regeneration passed.  The result artifact records the
hashes of both inherited source certificates.

## 4. Scope and adversarial audit

- Theorem 1.1 is field-independent at representation-finite module-category
  scope; the permanent controls are exactly over `GF(2)`.
- The proof uses the actual almost split sequence and its universal property,
  not AR-arrow support alone.  The certificate independently reconstructs the
  realized modules and sequence.
- QPA's additive approximation may contain a split old-wall summand; only its
  new basic support is compared.  The mathematical minimal approximation is
  the right-minimal AR map.
- The theorem assumes both endpoint corners are hereditary.  It supplies no
  general Gate A theorem and no path through nonhereditary Johnson vertices.
- A two-state subclass theorem is not campaign completion.  Universal hull
  relay, strict-quotient completeness/(co)confluence, weak OP, and graded OP
  remain open.

## Proposed ledger changes

- Add Theorem 1.1 to row 32/O8 at `proved/agent`: an adjacent hereditary
  equal-hull tau-successor swap is a genuine plateau whenever the AR middle
  of the removed relative projective lies in the common wall.
- Add the exact `GF(2)` control scope: the theorem explains both lollipop
  relays and all thirteen nontrivial fixed-rank loop-two-exits fibers;
  Nakayama, diamond, and the two A3 controls have singleton fibers.
- Retain hereditary Johnson-layer connectivity, non-AR relative-syzygy
  exchanges, strict-quotient completeness/(co)confluence, fixed-algebra
  alignment, weak OP, and OP as open.  Do not identify unrestricted Johnson
  connectivity with the legal relay graph.
