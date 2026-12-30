Date: 2026-07-14T12:02:02+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; factor-tau ladder death geometry

# Fixed-F closure by the literal rectangle/cube Stokes law

## 1. Status and exact scope

This note supplies the marker/collision audit left open in
`2026-07-14-115552-codex-fixed-f-overlap-ascent-and-fsus-filter-repair.md`.
It also corrects one unsafe sentence in Section 4 of that note.

The resulting statement is the following component law.

> Fix one `tau`-fixed center, one periodic partner occurrence orbit, one
> fixed-bounce wall chain, one labelled satellite occurrence component, and
> one parity sheet of the mesh-arrow rails.  Count lower Q access by the
> Boolean union of marker, wall-exit, and old-partner-exit faces, retain the
> labelled repair and suspended faces, and retain occurrence multiplicity at
> folds.  Its signed lower boundary equals its signed upper S boundary.

Equivalently, the compactified fixed-F occurrence current on each such
decorated component is zero.  This restores the conclusion, but not the
invalid proof, of
`2026-07-14-115016-codex-fixed-f-marker-compactification.md`.

In particular, geometric root provenance is **not** unique.  The
wall-exit/old-partner overlap exists and is the wall-ascent edge classified
in the 11:55 note.  The proof below retains that edge with its
inclusion-exclusion sign.

This is not a proof of universal corank five.  It does not sum different
fixed centers, partner orbits, wall chains, or several killed faces of one
five-set, and it does not treat the nonfixed one-hook/lollipop component.

## 2. The three finite rails and all index ranges

Fix the ordinary fixed-bounce wall data

```text
W_0=P,...,W_m=I,       tau W_k=W_(k-1),
tau x_i=x_(i+1),       i in Z/rZ,
P->x_i,                a=x_i, v=x_(i-1).              (2.1)
```

The core vertices are distinct, so `r>=2`.  The aligned S core has

```text
j=i-m+1,       a*=x_j,       v*=x_(j+1).              (2.2)
```

For `m>=1`, successive mesh rotations of the wall contact form the exact
two-arrow cells

```text
A^x_k: W_k->x_(i-k),
B^x_k: x_(i-k)->W_(k+1),       0<=k<=m-1.             (2.3)
```

Thus the complete wall rail is

```text
A^x_0,B^x_0,A^x_1,B^x_1,...,A^x_(m-1),B^x_(m-1),     (2.4)
```

where the first arrow is `P->a` and the last is `a*->I`.  In doubled
coordinates its two parity sheets are exactly

```text
I_m^0={0,2,...,2m-2},       A^x_k has coordinate 2k,
I_m^1={1,3,...,2m-1},       B^x_k has coordinate 2k+1. (2.5)
```

The square/cube shift on a fixed sheet is `sigma^2`, hence translation by
two in (2.5).  The half-step `sigma` glues the two sheets.  Every internal
half-step has two opposite incidences, so after the two sheet identities are
added only `A^x_0` and `B^x_(m-1)` remain as wall faces.  This is why the Q
and S faces may lie on different parity sheets without producing a seam
term.

Write a nontrivial satellite wall in the orientation

```text
Y_0=P_z,...,Y_n=I_z,       tau Y_l=Y_(l-1).            (2.6)
```

The marker coordinate is the ordinary interval

```text
J_n={0,1,...,n};       l=0 is M_Q, l=n is M_S.         (2.7)
```

On a fixed mesh-parity sheet we use its doubled copy

```text
J_n^epsilon={epsilon,epsilon+2,...,2n+epsilon},
Y_l has coordinate 2l+epsilon,       epsilon in {0,1}. (2.7a)
```

The two copies are glued by the same internal half-step convention as the
wall rail.  This makes every coordinate in the cube below a literal
step-two interval.

If an arrow `P->Y_l` occurs, its wall/satellite rail has cells

```text
A^E_(k,l): W_k->Y_l,
B^E_(k,l): Y_l->W_(k+1),                              (2.8)
```

and mesh rotation sends

