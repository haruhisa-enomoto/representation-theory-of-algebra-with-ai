Date: 2026-07-15T11:57:37+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: characteristic-hall, auslander-differentials, exact-euler-characteristics

# The actual bar differential cancels the crossing relation relay

## 0. Outcome

This wave constructs the first actual shared-coefficient differential behind
the O9 relation-relay proposal on the two mandatory discriminators.  It gives
a decisive split.

1. In equioriented hereditary `A4`, masks `15/113`, the mesh

   ```text
   8 -> 9 -> 7
   ```

   is a genuine one-dimensional normalized-bar homology class, equivalently
   `Ext^2(s_7,s_8)=k`.  The first canonical graded owner-line matrix has a
   unique lowest-degree matching and nonzero determinant.  Thus the A4 mesh
   cannot cancel after any nonzero scalarization which respects bar degree.
2. In crossing, masks `599/6246`, put

   ```text
   alpha:8->11,       beta:11->5,       gamma:5->7.
   ```

   Actual QPA composition gives

   ```text
   beta alpha != 0,       gamma beta=0.
   ```

   Therefore the normalized bar differential contains the unit pair

   ```text
   k[alpha|beta|gamma] --1--> k[(beta alpha)|gamma] -> 0.
   ```

   The purported relation-multiple owner occurrence is contractible.  It is
   not an `Ext` class and cannot be made into a chain-homotopy-invariant scalar
   owner entry.  The canonical graded owner-line matrix still has an exactly
   zero owner-`9` row.
3. The unit-pair cancellation also rules out using this occurrence as the
   missing pivot in a `q=1` determinant or Cauchy--Binet **zero-locus** count
   which is invariant under changing the bar resolution.  Deleting a unit
   contractible pair preserves rank deficiency and all homology.  This does
   not refute a full based-bar torsion/determinant mechanism: such a mechanism
   may retain contractible data, but this pair contributes only the invertible
   normalization `1`, not a new owner edge.  It still needs a specified based
   complex, boundary restrictions, and unweighted-count normalization.

Thus row 69's crossing relay is sharpened from “support only; actual rank
unproved” to “the first actual normalized-bar differential cancels it.”  Bare
relation-multiple rank must pivot.  Characteristic Hall, a full normalized
torsion mechanism with additional boundary data, and OP/weak OP remain open.

The fixed computation is paired at

```text
experiments/op-invariance/auslander_bar_owner_differential_probe.py,
data/op-invariance/auslander_bar_owner_differential_probe.json,
results/op-invariance/auslander_bar_owner_differential_probe.md.
```

Its exact command is

```bash
uv run python experiments/op-invariance/auslander_bar_owner_differential_probe.py
```

## 1. The actual canonical differential

Let `C=add(ind A)`, let `J=rad C`, and in the two fixed split controls put

```text
S=C/J=direct-sum_x k e_x.
```

For objects `m,p`, the endpoint component of the normalized relative radical
bar complex is

```text
B_r(m,p)=e_p J^(tensor_S r)e_m.                         (1.1)
```

Write a composable radical tensor as

```text
[f_1|...|f_r],        f_i:x_(i-1)->x_i,
x_0=m, x_r=p.
```

The actual shared-coefficient differential is

```text
d_r[f_1|...|f_r]
 =sum_(i=1)^(r-1)(-1)^(i-1)
   [f_1|...|f_(i+1)f_i|...|f_r].                       (1.2)
```

This is not a support convention: every product and every coefficient in
(1.2) is multiplication in the actual category `C`.  It is unchanged up to
chain isomorphism by changing bases.  Its homology is the endpoint component
of `Tor^C(S,S)`; finite-dimensional duality identifies it with the relevant
simple-functor `Ext` space.

For owner shores `D,E`, the first actual owner-indexed differential is the
matrix of complexes

```text
B_r(d,e)
 = direct-sum_(p in P_d, m in M_e) B_r(m,p),             (1.3)
```

with differential (1.2).  Crucially, (1.2) preserves the endpoint pair
`(m,p)` and changes bar degree.  It does **not** define a linear map
`k^E -> k^D`.  Turning (1.3) into a scalar `|D|`-by-`|E|` matrix requires
linear evaluations of different endpoint spaces and identifications across
different bar degrees.  Neither is supplied by the Auslander category.

The maximal canonical scalar shadow of the proposal used in wave four is the
graded **dimension** matrix

```text
P_(d,e)(t)
 = c_(d,e)
   +sum_(p in P_d,m in M_e) dim Hom_C(m,p)
   +t^2 sum_(p,m) dim Ext^2(s_p,s_m),                    (1.4)
```

where `c_(d,e)=1` for a direct owner contact and `0` otherwise.  The contact
line is external combinatorial data.  Formula (1.4) is canonical once the
owner packets are fixed, but it is only a dimension scalarization, not the
bar differential itself.  It is nevertheless the strongest scalar test
which can use the A4 `Ext^2` class without inventing independent variables.

## 2. Two reusable lemmas

