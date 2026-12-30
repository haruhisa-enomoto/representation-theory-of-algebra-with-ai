Date: 2026-07-17T19:38:50+09:00
Agent: codex
Type: proof
Strand: representation-directed OP proof simplification
Campaign: complete proof-simplification campaign
Related strands: AR orbit ladders, interval word meshes, Coxeter cancellation

# Greedy complementary bases compress the Coxeter half of the proof

## Outcome

The orbit-ladder, split-word, interval-positivity, and killed-Green packages
in claims 121--123 can be presented as two structural lemmas and one
first-cancellation argument.  The historical families `F`, `gamma1`,
`gamma2`, `gamma3`, slide moves, and the general row automaton are not needed
in the conceptual proof.

The exact combined statement is the following.

> **Greedy complementary-basis theorem.**  Let `R` be the orbit word of the
> Auslander--Reiten quiver of a connected representation-directed algebra
> over an algebraically closed field, and let `K=H^(-1)` be its mesh matrix.
> For a set `D` of word positions, replace column `j` of the identity by
> column `j` of `K` exactly when `j in D`, and call the resulting matrix
> `M_D`.  Then
>
> ```text
> M_D^(-1)>=0
>   iff D is the greedy-left reduced support of the element it spells. (0.1)
> ```

Together with the closure criterion in
`2026-07-17-193457-ar-mesh-two-sided-hom-rigidity-removes-zwara.md`, this
immediately identifies quotient-closed complements with greedy-left
supports.  Applying the result to the opposite algebra identifies
submodule-closed complements with greedy-right supports.

The only nonstandard technical input retained in the proof of (0.1) is a
specialized first-cancellation identity.  The corrected output mask is
included in its derivation and then proved to vanish at cancellation.

## 1. From the AR quiver to one interval word

Let `Gamma` be a finite acyclic translation quiver, without multiple arrows,
and suppose every nonprojective mesh has nonzero middle.  These conditions
hold for the AR quiver in the theorem; the absence of multiple arrows is ASS,
*Elements I*, Proposition IV.4.9.

### 1.1 The intrinsic two-orbit ladder

Consecutive objects `tau X,X` in a translation orbit are joined by a directed
path through the nonzero middle of the mesh ending at `X`.  Hence every
`tau`-orbit is totally ordered by paths.

The translation pairing propagates an arrow alternately between its two
endpoint orbits until it reaches a unique representative whose head is
projective.  If this boundary arrow is `X_d->Y_0`, with the two orbits
indexed from their projective ends, its entire arrow orbit is

```text
X_(d+r) -> Y_r -> X_(d+r+1)                             (1.1)
```

whenever the displayed objects exist.

There is only one such ladder for an unordered pair of orbits.

- A loop ladder closes the path along its own orbit.
- Two parallel ladders have boundary arrows `x->Y_0` and `y->Y_0`.
  Ordering `x,y` along their orbit, translation gives
  `Y_0->tau^(-1)x`; the orbit path to `y` and the arrow `y->Y_0` close a
  directed cycle.
- Two antiparallel ladders would have boundary arrows

  ```text
  x->Y_0,       y->X_0.
  ```

  The two orbit paths then give the forbidden cycle

  ```text
  X_0 -> ... -> x -> Y_0 -> ... -> y -> X_0.
  ```

The last item incorporates the filed antiparallel-ladder correction.
Literal repeated arrows are excluded by the no-multiple-arrows theorem.

It follows from (1.1) that the orbit adjacency graph `Delta` is simple and
that the two-letter projection for adjacent orbit labels alternates, except
possibly for one initial and one terminal constant run.  Equal or adjacent
labels are path-comparable.  If a neighboring orbit is absent from a mesh
window, all its occurrences lie on one side of that window.  No global
embedding in a repetition quiver is used.

### 1.2 The orbit word and its mesh

Choose a linear extension of the arrow order of `Gamma` and write the
`tau`-orbit label of each vertex.  This gives a word

```text
R=(i_1,...,i_N)
```

in the Coxeter generators of the simple graph `Delta`.  Incomparable
vertices have distinct nonadjacent labels, so changing the linear extension
only swaps commuting generators.