```text
A^E_(k,l) -> B^E_(k,l) -> A^E_(k+1,l+1).             (2.9)
```

Consequently the maximal run through a cell `(k,l)` is the intersection of
the diagonal `l-k=d` with the literal rectangle

```text
0<=k<=m-1,       0<=l<=n.                             (2.10)
```

Its endpoint indices are

```text
k_-(d)=max(0,-d),
k_+(d)=min(m-1,n-d),       l_+/-=k_+/-+d.             (2.11)
```

The first endpoint lies on `k=0` or `l=0`; the last lies on `k=m-1` or
`l=n`.  Equalities in (2.11) are precisely the pair edges and the two
simultaneous equalities are the rectangle corners.  These formulas include
all wall/satellite relative lengths; there is no unlisted overhang.

For the old-partner rail it is convenient temporarily to use the reverse
satellite convention

```text
z_0=I_z,...,z_n=P_z,       tau z_t=z_(t+1).            (2.12)
```

Starting with a forward contact, mesh incidence gives

```text
A^V_t: x_(q+t)->z_t,          0<=t<=n,
B^V_t: z_(t+1)->x_(q+t),     -1<=t<=n-1,              (2.13)

sigma A^V_t=B^V_t             (0<=t<=n-1),
sigma B^V_t=A^V_(t+1)         (-1<=t<=n-1).            (2.14)
```

Thus its complete alternating rail, including both marker ends, is

```text
B^V_(-1),A^V_0,B^V_0,A^V_1,...,B^V_(n-1),A^V_n.      (2.15)
```

The two parity ranges are therefore

```text
K_n^0={0,2,...,2n},          A^V_t has coordinate 2t,
K_n^1={-1,1,...,2n-1},       B^V_t has coordinate 2t+1. (2.16)
```

The partner suffix in (2.13) is read modulo `r`; it is cyclic and hence
contributes no boundary.  Formula (2.15), rather than a scalar partner
contact word, is the old-partner coordinate used below.

## 3. Literal rectangle and cube identities

We record the finite identity being used, including its signs.  Let

```text
I={i_-,i_-+2,...,i_+},
J={j_-,j_-+2,...,j_+},
K={k_-,k_-+2,...,k_+},                                (3.1)
```

and let a zero-one decorated occurrence weight satisfy

```text
c(i+2,j+2,k+2)=c(i,j,k)                               (3.2)
```

whenever both triples occur.  Extend `c` by zero to incompatible labelled
tuples.  Each orbit of the diagonal shift meets `I x J x K` in an interval.
Its first point lies on the union of the three lower faces and its last
point lies on the union of the three upper faces.  Inclusion-exclusion on
the two unions gives

```text
F_i^-+F_j^-+F_k^- -E_ij^- -E_ik^- -E_jk^- +C^-
=
F_i^++F_j^++F_k^+ -E_ij^+ -E_ik^+ -E_jk^+ +C^+.      (3.3)
```

Here, literally,

```text
F_i^-=sum_(j,k)c(i_-,j,k),
F_j^-=sum_(i,k)c(i,j_-,k),
F_k^-=sum_(i,j)c(i,j,k_-),

E_ij^-=sum_k c(i_-,j_-,k),
E_ik^-=sum_j c(i_-,j,k_-),
E_jk^-=sum_i c(i,j_-,k_-),

C^-=c(i_-,j_-,k_-),                                  (3.4)
```

and the plus terms use the upper endpoints.  Thus the signs are

```text
+ faces,       - pair edges,       + triple corner.   (3.5)
```

If one interval is a singleton, (3.3) is the corresponding square identity.
If a coordinate is cyclic, sum it over its full period; its two faces cancel
and it contributes no boundary.  No positivity, genericity, or distinctness
of underlying vertices is used.

