Date: 2026-07-15T09:55:42+09:00
Agent: codex
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: lethal-configurations, signed-morse-matching, translation-quiver-realizability

# Wall-priority perfectness is false for exact translation incidence

## 0. Outcome and scope

The wall-priority staged matching from
`2026-07-15-093925-codex-terminal-wall-residual-matching-and-first-toggle-obstruction.md`
is **not** universally perfect on connected acyclic binary exact
translation-incidence presentations.  The first counterexample has four
vertices:

```text
Gamma:  0 -> 1 -> 2 -> 3,
tau(0)=3, tau(2)=0, tau(3)=1.                              (0.1)
```

Its projective wall is `P={1}`.  The terminal wall family consists of the
single packet

```text
C={1,2,3},       Dead(C)={3},       sinkSCC(C)={{3}},       (0.2)
```

whose signed charge is `+1`.  No coordinate toggle is another terminal wall
packet, so the projective-first/full-characteristic staged matching leaves
the singleton critical residue `{C}`.

This is an exact translation-incidence counterexample to **matching
perfectness**, not an AR quiver, algebra, weak-OP, or graded-OP
counterexample.  It fails the A0--A4 full-coverage tier and positive
additivity.  Every A0--A4 presentation in the existing exhaustive binary
acyclic exact sector through six vertices still has a perfect wall-priority
full-characteristic matching.  That is bounded evidence only.

The durable replacement for projective-stage perfectness is an exact
order-independent wall-fiber Euler vector.  The counterexample has one
nonzero coefficient.  Its reversal is isomorphic to itself, showing that a
nonzero critical residue may be reversal-paired instead of internally
cancellable.  Thus the useful terminal rephrasing survives, but the next
target must compare critical residues under reversal or use realizability/full
coverage; universal same-shore vanishing is too strong.

## 1. The exact post-wall invariant

Let `T_wall(Gamma)` be the terminal wall family and write its sign as

```text
epsilon(C)=(-1)^(|C|+s(C)),                                (1.1)
```

where `s(C)` is the number of sink SCCs.  Split the ground set as

```text
V=P disjoint-union N,                                      (1.2)
```

with `P` the projective wall.  For `X subset N` and
`eta in Z/2`, define the wall-extension fiber

```text
W_(X,eta)
 ={ nonempty W subset P : X union W in T_wall(Gamma),
                           s(X union W)=eta mod 2 }

K_(X,eta)(z)=sum_(W in W_(X,eta)) z^|W|,
kappa_(X,eta)=K_(X,eta)(-1).                               (1.3)
```

### Proposition 1.1 (projective-wall Euler vector)

At every projective-coordinate stage, the residual-coordinate matching
decomposes independently over the pairs `(X,eta)`.  In each fiber its
residual signed charge is

```text
(-1)^(|X|+eta) kappa_(X,eta).                              (1.4)
```

Consequently the vector `kappa=(kappa_(X,eta))` is independent of the order
chosen on projective coordinates, although the actual residual packets can
depend on that order.  In particular, projective-stage perfectness forces all
`kappa_(X,eta)` to vanish.

### Proof

Toggling a projective coordinate changes only `W`; it preserves the nonwall
core `X`.  The sign-compatibility test for a staged pair is exactly equality
of the two `s` parities, so it also preserves `eta`.  The projective matching
therefore never crosses a fiber in (1.3).

Within a fixed fiber, the sign of `X union W` is

```text
(-1)^(|X|+eta) (-1)^|W|.                                  (1.5)
```

Every selected Boolean edge replaces `W` by `W triangle {p}` and hence
cancels two opposite terms in (1.5).  Removing such pairs at any sequence of
projective stages leaves the original alternating sum unchanged.  That sum
is exactly (1.4).  This proves both the formula and order independence of the
signed residual coefficient.  It does not assert order independence of the
residual set.  QED

This invariant is stronger information than the aggregate wall charge:

```text
chi_wall(Gamma)
 =sum_(X subset N, eta in Z/2)
     (-1)^(|X|+eta) kappa_(X,eta).                         (1.6)
```

Later nonprojective characteristic toggles can pair different cores `X`, so
nonzero individual `kappa` coefficients do not by themselves obstruct a
full-characteristic matching.  They are the exact signed state which remains
after the wall stage.  The witness below has a nonzero coefficient whose
packet is isolated under every remaining characteristic coordinate.

## 2. Exact-incidence certificate

For (0.1), translation incidence can be read off without computation:

```text
x=0:  In(0)=empty = Out(tau(0))=Out(3),
x=2:  In(2)={1}   = Out(tau(2))=Out(0),
x=3:  In(3)={2}   = Out(tau(3))=Out(1).                    (2.1)
```

Thus

```text
mult(y->x)=mult(tau(x)->y)
```

for every `x` in the domain of `tau` and every `y`.  The translation is
injective, and the arrow graph is connected, acyclic, loop-free, and binary.

For `C={1,2,3}`, the induced arrows are `1->2->3`.  Vertex `2` reaches the
projective wall immediately.  The positive ladder from `3` is

