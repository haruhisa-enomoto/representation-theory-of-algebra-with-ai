Date: 2026-07-13 00:44 JST
Agent: codex
Type: proof

# Accepted complementary bases are shellable balls, but their topology cannot carry OP: the A3 activity obstruction and the forced packet enlargement

## 0. Outcome

The complementary-basis route has a clean, general topological object, but it
also has a smallest possible obstruction.

For a deleted-set family `F` (Q-accepted or S-accepted), let `B_D` be the
complementary basis of `[Phi|-I]` indexed by `D`.  Regard the `B_D` only as
facets of the abstract cross-polytope boundary.  Then:

1. the accepted facets form a shellable pseudomanifold; it is a ball unless
   every subset is accepted, in which case it is the whole cross-polytope
   sphere;
2. on a shelling by decreasing `|D|`, the restriction size is not `|D|` but

   ```text
   e_F(D)=#{i notin D : D union {i} is accepted};
   ```

3. the ambient principal-cone theorem makes the characteristic map defined by
   `[Phi|-I]` unimodular on every accepted top simplex, but does not change
   (2);
4. already for hereditary A3, the Q and S balls have equal OP rank vectors
   but different ordinary simplicial `f`- and `h`-vectors:

   ```text
   h_Q(t)=1+6t+11t^2+6t^3,
   h_S(t)=1+6t+10t^2+6t^3+t^4.
   ```

Thus neither ordinary pseudomanifold homology, the shelling activity
polynomial, nor the natural complementary relative pair is the OP invariant.
This is stronger than the earlier nonconvexity warning: an abstract
pseudomanifold exists and is as nice as possible, but its combinatorics is
already asymmetric on the first control where OP holds.

There is nevertheless a useful packet chain.  At rank three in A3 the exact
surplus boundary is

```text
aby -> ayt,
bcy -> cxy,
abc -> acy -> axy -> xyt.
```

The last path is the isolated multi-pivot pair.  The hereditary D4 terminal
packet forces this chain to leave the union of the two accepted-basis balls,
and the folded lollipop further forces auxiliary states to remember decorated
occurrences rather than bare AR vertices.  Hence mesh decoration is logically
necessary for this particular topological/activity route: it must enlarge the
accepted chambers and distinguish folds, not merely choose a clever shelling
of the existing chambers.

This note proves a scoped theorem and a route obstruction.  It does not prove
OP.

## 1. The accepted complementary-basis complex

Let `E` be an `n`-element set.  Write

```text
O_E = *_(i in E) {x_i,z_i}
```

for the boundary complex of the `n`-dimensional cross-polytope.  Its facets
are

```text
B_D={x_i:i in D} union {z_i:i notin D},       D subset E.       (1.1)
```

Let `F subset 2^E` be a nonempty union-closed accessible family containing
`E`.  This is exactly the property needed below; for OP, `F` is the family of
deleted sets whose complements are quotient-closed or submodule-closed.  The
closure geometries give union closure and accessibility after taking
complements.

Define the pure `(n-1)`-complex

```text
Delta(F)=<B_D : D in F> subset O_E.                              (1.2)
```

### The augmentation fact

If `A,D in F` and `A-D` is nonempty, then there is `j in A-D` with
`D union {j} in F`.

Indeed, accessibility gives an ordering of `A` all of whose prefixes are in
`F`.  Take the first prefix which contains an element `j` outside `D`.  The
previous prefix lies in `D`.  Union closure of that prefix-with-`j` and `D`
gives `D union {j} in F`.

### Theorem 1 (shellable complementary-basis ball)

Order the facets `B_D`, first by decreasing `|D|` and arbitrarily inside each
size.  This is a shelling of `Delta(F)`.  Its restriction face at `B_D` is

```text
R_D={z_j : j notin D and D union {j} in F}.                     (1.3)
```

Consequently

```text
h_Delta(F)(t)=sum_(D in F) t^(e_F(D)),
e_F(D)=#{j notin D : D union {j} in F}.                         (1.4)
```

If `F=2^E`, then `Delta(F)=O_E` is a sphere.  Otherwise `Delta(F)` is a
shellable ball.

#### Proof

Let `B_A` be earlier than `B_D`.  Then `|A|>=|D|` and `A != D`, so `A-D` is
nonempty.  By augmentation choose `j in A-D` with `D+j in F`.  The facet
`B_(D+j)` is strictly earlier, and

```text
B_A intersect B_D
  subset B_(D+j) intersect B_D
  = B_D - {z_j},                                                 (1.5)
```