For the fixed-F specialization, take the fibre product of the doubled
marker rail (2.7a), the wall/satellite rail (2.8)--(2.11), and the
old-partner rail (2.15); the core rail (2.4) fixes their common wall and
partner alignment.  The weight `c` says that the wall, satellite, partner,
and arrow labels describe the same induced five-vertex occurrence and that
the stated safety and collision predicates hold.  A missing access arrow is
recorded by the corresponding zero-one face predicate, not by deleting the
ambient labelled tuple.
Full mesh incidence gives (3.2) on every parity sheet.  The projections of a
maximal fibre-product component are step-two intervals of the form (3.1):
the wall bounds are (2.5), the satellite bounds are (2.7a)/(2.16), and the
partner suffix is cyclic.  Adding the parity-sheet identities cancels the
internal `sigma` seams described after (2.5), (2.7a), and (2.16).

The three lower access faces are exactly

```text
M_Q=[z projective],       E_Q=[P->z],       V_Q=[v->z], (3.6)
```

and the three upper faces are

```text
M_S=[z injective],       E_S=[z->I],       V_S=[z->v*]. (3.7)
```

Therefore the lower boundary weight is the literal Boolean union

```text
T_Q=M_Q+E_Q+V_Q
       -M_QE_Q-M_QV_Q-E_QV_Q
       +M_QE_QV_Q,                                     (3.8)
```

and the upper boundary has the identical formula with `Q` replaced by `S`.
Declaring priority `M`, then `E`, then `V` merely disjointizes (3.8):

```text
M+(1-M)E+(1-M)(1-E)V.                                 (3.9)
```

It does not assert unique geometric provenance.  In particular, neither
`E_QV_Q` nor the triple `M_QE_QV_Q` is set to zero.

For readers wishing to avoid the fibre-product language, (3.3) can be
obtained by applying the rectangle orbit-interval proof to the `M/E`,
`M/V`, and `M/(E cap V)` labelled rails and then adding them with the
inclusion-exclusion signs in (3.8).  The endpoint list is the same because
(2.11) and (2.15) are the complete maximal runs.

## 4. Identification of every open face and edge

The interior and nonmarker edges in (3.3) have already been identified by
explicit mesh formulas; we list them to make clear that the abstract face
names hide no residue.

1. The `E` face is (2.8)--(2.11), the ordinary wall-exit bridge.
2. The `V` face is the raw interlocked `A^V/B^V` bijection
   (2.13)--(2.15).  For a Q contact `x_(i-1)->z_0`, the aligned S contact is

   ```text
   z_(-m+4)->x_(i-m+2),                               (4.1)
   ```

   whenever that labelled satellite position exists.
3. A strict nonmarker `E cap V` edge is not empty.  The oriented-cycle
   argument of the 11:55 note forces its fifth occurrence to be `W_2`.
   Wall-ascent propagation reflects it to `W_(m-2)`, giving the bijection

   ```text
   W_2 <-> W_(m-2).                                   (4.2)
   ```

4. An `M cap E` or `M cap V` edge is exactly an endpoint of (2.11) or
   (2.15), respectively.  It occurs once with the minus sign in (3.8).
5. An `M cap E cap V` state is the common endpoint of all three labelled
   runs.  It is retained once with the plus sign.  No arrow-bypass argument
   is used to remove it.

The safety restriction has only the following labelled boundaries.

- `R_v` is the next state of the interlocked mesh: `a->z_1->v` corresponds
  to the preceding contact `v->z_0`.  If the two rails fold to a fixed
  occurrence, it is the already balanced double-F repair.
- `R_c` is disjoint from `R_v` by the transitive triangle
  `a->c->z` with chord `a->z`.  Its nontrivial component is periodic and its
  weight is constant, so it has no wall boundary.
- Replacing the direct wall arrow by a subdivision gives the strict
  suspended-F face.  Its Q occurrences are rises and its S occurrences are
  shifted falls of the same cyclic contact word.  Section 5 below gives the
  corrected missing-filter proof.

Thus multiplying the raw cube weight by the F-preserving safety indicator
can break an orbit only on `R_v`, `R_c`, the fixed double-F fold, or
`F_sus`.  All four remain in the signed boundary; none is discarded.

## 5. Correction of the suspended-F filter proof