### Lemma 2.1 (unique lowest-degree matching)

Let `M(t)` be a square matrix over a polynomial ring over a field.  Suppose
there is a unique determinant term of minimum total degree and every entry
used by that term has nonzero leading coefficient.  Then `det M(t)` is
nonzero.

#### Proof

The coefficient in the minimum degree is the signed product of the displayed
leading coefficients.  No other permutation contributes in that degree, so
it cannot cancel.  QED

The statement remains valid with shared coefficients: it assumes only that
the specific leading factors are nonzero, not that all occurrences are
independent variables.

### Lemma 2.2 (unit bar-pair cancellation)

Let

```text
f:x_0->x_1,       g:x_1->x_2,       h:x_2->x_3
```

be radical morphisms satisfying

```text
gf != 0,                  hg=0.                           (2.1)
```

Put `u=gf`.  Then in the normalized bar complex

```text
d_3[f|g|h]=[u|h],           d_2[u|h]=0.                  (2.2)
```

The coefficient in the first equality is a unit.  Hence these two basis
directions can be removed by elementary chain cancellation.  In particular,
the long zero path `hgf=0` supplies no homology class through this occurrence.

#### Proof

Equation (1.2) gives

```text
d_3[f|g|h]=[gf|h]-[f|hg]=[u|h].                         (2.3)
```

The second equation is `d_2[u|h]=hu=hgf=0`.  Gaussian elimination on the unit
coefficient splits a contractible two-term summand.  Other rows or columns do
not obstruct the cancellation: clear them by elementary basis changes, and
`d^2=0` gives the induced differential on the complement.  QED

This is the exact shared-coefficient warning missing from bare relation
support.  A radical multiple of a minimal relation lies in `JR` (or `RJ`) and
vanishes in

```text
R_min=R/(JR+RJ),                                         (2.4)
```

the minimal-relation space dual to simple-functor `Ext^2`.  Lemma 2.2 shows
how the vanishing occurs in the actual bar differential, rather than merely
quotienting it away formally.

## 3. The A4 mesh gives genuine graded rank

For equioriented `A4`, masks `B=15,C=113`, use

```text
D=(1,2,3),              E=(4,5,6),
P_1={4}, P_2={7}, P_3={8},
M_4={7}, M_5={8}, M_6={3}.                              (3.1)
```

The actual composite in the mesh

```text
a:8->9,       b:9->7,       ba=0                        (3.2)
```

is zero.  The almost-split sequence gives the minimal simple-functor
resolution

```text
0 -> C(-,8) -> C(-,9) -> C(-,7) -> s_7 -> 0.           (3.3)
```

Applying `Hom(-,s_8)` shows directly that

```text
Ext^2(s_7,s_8)=s_8(8)=k.                                (3.4)
```

Thus `[a|b]` is a genuine nonzero `H_2` class.  This independently rederives
the simple-functor `Ext^2` input used in wave four.

Formula (1.4) is exactly

```text
P_A4(t)=
 [1+t^2    0       0   ]
 [1        t^2     0   ]
 [0        1       1+t^2].                              (3.5)
```

Here the constant diagonal corners are direct-contact lines, the two
subdiagonal constants are actual identity Hom lines, and the `t^2` terms are
the three applicable almost-split classes.  Therefore

```text
det P_A4(t)=t^2(1+t^2)^2
           =t^2+2t^4+t^6.                              (3.6)
```

More invariantly, the coefficient of `t^2` is the unique lowest-degree
matching

```text
(1,4) contact,       (2,5) Ext^2,       (3,6) contact.  (3.7)
```

Lemma 2.1 proves noncancellation over every field after choosing any nonzero
coordinates on these one-dimensional lines.  Basis changes rescale (3.7) by
a nonzero scalar.  What is genuine is nonvanishing, not a preferred numerical
determinant.

## 4. The crossing relation multiple is a unit boundary

For crossing, masks `B=599,C=6246`, use

```text
D=(0,4,9),              E=(5,11,12),
P_0={11}, P_4={10}, P_9={7},
M_5={8}, M_11={3}, M_12={4}.                            (4.1)
```

The AR paths relevant to the alleged owner-`(9,5)` relay are

```text
alpha:8->11,       beta:11->5,       gamma:5->7.        (4.2)
```

The fixed QPA calculation in the paired artifact composes the actual module
maps, rather than reading support.  It proves

```text
u=beta alpha !=0,          gamma beta=0,
gamma u=0.                                                (4.3)
```

It also checks that the other mesh arm `8->12->5` has the same nonzero
composite as `u` over `GF(2)`.  All matrices are defined over `GF(2)`, so the
displayed zero/nonzero identities persist after scalar extension to
`overline{GF(2)}`.

Apply Lemma 2.2 to (4.2).  The actual shared differential is

```text
d_3[alpha|beta|gamma]=[u|gamma],
d_2[u|gamma]=0.                                         (4.4)
```

Hence

```text
k[alpha|beta|gamma] --1--> k[u|gamma]                  (4.5)
```

