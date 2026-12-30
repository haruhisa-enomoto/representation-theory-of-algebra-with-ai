# The first infinite-global-dimension replicated boundary repairs orientation

Date: 2026-08-10T14:11:47+09:00

Agent: codex

## Status

The four-layer algebra and its CM-Auslander determinant are
verified-computationally over `GF(3)`.  Its identification as a
`5`-Gorenstein minimal Auslander--Gorenstein algebra is proved/literature.
The exhaustion of its ten nonprojective Gorenstein-projectives is
proved/agent from the triangular-matrix classification, with the explicit
Hom, `Ext^1`, periodicity, and determinant calculations independently
verified by QPA.  No Cartan counterexample is obtained.

## 1. Why this was a live candidate

Let

```text
A = k(u --y--> v, x:u->u)/(x^2).
```

Chan--Iyama--Marczinzik exhibit `A` as an infinite-global-dimension,
`1`-Iwanaga--Gorenstein algebra which is twisted `1/2`-Calabi--Yau.  Their
replicated-algebra theorem says that if an Iwanaga--Gorenstein algebra is
twisted `(p,l)`-Calabi--Yau, then its `(l-1)`-replicate is minimal
Auslander--Gorenstein of selfinjective dimension `l+p-1`.  Replacing
`(1,2)` by `(2,4)` therefore makes

```text
R = A^(3)
```

a minimal Auslander--Gorenstein algebra of selfinjective dimension `5`.
Unlike the radical-square-zero tails closed in Claim 87, this construction
starts from an algebra of infinite global dimension and is not derived from a
low-Gorenstein hereditary model.  It genuinely crossed Claim 75's
Gorenstein-dimension-three threshold.

Literature locators:

- Chan--Iyama--Marczinzik, *Fractionally Calabi--Yau algebras and cluster
  tilting*, arXiv:2604.19582v1, `Mainnew.tex` lines 437--537 for replicated
  algebras, lines 620--770 for the minimal Auslander--Gorenstein theorem,
  and lines 1386--1408 for the explicit algebra above.

## 2. Explicit four-layer presentation

For the `m`-replicate, use vertices `u_i,v_i`, loops `x_i` at `u_i`, arrows
`y_i:u_i->v_i`, and connectors `z_i:v_i->u_(i+1)`.  In QPA's left-to-right
path convention the relations are

```text
x_i^2 = 0,
z_i y_(i+1) = 0,
y_i z_i x_(i+1) = x_i y_i z_i,
z_i x_(i+1) y_(i+1) z_(i+1) = 0.
```

The last relation occurs when two successive connectors exist.  QPA obtains
for `m=3`

```text
dim R = 35,

C(R) =
[[2,2,2,0,0,0,0,0],
 [0,1,2,1,0,0,0,0],
 [0,0,2,2,2,0,0,0],
 [0,0,0,1,2,1,0,0],
 [0,0,0,0,2,2,2,0],
 [0,0,0,0,0,1,2,1],
 [0,0,0,0,0,0,2,2],
 [0,0,0,0,0,0,0,1]],

det C(R)=16,
Gorenstein dimension(R)=5.
```

The block-upper-triangular form also proves directly that the determinant is
`det C(A)^4=2^4`.

## 3. Exhausting the CM category without an ambient census

Write `R_r=A^(r)`.  It has a triangular decomposition with diagonal blocks
`R_(r-1)` and `A` and off-diagonal bimodule the corresponding stalk copy of
`DA`.  Xiong--Zhang's triangular-matrix theorem says, after passing to the
right-module convention, that a module represented by

```text
f : Y tensor_A DA -> X
```

is Gorenstein-projective precisely when `f` is monic, `Y` is
Gorenstein-projective over `A`, and `coker(f)` is Gorenstein-projective over
`R_(r-1)`.  The hypotheses hold here because the replicated algebras are
Gorenstein and the connecting bimodule has finite projective dimension on
both sides.

Literature locator: Xiong--Zhang, *Gorenstein-projective modules over
triangular matrix Artin algebras*, J. Algebra Appl. 11 (2012), 1250066,
DOI `10.1142/S0219498812500661`, Theorem 3.2.  The same finite-projective-
dimension hypotheses also give a recollement of the singularity categories;
see Lu, *Some applications of recollements to Gorenstein projective
modules*, arXiv:1412.0910v1, `arxiv-source.tex` lines 150--160 and 464--479.

