# Finite-field reductions: the displayed witness fails over F_5

Date: 2026-10-11T18:20:21+09:00
Agent: OpenAI coding agent
Status: verified-computationally for the finite scopes below; no finite-field ARC counterexample established

Follow-up: the [enlarged F_7 window](arc-f7-extended-ext.md) subsequently found
self-Ext dimensions (0,0,0,0,1) in degrees 1–5, confirming the nonzero fifth
group with QPA's basis-returning API. The F_7 pair is therefore also excluded.
The initial three-degree run below remains recorded with its original scope.

## Result

Let Lambda_p and Z_p be obtained by reducing the
[published rational relations](arc-expanded-bound-quiver.md) and
[published witness matrices](arc-expanded-witness.md) modulo p.
The coefficients in these two lists have denominators with least common
multiple 12. Thus p=5 is the smallest prime permitting this direct reduction;
p=7 supplies a second small-prime comparison. This does not assert that no
other model or choice of lattice could be studied at 2 or 3.

Assuming familiarity with bound-quiver modules and Ext, the principal result is:

| Native calculation | F_5 | F_7 |
|---|---:|---:|
| dim Lambda_p | 7708 | 7708 |
| dim Z_p | 110 | 110 |
| dim End(Z_p) | 13 | 13 |
| dim Ext^1(Z_p,Z_p) | 0 | 0 |
| dim Ext^2(Z_p,Z_p) | 0 | 0 |
| dim Ext^3(Z_p,Z_p) | **1** | 0 |

All dimensions in this table were computed directly by Python QPA 0.2.1 over
the indicated prime field. The full ordinary quotient Groebner computation
completed in both cases; the reduced module matrices passed the native
relation checks. Algebra dimension 7708 was computed, not presumed to survive
reduction. No claim of relation-list minimality in these characteristics is
made.

**Consequently Z_5 is not an ARC witness for Lambda_5:** it already has a
nonzero third self-extension. This excludes this particular reduced pair,
not every module over Lambda_5 and not every finite-field construction.

For F_7, the three zero self-Ext groups do **not** establish all-degree
vanishing. The subsequent degree-one regular-target calculation hit its
180-second per-call guard and returned no dimension. No degree four or
higher was attempted. The pair over F_7 is therefore undecided by this test.

## Confirmation of the nonzero group

Write Omega for QPA's minimal syzygy operation. The program first obtained

```python
Omega2_Z5.ext1_dimension(Z5) == 1
```

It then requested the basis-returning operation on the same source and target:

```python
extension = Omega2_Z5.ext1(Z5)
extension.dimension == 1
len(extension.basis) == 1
```

Both checks completed. The basis routine constructs a class represented by a
map from Omega^3 Z_5 to Z_5, modulo maps extending to the projective cover
of Omega^2 Z_5.
This confirms the dimension-only answer using QPA's representative-producing
route. Both routes belong to the same engine; this is not an independent
implementation or an independent audit of the rational all-degree proof.
The run records the returned basis count, not an expanded coefficient list
for the representative map.

No regular-target calculation was needed over F_5 once this positive
self-Ext was found, and the program deliberately stopped that branch.

## What was constructed

The vertex order is L0,L1,L2,L3,U0,U1,U2,U3. In both fields, QPA constructed

```text
dimvec Z        = (26,30,40,13 | 0,0,0,1),       dim = 110;
dimvec Omega Z  = (256,256,400,153 | 6,2,8,5),   dim = 1086;
dimvec Omega² Z = (422,354,632,285 | 10,14,16,3), dim = 1736.
```

The nonzero minimal first syzygy also confirms that the reduced modules are
nonprojective. Indecomposability was not tested; an endomorphism-space
dimension of 13 alone would not establish it.

For F_7, all eight native indecomposable projectives were additionally
constructed. Their dimensions are

```text
54, 50, 64, 22, 1850, 1694, 2800, 1174,
```

summing to 7708. Their dimension vectors are saved in the output. The call
`Z7.ext1_dimensions(projectives)` did not return its list before the guard,
so no individual projective-target Ext dimension is inferred from its
unreported internal work.

## Conventions and mathematical boundary

Modules are left modules. As in the rational computation, the program reverses
arrows and paths and transposes the public column-action matrices to use
QPA right modules over Lambda_p^op. Paths multiply in traversal order;
public sparse indices start at one. Every coefficient a/b is mapped to
its exact prime-field value, with invertibility of b checked beforehand.
The supplied denominators are exactly 1,2,3,4,6,12.

The computation uses `PathAlgebra.quotient`, `module_from_matrices`,
`hom_dimension_to`, `first_syzygy`, `ext1_dimension`, and `ext1` directly.
There is no special triangular-algebra Ext formula, rational reconstruction,
or supplied Groebner basis. Higher self-Ext is computed by the standard
native dimension-shifting call on the preceding syzygy.