The local word-mesh matrix of a word `Q=(j_1,...,j_m)` is the upper
unitriangular matrix whose column at a position `q` is

```text
e_q - sum_(r in middle(q)) e_r + e_(p(q)).               (1.2)
```

Here `p(q)` is the preceding occurrence of `j_q`, and `middle(q)` contains
the last occurrence of each neighboring label after `p(q)`; at a first
occurrence, take the last earlier occurrence of each neighbor and omit the
`p(q)` term.

The ladder description identifies (1.2), column by column, with the actual
AR mesh column, including the projective-radical boundary.  Thus

```text
K_R=K=H^(-1).                                            (1.3)
```

The word `R` is interval-alternating: in every adjacent two-letter
projection, long constant runs can occur only at the ends.

## 2. Splitting selected orbit runs

For a set `D` of positions, split its intersection with each old
`tau`-orbit into maximal consecutive runs.  Give every run a new label, and
join two run labels when an inherited AR arrow joins their selected
vertices.  Let `Q_D` be the word in these run labels.

The two-orbit ladder immediately gives

```text
Q_D is interval-alternating,       K_(Q_D)=K_DD.          (2.1)
```

Suppose now that the old-label `D`-subword of `R` is Coxeter-reduced.  First
join every two run labels whose old labels are adjacent, even when no
selected arrow joins the particular runs.  Sending each run generator to
its old generator defines a Coxeter-group homomorphism.  The run word maps to
the old reduced word of length `|D|`, so its source element also has length
`|D|` and the run word is reduced in this complete blow-up graph.

Delete the nonactual added edges one at a time.  The two corresponding run
intervals are separated in the unique ladder order.  Use the elementary
separated-edge lemma:

> If all occurrences of `a` precede all occurrences of `b`, deleting the
> edge `a--b` from a simply-laced Coxeter graph preserves reducedness of the
> word.

Indeed, write the word as `uv`, with no `b` in `u` and no `a` in `v`.
Prefix roots inside `u` do not change.  A root computed inside `v` has zero
`a`-coordinate.  Deleting `a--b` therefore leaves that computation unchanged;
after applying `u`, either its `b`-coordinate is positive, which prevents the
real root from being negative, or the changed Cartan entry is never sampled.
Every prefix root remains positive.

Deleting all spurious separated edges proves

```text
old D-subword reduced  =>  Q_D reduced.                 (2.2)
```

## 3. The interval word-mesh lemma

### Lemma

For every interval-alternating word `Q`,

```text
Q is reduced  iff  K_Q^(-1)>=0.                          (3.1)
```

If the word first becomes nonreduced at position `q`, column `q` of the
inverse has a negative entry in a row which is a first occurrence of its
label.

### 3.1 Reduced words give nonnegative inverses

Put

```text
beta_q=s_(j_1)...s_(j_(q-1))(alpha_(j_q)).               (3.2)
```

For consecutive occurrences `p<q` of a label `i`, reflection telescoping
gives

```text
beta_p+beta_q
 =sum_(p<r<q, j_r adjacent to i) beta_r.                 (3.3)
```

Interval alternation makes the right side exactly the word-mesh middle.  At
a first occurrence of `i`, subtracting the last earlier occurrence of every
neighbor from the corresponding telescope leaves

```text
alpha_i + sum_(earlier nonlast neighbor r) beta_r.       (3.4)
```

If `Q` is reduced, every `beta_q` is a positive root.  Their heights are
therefore positive; (3.3) gives zero mesh defect at repeated positions and
(3.4) gives strictly positive defect at first positions.  The height vector
is a positive right additive function on the local word mesh.

The local word quiver is a translation quiver.  If `p<q` are consecutive
`i`'s and `r` is a neighboring occurrence between them, interval alternation
makes `r` unique, and the local rule gives the paired arrows

```text
p->r  iff  r->q.
```

Its mesh category is therefore a finite `tau`-category.  Iyama's theorem
that a positive right additive function makes such a category strict is the
one specialized black box retained here.  Exact strict mesh sequences give

```text
H_Q K_Q=I,
```