a ridge of `B_D`.  This is the standard ridge form of the shelling
criterion.

Moreover a ridge `B_D-{z_j}` is present earlier exactly when `D+j in F`.
Every earlier intersection is contained in one of these ridges by (1.5).
Thus the old part of the boundary of `B_D` is precisely the union of the
`z_j`-opposite ridges indexed in (1.3).  The unique minimal new face is their
vertex set `R_D`, proving (1.3) and the shelling formula (1.4).

The first facet is `B_E`.  Every later `D` has at least one extension in `F`
by augmentation with `E`, so it is attached along a nonempty union of facets
of its boundary.  A union of a proper subset of the facets of a simplex is a
ball.  The attachment is along boundary ridges of the ball built so far,
because every ridge of a cross-polytope facet has at most two incident
facets.  Induction therefore gives a ball until possibly the last facet
`B_empty` is attached along its whole boundary.  That happens exactly when
every singleton is in `F`; union closure then gives `F=2^E`.  In that case
the last attachment closes the cross-polytope sphere.  Otherwise the result
remains a ball.  QED.

This proof uses the closure geometry only to establish the augmentation
property.  It is not an antimatroid representability claim.

## 2. What accepted unimodularity does and does not add

Now return to a split representation-finite algebra and put

```text
mathcal A_Phi=[Phi|-I],
x_i=the i-th Phi column,       z_i=-e_i.                         (2.1)
```

Send the abstract vertices of `O_E` to these columns.  The ordered matrix of
the facet `B_D` has determinant

```text
det B_D = (-1)^(n-|D|) det Phi[D,D].                            (2.2)
```

The audited ambient principal-cone theorem says that every Q- or S-accepted
principal block is unimodular in absolute value.  Hence the cone on every
top simplex of `Delta(F_Q)` or `Delta(F_S)` maps nondegenerately and
unimodularly to its complementary basis cone.

Thus failure of the topological route is not caused by singular accepted
facets.  The abstract domains are shellable balls and every accepted top
cell is locally unimodular.  What fails is global: the column map has
overlaps/nonconvex support, and the shelling restriction statistic is
`e_F(D)`, not the OP grade `|D|`.

In particular, all `B_D` have the same simplicial dimension `n-1`.
The quantity `|D|` is an extra sign/color weight on facets, not a homological
degree.  A standard shelling can turn restriction-face dimension into an
activity grading, but Theorem 1 identifies that grading exactly and it is
not the OP grading.

## 3. Hereditary A3: equal OP rank vector, unequal simplicial data

Use the A3 fork labels `(a,b,c,x,y,t)` of the existing principal-cone notes,
with `a,b,c` projective and `x,y,t` injective.  Direct evaluation of the
six-by-six Euler matrix

```text
Phi = [ 1  0  0  0 -1  1 ]
      [-1  1 -1  0  1  0 ]
      [ 0  0  1  1 -1  0 ]
      [ 0  0  0  1  0  0 ]
      [ 0  0  0 -1  1 -1 ]
      [ 0  0  0  0  0  1 ]                                    (3.1)
```

with the two wall vectors gives the following accepted deleted sets.  This
is a self-contained 64-state certificate; a dash denotes the empty set.

```text
size   Q accepted                         S accepted
0      -                                  -
1      a,b,c                              x,y,t
2      ab,ac,bc,ay,cy                     ay,cy,xy,xt,yt
3      abc,aby,acy,bcy,axy,cyt            acy,axy,cxy,ayt,cyt,xyt
4      abcy,abxy,acxy,acyt,bcyt           abcy,acxy,acyt,axyt,cxyt
5      abcxy,abcyt,acxyt                  abcxy,abcyt,acxyt
6      abcxyt                             abcxyt.                (3.2)
```

Thus the two **ranked facet enumerators** agree:

```text
sum_(D in F_Q) q^|D| = sum_(D in F_S) q^|D|
 = 1+3q+5q^2+6q^3+5q^4+3q^5+q^6.                              (3.3)
```

This is not the ordinary simplicial `f`-vector: it grades top-dimensional
facets by how many `x`-vertices they use.

Counting feasible one-element extensions in (3.2) gives

```text
             e=0  e=1  e=2  e=3  e=4
Q number       1    6   11    6    0
S number       1    6   10    6    1.                            (3.4)
```

By Theorem 1 this is the pair of ordinary shelling `h`-vectors

```text
h_Q=(1,6,11,6,0,0,0),
h_S=(1,6,10,6,1,0,0).                                           (3.5)
```