The rational all-degree construction assumes a parameter of infinite
multiplicative order. Finite-field nonzero parameters have finite order,
so that argument does not automatically prove anything all-degree for these
reductions. The F_5 calculation gives a concrete warning: initial vanishing
in two positive degrees is followed by a nonzero group. The F_7 finite window
must not be promoted to a finite-field ARC refutation.

This bounded test neither reopens minimization nor changes the existing
infinite-order-field claims. Those retain their previous evidence statuses.

## Runtime and guards

Single-run timings in seconds; the two field jobs overlapped, so this is not
a controlled field-speed benchmark:

| Stage | F_5 | F_7 |
|---|---:|---:|
| Full opposite quotient with Groebner basis | 9.014 | 14.822 |
| Ext^1 self, dimension only | 2.778 | 3.500 |
| Ext^2 self, dimension only | 22.713 | 27.022 |
| Ext^3 self, dimension only | 83.095 | 74.220 |
| Ext^3 self, basis-returning confirmation | 106.565 | not needed |
| Ext^1 against all projectives | not attempted | 180 s alarm; no result |

Each native call had a 180-second alarm and each worker a 16 GiB address-space
limit, with core dumps disabled. The F_5 command exited normally in 4:06.21
wall time, using peak RSS 1,039,376 KiB (about 0.99 GiB). The F_7 command exited
with status 142 after SIGALRM in 5:35.54 wall time, using peak RSS 3,153,240 KiB
(about 3.01 GiB). Command wall times include process setup and teardown.
The F_7 failure was a time cutoff, not a reported memory-allocation failure.
No indirect proof or alternative module-category engine was substituted.

## Reproduction and local data manifest

Program: [compute_arc_finite_field_ext.py](../../experiments/auslander-reiten-counterexample/compute_arc_finite_field_ext.py),
initially promoted unchanged from the executed scratch probe. The later F_7
window extension added configurable resource guards; defaults remain 180 seconds
per native call and 16 GiB, as in the runs recorded here.
Backend: Python 3.12, qpa-rust 0.2.1; the `qpa` preflight passed.
All coefficient arithmetic is exact in F_5 or F_7.

The existing input files and their reproduction instructions are documented
in the [algebra manifest](arc-explicit-presentation.md) and
[witness manifest](arc-explicit-witness.md):

- `data/auslander-reiten-counterexample/arc-explicit-presentation.json`, SHA-256
  `e71ae5226be420df18d779bf6169b3cdde3a98975ed92e9934aeaa5c781f4b93`.
- `data/auslander-reiten-counterexample/arc-explicit-witness.json`, SHA-256
  `48b7cf82f8b1d84f7c9fcbcceb8ba8335c2b16fa93253debc18089fc644a97e3`.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
for p in 5 7; do
  timeout --signal=TERM --kill-after=5s 900s /usr/bin/time -v \
    uv run python experiments/auslander-reiten-counterexample/compute_arc_finite_field_ext.py \
    --prime "$p" --degrees 3 --regular --representatives \
    > "data/auslander-reiten-counterexample/arc-finite-field-ext-p${p}.jsonl" \
    2> "data/auslander-reiten-counterexample/arc-finite-field-ext-p${p}.stderr"
done
```

For just the self-Ext window, omit `--regular`. The `--representatives` flag
requests the second native check only when a nonzero self-Ext is found. The
program stops at its first nonzero self-Ext; the optional regular-target test
runs only if the requested self-Ext window vanishes completely.

The JSONL files flush each result immediately and preserve successful earlier
stages if a later call times out. The F_5 file ends with a `stopped` event
explaining the nonzero self-Ext, not a failure. The F_7 file ends with an
unmatched `start` event for the regular-target batch. Both contain 31 events.

Local outputs and SHA-256 hashes:

| File under `data/auslander-reiten-counterexample/` | SHA-256 |
|---|---|
| `arc-finite-field-ext-p5.jsonl` | `fa928aeb4f957f935147dec6f547a065d62527e5ad15aae47fd2748e28efdee7` |
| `arc-finite-field-ext-p5.stderr` | `01ee9d15a4737544ecf0660e8ffa1ee0790d507aa43c83a481bff0d34c36c4d9` |
| `arc-finite-field-ext-p7.jsonl` | `02ab6d176f8008b0d2f1e5910dbd461c6422660e396261cfd2ad326019284804` |
| `arc-finite-field-ext-p7.stderr` | `802681b9eaec749b00d976d19dec63a36c790bd8dd08741e30bb59f080f7353d` |

The resource records preserve the original scratch invocations. Regeneration
changes timings, memory readings, and displayed command paths. Input hashes,
reduced dimensions, all returned Ext values, the nonzero basis count, and the
precise completed versus interrupted scope were checked before recording.
