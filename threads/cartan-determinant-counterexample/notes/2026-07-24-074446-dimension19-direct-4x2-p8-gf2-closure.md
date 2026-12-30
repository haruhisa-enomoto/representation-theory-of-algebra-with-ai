# Dimension-19 direct-`(4,2)` P8 closure over `GF(2)`

Date: 2026-07-24T07:44:46+09:00
Agent: codex, with exact computation by `direct42_p2_compression` and
`p3_packaging_design`, and independent audits by
`dim19_p9p11_second_audit` and `p8_certificate_audit`
Status: verified-computationally, with a proved/agent characteristic-free
reduction

## Outcome

Let `A` be a split basic algebra over `GF(2)` with repository Cartan matrix

```text
[[4,3],[7,5]]
```

and four arrows `0->1` and two arrows `1->0`. The radical-layer profile

```text
P8=(4,2)|(3,2)|(3,1)|(0,2)
```

always has infinite global dimension.

The proof first closes every homogeneous flag whose first quadratic
quotient-dual space has proper left support, over an arbitrary field and for
every filtered tail. Over `GF(2)`, an exact homogeneous census leaves only
nine full-support flags up to arrow change. Their `1,152` tail-gauge cosets
are exhausted by gradings, a top-socle test, exact stabilizer saturation, and
`55` linked QPA simple-syzygy recurrences.

This lowers the binary dimension-19 frontier from `17` to `16` profiles. The
arbitrary-field frontier remains `28`: the characteristic-free reduction
does not classify the surviving full-support normal form over every field.

## Quotient-dual tensor form

Let `X` and `Y` be the actual arrow spaces from `0` to `1` and from `1` to
`0`. Put `U=X*` and `V=Y*`. Write the quotient-dual layers as

```text
E=H_{2,0} <= U tensor V,       dim E=3,
F=H_{2,1} <= V tensor U,       dim F=2,
P=H_{3,0} <= U tensor V tensor U, dim P=3,
Q=H_{3,1}=kq <= V tensor U tensor V,
W=H_{4,1} <= V tensor U tensor V tensor U, dim W=2,
H_{4,0}=0.
```

The universal first- and last-arrow incidence relations force

```text
q=b tensor u tensor b,
F=b tensor L,
u in L,
W=q tensor L,
u tensor b tensor L <= P
```

for a nonzero `b in V`, a nonzero `u in U`, and a two-plane `L<=U`.

Indeed, `W<=Q tensor U` first gives `W=q tensor L`. Contracting the inclusion
`W<=V tensor P` on its first factor shows that the first contraction support
of `q` tensored with `L` lies in the three-plane `P`. It must therefore be a
line, so `q=b tensor r` for `r in U tensor V`. Now

```text
r tensor L <= P <= U tensor F.
```

Since `dim F=dim L=2`, the tensor `r` has rank one, say
`r=u tensor c`, and `F=c tensor L`. Finally `Q<=F tensor V` forces
`kb=kc` and `u in L`, giving the displayed form after rescaling.

Identify `P` with a three-plane in `U tensor L` containing `u tensor L`.
Its extra class in `(U/ku) tensor L` has tensor rank one or two. Put

```text
E0={e in U : e tensor b in E}.
```

The rank-two branch forces `dim E0=3`. In the rank-one branch,
`dim E0` is two or three. Every branch has proper left support for `E`
except the transverse `dim E0=2` form

```text
E=R tensor b + k(s tensor c + y tensor b),
dim R=2,
```

where `b,c` are independent in `V` and the images of `s,y` form a basis of
`U/R`. This is the only full-left-support normal form requiring a finite-field
computation.

## Characteristic-free proper-support split

Let `L_E<=X*` be the left contraction support of `E` and suppose
`L_E` is proper. Choose nonzero actual arrows

```text
z in ann_X(L_E),       y0 in ann_Y(kb).
```