```text
e_3 -> e_2 -> theta(e_2)-tau(e_3)=e_1-e_1=0,              (2.2)
```

so `3` is dead.  The unique sink SCC is `{3}`, hence `mu(C)=-1` and

```text
mu(C)(-1)^|C|=+1.                                          (2.3)
```

The zone is full because the omitted predecessor `0` points to `1`, and
`C` meets the wall at `1`.  Therefore `C` is terminal.

The wall-priority characteristic order is

```text
1,3,0,2.                                                   (2.4)
```

Every possible one-coordinate partner fails a different exact gate:

| toggle | packet | failure |
|---:|---|---|
| add `0` | `{0,1,2,3}` | `Dead={0,3}` and dead `0` lies in a nonsink SCC |
| delete `1` | `{2,3}` | loses the projective wall and full zone |
| delete `2` | `{1,3}` | full zone survives, but the new sink SCC `{1}` has no dead vertex |
| delete `3` | `{1,2}` | loses full zone (and has empty death) |

Hence no stage can remove `C`.  In the notation of Section 1,

```text
X={2,3}, eta=1, W_(X,eta)={{1}},
K_(X,eta)(z)=z, kappa_(X,eta)=-1,                          (2.5)
```

and (1.4) gives `(-1)^(2+1)(-1)=+1`, as required.

## 3. Why this is not a realizable counterexample

The full packet already has

```text
Dead({0,1,2,3})={0,3}.                                     (3.1)
```

It therefore fails the full-set ladder-coverage clause in A0--A4 (and its
reverse does as well).  Positive additivity fails even more directly: the
mesh at nonprojective vertex `0` has empty middle and `tau(0)=3`, so any
additive function would satisfy

```text
h(0)+h(3)=0,                                               (3.2)
```

which is impossible for a strictly positive function.

Thus exact translation incidence alone is insufficient for universal
same-shore cancellation.  The presentation is not certified as an AR quiver
and has no implication for OP status.

On the other hand, reversal does not kill the mechanism.  If
`rho(i)=3-i`, then `rho` identifies (0.1) with its reversed translation
quiver.  The singleton critical residue therefore has a reversed-shore mate
of the same charge.  This is a minimal model for the corrected objective:
compare critical wall Euler data under reversal rather than force each shore
to vanish separately.

## 4. Exhaustive discriminator

The permanent verifier is

```text
experiments/op-invariance/terminal_wall_priority_counterexample.py
data/op-invariance/terminal_wall_priority_counterexample.json
results/op-invariance/terminal_wall_priority_counterexample.md
```

run by

```bash
uv run python experiments/op-invariance/terminal_wall_priority_counterexample.py --max-n 6
```

It reconstructs all connected acyclic binary exact translation-incidence
presentations with topological labelling through six vertices.  The counts
agree with the existing exact-TQ audit.

| `n` | exact connected | wall terms occur | projective residue | full residue | nonzero wall charge | A0--A4 | A0--A4 wall terms | A0--A4 full residue |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 3 | 12 | 0 | 0 | 0 | 0 | 4 | 0 | 0 |
| 4 | 156 | 2 | 1 | 1 | 1 | 26 | 0 | 0 |
| 5 | 3942 | 24 | 8 | 8 | 7 | 296 | 4 | 0 |
| 6 | 180498 | 417 | 93 | 93 | 75 | 5193 | 38 | 0 |

Here each residue count is a count of presentations with nonempty residue,
not a count of critical packets.  The first failure is (0.1).  All `5520`
A0--A4 presentations through `n=6` pass full wall-priority perfectness, even
though `42` of them have terminal wall terms.  This bounded survival does not
prove perfectness for A0--A4 presentations, positive-additive translation
quivers, or actual AR quivers.

## 5. Status and route correction

- The wall-fiber Euler formula (1.4) is `proved/agent`.
- Universal wall-priority full-characteristic perfectness is `refuted` for
  connected acyclic binary exact translation-incidence presentations by
  (0.1).
- Wall-priority perfectness remains `verified-computationally` for the seven
  stored exact AR controls and, separately, for all `5520` A0--A4 exact
  presentations through `n=6`.
- Perfectness for actual AR quivers remains open; no algebraic OP status has
  changed.
- The terminal route should pivot from universal same-shore vanishing to
  reversal transport of `kappa`/critical residue, with full coverage and
  positive additivity as possible missing inputs.

## Proposed ledger changes

- Extend row 70 with the projective-wall Euler vector (1.3)--(1.6) at
  `proved/agent`.
- Mark universal wall-priority perfectness as `refuted` at the exact
  translation-incidence level, citing the four-vertex singleton residue and
  explicitly recording its A0--A4/positive-additivity failure.
- Retain actual-AR perfectness only as open and the seven controls as bounded
  verification; add the `5520` A0--A4-through-six verification as a separate
  bounded discriminator.
- Refocus O10 on reversal transport of critical wall Euler data or on a proof
  using full coverage/positive additivity, rather than same-shore perfectness
  for bare exact translation incidence.