The base `A` has two projectives and one nonprojective Gorenstein-projective
`X`, with `Omega X ~= X` and stable endomorphism ring `k`.  Applying the
triangular criterion successively reduces the nonprojective part to ordinary
matrix reduction along a line.  At stage `r`, every matrix decomposes into
interval blocks `[i,j]`, `0<=i<=j<=r`; no parameter families remain.  Thus

```text
# indecomposable nonprojective Gproj(R_r) = (r+1)(r+2)/2.
```

For `r=3` the ten intervals occur in the order

```text
[0,3], [1,3], [2,3], [3,3], [0,0],
[0,1], [0,2], [1,1], [1,2], [2,2].
```

Their dimension vectors are recorded in the computational result.  Direct
QPA calculation supplies a second exhaustion check: the four terminal
syzygies are period-one Gorenstein-projectives; closing them under every
nonzero indecomposable-endpoint `Ext^1` class produces exactly the ten
intervals; every such `Ext^1` space has dimension at most one; and a second
closure pass produces nothing new.  The resulting stable Hom/`Ext^1`
category is the one-periodic type-`A4` interval category.  Counts at the
preceding stages are `1,3,6`, exactly as the same induction predicts.

## 4. Orientation calculation

Let `G` be the sum of the eight indecomposable projectives and the ten
nonprojective intervals.  QPA computes the exact matrix

```text
H_ij = dim_k Hom_R(G_i,G_j)
```

and obtains

```text
det H = 1.
```

Consequently the CM-Auslander algebra

```text
Gamma = End_R(G)^op
```

has Cartan determinant `1`.  Its eighteen simple projective dimensions are

```text
5,5,4,3,2,2,2,0,2,2,2,2,2,2,2,2,2,2,
```

so `gldim Gamma=5`.  The zero belongs to the summand whose representable
projective has a one-entry Cartan column; the remaining dimensions are
computed by exact minimal relative resolutions.  This independently checks
the finite-global-dimension conclusion of the CM-Auslander theorem.

The same calculation for `r=0,1,2` gives

```text
r                         0  1  2  3
nonprojective CM indecs   1  3  6 10
det C(R_r)                2  4  8 16
det C(CM-Aus(R_r))        1  1  1  1.
```

The maintained verifier and human-readable result are

- [`verify.py`](../../../experiments/cartan-determinant-counterexample/replicated-onehalf-cm-auslander/verify.py),
- [`replicated-onehalf-cm-auslander-gf3.md`](../../../results/cartan-determinant-counterexample/replicated-onehalf-cm-auslander-gf3.md).

The ignored machine-readable output is
`data/cartan-determinant-counterexample/replicated-onehalf-cm-auslander-gf3.json`.

## 5. Strategic consequence

Higher Gorenstein dimension, infinite global dimension of the input, and a
nontrivial singularity category are still not enough.  In this example the
directed replicated gluing turns the single periodic singular atom into a
standard one-periodic type-`A` interval category, and its additional boundary
objects repair the orientation exactly.

The next host should therefore not be another directed replicated tail of a
single standard periodic atom.  The sharper target is one of:

1. a higher-Gorenstein atom whose stable mesh already has negative
   determinant;
2. a cyclic or non-recollement gluing that changes the sign rather than only
   adjoining interval objects;
3. a nonstandard finite triangulated singular core paired with a positive
   projective Cartan boundary.

This leaves the nonstandard representation-finite selfinjective deformations
and genuinely cyclic higher-Gorenstein realizations as the nearest concrete
sources.  A broader rank-two presentation census does not address the new
obstruction.

## Canonical implications

- The explicit infinite-global-dimension twisted-`1/2`-CY input of
  Chan--Iyama--Marczinzik produces a genuine `5`-Gorenstein CM-finite host,
  but its CM-Auslander algebra has global dimension `5` and Cartan determinant
  `1` over `GF(3)`.
- The first four replicated stages have `1,3,6,10` nonprojective interval
  objects and all have CM-Auslander determinant `1`.
- Directed replication of this standard periodic singular atom is closed as
  a counterexample route; the campaign should now demand a negative stable
  mesh atom or a cyclic/nonstandard gluing mechanism.