Then `z tensor Y<=E^perp`, so every product `zy` has zero graded quadratic
initial form. Such a product could only acquire a quartic term in the
start-zero diagonal corner. Here `H_{4,0}=0` and `J^5=0`, hence

```text
e0 J^4 e0=0,       zY=0 in A.
```

Also `y0 tensor z in F^perp`. Choose its filtered minimal relation lift

```text
y0 z - t,       t in e1 J^4 e1,
```

and write `t=sum_i y_i t_i` with `t_i in e0 J^3 e1`. In the minimal
right-projective presentation of the right simple `S1`, this relation
defines a vector `k in K=Omega_A^2(S1)` whose leading coordinate is `z`.
Its class in `K/KJ` is nonzero because `y0z` is a minimal quadratic
relation. For every `y in Y`, the coordinates of `ky` are either

```text
zy=0
```

or elements `t_i y in e0 J^4 e0=0`. Thus `kJ=0`. The submodule
`kA` is a top and socle copy of `S1`; a functional on `K/KJ` nonzero on
`[k]` retracts `K` onto it. Therefore

```text
S1 | Omega_A^2(S1)
```

on right modules. This proves infinite global dimension for every filtered
tail whenever `L_E` is proper, over every field.

## Exact homogeneous census over `GF(2)`

The `65,535` nonzero cubic tensors in `V tensor U tensor V` form `21` exact
orbits under `GL(4,2) x GL(2,2)`. Three pass the initial capacity bound, and
only the orbit of `q=1` realizes P8. It has orbit size `45` and stabilizer
order `2,688`.

The fixed slice has `9,555` flags. Its exact stabilizer quotient has `49`
homogeneous orbits whose full-group weights sum to all

```text
429,975
```

raw homogeneous flags. Their support distributions are:

| Left support of `E` | Homogeneous orbits | Raw homogeneous flags |
| ---: | ---: | ---: |
| `2` | `9` | `19,845` |
| `3` | `31` | `251,370` |
| `4` | `9` | `158,760` |

Thus the characteristic-free split closes the first `40` homogeneous orbits
and all of their tails.

Every homogeneous representative has `12` raw quadratic-to-quartic tail
coordinates. Cubic arrow lifts have rank `5`, so the tail quotient has
dimension `7` and `128` gauge cosets. There is no further admissibility
equation: multiplying a visible quartic tail into a critical overlap lands
in the zero fifth layer.

The complete raw flag-tail box has

```text
429,975 * 2^12 = 1,761,177,600
```

assignments. The proper-support part has `1,110,896,640`; the nine
full-support orbits have `650,280,960`.

## Full-support tail screen and stabilizers

The nine full-support representatives give `9*128=1,152` tail-gauge cosets.
Using the exclusive priority path-length grading, other positive integral
arrow grading, quadratic top-socle test, then residual, the exact fixed-basis
screen is:

| Certificate | Gauge cosets |
| --- | ---: |
| path-length grading | `9` |
| other positive arrow weight | `379` |
| quadratic top-socle | `266` |
| residual before stabilizers | `498` |
| **total** | **`1,152`** |

The positive-weight screen depends on the chosen arrow basis, although
existence of such a grading is isomorphism invariant. The exact homogeneous
stabilizers were therefore applied to the complete `128`-coset box before
calling any residual canonical.

The `498` screened residual cosets meet `97` exact stabilizer orbits:

```text
42 mixed orbits:
    296 residual cosets, isomorphic to 76 screened cosets;

55 wholly residual orbits:
    202 residual cosets.
```

Every mixed orbit is closed by its screened representative. The `55` wholly
residual orbits have full filtered-pair weight `6,350,400` and raw
flag-tail weight `203,212,800`. Their distribution over homogeneous orbit
indices `43,44,45,47,48,49` is

```text
1, 15, 31, 1, 2, 5.
```

## Linked QPA closure

The compact certificate records, for each of the `55` survivors, its
homogeneous-orbit index, canonical tail-gauge coset, canonical tail bits,
and one opposite-algebra simple self-loop depth. The verifier checks that:

1. the `49` homogeneous orbits and their weights are complete;
2. the nine full-support tail screens have the stated `1,152`-coset
   partition;
3. the stabilizer intersections partition all `498` input residuals;
4. each canonical tail bit-vector is the stated quotient-basis coset;
5. the certificate keys are exactly the `55` wholly residual orbits; and
6. every reconstructed quotient is admissible, has dimension `19`, Loewy
   length `5`, QPA Cartan matrix `[[4,7],[3,5]]`, and repository Cartan
   transpose `[[4,3],[7,5]]`.

On QPA right modules over the opposite algebra, every survivor has

```text
S0 | Omega^d(S0),

d=2 in 17 cases,
d=3 in 38 cases.
```

The verifier reconstructs the relations from the homogeneous signature,
the deterministic tail-slot order, and the canonical tail bits; it does not
trust stored relation lists or syzygy traces. No generic module search is
used.

The engine is the `qpa` Python binding, distribution `qpa-rust 0.1.0`, over
`GF(2)`. Paths multiply left-to-right. The algebra and module calculations
use QPA; Python handles the exact finite enumeration and certificate linkage.

## Reproduction

From the repository root:

```text
p8_run_dir=.research-scratch/cartan-determinant-counterexample/p8-direct42-replay
mkdir -p "$p8_run_dir"

uv run python tools/research_preflight.py --profile qpa

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-4x2-p8-homogeneous-gf2.py \
  --mode pilot \
  --output "$p8_run_dir/homogeneous-pilot.json"

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-4x2-p8-homogeneous-gf2.py \
  --mode full \
  --pilot-input "$p8_run_dir/homogeneous-pilot.json" \
  --output "$p8_run_dir/homogeneous.json"

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-4x2-p8-tail-screen-gf2.py \
  --homogeneous "$p8_run_dir/homogeneous.json" \
  --indices 41,42,43,44,45,46,47,48,49 \
  --output "$p8_run_dir/tail-screen.json"

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-4x2-p8-stabilizer-gf2.py \
  --mode pilot \
  --homogeneous "$p8_run_dir/homogeneous.json" \
  --tail-screen "$p8_run_dir/tail-screen.json" \
  --output "$p8_run_dir/stabilizer-pilot.json"

uv run python \
  experiments/cartan-determinant-counterexample/\
rank-two-dimension19-direct-4x2-p8-stabilizer-gf2.py \
  --mode full \
  --homogeneous "$p8_run_dir/homogeneous.json" \
  --tail-screen "$p8_run_dir/tail-screen.json" \
  --pilot-input "$p8_run_dir/stabilizer-pilot.json" \
  --output "$p8_run_dir/stabilizer.json"

RAYON_NUM_THREADS=1 uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-two-dimension19-direct-4x2-p8-cycles-gf2.py \
  --homogeneous "$p8_run_dir/homogeneous.json" \
  --tail-screen "$p8_run_dir/tail-screen.json" \
  --stabilizer "$p8_run_dir/stabilizer.json" \
  --output "$p8_run_dir/linked-verification.json"
```

The discovery run took `69.96` seconds for the full homogeneous census,
`17.42` seconds for the full-support tail screen, `23.50` seconds for the
stabilizer quotient, and `18.80` seconds for the original broad QPA screen.
The hardened compact verifier took `61.40` seconds, including all linkage,
structure, and QPA replays. The preceding pilots projected `52.79` and
`22.85` seconds, both below the ten-minute campaign gate. No hashes are
required.

## Canonical implications

- Close direct-`(4,2)` P8 over `GF(2)`.
- Record the characteristic-free proper-left-support syzygy split.
- Set the binary dimension-19 frontier to `16` profiles.
- Keep the arbitrary-field dimension-19 frontier at `28` profiles.
- Continue the modified strategy with the next economical genuinely
  uncomputed profile.