The last paragraph of Section 4 of the 11:55 note used an unnecessary and
unsafe projective/injective assertion.  Replace it by the following literal
transitive-triangle argument.

Consider

```text
P->z->a,       a<->c<->v,
tau c=c,       tau v=a,
z-/->c,        z-/->v.                                (5.1)
```

Suppose `P->v`.  Mesh incidence across `tau v=a` gives `a->P`.  Hence

```text
P->z->a->P                                     
```

is an oriented triangle.  The length-two path ending at projective `P` is
sectional.  Absence of a sectional oriented cycle forces

```text
tau z=a       or       tau a=P.                       (5.2)
```

The first alternative and `tau v=a` give `z=v` by injectivity of `tau`, a
forbidden collision.  In the second alternative, the existing arrow
`c->a` meshes across `tau a=P` to give

```text
P->c.                                                  (5.3)
```

We already have `a->P`, and (5.1) contains `a->c`.  Therefore

```text
a->P->c,       with chord a->c,                        (5.4)
```

is a forbidden transitive triangle.  Both alternatives in (5.2) are
impossible, so `P-/->v`.

This proves the omitted primitive-face filter.  Together with the
orbit-constant center filter, it restores the strict `F_sus` cyclic
rise/fall theorem.  The dual proof reverses arrows and exchanges the two
walls.  This section supersedes only the unsafe final argument in Section 4
of the 11:55 note; the rest of its overlap proof is unchanged.

## 6. Why marker weights do not balance pointwise

The cube argument is needed even after the cyclic rise/fall theorems.  In
the old satellite convention (2.12), put

```text
q_s=[P_z->x_s],       r_s=[x_s->I_z].                  (6.1)
```

Rotating through the length-`n` satellite wall gives the exact bridge

```text
r_s=q_(s+n-1).                                         (6.2)
```

At a Q marker rise indexed by `i`, the old-partner safety blocker is
`q_(i-1)`.  At the aligned S fall, `j=i-m+1`, the blocker is

```text
r_(j+1)=q_(j+n)=q_(i+n-m+1).                          (6.3)
```

There is no reason for the two bits in (6.3) and `q_(i-1)` to agree.
Consequently a scalar proof comparing marker-weighted rises term by term
would be false.

In the rectangle (2.10), these are the values at the two ends of the same
diagonal component.  Put

```text
u=i-1,       v=i+n-m+1,       delta=v-u=n-m+2.        (6.4)
```

With suffixes read modulo `r`, define the oriented sum by

```text
OSum(u,v)= sum_(s=u)^(v-1)(q_(s+1)-q_s)       if v>u,
           0                                  if v=u,
          -sum_(s=v)^(u-1)(q_(s+1)-q_s)       if v<u.

Then OSum(u,v)=q_v-q_u.                                (6.5)
```

The summands are exactly crossings of the
wall-exit face.  When a crossing also lies on the partner or marker face,
the product rule contributes respectively the `E cap V` edge or the
`M cap E cap V` corner.  These are the minus/plus terms of (3.8).  Hence the
rectangle/cube Stokes sum, not a pointwise marker matching, supplies the
missing compensation.

## 7. Short walls and degenerate intervals

All degenerate cases are specializations of (2.11) and (3.3), but their
geometric meanings are as follows.

| parameter | disposition |
|---|---|
| `m=0` | `P=I`; the established projective-injective fixed-wall/configuration lemma excludes an ordinary fixed-F component. |
| `m=1` | `W_2` does not exist, so there is no strict nonmarker `E cap V` overlap; only faces and marker edges/corners remain. |
| `m=2` | (4.2) is the endpoint pairing `W_2=I <-> W_0=P`. |
| `m=3` | the ascent edge pairs `W_2 <-> W_1`. |
| `m=4` | `W_2` is reflection-fixed as a labelled occurrence. |
| `m>=5` | (4.2) is the ordinary interior reflection. |
| `n=0` | `P_z=I_z`; the marker interval is a singleton and its lower/upper faces are the same labelled corner.  Pair-edge and triple-corner signs in (3.8) are unchanged. |
| `n=1` | the satellite rail has no bulk cell; only its two marker faces and their edges/corners occur. |
| `n>=2` | (2.11)--(2.16) give the ordinary finite strips. |

