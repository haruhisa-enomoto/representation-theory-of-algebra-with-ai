Date: 2026-07-15T11:23:33+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, hammock-flow, exact-euler-characteristics, auslander-differentials

# Kernel blindness needs wall avoidance, and crossing forces the full relation relay beyond simple `Ext^2`

## 0. Correction and outcome

This note corrects two scopes in
`2026-07-15-111643-codex-minimal-dm-kernel-blindness-and-mesh-cut-repair.md`.

1. The kernel-blindness proof is unconditional for a factor hammock whose
   coefficient support contains no ambient-projective mesh column.  This
   includes the wall-avoiding singleton witnesses which enter the formal
   Characteristic Hall sets `P_d,M_e` and all fixed `A3/A4` certificates.
   Plus-admissibility of an arbitrary packet `B` by itself was not proved to
   imply this support condition.  The old factor wall `pi_B A` must not be
   conflated with the ambient projective vertex set.  The earlier phrase
   “every admissible singleton factor hammock” is therefore narrowed to the
   explicitly wall-avoiding characteristic hammocks.
2. The simple-functor degree-two mesh-cut candidate is false universally.
   The actual A5-positive crossing algebra has a cross-owner pair whose
   Hom/contact plus simple-`Ext^2` graph contains an isolated left owner.
   Whole Characteristic Hall is repaired only after retaining the first
   nonminimal multiple of a mesh relation.  Thus the live differential object
   is the full relation ideal or bar-resolution differential, not merely its
   semisimple `Ext^2` top.

The finite defect-one DM theorem, the exact `A4` block, its six zero charges,
the `A4` mesh repair, and the simple-functor `Ext^2` formula remain unchanged.

The updated permanent verifier is

```bash
uv run python experiments/op-invariance/characteristic_dm_mesh_cut_probe.py
```

with paired outputs

```text
data/op-invariance/characteristic_dm_mesh_cut_probe.json
results/op-invariance/characteristic_dm_mesh_cut_probe.md.
```

## 1. Precise kernel-blindness scope

Fix the ambient module category and write

```text
r_X=[tau X]_split-[E_X]_split+[X]_split
```

for the almost-split relation at each ambient nonprojective `X`.  Let `h` be
any integral factor hammock, extended by zero to ambient indecomposable
coordinates, and assume explicitly that

```text
h(P)=0 for every ambient indecomposable projective P.       (1.1)
```

Then

```text
q=Phi h=sum_(X nonprojective) h(X) r_X,                    (1.2)
```

so `kappa(q)=0` in module `K_0`.  This is the exact theorem proved in the
parent note.  It is a statement about absence of **ambient projective mesh
columns** in (1.2).

For a final packet `B`, the categorical old factor wall is

```text
O_B^+=ind add(pi_B A).
```

It consists of the nonzero images of ambient projectives, but its objects live
in the factor.  Saying that an outsider is old-undetected is the categorical
condition that its factor hammock vanish on this old wall.  In the formal
translation-quiver construction used to define the Characteristic Hall
witness sets, only radical ladders whose support avoids the ambient projective
vertex set are retained before singleton hyperedges are recorded.  Therefore
the fixed formal `P_d,M_e` witnesses satisfy (1.1) by construction.

What has **not** been proved is

```text
plus-admissible B
  => every conceivable singleton presentation attached to B satisfies (1.1).
                                                                    (1.3)
```

Admissibility says that the appropriate cumulative wall weakly generates the
factor; it does not say that every auxiliary hammock avoids its old wall.
Accordingly:

- `proved/agent`: `kappa(Phi h)=0` under (1.1), and hence for the explicitly
  wall-avoiding characteristic hammocks;
- `verified-computationally`: (1.1) and zero charge for every displayed
  `A3/A4` singleton certificate;
- `open/definition-dependent`: automatic wall avoidance for arbitrary
  categorical singleton presentations not already selected as
  old-undetected witnesses.

The no-go relevant to Characteristic Hall remains: its selected witness
generators lie in the wall-avoiding sector, so module-`K_0` kills each of
those generators separately.

## 2. Actual crossing control

Take the crossing algebra

```text
1 -a-> 0 <-b- 2,       0 -c-> 3,       0 -d-> 4,
ad=0,                  bc=0.                            (2.1)
```

The QPA certificate is over `GF(2)`.  The modules used below are simples and
the Hom calculations are kernels of scalar-extension-stable linear systems,
so the displayed zero/nonzero pattern persists over `overline(GF(2))`, the
chosen algebraically closed proof field.

Use the exact AR labels from the stored crossing mesh and the owner pair

```text
B={0,1,2,4,6,9}       (mask 599),
C={1,2,5,6,11,12}     (mask 6246),

D=B-C={0,4,9},
E=C-B={5,11,12}.                                       (2.2)
```

The complete singleton witness sets are

```text
P_0={11},       P_4={10},       P_9={7},
M_5={8},        M_11={3},       M_12={4}.              (2.3)
```

All three minus witnesses `8,3,4` and the problematic plus witness `7` are
pairwise nonisomorphic simples.  The exact QPA Hom dimensions needed for the
matrix are

```text
Hom(8,11)=1,   Hom(3,11)=0,   Hom(4,11)=0,
Hom(8,10)=0,   Hom(3,10)=1,   Hom(4,10)=0,
Hom(8,7)=0,    Hom(3,7)=0,    Hom(4,7)=0.              (2.4)
```

