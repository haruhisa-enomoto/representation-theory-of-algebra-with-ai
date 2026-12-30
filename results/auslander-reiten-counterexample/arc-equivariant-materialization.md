# Exact ARC connecting bimodule and compatible quotient

Date: 2026-10-10T21:46:37+09:00
Agent: OpenAI coding agent
Status: verified-computationally over Q for the finite matrices and ranks below; the identification with the recorded construction uses the constructing-agent argument below

## Scope and conventions

The connecting bimodule of the recorded rational ARC construction is now
materialized, including its normalized branches, factor interchange, basic
corner, and compatible quotient. In particular the final connecting module
has dimension **7328**, so the associated triangular algebra has dimension
**7708**. This package stops at action matrices; extraction of the expanded
bound-quiver relations is a separate step, now completed in
[the expanded presentation and verification](arc-explicit-presentation.md).

The construction is the [relative-complex construction](../../threads/auslander-reiten-counterexample/notes/2026-10-09-160349-arc-below-ten-thousand.md)
followed by the [compatible quotient](../../threads/auslander-reiten-counterexample/notes/2026-10-09-222659-arc-7708-compatible-quotients.md).
No minimization, Tachikawa materialization, or independent all-degree proof
audit was undertaken. The all-degree ARC theorem and the 110-dimensional
witness retain their previous proved/agent status.

All arithmetic is exact over Q. Paths multiply in traversal order. Bimodules
are represented by QPA right modules over the opposite-left/right enveloping
algebra, using their finite homogeneous support. The support quivers are
computational devices, not the final eight-vertex quiver.

Write E for the 200-dimensional tensor-first core, X for its left ff-simple,
and V for the 10496-dimensional relative kernel. The internal bidegrees are
`deg x1=(2,0)`, `deg u1=deg t1=(1,0)`, with the analogous second-factor
degrees. The dual generator w has bidegree (1,1) and dual-ideal degree one.
For the branch calculation the two separate dual degrees on V are added.
Put delta=(5,5,1) in these three grading coordinates.

## 1. An equivariant minimal representative of V

`materialize_arc_equivariant_kernel.py` is a variant of the
[graded kernel construction](arc-graded-materialization.md). It retains
factor interchange throughout the last two essential embeddings.
The interchange on the tensor-resolution summand of bidegree (i,j)
includes the Koszul sign (-1)^(ij).

The one-dimensional defect of the fourth natural embedding has interchange
character +1. Averaging its additional map to K0 therefore still detects
that defect. For the fifth embedding, two extra projectives and their maps
are chosen first; the other two maps are transported by interchange. QPA
checks injectivity and equality of socles as before. Native cokernel maps
then give the semilinear involution on V.

The program checks its arrow-intertwining identities and its square being
the identity. On the fixed corners indexed by ee,ff its traces are

```text
[[-48,-40],
 [-40,-32]].
```

These are actual matrix traces, not an extrapolation from a character
formula. The construction still gives the same graded minimal cosyzygy
object. Minimal essential-envelope choices change its coordinates, not
its graded isomorphism class. The specified involution is transported
from the original tensor complex, rather than selected just to match a
numerical trace.

## 2. The two homogeneous normalized branch classes

Let sigma_H fix the tensor seed and multiply the dual ideal by H, and let
U_H=E_(sigma_H), for H=2,4. A normalized quiver derivation phi satisfies

```text
phi(ab) = a phi(b) + phi(a) sigma_H^(-1)(b),
phi(e_i) = 0.
```

The standard quiver-relation presentation gives its cochain complex.
In degree delta its three vector-space dimensions are (232,612,626),
and the differential ranks are (229,382). Thus this homogeneous component
of bimodule Ext1(U_H,V) is one-dimensional, for both values of H.
QPA computes both differentials and checks that their composite is zero.
The chosen cocycles are averaged under interchange; their averaged classes
are checked to remain nonzero modulo coboundaries.

This assertion is deliberately homogeneous. The separate all-piece
calculation checks all 116 shifts having a nonzero first cochain space.
The **total ungraded Ext1 dimension is nine**, for each H. Its nonzero
components are

```text
(2,10,2):1   (5,5,1):1   (5,7,1):1   (6,6,2):2
(6,8,2):1    (7,5,1):1   (8,6,2):1   (10,2,2):1.
```

Consequently evaluation and normalization alone do not establish uniqueness
among arbitrary ungraded branch choices.

For the actual normalization, QPA forms T=V tensor_E X, a left E-module
with dimension vector (48,32,32,18), and computes Ext1_E(X,T)=Q.
The two chosen cocycles evaluate to coordinates **2** and **4** in its
native basis. Scaling them by **1/2** and **1/4** gives coordinate one in
both cases; these unit coordinates are explicitly checked.