The core has `r>=2`.  Periods `r=2` and `r=3` need no separate correction:
partner suffixes remain occurrence-labelled and cyclic.  A constant contact
word has no rise/fall packet.  Repeated underlying vertices are handled by
the fold rules below, not by shortening the occurrence interval.

## 8. Equality folds and repair corners

The following is the complete equality audit for the labelled fifth
occurrence `z`.

| equality/contact | cubical disposition |
|---|---|
| `z=P` on the Q wall | lower wall-equality edge; diagonal transport carries it to `z=I` on the S wall. |
| `z=I` on the S wall | upper member of the preceding equality component. |
| `z=c` | fixed/cyclic equality component; it has no wall charge. |
| `z=x_i` or `z=x_(i-1)` | forbidden five-set collision with a displayed partner; injectivity of `tau` propagates the equality around the periodic occurrence rail, so Q and S positions are cyclic shifts. |
| `z=x_s` at any other partner position | a valid same-orbit fifth occurrence; retain its labels and do not quotient before applying (3.3). |
| `v<->z` | the fixed fold of `R_v`, namely the balanced double-F repair. |
| `c<->z` on a nontrivial satellite wall | impossible by the fixed-neighbor wall lemma; if `P_z=I_z`, it is the common marker/repair corner. |
| `P=I` for the F wall | no ordinary fixed-F component, as in the `m=0` row above. |

Formally, multiply the occurrence weight by

```text
chi=1-[z equals a displayed core occurrence].         (8.1)
```

The equality predicate is preserved by simultaneous mesh shift, so
`chi c` still satisfies (3.2).  Therefore deleting collisions removes an
entire diagonal subcomponent and leaves precisely its labelled edge/corner
with the inherited signs (3.5); it cannot create an interior defect.

Occurrence labels must be retained through this calculation.  Only after
(3.3) is proved may a free symmetry be divided out.  At a fixed fold there
is no division: the occurrence is the fixed double-F or equality corner
listed in the table.

## 9. Component law and what remains open

For the fixed data (2.1), (2.6), a chosen old-partner rail (2.15), and one
parity component, define `Phi_F` to be

```text
lower Q union (3.8)
 - upper S union (3.8)
 + the oriented R_c, R_v, double-F, and F_sus boundary faces,
```

with the collision factor (8.1).  Sections 2--8 identify every boundary of
the maximal decorated component, and (3.3) gives

```text
Phi_F=0.                                               (9.1)
```

This is an occurrence-current identity.  If one five-set exposes two fixed-F
four-faces, both occurrences remain until the later global
inclusion-exclusion assembly; the double-F theorem identifies the first
such fold but does not authorize replacing occurrence count by set count.

The proof is support-uniform at the arrow-rail level.  Cardinality five is
used only to interpret the single satellite label as the unique fifth
vertex outside the displayed four-support core.  It does not sum all
five-sets, compare all killed faces, or control the nonfixed long lollipop.
Thus (9.1) is strictly weaker than the corank-five target and cannot be used
as an equivalent reformulation of universal OP.

The fixed span-three occurrence gate is closed.  The active mathematical
gate remains the nonfixed ordered one-hook/lollipop component together with
the final occurrence-to-five-set multiplicity assembly.

## Proposed ledger changes

- Restore fixed-F compactification at `proved/agent`, using the literal
  rectangle/cube identity (3.3), the retained ascent edge (4.2), the marker
  mismatch audit (6.1)--(6.4), and the equality table in Section 8.
- Replace the unsafe last argument in Section 4 of the 11:55 note by the
  transitive triangle `a->P->c` with chord `a->c` in (5.4).
- Remove the fixed span-three occurrence component from the local T2 gate,
  while keeping the nonfixed lollipop and global multiplicity assembly open.
