# Completed construction pilot: relative-kernel-repairs-gf5

Date: 2026-10-24T11:52:07+09:00
Agent: /root (record preparation); mathematical construction by /root/geometric_orientation

All outputs are local under `data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/`. Create that directory before regeneration. The exact output manifest is below; timings and absolute diagnostic paths need not reproduce byte for byte. No independent mathematical audit was performed.

The scripts use qpa-rust 0.2.1. For the GF(5) scripts, pass each output path explicitly as shown below. For the GF(3) scripts, the output directory is set from the repository root. Run QPA preflight before regeneration.

# Partial relative kernels at the singular three-Kronecker host

Status: `proved/agent` for the elementary minimal-approximation lemma and
Schur calculation; `verified-computationally` over GF(5) for the module
construction, decompositions, and Hom matrices. No independent audit was
performed. This is a bounded counterexample-construction attempt, not a
general sign theorem.

The six partial relative-kernel quotients below all supply a genuinely new
map into a recurring kernel. Nevertheless, their joint Schur matrix is
`I - J`. Adjoining any nonempty subset of `m` of their new indecomposable
summands changes the host Cartan determinant from `-1` to `m - 1`.
Thus this entire six-element pool fails the negative determinant gate.

## 1. Source and conventions

Work with finite-dimensional right modules over `k = GF(5)`. Let `T` be the
trivial extension of the three-arrow Kronecker algebra, with vertices 1,2,
arrows `a_i:1→2`, `c_i:2→1`, for `0≤i≤2`, and relations

```
a_i c_j = c_i a_j = 0             (i ≠ j),
a_i c_i = a_0 c_0,
c_i a_i = c_0 a_0                (i = 1,2).
```

Products traverse the left path first, as in the QPA right-module API.
The existing generator-cogenerator is

```
N = P1 ⊕ P2 ⊕ I2 ⊕ X ⊕ Ω(I1) ⊕ Ω(X),
```

whose ordered dimension vectors are
`(2,3), (3,2), (3,1), (1,1), (1,3), (1,2)`.
Here `I1` is `(1,0)`, `I2` has its three `a_i` actions equal to the three
coordinate columns and all `c_i` actions zero, and `X` has `a_0=1` and
all other arrow actions zero.

The previous host and recurrent relative kernels are from

- `threads/cartan-determinant-counterexample/notes/2026-08-10-035056-three-kronecker-orientation-atom-remains-periodic.md`;
- `threads/cartan-determinant-counterexample/notes/2026-08-10-044102-the-first-nonstandard-kronecker-completion-hits-an-orientation-wall.md`;
- `results/cartan-determinant-counterexample/three-kronecker-relative-completion-gf5.md`.

The existing recurrence and the earlier closed completions were used as
input, without independently auditing their proofs. The present script
obtains the actual representatives `U` and `V` as the first stripped
relative kernels for host simples 4 and 6. Their dimension vectors are
`(3,8)` and `(8,3)`, respectively.

For Hom matrices, rows are source modules and columns are target modules.
Transposing to the opposite endomorphism-algebra convention does not
change the determinant. The host Hom matrix is

```
H = [2 3 3 1 1 1]
    [3 2 1 1 3 2]
    [3 1 1 0 3 3]
    [1 1 1 1 1 1]
    [1 3 3 3 1 0]
    [1 2 2 2 1 1],       det H = -1.
```

## 2. A nonfactoring-map construction

Let `p:E→U` be a right-minimal right `add(N)`-approximation that is
surjective. Let `0≠L⊂ker p`, let `π:E→Z=E/L` be the quotient, and let
`q:Z→U` be the induced map. Then `q` does not factor through `add(N)`.

Indeed, suppose `q=b a` with `a:Z→N'`, `b:N'→U`, and `N'∈add(N)`.
The approximation property gives `c:N'→E` with `b=p c`. Set `h=c a`.
Then `p h π=q π=p`. Right minimality implies that `h π` is an
automorphism of `E`. It follows that `π` is injective, contradicting
`L≠0`. This argument is field independent and does not require a split
embedding of `L` in `ker p`.

If `Z=Z_old⊕W` with `Z_old∈add(N)`, the restriction `q|W` also cannot
factor through `add(N)`: otherwise both restrictions, and hence `q`,
would do so.

## 3. All copies of V in the first relative kernel

QPA constructs a list-based right approximation of `U`, then takes its
right-minimal version. The source dimensions before and after
minimalization are `(34,28)` and `(19,14)`. The final map is checked
surjective and right minimal. Its kernel has dimension `(16,6)`, and
QPA supplies an isomorphism

```
ι : V ⊕ V  ≅  ker p.
```