where `H_Q` is the Hom-dimension matrix of the mesh category.  Thus
`K_Q^(-1)=H_Q>=0`.

### 3.2 A first cancellation gives a negative entry

Let `q` be the first bad position, let `K_0` be the mesh of the preceding
reduced prefix, and let `p` be the preceding occurrence of `j_q`.  The
cancellation root `beta_q` is negative.  The label must have occurred before:
otherwise earlier reflections lie in the parabolic omitting that label and
leave its simple-root coefficient equal to one.

Let `h` be the part of the new inverse column above the diagonal.  Block
inversion and (3.3) give

```text
K_0 h=sum_(r in middle(q))e_r-e_p.                       (3.5)
```

Let `ell_r=height(beta_r)>0` on the prefix and put

```text
b^T=ell^T K_0.
```

Equations (3.3)--(3.4) say that `b>=0` and that it is supported on first
occurrences.  Pairing (3.5) with `ell` gives

```text
b^T h=height(beta_q)<0.                                  (3.6)
```

Hence a first-occurrence coordinate of `h` is negative.  This proves the
converse in (3.1).

For the full AR word, (1.3) gives `K_R^(-1)=H>=0`; (3.1) therefore proves
that `R` itself is reduced.  Combining (2.1)--(2.2) with the forward half of
(3.1) gives the only selected-support positivity needed later:

```text
old D-subword reduced  =>  K_DD^(-1)>=0.                (P)
```

The stronger coefficientwise polynomial version of `(P)` is true, but it is
not needed for the rank-polynomial theorem and is omitted from the simplified
dependency chain.

## 4. Complementary bases and their row recurrence

For `D subset {1,...,N}`, define

```text
M_D e_j = K e_j  if j in D,
M_D e_j = e_j    if j notin D.                           (4.1)
```

Both `K` and `M_D` are upper unitriangular.  Write

```text
psi_a(x)=(M_D^(-1))_(a,x).
```

The equation `M_D^(-1)M_D=I` gives the exact recurrence

```text
psi_a(x)=delta_(a,x)                       if x notin D,

psi_a(x)=delta_(a,x)
          +sum_(r in middle(x))psi_a(r)
          -psi_a(p(x))                     if x in D,     (4.2)
```

with the last term omitted at a first occurrence.  Thus a selected position
performs the local simple reflection, while an unselected position resets
its orbit coordinate to zero, except at the start `a`.

After rows and columns are ordered as `(D^c,D)`, block inversion gives

```text
M_D^(-1) = [ I  -K_(D^c,D)K_DD^(-1) ]
             [ 0          K_DD^(-1) ].                  (4.3)
```

Formula (4.2), rather than the historical block names, is enough for the
remaining proof.

## 5. The only transport statement needed

Use the honest Coxeter root walk which starts with `alpha_(i_a)` and reflects
at the selected positions after `a`.  Suppose it first cancels at a selected
position `x`: immediately before `x` it is `alpha_(i_x)` and immediately
afterward it is `-alpha_(i_x)`.

### First-cancellation identity

There are unselected positions `e` with `a<e<x` and positive integers `c_e`
such that

```text
psi_a(x)=-1-sum_e c_e psi_e(x).                          (5.1)
```

### Proof, including the corrected output term

Compare the pruned recurrence (4.2) with the honest root walk.  At an
unselected occurrence `e`, the pruned walk erases the honest coordinate
`c_e`.  At a selected occurrence whose actual mesh window misses an adjacent
orbit, the pruned walk omits the corresponding honest coordinate; call their
sum `d_p`.

For two sequences of linear operators `P_r,T_r`, use

```text
P_m...P_1-T_m...T_1
 =sum_r P_m...P_(r+1)(P_r-T_r)T_(r-1)...T_1.            (5.2)
```

Applied to the pruned and honest walks, (5.2) gives at the output `x`

```text
psi_a(x)=honest_a(x)
 -sum_(unselected e<x)c_e psi_e(x)
 -sum_(mask p<x)d_p psi_p(x)
 -d_x.                                                   (5.3)
```

The final `-d_x` is the mask created at the output itself and is the term
missing from the superseded display in the original synthesis.