is a contractible pair.  The support occurrence `(8->11)rho_7` is the left
multiple `alpha rho_7 in JR`; (4.4) is the precise cancellation hidden when
that occurrence was assigned an independent variable.

The simple-functor resolution at `7` is

```text
0 -> C(-,11) -> C(-,5) -> C(-,7) -> s_7 -> 0.          (4.6)
```

For each crossing minus witness `m in {8,3,4}`, evaluation of (4.6) at `s_m`
is zero in every term.  Thus there is no `Ext` line in any positive degree
from the problematic owner `9`; higher `Ext` also vanishes because (4.6) has
length two.  Ordinary `Hom_C(m,7)` and direct contacts are already zero.

Consequently (1.4) is

```text
P_cross(t)=
 [1    1    0      ]
 [0    1    1+t^2  ]
 [0    0    0      ],                                  (4.7)
```

and

```text
det P_cross(t)=0.                                       (4.8)
```

This is not a cancellation between two determinant monomials.  The actual
derived owner row is absent.  A scalar matrix which inserts a nonzero
`(9,5)` entry from `alpha rho_7` is therefore not induced by bar homology and
changes under elementary chain contraction.

## 5. Exact `q=1` determinant/Cauchy--Binet scope

### Proposition 5.1 (stabilization dichotomy)

Suppose a determinant or maximal-minor zero locus is intended to depend only
on the categorical complex, hence is invariant under chain isomorphism and
deletion of unit contractible pairs.  Then adding the pair

```text
k --1--> k                                                (5.1)
```

does not change that zero locus.  In a square presentation its determinant
factors by `1`; in a rectangular presentation full-rank failure is unchanged.
Therefore the crossing pair (4.5) cannot repair the missing owner-`9` zero
row in such a `q=1` count.

If a raw sum of minors does change after (5.1), then it depends on the chosen
bar resolution or bases.  Arbitrarily inserting a unit stabilization changes
its value, so it cannot yet be the unweighted categorical owner count.  A
normalization proving stabilization invariance is then an additional theorem,
not supplied by relation support.

#### Proof

Unit Gaussian elimination puts the relevant differential into block form

```text
[1 0]
[0 d_red].                                               (5.2)
```

Rank is `1+rank(d_red)`, and every determinant-line contribution factors by
the unit.  Conversely, a statistic which distinguishes (5.2) from `d_red`
distinguishes two chain-homotopy-equivalent resolutions.  QED

This proposition is deliberately narrower than a no-go for every
Cauchy--Binet idea.  A full based bar complex can carry Reidemeister torsion
or another determinant-line invariant.  The contractible pair then has
torsion `1` (up to the standard harmless inversion/sign convention) and may
be needed to define the global normalization.  What it cannot do is act as
an independent owner edge or alter the homological zero locus.  The open
full-complex route must still construct:

1. the based complex and its owner-dependent boundary restrictions;
2. invariance under presentation and unit stabilization;
3. a normalization making its `q=1` determinant/minor sum an unweighted
   owner indicator;
4. the plus/minus comparison.

None of these follows from `(8->11)rho_7`.

## 6. Verification and status

The permanent probe reruns both QPA oracles, reconstructs the actual GF(2)
Hom matrices, performs the listed compositions, builds (3.5) and (4.7), and
computes their polynomial determinants.  All ten locked assertions pass.  It
also passes `py_compile`, and the paired JSON parses.

Exact status:

- `proved/agent`: normalized-bar unit cancellation Lemma 2.2, unique
  lowest-degree determinant Lemma 2.1, and the stabilization dichotomy;
- `proved/agent` with fixed computed composition input: the A4 mesh is a
  genuine owner `Ext^2` line, while the crossing relay is a contractible unit
  pair and gives no canonical scalar owner entry;
- `verified-computationally`: the actual A4/crossing compositions, graded
  dimension matrices, and determinants over the stated fixed scope;
- `refuted`: the crossing relation multiple as the missing scalar owner entry
  in a homology/stabilization-invariant rank or `q=1` zero-locus mechanism;
- `open`: a full based-bar torsion/determinant construction with boundary
  data and unweighted normalization, Characteristic Hall, cross-rank purity,
  weak OP, and graded OP.

## Proposed ledger changes

1. Correct row 69/O9: the fixed crossing occurrence does not merely lack a
   proved shared-coefficient rank theorem.  In the first actual normalized
   radical bar differential it is a unit contractible degree-3/degree-2 pair,
   so it cannot be a canonical scalar owner entry.
2. Retain the A4 mesh as a genuine `Ext^2` line whose unique lowest-degree
   owner matching proves noncancellation after any nonzero graded
   scalarization.
3. Mark relation-multiple scalar rank and any stabilization-invariant `q=1`
   zero-locus repair using that entry as refuted.  Do not overstate this as a
   refutation of a fully specified based-bar torsion/Cauchy--Binet mechanism;
   such a mechanism remains open but must supply boundary data,
   stabilization invariance, and unweighted normalization.