For `λ∈{0,1,2,3,4}`, compose `v↦(v,λv)` with `ι` and the kernel
inclusion. For `λ=∞`, use `v↦(0,v)`. Let `Z_λ` be the cokernel.
Each quotient has dimension `(11,11)`, and its induced surjection to
`U` has kernel dimension `(8,3)`.

The exact QPA Hom computation gives `dim_k End_T(V)=1`, so
`End_T(V)=k`. Consequently every nonzero map `V→V²` is a scalar
column, is split injective, and has one of these six images. Thus the
six images exhaust all submodules of this fixed kernel isomorphic to
`V`; there are no additional nonscalar embeddings of this type over
GF(5).

For every `λ`, the QPA decomposition with inclusion maps is

```
Z_λ ≅ P2³ ⊕ W_λ,        dimvec W_λ=(2,5).
```

The six `W_λ` are pairwise nonisomorphic bricks. Every `W_λ` has a map
to `U` that does not factor through `add(N)`, by the lemma and the
displayed decomposition. The map is explicitly the stored inclusion
`W_λ→Z_λ` followed by the stored map `Z_λ→U`.

Basicization is performed by decomposing first and then comparing each
indecomposable with retained modules using QPA isomorphism maps. The
initial use of `MakeBasicListOfModules` was insufficient here: removing
one common old summand before decomposition left repeated copies of
`P2` in the list. Those preliminary matrices are superseded by the
seven-summand basic matrices in the final certificates.

## 4. The full cross-Hom Schur matrix

For every `λ`, put

```
b = Hom-dimension column from N to W_λ = (2,5,6,2,0,1)^tr,
c = Hom-dimension row from W_λ to N    = (2,5,5,5,2,0).
```

The complete cross-Hom computation is

```
dim Hom_T(W_λ,W_μ) = 1 if λ=μ, and 0 otherwise.
```

The exact integer inverse of `H` in `pool.json` gives `c H^(-1) b=1`.
Therefore, for any subset `Λ` of `m` of these modules, the Hom matrix is

```
H_Λ = [ H              b 1_m^tr ]
      [ 1_m c          I_m       ],
```

and its Schur complement is `I_m-J_m`, where every entry of `J_m`
equals 1. The vector `1_m` has eigenvalue `1-m`; the kernel of the
summation map has eigenvalue 1. This proves, over the rational numbers
where the integer Cartan determinant is computed,

```
det H_Λ = det H · det(I_m-J_m) = -(1-m) = m-1.
```

All 63 nonempty subsets were also evaluated directly from their integer
Hom matrices. The results, grouped by cardinality, are

| m | Number of subsets | det H_Λ |
|---|---:|---:|
| 1 | 6 | 0 |
| 2 | 15 | 1 |
| 3 | 20 | 2 |
| 4 | 15 | 3 |
| 5 | 6 | 4 |
| 6 | 1 | 5 |

None has Schur determinant `+1`, which would be necessary to retain
the host determinant `-1`. For `m=1` and `m≥3`, unimodularity already
rules out finite global dimension. The cases `m=2` have the CDC sign;
their global dimensions were not computed in this experiment.

## 5. Reproduction and certificate scope

The reproducible source is `partial-relative-kernel-lines-gf5.py`. For each
`λ∈{0,1,2,3,4,inf}`, run from the repository root, replacing `DIR` by
`data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5`:

```
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/partial-relative-kernel-lines-gf5.py --line λ --output DIR/line-λ.json
```

Then run

```
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/partial-relative-kernel-lines-gf5.py --pool --output DIR/pool.json
```

The engine is `qpa-rust 0.2.1`, with exact GF(5) coefficients, and the
QPA preflight passed. The worker imposes a 2 GiB address-space limit;
every final line worker completed in under one second. An initial
whole-generator minimal-approximation call hit its 45-second timeout.
It was replaced by the supported list-based approximation followed by
minimalization; that timeout is an operational failure, not mathematical
evidence.

Every `line-λ.json` records the host-derived `U,V`, the actual relative
cover, full kernel inclusion, the `V²`-to-kernel isomorphism, the chosen
partial kernel inclusion, quotient projection, quotient actions,
induced quotient map, decomposition inclusions, basic module actions,
and exact Hom matrix. Scalars are serialized as strings `n mod 5`.
`pool.json` records all twelve basic module actions, all cross-Hom
dimensions, the host inverse, the Schur correction, Schur matrix, and
all 63 subset determinants. QPA performs all algebra/module operations;
Python performs only exact integer/rational matrix arithmetic and
orchestration.

No larger endomorphism-algebra presentation or deep simple resolution
was constructed after the determinant gate failed. No computation here
asserts that the same family is exhaustive over larger fields, although
the nonfactoring lemma itself is field independent.

