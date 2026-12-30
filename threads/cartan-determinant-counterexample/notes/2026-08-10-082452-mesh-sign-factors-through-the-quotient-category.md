# Mesh sign factors through the quotient category

Date: 2026-08-10T08:24:52+09:00
Agent: codex

## Outcome

The representation-finite selfinjective compiler has an exact categorical
factorization which separates its two possible sources of a negative Cartan
sign.  Let

```text
N=A direct_sum T,
X=direct_sum_(j in J) X_j,
B=End_A(N)^op,
E=End_(mod A/[add N])(X)^op.
```

Here `J` is the set of stable indecomposables omitted from `T`.  Let `F` be
the nonnegative relative-kernel transition matrix of Claim 81, let `M[J,J]`
be the corresponding principal stable-mesh minor, put
`Delta_i=End_A(X_i)/rad End_A(X_i)`, and let

```text
L_ij=dim_k Hom_(mod A/[add N])(X_i,X_j),
D_ij=L_ij/dim_k Delta_i.
```

Then, up to the harmless Cartan transpose convention, `D=C(E)`, and

```text
I+F = M[J,J] D.                         (1)
```

Consequently

```text
det(I+F)=det C(B) det C(E).             (2)
```

This is proved/agent.  If `B` has finite global dimension, Claim 81 makes
`F` nilpotent, so `(2)` becomes

```text
det C(B) det C(E)=1.
```

Thus a counterexample produced by this compiler is *equivalently* an
acyclic relative transition together with an orientation-reversing quotient
category `E`, meaning `det C(E)=-1`.  The quotient `E` need not have finite
global dimension.  If a construction proves finite global dimension for
`E` as one of its hypotheses, it has merely moved the Cartan counterexample
to `E`; this is the precise circularity in the standard Han--Chen folding
route.

Correction (2026-08-18): the displayed `D` is the integral Cartan matrix
obtained by residue-normalizing raw quotient-Hom dimensions, not necessarily
the raw dimension matrix itself.  With that correction the factorization is
unchanged; see
[`2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md`](2026-08-18-114218-arbitrary-field-normalization-and-valued-rank-three-closure.md).

The first unrestricted-rank application was also completed.  In Asashiba's
nonstandard `GF(2)` algebra of type `(D6,1/3,1)`, negative principal mesh
minors first occur for omitted sets of size six.  There are exactly 18 such
sets, in five `C3 x C2` orbits.  Every orbit representative has

```text
det M[J,J]=-1,
det D=+1,
det(I+F)=-1,
F nonnilpotent.
```

Exact QPA decomposition exhibits a directed cycle in each support graph.
Hence all 18 new rank-14 endomorphism algebras have infinite global
dimension.  This is verified-computationally over `GF(2)`; it is not a
counterexample.

## Proof of the factorization

Order a complete list `G_1,...,G_s` of indecomposable `A`-modules with the
summands selected by `N` first and the omitted modules `X_1,...,X_r` last.
Put

```text
H_ab=dim_k Hom_A(G_a,G_b),
W=diag(dim_k(End_A(G_a)/rad End_A(G_a))),
C_G=W^(-1)H.
```

For each omitted `X_j`, take a minimal right `add(N)` approximation.  It is
surjective because `A` belongs to `add(N)`, so there is a short exact
sequence

```text
0 -> K_j -> N_j -> X_j -> 0,
N_j in add(N),
K_j=Omega_N(X_j).
```

Let `r_j` be the split-Grothendieck coefficient column

```text
r_j=[K_j]-[N_j]+[X_j],
```

and assemble these columns into `R`.  Applying `Hom_A(G_a,-)` to the short
exact sequence shows that `(H r_j)_a` is the dimension of the cokernel of

```text
Hom_A(G_a,N_j) -> Hom_A(G_a,X_j).
```

