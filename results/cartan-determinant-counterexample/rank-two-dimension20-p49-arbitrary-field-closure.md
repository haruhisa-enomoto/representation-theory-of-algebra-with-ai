# Arbitrary-field closure of the dimension-20 P49 profile

Date: 2026-07-25T08:33:22+09:00
Agent: codex, with characteristic-free reduction by `d20_p49_uniform` and
independent integral cycle audit by `p49_cycle_cert`
Status: proved/agent; verified-computationally for the exact QPA matrix
generation and universal symbolic certificate

## Result

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with two simple modules and Claim-129 profile

```text
direct (2,2) P49
radical layers=(2,2);(3,2);(3,3);(0,3)
C(A)=[[4,5],[5,6]].
```

Then `gldim(A)=infinity`.

Use arrows

```text
a,b:0->1,       c,d:1->0
```

and left-to-right path multiplication. Since the next radical layer is zero,
`J^5=0`.

## Five quadratic types over every field

Put `X=<a,b>` and `Y=<c,d>`. Let

```text
L <= X tensor Y,   dim L=1,
R <= Y tensor X,   dim R=2
```

be the homogeneous quadratic relation spaces. The two cubic quotient
dimensions can both be at least three only if

```text
(L tensor X) intersect (X tensor R) != 0,
(R tensor Y) intersect (Y tensor L) != 0.                (1)
```

If a generator of `L` had tensor rank two, normalize it to `ac+bd`.
The first intersection would force `R=Y tensor kx` for a line `kx<=X`;
the second would then require the rank-two tensor `ac+bd` to have its
`X`-factor in `kx`, a contradiction. Thus `L` has rank one and may be
normalized to `<ac>`.

Now (1) says that `R` meets both `c tensor X` and `Y tensor a`. The
stabilizer of the lines `ka` and `kc` gives exactly five possibilities:

```text
T1: <ca,cb>          T2: <ca,da>          T3: <ca,db>
T4: <ca,cb-da>       T5: <cb,da>.                          (2)
```

Indeed, a two-dimensional intersection gives T1 or T2. If both
intersections are lines distinct from `<ca>`, triangular changes give T5.
If both equal `<ca>`, write the other generator modulo `ca` as
`beta cb+gamma da+delta db`. For `delta!=0`, triangular changes remove the
`cb,da` terms and give T3. For `delta=0`, the two remaining coefficients
are nonzero and scalings give T4. This argument includes characteristic two.

The universal cubic quotient dimensions are `(4,3)` for T1, `(3,4)` for
T2, and `(3,3)` for T3--T5. Thus T1 and T2 acquire one arbitrary nonzero
cubic relation, while the other three cubic layers are forced.

## Graded and guarded types

For T1 the cubic relation lies in `X d X`, and every possible filtered
quadratic tail lies in

```text
(d X d X)/(d f).
```

The arrow weights

```text
(w_a,w_b,w_c,w_d)=(1,1,3,1)
```

make the cubic relation homogeneous of weight three and both its quadratic
leaders and all quartic tails homogeneous of weight four. Hence every T1
algebra has a positive grading whose positive part is its radical.

T2 is the opposite calculation: its cubic relation lies in `Y b Y`, its
tails lie in `(Y b Y b)/(f b)`, and weights `(3,1,1,1)` work uniformly.
Wilson's graded Cartan theorem therefore excludes finite global dimension
for T1 and T2.

For T3, unit-pivot cubic arrow lifts reduce every filtered presentation to

```text
ac=ca=0,
db+t cbda=0,
adad=bcbc=bcbd=bdad=0.                                  (3)
```

When `t=0`, this is path-length graded. When `t!=0`, its only nonmonomial
arrow-count equality is `db~cbda`. The recursive weights

```text
(0,1,0,1),       then (1,0,1,0)
```

give a two-step Saorin guard, so Claim 26 excludes finite global dimension.

## Two universal recurrent families

The same unit-pivot arrow-lift calculation reduces T4 and T5 to

```text
T4:
  ac,
  ca+x dbdb,
  cb-da+y dbdb,
  adbc, adbd, bcbd, bdbc, bdbd;

T5:
  ac,
  cb+x dbca,
  da+y cadb,
  adbc, adbd, bcad, bdbc, bdbd.                          (4)
```

Here `x,y` are arbitrary elements of the base field. The pivots are units,
so this reduction is characteristic-free. For reference, the source-one
quartic quotient bases before gauge are respectively

```text
T4: cbdb, dbcb, dbdb;
T5: cadb, dbca, dbdb.
```

The following recurrence works for every `x,y`; no parameter normalization
or root extraction is needed.

For T4, let `M_0=M_1=k^2` and let

```text
a=[[0,0],[1,0]],       b=I_2,       c=d=0.               (5)
```

All relations in (4) annihilate `M`. Its projective cover is
`P_0^2 -> M`, where `P_0=e_0A` has path bases

```text
(P_0)_0: e0,ad,bc,bd;
(P_0)_1: a,b,adb,bcb,bdb.
```

Writing subscripts for the two copies, the kernel has bases

```text
K_0: ad_1,bc_1,bd_1,ad_2,bc_2,bd_2;
K_1: a_1,adb_1,bcb_1,bdb_1,a_2-b_1,adb_2,bcb_2,bdb_2.
```

The submodule with bases

```text
W_0=<bc_2,bd_2>,       W_1=<bcb_2,bdb_2>
```

has exactly the actions (5). The spans of the other displayed basis
vectors form a stable complement, so

```text
M is a direct summand of Omega(M).                       (6)
```

For T5, take the one-dimensional representation at each vertex with
`b=1` and `a=c=d=0`. Its cover is `P_0->M`, with kernel bases

```text
K_0: ad,bc,bd;       K_1: a,adb,bca,bdb.
```

The paths `bd,bdb` span a copy of `M`, and the complementary spans
`<ad,bc>` and `<a,adb,bca>` are stable. Thus (6) also holds for T5.

In both cases `M` is nonprojective: its dimension vector, `(2,2)` or
`(1,1)`, is not a nonnegative integral combination of the projective
dimension vectors `(4,5)` and `(5,6)`. If `M` had finite positive
projective dimension, (6) would give

```text
pd(M) <= pd(Omega(M)) = pd(M)-1,
```

a contradiction. Hence T4 and T5 have infinite global dimension.

## Universal certificate

The integral certificate records the two modules, projectives, covers,
kernels, and split maps:

- `cycle certificate`;
- [`symbolic verifier`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p49-arbitrary-field/universal_cycle_certificate.py); and
- [`Python-QPA generator`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p49-arbitrary-field/python_qpa_cycles.py).

The verifier checks the defining relations over `Z[x,y]`, projectivity from
unit-determinant path-generator orbits, the exact sequence from unit minors,
and the split identity. These identities, not the finite generation samples,
are the all-field proof. The QPA generator independently constructs 36
rational parameter samples in each family and obtains the same integral
matrices in all 72 cases.

Run the stored universal proof gate:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension20-p49-arbitrary-field/\
universal_cycle_certificate.py \
  --verify data/cartan-determinant-counterexample/\
rank-two-dimension20-p49-arbitrary-field-cycle-certificate.json
```

The certificate records Python 3.12.11, SymPy 1.14.0, `qpa-rust 0.1.0`,
right modules, and left-to-right paths. The canonical verifier, Ruff, Python
compilation, and a fresh 72-case QPA generation pass.

## Canonical consequence

Claim 129's arbitrary-field dimension-20 `gldim<=5` frontier now has only
three profiles:

```text
direct (2,2): P1, P22
direct (3,2): P20.
```