The next construction must change the removed submodule type, use a
different extension, or leave this partial-cover family. Passing the
nonfactoring-map gate alone does not ensure the required Schur sign.


# Socle quotients of the relative cover

Status: `verified-computationally` over GF(5) for the QPA module
certificates; `proved/agent` for the all-socle reduction and determinant
formulas below. No independent audit. The six-line package
`partial-relative-kernel-lines.md`, `partial-relative-kernel-lines-gf5.py`, and its
seven JSON outputs remain unchanged.

Use the host `T`, generator `N`, recurring kernel `U`, and right-minimal
surjection `p:E→U` from that package. Its kernel is `K≅V²`. All
modules are right modules, with Hom source rows and target columns.

## 1. Every nonzero socle removal has the same new basic summand

The separate structure certificate `socle-structure.json` supplies an
actual QPA isomorphism

```
E ≅ ΩX ⊕ P2^6,
```

and verifies

```
soc(K) ≅ S2^6,
soc(ΩX) ≅ S1,
soc(P2) ≅ S2.
```

Under any displayed decomposition of `E`, the submodule `soc(K)` must
equal `soc(P2^6)`: both are the full `S2`-isotypic part of `soc(E)`.
For any `r`-dimensional submodule `0≠L⊂soc(K)`, the scalar matrix
subgroup `GL_6(k)⊂Aut_T(P2^6)` carries `L` onto the socles of `r`
coordinate projective summands. It follows that

```
E/L ≅ ΩX ⊕ P2^(6-r) ⊕ Y^r,
Y = P2/soc(P2).
```

Here `Y` has dimension vector `(3,1)`, every `a_i` action zero, and its
three `c_i` actions equal to the three coordinate rows. It is a brick
and does not occur in `N`.

Consequently every nonzero socle removal has basic additive closure
`add(N⊕Y)`. This includes all socle subspaces over GF(5), without
enumerating them. The minimal-approximation lemma in the six-line note
also shows that some map `Y→U` does not factor through `add(N)`.

The six initial exact constructions, retained separately, were:

| Removal in K=V² | r | Quotient decomposition |
|---|---:|---|
| First coordinate simple in copy 1 | 1 | ΩX ⊕ P2^5 ⊕ Y |
| First coordinate simple in copy 2 | 1 | ΩX ⊕ P2^5 ⊕ Y |
| Diagonal of these simple inclusions | 1 | ΩX ⊕ P2^5 ⊕ Y |
| First two coordinate simples in copy 1 | 2 | ΩX ⊕ P2^4 ⊕ Y² |
| Whole socle of copy 1 | 3 | ΩX ⊕ P2³ ⊕ Y³ |
| Whole socle of V² | 6 | ΩX ⊕ Y^6 |

Every one has seven basic summands and basic endomorphism-algebra
dimension 88. Its Hom-Cartan determinant is 17, so none has finite
global dimension.

## 2. Joint additions with the six line modules

The six new modules `W_λ` from the preceding package satisfy
`Hom(W_λ,W_μ)=k` for `λ=μ` and zero otherwise. QPA gives

```
Hom(N,Y) dimension column = (3,1,9,3,0,0)^tr,
Hom(Y,N) dimension row    = (3,1,1,1,3,2),
dim End(Y)=1,
Hom(W_λ,Y)=0,
dim Hom(Y,W_λ)=5.
```

Using the stored inverse of the host matrix `H`, the Schur matrix for
`Y` and any `m` distinct modules `W_λ` is

```
S_m = [ I_m-J_m    -3·1_m ]
      [ -3·1_m^tr  -17    ].
```

For `m≥1`, its action on the `m-1` dimensional summation-zero subspace
is the identity. On the remaining two-dimensional subspace its matrix
is

```
[ 1-m  -3  ]
[ -3m  -17 ],
```

whose determinant is `8m-17`. Since `det H=-1`, the full Cartan
determinant is

```
det C_End(N⊕Y⊕⊕W_λ) = 17-8m,       0≤m≤6.
```

The case `m=0` follows directly from the scalar Schur complement
`-17`. These determinants are `17,9,1,-7,-15,-23,-31`; none is `-1`.
Without `Y`, the previous determinant is `m-1`.

The combined pool contains exactly seven new isomorphism types. Its
127 nonempty subsets were checked directly in `socle-pool.json`.
Those containing `Y` and two `W` modules have determinant `+1`; no
global-dimension computation was made for them. All remaining subsets
containing `Y` fail unimodularity. This closes the entire socle-removal
construction, including its mixtures with the six line additions, over
GF(5).