At a first cancellation, every mask coefficient through `x` is zero.  By the
two-orbit ladder, a missing neighboring orbit lies wholly on one side of the
mesh window.  If it has not yet occurred, its coordinate was never activated.
If it has ended, its coordinate is frozen; a nonzero frozen coordinate is
impossible when the honest root reaches the simple root `alpha_(i_x)`.  At
the output, every adjacent coordinate is zero for the same reason.  Thus

```text
d_p=0 for every p<=x,                                   (5.4)
```

including `d_x`.  Before the first cancellation all honest roots are
positive, so every nonzero erased coordinate `c_e` is positive.  Finally
`honest_a(x)=-1`, and (5.3) reduces to (5.1).

The one-side assertion in (5.4) uses uniqueness of the two-orbit ladder and
therefore includes both the parallel and antiparallel exclusions.

## 6. Proof of the greedy complementary-basis theorem

For a reduced subword support `D`, call it **greedy-left** if its increasing
position sequence is lexicographically first among the reduced supports of
the same Coxeter element.

Strong Exchange gives two elementary consequences.

1. A reduced support `D` is greedy-left exactly when

   ```text
   {a} union D_(>a) is reduced for every a notin D.      (6.1)
   ```

   If this word is nonreduced, deleting the exchanged later letter replaces
   it by `a` and produces a lexicographically earlier support.  Conversely,
   the first new position in an earlier support gives such an exchange.
2. If `D` is nonreduced, some selected start `z` has a selected suffix which
   first cancels at a later selected position `x`.

### Greedy-left implies positivity

Assume `D` is greedy-left.  It is reduced, so `(P)` gives

```text
K_DD^(-1)>=0.                                            (6.2)
```

For every `a notin D`, (6.1) and `(P)` give a nonnegative inverse for the
principal mesh on `{a} union D_(>a)`.  Its first row is exactly row `a` of
`M_D^(-1)` on the later selected positions; earlier entries vanish by
triangularity.  Rows indexed by `D` form the block (6.2), and all other
unselected columns form the identity.  Hence

```text
M_D^(-1)>=0.                                             (6.3)
```

### Positivity forces reducedness and greediness

Assume (6.3).  Its `D x D` block is `K_DD^(-1)>=0`.

If `D` were nonreduced, choose an internal canceling start `z in D` and
output `x in D`.  Then `psi_z(x)>=0` by the nonnegative principal block.
Equation (5.1) forces some unselected event row to satisfy
`psi_e(x)<0`, contradicting (6.3).

Thus `D` is reduced.  If it were not greedy-left, (6.1) supplies an
unselected canceling start `a`.  In (5.1), either some event row is negative,
or every event row is nonnegative and then `psi_a(x)<=-1`.  Either alternative
contradicts (6.3).  Therefore `D` is greedy-left, proving (0.1).

## 7. Bruhat conclusion

The full word `R` is reduced and spells an element `w_A` of length `N` in
the possibly infinite Coxeter group `W(Delta)`.  By the closure theorem,

```text
D^c quotient-closed iff M_D^(-1)>=0.
```

Equation (0.1) therefore gives

```text
quotient-closed complements = greedy-left reduced supports. (7.1)
```

For `A^op`, the AR word is the reverse word and the mesh matrix is `K^T`,
after reversing the order.  Greedy-left in the reverse word is greedy-right
in `R`, so

```text
submodule-closed complements = greedy-right reduced supports. (7.2)
```

The Coxeter subword property identifies the elements admitting reduced
supports in `R` with the Bruhat interval `[e,w_A]`.  Each `u<=w_A` has one
greedy-left and one greedy-right support, both of size `ell(u)`.  Taking
complements gives

```text
R_Q(A;q)=R_S(A;q)=sum_(u<=w_A) q^(N-ell(u)),             (7.3)
```

with the explicit bijection

```text
ind A-left_R(u)  ->  ind A-right_R(u).                   (7.4)
```

Disconnected algebras follow by products.

## 8. Why the remaining machinery cannot be removed cleanly

The attempted simplifications stop at (5.1) for precise reasons.