Include the two direct-contact clauses and all actual witness morphisms.  In
row order `(0,4,9)` and column order `(5,11,12)`, the support is

```text
G_Hom = [1 1 0
         0 1 1
         0 0 0].                                      (2.5)
```

The last row is zero.  Its singleton set `{9}` is therefore a minimal
defect-one DM block with empty neighborhood.

Now add every simple-functor degree-two bridge

```text
Ext^2(s_p,s_m) != 0  iff  m=tau(p).
```

For the zero row, `p=7` and

```text
tau(7)=11 notin {8,3,4}.                               (2.6)
```

Hence no `Ext^2` edge is added.  In fact the entire support remains (2.5),
with matching size two.  This refutes the Mesh-cut candidate stated in the
parent note.

## 3. The first full-differential relation relay

The whole-characteristic support for the same pair is

```text
G_char = [1 1 1
          0 1 1
          1 1 1],                                     (3.1)
```

which has matching size three.  The first missing categorical edge can be
located exactly.  The AR mesh ending at `7` is

```text
11 -> 5 -> 7,       tau(7)=11,                         (3.2)
```

and there is an irreducible arrow

```text
8 -> 11.                                               (3.3)
```

The simple `Ext^2` class records the minimal relation (3.2), whose left
endpoint is `11`.  It forgets its nonminimal relation-ideal multiples.  The
path from the actual minus witness `8` is the concatenation

```text
8 -> 11 -> 5 -> 7
 = (8 -> 11) times (the mesh relation at 7).            (3.4)
```

Its actual composite is zero--indeed `Hom(8,7)=0`--but as a chain-level
element it is a nonzero left multiple of the mesh generator in the free path
algebra's relation ideal.  Retaining this relay adds edge `(9,5)` and gives

```text
G_rel = [1 1 0
         0 1 1
         1 0 0].                                      (3.5)
```

Now

```text
(0,11), (4,12), (9,5)                                 (3.6)
```

is a perfect matching.  Thus one relation-ideal multiple repairs the exact
defect-one block, while its image in both ordinary Hom and the semisimple
`Ext^2` top is zero.

This also sharpens the generic-rank assessment.  Independent variables on
ordinary morphisms and minimal mesh relations do not suffice: their generic
matrix has the zero row in (2.5).  A variable attached to the full
differential occurrence (3.4) restores a nonzero determinant monomial from
(3.6).  Conversely, adjoining an independent variable for every reachable
pair without producing it from the relation differential would merely restate
Characteristic Hall.

## 4. Revised live target

Let `Gamma` be the Auslander algebra, presented as the AR path algebra modulo
its mesh-relation ideal `I`.  The simple-functor `Ext^2` layer sees only the
semisimple top

```text
I/(J I + I J).
```

Crossing shows that the live owner transfer must retain at least the full
relation ideal as a bimodule: (3.4) lies in `J I`.  This is exactly the
nonprojective differential information which the coordinate-shadow no-go in
`2026-07-11-2203-transpose-coordinate-shadow-obstruction.md` said cannot be
discarded.

The revised tool-bearing target is:

> **Relation-relay Hall target.**  For every minimal Hom/contact DM-deficient
> owner block, construct a cut-crossing generator in the full Auslander
> relation differential, and prove that the resulting generic owner matrix
> has full rank.

This remains OP-equivalent in strength at the final universal matching gate,
but it is not a bare rename: the relation ideal supplies an explicit
filtration by minimal mesh generators and their left/right relays.  The exact
new difficulties are independence of several relays, cancellation among
different relation expressions, and unit normalization after passing from a
chain-level determinant to the owner flow.

The ambient projective-to-injective reachability theorem from the concurrent
wave supplies a useful boundary base case, but it does not settle these
internal owner multiplicities.  The hereditary `A4` block has length charge
`-4+2+2=0`, and the crossing block is repaired by (3.4), so strict wall
inequalities cannot replace the full relation differential.

## 5. Status

- `proved/agent`, scope-corrected: kernel-charge blindness under explicit
  ambient-projective-column avoidance (1.1).
- `verified-computationally`: the crossing masks, exact AR labels, witness
  sets, simple dimension vectors, Hom dimensions (2.4), supports (2.5),
  (3.1), and (3.5), and all matching/deficiency assertions.
- `refuted`: universal positivity of the simple-`Ext^2` mesh-cut charge, by
  the actual A5-positive crossing block `{9}|empty`.
- `proved/agent`, fixed chain-level repair: the relation relay (3.4) crosses
  that block and the support (3.5) has the matching (3.6).
- `open`: a universal relation-relay cut theorem, independence of its generic
  variables, Characteristic Hall, cross-rank purity, OP, and weak OP.

## Proposed ledger changes

- Narrow any universal kernel-blindness wording to explicitly wall-avoiding
  characteristic hammocks; distinguish the ambient projective mesh columns
  from the final factor's old wall.
- Mark the simple-functor `Ext^2` mesh-cut candidate as refuted by the exact
  crossing pair `B=599,C=6246`.
- Retain the hereditary `A4` degree-two repair as the first successful local
  mechanism, but pivot O9's categorical target to the full Auslander
  relation-ideal/bar differential and its cut-crossing relays.