## 3. Reproducibility and limits

The separate source is `socle-relative-kernel-quotients-gf5.py`. Set `DIR` to `data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5`. Run each of

```
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/socle-relative-kernel-quotients-gf5.py --removal simple-first --output DIR/socle-simple-first.json
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/socle-relative-kernel-quotients-gf5.py --removal simple-second --output DIR/socle-simple-second.json
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/socle-relative-kernel-quotients-gf5.py --removal simple-diagonal --output DIR/socle-simple-diagonal.json
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/socle-relative-kernel-quotients-gf5.py --removal two-simples-first --output DIR/socle-two-simples-first.json
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/socle-relative-kernel-quotients-gf5.py --removal socle-first --output DIR/socle-socle-first.json
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/socle-relative-kernel-quotients-gf5.py --removal socle-both --output DIR/socle-socle-both.json
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/socle-relative-kernel-quotients-gf5.py --structure --output DIR/socle-structure.json
timeout --signal=TERM --kill-after=3s 45s uv run python experiments/cartan-determinant-counterexample/socle-relative-kernel-quotients-gf5.py --pool --output DIR/socle-pool.json
```

The final pool command reads the six unchanged `line-*.json` files as
well as the six socle files. The script imposes a 2 GiB address-space
limit. All workers completed; the slowest selected removal took about
2.4 seconds. Engine and field are `qpa-rust 0.2.1` and GF(5). All module
operations, isomorphisms, Hom spaces, kernels, and cokernels use QPA;
the Schur arithmetic and subset determinants use exact Python integers
and rational numbers.

This is a construction-specific obstruction. It does not assert that
every removal of another submodule type has the same outcome. The
current owner strategy now moves to long composable theoretical
constructions, so no further small-host submodule screening is planned.


## Local output manifest

```json
[
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/line-0.json",
    "bytes": 121287,
    "sha256": "d4bec31eb92be73334b88624f3dc26e19cfbaf1ce111a308cafe094a82857ac4"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/line-1.json",
    "bytes": 121286,
    "sha256": "f2585a5d1ced632a62d0ded35b332f25a8844e455f04c3edf5a507fed151a797"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/line-2.json",
    "bytes": 121287,
    "sha256": "b27e8b2c68ca3c36dc20f587ba5eea1f112fa53d1f0bcb5fce4c3abb692491e1"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/line-3.json",
    "bytes": 121287,
    "sha256": "6563af15cb298ae6e05994f42eda83b401bdd6a36a36ee9a26d528708aa139ea"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/line-4.json",
    "bytes": 121287,
    "sha256": "66123d4fcf872b900b49a5482212fa6f9aeee6435e6c155ce687bb1493dcbc11"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/line-inf.json",
    "bytes": 121289,
    "sha256": "89d92837eb2c7261ab711fa90b9dba8f9c9799d886c718e6dcfa423841dedce2"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/pool.json",
    "bytes": 27853,
    "sha256": "cbdf8184f508d9dd308df4a61fe10a10dcfbdd313087fced3b3f578d283c813d"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/socle-pool.json",
    "bytes": 36947,
    "sha256": "036dab97d024aea9e458210f19597de51383d260d542268f365de0674cbd2bc1"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/socle-simple-diagonal.json",
    "bytes": 145506,
    "sha256": "1dbc404059f50e31adc5266b87009d6fd22c748eb2b20ea131542a0192cd54ad"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/socle-simple-first.json",
    "bytes": 145502,
    "sha256": "82f03e09826e23428b663ef54ba60fd9d1db26ad53e5f1d749f8e81ed3c152f3"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/socle-simple-second.json",
    "bytes": 145502,
    "sha256": "6703eae1587e6436b9f20f89d6ac6983435c6e8645a2607e908dcc7e272a9907"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/socle-socle-both.json",
    "bytes": 130865,
    "sha256": "7b1b855b9add94ae645ee3a240dd86954684ea4f0947166cb0b9857445c27a47"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/socle-socle-first.json",
    "bytes": 139510,
    "sha256": "0ec206ed547f0f90626bb4ba2b996179bce24daaee4ee7d5c5223230f83f11bf"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/socle-structure.json",
    "bytes": 111189,
    "sha256": "9eea653b90739130fefc90f8c0a2c0691bf2697f70956e79cbd8bd6aefb864e5"
  },
  {
    "file": "data/cartan-determinant-counterexample/2026-10-24-relative-kernel-repairs-gf5/socle-two-simples-first.json",
    "bytes": 142489,
    "sha256": "ab4cc6247186fe36f5d3d69e17e154ac2bd3190a80d27caed15ef4caa90922ae"
  }
]
```
