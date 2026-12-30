# Polarized leaf routing reduces the strict demand by half

Date: 2026-08-31T14:45:42+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note refines Claim 80's strict leaf-routing target.  The canonical leaf
paths of one escape forest split into `u` monic-anchor paths and `u`
epic-anchor paths.  A matching of one copy of every finite orbit and
three-mesh, plus one further copy of a three-mesh, into either half already
proves the strict terminal inequality.

The partition and the conditional implication are `proved/agent` and
cover-free.  The required matching is still open universally.  Its exact
748-state diagnostic is `verified-computationally` in the scope below.

## 1. The polarized leaf classes

Fix either Claim 80 escape forest and let `L` be its canonical-leaf paths.
Write `L_m` for the paths containing the canonical monic occurrence at a
one-middle mesh and `L_e` for those containing the canonical epic occurrence.

The proof of Claim 80 already shows that distinct canonical occurrences lie
on distinct paths.  Every one-middle mesh contributes exactly one canonical
occurrence of each kind.  Therefore

```text
L=L_m disjoint-union L_e,       |L_m|=|L_e|=u.        (1)
```

The disjointness is useful: it exposes two separate capacity networks rather
than using the undifferentiated `2u` resources.

## 2. Polarized strict leaf routing

Let `D` consist of one demand for each complete finite arrow-translation
orbit and one demand for each three-middle mesh.  Thus `|D|=f+t`.  For
`epsilon in {m,e}`, a finite-orbit demand is adjacent to every path in
`L_epsilon` containing an occurrence of that complete orbit, and a mesh
demand is adjacent to every such path containing one of its six ports.

For a three-mesh `X`, define polarized strict leaf routing by

```text
D together with one additional copy of X
matches into L_epsilon for at least one epsilon.       (PLR_X)
```

If `(PLR_X)` holds, then `(1)` gives

```text
f+t+1 <= |L_epsilon|=u.                               (2)
```

For the full terminal orbit family, Claim 71 has `b=0`, so `(2)` is exactly
strict terminal surplus.  Consequently it is enough to prove `(PLR_X)` for
one three-mesh whenever `t>0`.  The stronger and more symmetric target is to
prove it for every `X`.

This uses half as many demands and half as many resources as Claim 80's
two-copy condition `(SLR)`.  It is a sharper target rather than a formal
consequence of `(SLR)`, because all matched paths must have one polarity.

## 3. Exact Hall form

Write `N_epsilon(T)` for the polarized neighborhood of `T subset D`.  A
base matching of `D` into `L_epsilon` is equivalent to

```text
|N_epsilon(T)| >= |T|                    for all T.    (PB_epsilon)
```

Assuming `(PB_epsilon)`, the extra copy of `X` fails precisely when there is
a tight set `T` containing `X`:

```text
X in T,       |N_epsilon(T)|=|T|.                      (3)
```

Thus a convenient universal proof target is:

```text
(PB_m) and (PB_e) hold; and for every three-mesh X,
the monic and epic networks do not both have a tight set through X.        (PT)
```

This separates the remaining work into ordinary Hall and a genuinely
two-sided strictness statement.  A failed extra matching canonically produces
the tight set in `(3)` by alternating closure from the unmatched copy of
`X`.  If `(PT)` failed, there would be one saturated alternating closure of
each polarity through the same switch mesh.  The missing proof step is to
combine those closures and use Claim 78's strict defect-excess descent to
exclude the resulting closed switch network.  Complete finite-orbit hook
turns are the part not yet controlled by that rank.

## 4. Exact diagnostic

The durable verifier constructs one escape forest, partitions its leaf paths
by anchor polarity, and performs the base and extra-copy matchings.  Across
the established 748 terminal states it finds

```text
base failures in either polarity                         0,
three-meshes tested                                  4,323,
meshes failing the extra copy in both polarities          0,
meshes failing it in exactly one polarity                11.
```

The eleven one-sided failures occur in nine incidence-algebra states.  Five
fail on the epic side and six on the monic side.  Hence one cannot simply
choose a fixed polarity for all meshes; the cross-polarity exclusion in
`(PT)` is load-bearing.

Evidence and regeneration:

- [`verify_factor_order_escape_leaf_routing.py`](../../../experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py)
- [`factor-order-polarity-leaf-routing.md`](../../../results/magnitude-module-categories/factor-order-polarity-leaf-routing.md)
- local machine-readable output
  `data/magnitude-module-categories/factor-order-polarity-leaf-routing.json`

The exact run uses the source-faithful `qpa` Python binding 0.1.0, `GF(2)`,
right modules, left-to-right path composition, and uncapped knitting.

## Canonical implications

- Replace `(SLR)` as the preferred terminal target by polarized strict leaf
  routing; retain `(SLR)` as a stronger fallback capacity statement.
- Organize the proof as base Hall in each polarity plus exclusion of
  simultaneous tight closures through one three-mesh.
- Do not impose a globally fixed successful polarity: the exact corpus has
  one-sided failures in both directions.