Here is the identification with the branch recipe in the recorded proof.
All relative-complex comparisons respect the grading. Evaluation also
respects it, and its one-dimensional nonzero target is in degree delta.
One may therefore take the delta-component of each original transported
lift without changing its evaluation. The one-dimensional calculation
above identifies our normalized cocycle with that permitted homogeneous
transported class. This fixes previously unexpanded choices in the
construction; it does not assert that all nine-dimensional families of
ungraded lifts give isomorphic middle terms.

Writing the normalized cocycles again as phi_H, the materialized middle
term is V direct-sum E direct-sum E as a left module, with right action

```text
(v,x2,x4) a =
(v a - x2 phi_2(sigma_2(a)) - x4 phi_4(sigma_4(a)),
 x2 sigma_2(a), x4 sigma_4(a)).
```

The minus sign makes the induced left extension after tensoring with X
have the evaluation used above. The derivation identities ensure this
is a bimodule. In addition to replaying those identities, the program
checks all new matrix blocks of 1146 left relations, 1146 right relations,
and 1914 commuting squares. The old V blocks inherit their input
certificate. Its dimension is **10896**, and its corner matrix is

```text
[[1024,832,832,672],
 [ 832,672,672,528],
 [ 832,672,672,528],
 [ 672,528,528,400]].
```

The interchange is diagonal on the left splitting because the cocycles
are invariant. Its native semilinear map and involution identities are
checked. The fixed-corner trace matrix is

```text
[[-32,-32],
 [-32,-24]].
```

## 3. Actual basic-corner action matrices

Let A be the five-vertex basic algebra of E skew C2, with ordered vertices
`ee+,ee-,m,ff+,ff-`; let q=ff- and h=1-e_q. Its retained corner is R=hAh,
of dimension 190. Taking the corresponding basic bimodule corner of
F skew C2 gives a module of dimension **12320**, with corner matrix

```text
[[496,528, 832,320,352],
 [528,496, 832,352,320],
 [832,832,1344,528,528],
 [320,352, 528,188,212],
 [352,320, 528,212,188]].
```

For two fixed vertices of signs epsilon,eta, the required subspace of
F is the epsilon*eta eigenspace of interchange. QPA constructs it as the
image of `(1+epsilon*eta*swap)/2`, including its inclusion and projection.
The other corners use the two-element orbits. The program saves explicit
embeddings of all basis vectors in the two group components of F skew C2.
Every one of the 2872 graded arrow maps is checked by reconstructing its
action through these embeddings and the published A-arrow images.

The retained four-by-four corner has dimension **9308**, and its V-submodule
has dimension **8928**. The program records which basis vectors belong to
V and which to each of the two left-split regular summands. Their quotient
corner dimensions are twice the Cartan matrix of A, as required.

## 4. Compatible lifts in the actual V and the quotient

This step no longer uses an independently modeled coefficient row.
From the actual five-vertex basic V, native homogeneous cokernels form

```text
G = S_m^r tensor_A V,
H = (e_q A / e_q rad(A)^2) tensor_A V,
iota:G -> H.
```

The checked dimension vectors and top data are

```text
G:              (16,16,30,14,14)
H:              (44,36,62,26,20)
top G:          (0,0,1,2,2)
top H:          (1,0,3,2,1)
ker(top iota):  (0,0,0,0,1).
```

With the original fifteen-arrow names of A, set
`zeta_r=a14*a9*a4*a1*a2*a7` and `z_m=a12*zeta_r`.
A lift u of the displayed top kernel has `u*zeta_r != 0`.
Native rational preimages give vectors

```text
w_r in e_m V e_q,     w_l in e_q V e_m,
a14*w_r = w_l*a12,
z_m*w_r*zeta_r != 0.
```

Both vectors have total internal/dual degree (-1,0). Each of these two
homogeneous corner spaces is **one-dimensional**, and the left radical
at w_r is zero. In the saved basic coordinates both chosen vectors are
their respective first basis vector. Thus the compatible homogeneous
pair is fixed up to its common nonzero scalar; its generated subbimodule
does not depend on that scalar.

In F'=hFh, set `g1=w_r*a14`, `g2=a12*w_l`. Both have corner (m,m) and
degree (0,0). The program constructs native maps from the genuine external
projective `R e_m tensor e_m R`, of dimension 4096, sending its generator
to g1 or g2. Their images have dimension **1152** each. The combined
native image has dimension **1980**, so their intersection has dimension
**324**. This is the compatible subbimodule N in the recorded construction.
The native inclusion N->F' and its cokernel projection are saved.