Equivalently, their standard simplicial face vectors `(f_0,...,f_5)` are

```text
f(Delta_Q)=(12,56,130,159,98,24),
f(Delta_S)=(12,55,126,154,96,24).                               (3.6)
```

Both complexes are 5-balls, so both have trivial reduced homology, but they
are not even combinatorially equi-enumerative below the facet level.  No
shelling of either fixed complex can repair (3.5), since the aggregate
`h`-vector is independent of the chosen shelling.

There is an equally sharp relative version.  Let `Gamma_F` be the subcomplex
of `O_E` generated by the facets not in `F`.  Then

```text
(O_E,Gamma_F) = (Delta(F), boundary Delta(F))                   (3.7)
```

at the level of relative faces: a face shared by an accepted and a rejected
facet lies in a crossing ridge, hence in the boundary of the accepted ball.
Indeed, follow a shortest cube path between the two indexing subsets while
changing only coordinates on which they differ; its first
accepted-to-rejected edge has a ridge containing their common face.
Therefore the relative homology is just the one-dimensional top fundamental
class.  Its relative `h`-polynomial is the reciprocal

```text
t^n h_Delta(F)(t^(-1)).                                        (3.8)
```

For A3 the two natural relative `h`-vectors are respectively

```text
(0,0,0,6,11,6,1),       (0,0,1,6,10,6,1),                      (3.9)
```

again unequal.  Hence passing from the accepted patch to the most immediate
relative pair supplies Poincare-Lefschetz duality but no OP activity
identity.

This is the promised sharp obstruction: the topological objects exist and
are balls, while both their absolute and natural relative activity data are
already side-asymmetric in hereditary A3.

## 4. The exact A3 packet boundary

Let `J(E,3)` be the Johnson graph on three-subsets, oriented paths having
boundary `endpoint-startpoint`.  From (3.2), at rank three

```text
Q-only = {abc,aby,bcy},
S-only = {ayt,cxy,xyt},
common = {acy,axy,cyt}.                                         (4.1)
```

The following integral one-chain has exactly the surplus difference as its
boundary:

```text
Xi_A3 = (aby -> ayt)
      + (bcy -> cxy)
      + (abc -> acy -> axy -> xyt),                             (4.2)

partial Xi_A3
 = [ayt]+[cxy]+[xyt]-[aby]-[bcy]-[abc].                         (4.3)
```

The first two terms are one replacements.  The third is the isolated
multi-pivot packet: `abc` has no one-replacement neighbour in the S-only
family, and `xyt` has no one-replacement neighbour in the Q-only family.
The common states `acy,axy` are essential intermediate vertices of this
particular accepted-union flow.

A Johnson edge is itself a two-coordinate principal-basis move (remove one
deleted vertex and insert another), so (4.2) is not a ridge matching of the
cross-polytope facets.  It is the smallest exact model of the enlarged
grade-preserving packet differential that a successful activity complex
would need.

## 5. D4 forces auxiliary nonaccepted states

For the alternating `r`-arm star slice, use the notation of
`2026-07-12-2333-codex-coxeter-star-slice-packet.md`:

```text
D_Q(S)={c_0} union {a_(j,1):j in S} union {a_(j,0):j notin S},

D_S(S)={c_1} union {a_(j,1):j in S} union {a_(j,2):j notin S}
        for S proper subset [r],

D_S([r])={c_2} union {a_(j,2):1<=j<=r}.                         (5.1)
```

These are the two `2^r` accepted packets.  Choose an order on the arms.  A
Johnson path replacing the central vertex and then each complementary arm
gives a chain from `D_Q(S)` to `D_S(S)`.  Different arm orders are related by
the obvious commuting squares, so the path is canonical modulo the square
boundaries.

I independently rechecked (5.1) from the induced slice reachability test.  On
the Q side `c_0` reaches precisely the selected level-1 arms while selected
level-0 arms are old projectives.  On the S side `c_1` needs at least one
selected level-2 arm to reach the old injective wall, and `c_2` works only
when every selected arm is itself at level 2.  This gives exactly (5.1),
without importing an unverified count.

For the terminal hereditary D4 state (`r=3`) this cascade is explicitly

```text
{c_0,a_11,a_21,a_31}
 -> {c_2,a_11,a_21,a_31}
 -> {c_2,a_12,a_21,a_31}
 -> {c_2,a_12,a_22,a_31}
 -> {c_2,a_12,a_22,a_32}.                                      (5.2)
```

