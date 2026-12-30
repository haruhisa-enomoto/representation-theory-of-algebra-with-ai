# Arbitrary-field closure of the dimension-20 P1 profile

Date: 2026-07-25T09:19:49+09:00
Agent: codex, with characteristic-free reduction by `d20_p1_uniform`
Status: proved/agent; verified-computationally for the integral symbolic
normal-form certificate and 47 QPA sanity samples

## Result

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with two simple modules and Claim-129 profile

```text
direct (2,2) P1
radical layers=(2,2);(1,2);(1,1);(1,1);(1,1);(1,1);(1,1);(0,1)
C(A)=[[4,5],[5,6]].
```

Then `gldim(A)=infinity`.

Use arrows

```text
a,b:0->1,       c,d:1->0
```

and left-to-right path multiplication. Put `X=<a,b>` and `Y=<c,d>`.

## Four homogeneous types

Let

```text
L=H_2^0 <= X tensor Y,       dim L=1,
U=H_2^1 <= Y tensor X,       dim U=2
```

be the degree-two quotient-dual spaces. The nonzero line `H_4^0` lies in
`L tensor L`. If a generator of `L` has tensor rank `r`, the middle
two-letter support of its tensor square has dimension `r^2` and lies in
`U`. Hence `r^2<=2`, so `r=1`. Normalize

```text
L=<ac>.
```

The degree-four line is `<acac>`. Its two degree-three contractions force

```text
H_3^0=<aca>,       H_3^1=<cac>,       ca in U.
```

Modulo `ca`, write a second generator of `U` as

```text
beta cb + gamma da + delta db.
```

The stabilizer of the lines `ka<=X` and `kc<=Y` has exactly four orbits:

```text
T1: U=<ca,cb>,       with cubic relation acb;
T2: U=<ca,da>,       with cubic relation dac;
T3: U=<ca,cb+da>,    with no cubic relation;
T4: U=<ca,db>,       with no cubic relation.
```

For `delta!=0`, triangular changes remove `beta,gamma`. For `delta=0`,
the two coordinate points give T1 and T2, while two nonzero coefficients
scale to T3. This classification is valid in every characteristic.

T3 is empty for every field. In the critical word `ada`, reducing `da`
first leaves the normal word `acb` with coefficient one, whereas reducing
`ad` first has no term of length three. No higher tail can cancel this unit
remainder.

## Integral PBW normal forms

Write `A_0=ac` and `C_0=ca`. The complete PBW-flat T1 family has seven
parameters:

```text
ad=x A_0^2+y A_0^3,          bc=z A_0^2+w A_0^3,
bd=xz A_0^3,
da=x C_0^2+y C_0^3+u C_0^4, db=xz C_0^3+v C_0^4,
acb=z acaca+t acacaca,       A_0^4=0.
```

The unitriangular changes

```text
b'=b-z aca-w acaca,
d'=d-x cac-y cacac-u cacacac
```

reduce this to

```text
ad=bc=bd=da=0,
db=nu C_0^4,       acb=tau acacaca,       A_0^4=0,       (N1)

nu=v-xt-yz,        tau=t-w.
```

The complete T2 family is the opposite-shaped seven-parameter family. The
changes

```text
b'=b-z aca-w acaca-u acacaca,
d'=d-x cac-y cacac
```

reduce it to

```text
ad=bc=bd=cb=0,
db=nu C_0^4,       dac=tau cacacac,       A_0^4=0,       (N2)

nu=v-zt-xw,        tau=t-y.
```

The complete T4 family has six parameters. Degree-three, degree-five, and
degree-seven unitriangular arrow changes remove every tail, leaving

```text
ad=bc=bd=da=cb=A_0^4=0.                              (N4)
```

The integral critical-pair verifier proves that these parameterizations are
exhaustive. The three normal leading-word systems have exactly 20 normal
paths and Loewy length nine.

## Uniform second-syzygy split

In every normal form, the exact source-zero quadratic relation space is

```text
R_0=<ad,bc,bd>.
```

Thus

```text
b tensor Y <= R_0,       X tensor d <= R_0.             (1)
```

Let `L_X(R_0)` be the set of `x in X` with `x tensor Y<=R_0`, and let
`R_Y(R_0)` be the set of `y in Y` with `X tensor y<=R_0`.

- In N1, `da` is an exact relation for every `nu,tau`, and
  `da in R_1 intersect (R_Y(R_0) tensor X)` because `d in R_Y(R_0)`.
- In N2, `cb` is exact and
  `cb in R_1 intersect (Y tensor L_X(R_0))` because `b in L_X(R_0)`.
- In N4, both exact witnesses are present.

Each nonzero intersection gives a relation vector in a second syzygy that
is killed by the radical but remains nonzero in the top. Consequently the
corresponding simple splits from its own second syzygy. Iterating the split
shows that this simple has infinite projective dimension. This proves the
result over every field.

## Certificates and reproduction

The integral proof certificate and its verifier are

- `symbolic certificate`;
- [`normal-form verifier`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p1-arbitrary-field/verify_normal_forms.py).

The certificate records all critical equations, the unit obstruction in T3,
the normal parameters, and the dimension/Loewy checks over
`Z[x,y,z,w,u,v,t]`.

As an independent engine check, Python QPA 0.1.0 constructs 47 normal-family
samples over `QQ`, `GF(2)`, and `GF(3)`. Every sample has dimension 20,
Loewy length nine, Cartan matrix `[[4,5],[5,6]]`, and the predicted
same-simple direct summand in the second syzygy:

- `QPA samples`;
- [`QPA generator`](../../experiments/cartan-determinant-counterexample/rank-two-dimension20-p1-arbitrary-field/qpa_samples.py).

Run:

```text
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension20-p1-arbitrary-field/verify_normal_forms.py \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension20-p1-arbitrary-field-symbolic.json

uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension20-p1-arbitrary-field/qpa_samples.py \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension20-p1-arbitrary-field-qpa-samples.json
```

The all-field conclusion rests on the integral identities and exact
top-socle split, not on the finite QPA sample.

## Canonical consequence

Claim 129's arbitrary-field dimension-20 `gldim<=5` frontier now has only
two profiles:

```text
direct (2,2): P22
direct (3,2): P20.
```