This cokernel is zero when `G_a` belongs to `add(N)`, by the approximation
property.  For `G_a=X_i`, its image consists exactly of the maps
`X_i -> X_j` factoring through `add(N)`.  Therefore, for the raw
quotient-Hom matrix `L`,

```text
H R = (0;L).
```

The omitted-row block of `R` is `I+F`: the middle terms `N_j` have no omitted
summands, the terminal terms contribute `I`, and the kernels contribute
`F`.  On the other hand the omitted principal block of `C_G^(-1)` is the
stable mesh block `M[J,J]`.  Multiplying first by `W^(-1)` and then by
`C_G^(-1)`, and restricting to the omitted rows, proves `(1)` because
`D=W_J^(-1)L`.

The identity also gives a useful non-computational obstruction.  If
`det M[J,J]<0` but `det D>0`, then `det(I+F)<0`.  A nonnegative matrix with
acyclic support is nilpotent and would instead have `det(I+F)=1`.  Hence the
relative support must contain a directed cycle.

## Theoretical construction target

The analogue of the Han counterexample pattern is now exact, but its
pathology is different.  A phantom or Hochschild-acyclic triangulated
category is numerically invisible and does not itself reverse Cartan
orientation.  Standard one-periodic folding exposes an ordinary quotient
algebra and Chen's certification assumes that quotient has finite global
dimension; a negative quotient would already be a smaller Cartan
counterexample (Claim 71).

The noncircular target is instead:

1. begin with a singular finite-dimensional algebra or finite category `E`
   with `det C(E)=-1`;
2. realize `E` as the ideal quotient
   `End_(mod A/[add N])(X)^op` inside a finite exact or stable category;
3. arrange the complementary relative approximation graph `F` to be
   acyclic, without requiring `E` itself to be smooth.

Then `B=End_A(N)^op` has finite global dimension and `(2)` forces
`det C(B)=-1`.  In idempotent language this asks for a smooth corner of an
Auslander-type algebra whose complementary quotient is singular and
orientation-reversing.  This is more promising than running the rank-two
presentation hunt indefinitely: it identifies the exact categorical
pathology that must be realized and explains why ordinary exceptional,
phantom, and Chen-folding inputs repair or merely relocate the sign.

## Nonstandard D6 computation

The stable mesh is indexed by `6p+i` on `Z D6/<tau^3>`.  The negative
six-object principal minors form the following five symmetry orbits:

```text
[0,1,2,7,12,14]   orbit 3,
[1,2,3,7,9,14]    orbit 3,
[2,3,4,5,9,15]    orbit 3,
[2,3,4,9,14,16]   orbit 6,
[3,4,5,9,16,17]   orbit 3.
```

For each representative the verifier constructs all minimal right
approximations of the six omitted modules, decomposes their kernels in the
complete 20-module catalog, computes `F` and `D`, and checks `(1)` entry by
entry.  All five quotient matrices have determinant `+1`; all five
transition matrices have determinant `det(I+F)=-1` and a directed support
cycle.

The durable command is

```text
uv run python tools/research_preflight.py --profile qpa
uv run python \
  experiments/cartan-determinant-counterexample/rfs-d6-nonstandard-relative-minor-screen/verify.py \
  --output data/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.json
```

The computation uses the QPA Python binding to the qpa-rust engine, right
modules, and `GF(2)`.  The local machine-readable output is
`data/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.json`;
the tracked manifest is
`results/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.md`.

## Canonical implications

- Claim 81's two-condition search can be sharpened: under acyclicity, a
  negative mesh minor is exactly a negative Cartan determinant in the
  complementary ideal quotient.
- Han--Chen folding with a finite-global-dimension quotient is a transport
  theorem, not a first-counterexample compiler for the Cartan sign.
- The smallest nonstandard RFS host is now excluded in a new unrestricted
  regime: all 18 negative omitted six-sets, giving rank-14 endomorphism
  algebras, force relative cycles.
- The live theory-first target is a singular orientation-reversing quotient
  with a smooth complementary corner, not a rank-two-only search.