Here `a_j1` means `a_(j,1)` and `a_j2` means `a_(j,2)`.  The endpoints are
the saturated all-middle Q state and the all-bottom S state.  Every strict
intermediate in (5.2) is accepted by neither side.

In fact the induced Johnson graph on the union of the two transversal
packets has no Q-to-S edge at all.  A Q state has central vertex `c_0` and arm
levels in `{0,1}`.  An S state has central vertex `c_1` and arm levels in
`{1,2}`, with at least one level 2, or is the all-level-2 `c_2` state.  For a
single replacement to change the central vertex, every arm would have to
agree.  The only possible common arm choice for `c_0` versus `c_1` is
all-level-1, which is excluded on the S side; no arm agrees with the terminal
all-level-2 state.  Thus the two accepted packets are distinct connected
components at fixed grade.

Consequently an activity-chain proof of the D4 packet cannot live on the
accepted complementary bases alone.  Auxiliary nonaccepted characteristic
states such as those in (5.2) are forced, not optional.  Summing the chosen
paths over `S subset [r]` gives a concrete chain whose boundary is

```text
sum_S [D_S(S)] - sum_S [D_Q(S)],                                (5.3)
```

and recovers the complete `2^r` packet.  This is a scoped packet dissection,
not an all-AR construction.

## 6. The lollipop forces occurrence decoration

For a packet calculus decomposed into clipped DR components, auxiliary states
labelled only by bare occurrence words or vertex supports do not suffice.  The
folded lollipop event from
`2026-07-13-0015-codex-corank4-clipped-chain-collision-handoff.md` uses the
same folded occurrence word on the two sides,

```text
[4,2,6,4,5,6,1,5],       L=M=7,                                (6.1)
```

but the Q and reversed-S contributions lie in distinct decorated components:

```text
A_0 = {(gamma_0,3),(gamma_2,5),(gamma_4,7)},
B_1 = {(gamma_2,2),(gamma_4,4),(gamma_6,6)}.                     (6.2)
```

Each contributes one.  They are not the same DR component, even though the
fold reuses the bare vertices and satellite arrows.  A state space which
remembers only the bare vertex word/support or an undecorated tau orbit cannot
distinguish the two component occurrences with their multiplicity.  This
paragraph imports the exact displayed lollipop event from the cited handoff;
I did not redo its QPA mesh extraction here.  The logical conclusion uses
only the two explicit distinct occurrence sets in (6.2).

The rank-four shadow says the same thing module-theoretically.  The two
lollipop packets are

```text
Q: {I_2,S_1,P_2^B,S_2},
S: {P_1,P_2,P_2^B,S_2},                                        (6.3)
```

and the crossing cell is supplied by the pushout sequence

```text
0 -> S_2 -> P_1 direct-sum P_2 -> I_2 -> 0.                    (6.4)
```

The decomposable middle remembers which arm quotient produces `S_1` and
which produces `P_2^B`.  Collapsing to an undecorated vertex relation loses
exactly that information.

Thus the minimal enlarged packet complex suggested by the three controls
must contain:

1. grade-preserving replacement paths through common states (A3);
2. auxiliary nonaccepted characteristic states and commuting higher cells
   (D4);
3. positional mesh occurrences, hook/satellite wall parity, and
   multiplicity under folds (lollipop).

This is the precise sense in which mesh decoration is logically necessary
for the relative-activity route.  It is not a claim that every possible proof
of OP must use mesh decorations.

## 7. Verdict for the Eulerian/activity campaign

The accepted-unit-basis geometry is now completely understood at its first
topological level:

- it always supports an abstract shellable ball/sphere;
- accepted principal unimodularity gives a locally unimodular characteristic
  map;
- absolute homology is trivial and the natural relative homology is one top
  class;
- the actual shelling activities are extension degrees and already differ
  Q versus S in A3;
- the OP grade is an external facet color, not a topological dimension.

Therefore a common-polytope or ordinary relative-homology proof cannot be
obtained by merely declaring the accepted bases to be cells.  The viable
successor is a decorated mesh-state complex whose extra cells realize packet
boundaries (4.2), (5.3), and (6.2), followed by a genuinely new reversal
theorem for that enlarged complex.  Constructing it globally remains
OP-strength and open.

## Proposed ledger changes

None without owner instruction.  If later recorded, add Theorem 1 as
`proved/agent`; record the hereditary-A3 unequal `h`-vectors as a sharp
obstruction to ordinary complementary-basis topology; and keep the proposed
global decorated complex as open.  The A3 and alternating-star chains are
scoped explicit packet constructions, not a proof of general OP.