The cokernel F_bar has dimension **7328**, with all **135426** nonzero
graded action coefficients expanded. Hence

```text
Lambda = [[R,0],[F_bar,R]],
dim Lambda = 190+7328+190 = 7708.
```

The identification uses the actual essential-envelope construction,
normalized transported branches, idempotent corner embeddings, and
compatible vectors—not dimension agreement alone. It invokes the recorded
quotient criterion for the all-degree properties, without independently
rechecking that proof.

## 5. Reproduction and local output manifest

Backend: Python QPA, `qpa-rust` 0.2.0; Python 3.12.11. The routine QPA
preflight passed. The definitive runs are over Q. A disposable GF(101)
equivariant-kernel pilot was field-specific; none of these rational
coefficients was reconstructed from a finite field. GAP was not used.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/materialize_arc_equivariant_kernel.py --degree 5 --equivariant --socle --save-actions --output data/auslander-reiten-counterexample/arc-equivariant-relative-kernel.json
for H in 2 4; do
  uv run python experiments/auslander-reiten-counterexample/compute_arc_branch_cocycles.py --H "$H" --output "data/auslander-reiten-counterexample/arc-branch-cocycle-h$H.json"
done
uv run python experiments/auslander-reiten-counterexample/normalize_arc_branches.py --output data/auslander-reiten-counterexample/arc-branch-normalization.json
uv run python experiments/auslander-reiten-counterexample/materialize_arc_connecting_bimodule.py --output data/auslander-reiten-counterexample/arc-equivariant-connecting-bimodule.json
uv run python experiments/auslander-reiten-counterexample/materialize_arc_basic_corner.py --output data/auslander-reiten-counterexample/arc-basic-connecting-bimodule.json
uv run python experiments/auslander-reiten-counterexample/materialize_arc_compatible_quotient.py --output data/auslander-reiten-counterexample/arc-connecting-quotient.json
uv run python experiments/auslander-reiten-counterexample/compute_arc_branch_cohomology.py --output data/auslander-reiten-counterexample/arc-branch-cohomology.json
```

The existing input regeneration records are the
[graded materialization](arc-graded-materialization.md),
[tensor-first core](tensor-first-core.md), and
[five-vertex core](arc-8536-quotient.md) manifests.
All new data files are local and ignored by Git. Filenames below are under
`data/auslander-reiten-counterexample/`; timestamps and resource metadata
can change their hashes on regeneration.

| File | Bytes | SHA-256 |
|---|---:|---|
| arc-equivariant-relative-kernel.json | 8206304 | `124737f59b628e6fc05817174d92263e2ce268aeb746b1a255aa635be455c5f3` |
| arc-branch-cocycle-h2.json | 12340 | `3b2f7041eceaf5c049f12287fb918964b5ffa5e673e1e1aa6535907054ed7e77` |
| arc-branch-cocycle-h4.json | 12307 | `8b277892bd189d02f9ab9928db619960a0e1983a2645096683a3ee300447c0fb` |
| arc-branch-normalization.json | 23900 | `10e61cb20103041159c4fb2de8240b9b3b7b46a060d4117d81383adb1a8619cf` |
| arc-equivariant-connecting-bimodule.json | 7701263 | `7e5b3b7afc5a634a96f27c0d3a7e011665f9ccd7a484cc7c997d970aec2926b3` |
| arc-basic-connecting-bimodule.json | 14642857 | `7a4700e5a931af562909b2c931b165ebfefa86abb9fde5606ae1987617c2fceb` |
| arc-connecting-quotient.json | 9296397 | `df844765060ce3f923e4c455d801c897eb78ff9399ae2c6477ced7bf699bccf3` |
| arc-branch-cohomology.json | 55049 | `0fcaf0bcf75f1d8f1cc4242e5b54664f23021ab55fd9c273b1c338523df89d88` |

The rational equivariant-kernel run took about 125 seconds and 3.2 GiB
peak resident memory. Branch cocycles took about 47 seconds each;
normalization, F assembly, and the basic corner took about 10, 19, and
6 seconds. The actual compatible-quotient run took about 42 seconds and
5.6 GiB peak resident memory. All-piece branch cohomology took about
7 seconds.

A generic whole-module subrepresentation closure was stopped at its
300-second guard. The successful quotient computation instead uses maps
from explicit external projectives and native QPA images. Similarly,
small homogeneous native cokernels compute the coefficient rows. These
are finite module presentations evaluated by QPA, not host-language
implementations of kernels or submodule closure.