1. **Run splitting cannot detect old-label folding.**  In the hereditary
   `A3` word

   ```text
   R=(1,2,3,1,2,1),
   ```

   take `D={1,6}`.  The old word is `s_1s_1` and is nonreduced, but its two
   selected vertices are distinct split runs and `K_DD=I`.  The kept
   occurrence at position 4 gives

   ```text
   (K_(D^c,D)K_DD^(-1))_(4,6)=1,
   ```

   so `M_D^(-1)` has the required negative entry.  Pure split-word exchange
   misses it; first-cancellation transport detects it.
2. **Fixed Coxeter roots lose edge death.**  In the actual word
   `(0,1,0,2,0)`, selecting positions 2 and 5 gives `K_DD=I`, while a fixed
   old-graph reflection retains a stale `1--0` coordinate.  Here the output
   mask is nonzero away from cancellation, so deleting `-d_x` from (5.3) is
   false.
3. **Direct pivot induction reproduces the sign problem.**  Appending a mesh
   column gives a difference of nonnegative preceding columns.  No sign is
   visible until one supplies either Iyama strictness or the cancellation
   invariant.
4. **Positive distinguished subexpressions select the greedy support but do
   not control the occurrence-lattice inverse.**  The root configuration has
   rank `|Delta_0|`, whereas `M_D` has one coordinate for every AR object;
   edge birth/death and split-run folding are lost.  Known greedy-facet
   formulations also do not by themselves cover the possibly infinite
   Coxeter group here.
5. **A single cosmetic mega-lemma is not shorter.**  Keeping the AR-to-word
   and interval-word statements separate exposes exactly where
   representation theory ends and pure Coxeter combinatorics begins.

Thus the saturated short proof retains local ladders, one use of Iyama
strictness for interval meshes, and the specialized first-cancellation
identity.  Removing any of these recreates a known false shortcut or a longer
proof of the same assertion.

## 9. Minimal literature inputs

The compressed Coxeter half retains only the following imported facts.

- ASS, *Elements of the Representation Theory of Associative Algebras I*,
  Proposition IV.4.9, supplies the absence of multiple AR arrows in the
  present algebraically closed representation-finite scope:
  `references/derived/text/assem-simson-skowronski-elements-I.txt`, lines
  10204--10229.
- Iyama, *tau-Categories I*, says that the mesh category of a `tau`-species
  is a `tau`-category:
  `references/derived/text/iyama-tau-categories-i.txt`, lines 302--315.
- Iyama's right-additive-function theorem gives strictness:
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 403--405,
  454--467, and 555--557.
- Bjorner--Brenti, *Combinatorics of Coxeter Groups*, supplies the positive
  root/length criterion, Strong Exchange, and the Bruhat Subword Property:
  `references/derived/text/bjorner-brenti-combinatorics-coxeter-groups.txt`,
  lines 1208--1256, 2006--2010, and 5473--5485.

All other arguments in Sections 1--8 are proved there.  In particular, no
global repetition-quiver embedding, BGP admissibility, bounded braid sorting,
or positive-distinguished-subexpression theorem is imported.

## 10. Exact checks

A read-only exact enumeration verified (0.1) on all subsets of the words

```text
(1,2,1),              8 subsets, 6 positive bases;
(1,2,3,1,2,1),       64 subsets, 24 positive bases;
(0,1,0,2,0),         32 subsets, 18 positive bases.
```

In every case the positive bases were exactly the greedy-left reduced
supports.  The stored nonhereditary `D5` control again gives 840 on each
closure side and 492 compatible AR readings.  These computations check
conventions and the corrected interfaces; they are not proof inputs.

## Proposed ledger changes

- Replace the owner-visible `gamma1/gamma2/gamma3` dependency description by
  the greedy complementary-basis theorem (0.1), while retaining claims
  121--123 as its detailed proof lineage.
- Record that the proof of claim 124 needs only ungraded interval-mesh
  positivity; coefficientwise mesh grading is a stronger optional result.
- Retain both filed corrections as incorporated: antiparallel ladders in
  Section 1 and the output mask `-d_x` in Section 5.
- Record the failed simplification routes in Section 8 so that the campaign's
  saturation claim is checkable.
