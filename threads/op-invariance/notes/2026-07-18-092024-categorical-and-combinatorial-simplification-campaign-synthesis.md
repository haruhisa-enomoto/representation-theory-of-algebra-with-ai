Date: 2026-07-18T09:20:24+09:00
Agent: codex
Type: synthesis
Strand: representation-directed OP proof simplification
Campaign: categorical and combinatorial simplification campaign
Related strands: restricted Yoneda functors, rejective subcategories, Auslander--Reiten factors, Coxeter sorting, Bruhat order

# Categorical and combinatorial simplification of the representation-directed OP proof

## Outcome

The campaign found a materially simpler proof architecture for the
representation-directed graded OP theorem.  It does not remove every
calculation, but it separates the calculations that are only coordinates from
the one occurrence-sensitive calculation that still carries real information.

The principal advances are these.

1. The inverse Hom matrix is the Euler matrix of the simple functors in the
   Auslander functor category.  Its columns come from the projective
   resolutions induced by almost-split sequences; no numerical inversion is
   needed.
2. The complementary basis is the mixed basis consisting of representable
   functors at kept indecomposables and simple functors at deleted
   indecomposables.
3. Positivity in that mixed basis constructs an actual right adjoint to the
   kept subcategory.  A one-line counit and dimension argument then proves
   quotient closure.  This replaces the old Schur-complement converse,
   factor-category strictness argument, and two-sided Hom-rigidity lemma in the
   proof of claim 93.
4. If a selected Coxeter subword is reduced, the inverse principal mesh matrix
   is the Hom matrix of the actual ideal factor of `mod A` by the omitted
   indecomposables.  The only possible mismatch is the explicit zero-middle
   factor mesh, and reducedness excludes it.
5. Quotient-closed complements admit a direct categorical description as
   prescribed right-cancellation sequences.  Their feasible sets form a
   supersolvable antimatroid in a Hom-compatible order, by a direct trace
   argument.
6. Armstrong's sorting theory supplies the standard Coxeter language, the
   left-descent algorithm, the supersolvable-antimatroid structure, and the
   Bruhat enumeration.  The final Bruhat layer is completely discrete.
7. The greedy-support bridge can be written as a signed path calculation with
   a canonical rightmost failure witness.  One global first-divergence identity
   remains load-bearing.  A pure selected-subword, heap, PDS, or `0`-Hecke
   argument loses the omitted occurrence that carries this witness.

Thus claim 125 remains a correct independent result but is no longer needed
for claim 93 or claim 124.  The auxiliary coefficientwise graded word-mesh
inverse from claim 122 is also not needed for OP: only its ungraded reduced-word
consequence and a scalar positive additive function are used.

## Scope and conventions

Let `A` be a basic finite-dimensional representation-directed algebra over an
algebraically closed field `k`.  Write

```text
C = add(ind A) = mod A
```

where the equality means equality up to choosing one representative of each
indecomposable and then closing under finite direct sums and summands.  Choose
a Hom-compatible order

```text
X_1 < X_2 < ... < X_N,
```

so `Hom_A(X_j,X_i)=0` for `j>i`.  Put

```text
H_(X,Y) = dim_k Hom_A(X,Y),       K = H^(-1).
```

For `E subset ind A`, write `D=(ind A)-E` and `B=add E`.  Quotient closure
always means closure under quotients of finite direct sums, not only quotients
of one indecomposable.

The orbit word `R` records at position `i` the old `tau`-orbit of `X_i`.  The
simple graph on orbit labels joins two labels when the corresponding orbits
are connected by irreducible maps.  The local AR geometry says that the arrows
between two adjacent orbits alternate along one maximal two-orbit pattern;
this is the only meaning needed from the older internal term “ladder.”

## 1. Inventory of the old linear algebra

| Old step | Coordinate input | Mathematical output | Campaign verdict |
|---|---|---|---|
| `K=H^(-1)` | invert the full Hom matrix | AR mesh columns | Fully categorical: projective resolutions of simple functors |
| `M_D` and `M_D^(-1)` | replace deleted identity columns by mesh columns | closure predicate | `M_D` is the mixed representable/simple basis; positivity is effectivity in that basis |
| `U=A_E^(-1)B` | solve the kept block | formal trace multiplicities | Replaced by representability of restricted Yoneda functors and an actual right adjoint |
| `S=F-CA_E^(-1)B` | Schur complement | factor Hom dimensions and converse closure | Full factor block is unnecessary in the converse; the projective-wall sum gives the needed dimension inequality |
| Claim 125 | transpose mesh identity | turn incoming Hom dominance into outgoing dominance | Removed from the OP proof; retained as an independent lemma |
| `K_DD^(-1)>=0` | invert a principal mesh block | reducedness/positive multiplicities | For reduced `D`, realized as actual Hom dimensions in `C/[E]`; scalar root heights still prove strictness |
| `K_DD(t)^(-1)>=0` | graded word-mesh inversion | coefficientwise refinement | Not load-bearing for OP; retain only as the independent strengthening in claim 122 |
| complementary-basis recurrence | entrywise triangular solve | greedy-left support | Reorganized as signed occurrence paths; one first-divergence identity remains |
| Bruhat sum | subword enumeration | rank formula | Fully discrete via Armstrong sorting and the Bruhat subword property |
| transpose/opposite | matrix transpose and order reversal | submodule side | Categorical duality plus reversal of the sorting word |

## 2. The inverse Hom matrix is an Auslander-functor Euler matrix

Let `mod C` denote the category of finitely presented contravariant functors
from `C` to finite-dimensional vector spaces.  For an indecomposable `X`, put

```text
P_X = Hom_A(-,X),
S_X = P_X / rad_C(-,X).
```

For a nonprojective `X`, the almost-split sequence

```text
0 -> tau X -> theta X -> X -> 0
```

gives the exact minimal projective resolution

```text
0 -> P_(tau X) -> P_(theta X) -> P_X -> S_X -> 0.       (2.1)
```

At a projective module `P`, the boundary resolution is

```text
0 -> P_(rad P) -> P_P -> S_P -> 0.                      (2.2)
```

Consequently the class of `S_X` in the representable basis is

```text
[S_X] = [P_X]-[P_(theta X)]+[P_(tau X)]
```

with the evident boundary version.  Evaluating at `Z` gives

```text
dim S_X(Z) = delta_(Z,X).
```

Therefore the column matrix of the classes `[S_X]` in the basis `[P_X]` is
exactly `K`, and `HK=I` follows by evaluation.  This is not a relabelling of a
matrix inverse: the objects, maps, and exact resolutions producing every
column are explicit.

## 3. The mixed basis and a categorical closure theorem

Use the following basis of `K_0(mod C)`:

```text
P_X  for X in E,          S_Z  for Z in D.              (3.1)
```

In the representable basis, its column matrix is exactly

```text
M_D e_X = e_X       (X in E),
M_D e_Z = K e_Z     (Z in D).                           (3.2)
```

Thus `M_D^(-1)>=0` says precisely that every representable has an effective
mixed expansion

```text
[P_Y] = sum_(X in E) u_X(Y)[P_X]
      + sum_(Z in D) s_Z(Y)[S_Z],
u_X(Y),s_Z(Y) >= 0.                                    (3.3)
```

This interpretation fixes the formerly easy-to-reverse matrix orientation:
columns of `M_D^(-1)` are the coefficients of representables in the mixed
basis.

### 3.1 Effective restricted Yoneda classes are representable

The load-bearing categorical input is claim 118 in its self-contained form.
Suppose that, for every module `M`, the class of the restricted representable

```text
Hom_A(-,M)|_B
```

is a nonnegative combination of the representables `B(-,X)`, `X in E`.
Then the restricted functor itself is projective and hence representable:

```text
Hom_A(-,M)|_B ~= B(-,r_E(M))                            (3.4)
```

for an object `r_E(M)` of `B` with the prescribed multiplicities.

The proof is by induction through a Hom-minimal object `X` of `E`.  After the
other objects have been handled, let `T->M` represent the restriction to
`E-{X}` and let `K_M` be its kernel.  If `Hom_A(X,K_M)` were nonzero, choose an
indecomposable summand `Z` detected by `X` and pass from `T` to `T/Z`.
Effectivity forces

```text
dim Hom_A(X,T/Z) >= dim Hom_A(X,T).
```

The exact sequence `0->Z->T->T/Z->0` then gives
`Ext_A^1(X,Z)!=0`.  AR duality supplies a nonzero stable map `Z->tau X`.
Together with `X->Z` and the two nonzero maps through a summand of the
almost-split middle term from `tau X` to `X`, this is an oriented cycle of
nonisomorphisms.  Representation-directedness excludes it.  Hence
`Hom_A(E,K_M)=0`, and the missing maps from `X` complete the representing
object.

This proof uses kernels, quotients, AR duality, and directedness.  It uses
neither claim 93 nor claim 125, so the new use of claim 118 is noncircular.

Because restricted Yoneda is a functor and Yoneda identifies `B` with the
projectives of `mod B`, the representing objects assemble functorially into a
right adjoint

```text
r_E : C -> B
```

to the inclusion.  Write its counit as

```text
epsilon_M : r_E(M) -> M.                               (3.5)
```

It induces an isomorphism on `Hom_A(B,-)`, and its image is the full trace of
`B` in `M`.  Unlike the old formal trace object, `r_E(M)` and `epsilon_M` are
actual categorical data.

### 3.2 The dimension-wall argument

Restricting (3.3) to `B` kills every `S_Z`, `Z in D`, so (3.4) applies and

```text
r_E(Y) = direct sum_(X in E) X^(u_X(Y)).                (3.6)
```

Evaluate (3.3) at the indecomposable projective `A`-modules `P_i=e_iA`.
Since `S_Z(P_i)` is one exactly when `Z=P_i` and is zero otherwise,

```text
[P_i,Y]-[P_i,r_E(Y)] = s_(P_i)(Y)  if P_i in D,
[P_i,Y]-[P_i,r_E(Y)] = 0           if P_i in E.         (3.7)
```

For right modules, `[P_i,M]=dim_k(Me_i)`.  Summing (3.7) yields

```text
dim_k Y - dim_k r_E(Y)
  = sum_(P_i in D, P_i projective) s_(P_i)(Y) >= 0.     (3.8)
```

Now suppose an outside indecomposable `Y in D` were a quotient of an object
`B_0 in B`.  The epimorphism `B_0->Y` factors through the counit (3.5), so
`epsilon_Y` is epic.  Hence `dim r_E(Y)>=dim Y`, while (3.8) gives the reverse
inequality.  The counit is therefore an isomorphism, contradicting
`Y notin E`.

If a quotient of a finite direct sum of objects of `E` had an outside
indecomposable summand, projection onto that summand would give the forbidden
epimorphism.  This proves quotient closure in the required direct-sum-safe
sense.

### 3.3 The forward direction

If `E` is quotient-closed, the full trace `t_E(Y)` belongs to `B`, and its
inclusion into `Y` is the counit of the trace right adjoint.  It gives a
pointwise exact sequence

```text
0 -> P_(t_E(Y)) -> P_Y -> F_Y -> 0.                    (3.9)
```

The functor `F_Y` vanishes on `B`.  Since `mod C` has finite length, all its
composition factors are `S_Z` with `Z in D`.  Taking classes in (3.9) gives an
effective expansion (3.3).  Therefore

```text
E is quotient-closed  iff  M_D^(-1)>=0.                (3.10)
```

The proof of (3.10) contains no block inversion, no Schur-complement
realization, no factor strictness, and no two-sided Hom-rigidity argument.

### 3.4 A sharper numerical corollary

If the old block notation is retained,

```text
H = [ A_E  B ],      U=A_E^(-1)B,
    [ C    F ]       S=F-CU,
```

then the preceding converse uses only

```text
U >= 0
```

to construct `r_E`, and only the sum of the rows of `S` indexed by original
projective modules in `D` to obtain (3.8).  If `alpha_D` is the indicator of
those projectives, then

```text
E quotient-closed
iff U>=0 and alpha_D^T S>=0.                            (3.11)
```

The implication from right to left is the counit argument.  The converse
follows from (3.9), which in fact recovers all entries of `S` as nonnegative
composition multiplicities.  Thus full entrywise `S>=0` is stronger than the
amount of numerical information needed to prove closure.

The submodule statement is obtained by applying the result to `A^op`.
Projectives of `A^op` correspond to injectives of `A`, and the Hom-compatible
order is reversed.

## 4. Quotient closure as prescribed right cancellation

There is also a matrix-free categorical recognition of the feasible sets.
For an additive subcategory `T` and an indecomposable `X in T`, let

```text
f_T(X) = sum im(g),
```

where `g:Y->X` ranges over radical maps with `Y in T`.  Iyama calls removal of
`X` a right cancellation when `f_T(X)!=X`.  For a quotient-closed subcategory,
such a cancellation preserves quotient closure.

Let

```text
D={d_1<...<d_r},       E=(ind A)-D,
C_(j-1)=add(E union {X_(d_j),...,X_(d_r)}).
```

Then

```text
E is quotient-closed
iff every removal X_(d_j) from C_(j-1) is a legal right cancellation.  (4.1)
```

For the forward direction, later objects have no maps into `X_(d_j)`.  Hence
`f_(C_(j-1))(X_(d_j))` is the trace from `E`, together with images of radical
endomorphisms of `X_(d_j)`.  If this sum were all of `X_(d_j)`, pass to the
quotient by the trace from `E`.  The quotient would satisfy `Q=QJ`, where `J`
is the radical of the local endomorphism ring of `X_(d_j)`.  Nakayama's lemma
gives `Q=0`; thus `X_(d_j)` would be a quotient of a finite direct sum from
`E`, contradicting quotient closure.  Every removal is therefore legal.

Conversely, start with `mod A`, which is quotient-closed.  Iyama's right
cancellation theorem preserves quotient closure at every legal removal, so
the final category `add E` is quotient-closed.

This also gives a direct categorical proof of a stronger order property.  Let

```text
F_Q={D : (ind A)-D is quotient-closed}.
```

If `D_1,D_2 in F_Q`, `D_2` is not contained in `D_1`, and
`x=min(D_2-D_1)`, then

```text
D_1 union {x} in F_Q.                                  (4.2)
```

Indeed, every earlier object which can map into `X_x` and which remains after
deleting `D_1` also remains after deleting `D_2`, by minimality of `x`.
If the radical trace filled `X_x`, the same Nakayama argument would make
`X_x` a quotient of the quotient-closed complement of `D_2`, a contradiction.
Thus removing `X_x` is a legal right cancellation.  Formula (4.2) says that
the deleted sets form a supersolvable antimatroid in the Hom-compatible order.

This is the categorical counterpart of Armstrong's Coxeter sorting
antimatroid.  It does not by itself identify the two families; that
identification is the remaining occurrence-sensitive bridge.

## 5. Reduced principal meshes are actual factor Hom spaces

Assume the old-label subword selected by `D` is Coxeter-reduced, and form the
actual ideal factor

```text
C_D = C/[add E].                                       (5.1)
```

Then, in the induced order on `D`,

```text
dim_k Hom_(C_D)(X,Y) = (K_DD^(-1))_(X,Y).              (5.2)
```

This is stronger than saying that an artificial mesh category has that Hom
matrix.

Iyama's factor theorem makes `C_D` a finite `tau`-category.  Its AR diagram is
obtained by deleting the omitted vertices.  There is one possible correction
to the principal mesh: `tau X` and `X` may both survive while every summand of
the old middle term `theta X` is killed.  Then `X` becomes projective in the
factor, so the factor mesh drops the translation term which `K_DD` retains.

This zero-middle correction is impossible for reduced `D`.  The positions of
`tau X` and `X` are consecutive occurrences of the same orbit label `i`.
The alternating two-orbit arrow pattern says that every intervening occurrence
whose label is adjacent to `i` is a summand of `theta X`.  If all those middle
terms are omitted, every selected intervening letter commutes with `s_i`.
The selected word therefore contains

```text
s_i (commuting selected letters) s_i,
```

which commutes to adjacent `s_i s_i` and shortens by two.  This contradicts
reducedness.  Thus the factor mesh is exactly `K_DD`.

Split `D` into maximal consecutive pieces along the old `tau`-orbits.  The
resulting interval-alternating split word is reduced.  If `beta_x` is its
inversion root, the positive integer

```text
h_x = height(beta_x)
```

satisfies the mesh equality at every nonprojective factor vertex and a strict
positive boundary inequality at every factor-projective vertex.  It is
therefore a positive right additive function on `C_D`.  Iyama's theorem makes
`C_D` strict.  Its simple functors now have exact mesh resolutions, and
evaluation gives

```text
H(C_D) K_DD = I,
```

which proves (5.2).

The scalar root-height argument is residual discrete linear algebra.  The old
coefficientwise polynomial inverse `K_DD(t)^(-1)` is not needed here or later
in the OP proof.

### 5.1 Boundary controls

The distinction between the inherited full subcategory and the factor is
essential.  In the running nonhereditary example, for

```text
D={S_3,M_23,M_234},
```

one has

```text
H_DD = [1 1 1]          K_DD^(-1) = [1 1 0]
       [0 1 1]                       [0 1 1].
       [0 0 1]                       [0 0 1]
```

The map from `S_3` to `M_234` becomes zero in the factor because it factors
through an omitted arm; the surviving one-arm mesh relation kills the
length-two path.  Thus `K_DD^(-1)` records factor Hom, not inherited Hom.

For the zero-middle selection `D={S_3,M_234}`, the word is `s_2s_2` and

```text
K_DD^(-1) = [1 -1],       H(C_D)=I_2.
              [0  1]
```

This is exactly the nonreduced anomaly excluded above.

The inward-`D4` mesh with middle `9+10+11` has the same discriminator.  Keeping
only the two ends produces the negative two-by-two inverse and a semisimple
factor; keeping one middle vertex gives

```text
K_DD^(-1) = [1 1 0]
             [0 1 1],
             [0 0 1]
```

which is the actual factor-Hom matrix.  These small calculations also show why
the zero-middle case must be stated explicitly.

The full campaign battery produced no contrary case.  Fork `A3` distinguishes
effective restriction from the projective-wall inequality; the nonhereditary
example and `D4` distinguish inherited Hom from factor Hom and isolate the
zero-middle case.  The existing crossing, double-fork, and nonhereditary `D5`
certificates continue to test the full closure/sorting interfaces.  Lollipop
and its opposite contain an oriented cycle in their irreducible graph, so they
are robustness controls outside the representation-directed theorem, not
instances of (5.2).  A scratch all-subset crossing check found no reduced
zero-middle case or factor-Hom mismatch, but it is not admitted as separate
computational evidence because no durable checker was retained.

## 6. Armstrong sorting and the residual signed path lemma

Let `R=(i_1,...,i_N)` be the reduced full orbit word.  For a position set `D`
and any position `a`, put

```text
C_a = {a} union {d in D : d>a}.                        (6.1)
```

Armstrong's sorting algorithm scans `R` from left to right and takes a letter
exactly when it is a left descent of the current group element.  His
recognition criterion gives

```text
D is the lexicographically first reduced support of its product
iff C_a is reduced for every position a.                (6.2)
```

For selected `a`, this just says every suffix of a reduced word is reduced;
for omitted `a`, it is Armstrong's no-earlier-left-descent condition.  His
theorem also says that these sorted position sets form a supersolvable
antimatroid.  Thus sections 4 and 6 identify the categorical and Coxeter
families as two supersolvable antimatroids on the same ordered ground set.

The exact bridge can be made more transparent than the old row recurrence.
Make a directed occurrence network as follows.  An edge entering a selected
position comes with weight `+1` from the appropriate intervening adjacent
orbit occurrences and weight `-1` from the preceding occurrence of the same
orbit; no edge enters an unselected position.  If `A_D` is its strictly upper
triangular weighted adjacency matrix, then

```text
M_D = I-A_D,
M_D^(-1)=I+A_D+...+A_D^(N-1).                           (6.3)
```

Hence `(M_D^(-1))_(a,x)` is the signed sum of directed occurrence paths from
`a` to `x`.  Every path starting at `a` stays in `C_a`, and the induced
network there is the principal word mesh.  Therefore

```text
(M_D^(-1))_(a,x)=(K_(C_a,C_a)^(-1))_(a,x).             (6.4)
```

If every `C_a` is reduced, section 5 realizes the right side as a factor-Hom
dimension, proving mixed-basis positivity.

If (6.2) fails, choose the rightmost position `a` for which `C_a` is
nonreduced.  Then `D_(>a)` is reduced, and adjoining `a` has a first Coxeter
cancellation at a selected position `x`.  Comparing the full Coxeter root walk
with the pruned occurrence network at their first divergence gives

```text
(M_D^(-1))_(a,x)
 = -1 - sum_(a<e<x, e notin D) c_e (M_D^(-1))_(e,x),
c_e>0.                                                  (6.5)
```

The alternating two-orbit arrow geometry makes the missing-neighbor terms at
the output vanish.  Rightmostness of `a` makes every `C_e` in (6.5) reduced,
so every remaining path sum is nonnegative by (6.4).  Thus

```text
(M_D^(-1))_(a,x) <= -1.                                (6.6)
```

This gives a canonical negative witness and treats nonreduced and reduced but
nongreedy supports uniformly.

The conceptual improvement is real: (6.3) is a path enumeration, (6.2) is a
standard sorting criterion, and (6.5) identifies the one exact defect.  But
(6.5) is still load-bearing.  It is the residual first-divergence identity,
not a consequence of generic antimatroid theory.

The omitted occurrence cannot be discarded.  In fork `A3`, a selected set
whose first and last letters are retained can have `K_DD=I`, while an omitted
middle occurrence supplies a single weight `-1` path and hence the negative
entry.  A model using only the selected principal block, a fixed root
configuration, a PDS, or a `0`-Hecke state deletes this witness.  This explains
the earlier failures of selected-block folding and bounded braid moves.

## 7. The Bruhat and opposite layers are purely discrete

For a reduced word `R` spelling `w_A`, the Bruhat subword property says that
the group elements which occur as reduced subwords of `R` are exactly the
interval

```text
[1,w_A].
```

Armstrong sorting selects exactly one lexicographically first support for each
element of this interval.  Sections 3 and 6 identify those supports with the
complements of quotient-closed subcategories.  Therefore

```text
R_Q(A;q) = sum_(u<=w_A) q^(N-length(u)).                (7.1)
```

For `A^op`, vector-space duality exchanges quotients with submodules, reverses
the Hom-compatible order, and reverses the orbit word.  Sorting the reversed
word and then reversing the selected positions gives the colexicographically
maximal, or right-sorted, support in `R`.  Thus

```text
R_S(A;q) = sum_(u<=w_A) q^(N-length(u)),                (7.2)
```

and the left-sorted to right-sorted support map is the explicit
size-preserving bijection.  No matrix calculation belongs to this layer.

Armstrong, *The sorting order on a Coxeter group*, supplies the sorting
algorithm, recognition criterion, commutation invariance, and antimatroid
theorem.  Oppermann--Reiten--Thomas, *Quotient closed subcategories of quiver
representations*, is the hereditary antecedent.  Iyama, *Rejective
subcategories of artin algebras and orders*, supplies the right-cancellation
language; Iyama's work on `tau`-categories supplies the additive-factor and
strictness results.  Full bibliographic decoration is unnecessary here.

## 8. Simplified proof pipeline

The representation-directed OP proof can now be organized as follows.

1. Read the simple orbit graph and full word `R` from the AR diagram.  The
   alternating two-orbit arrow patterns give the interval-alternating word
   mesh.
2. Use the simple-functor resolutions (2.1)--(2.2) to identify the mesh matrix
   categorically.  Since the full inverse is the actual Hom matrix, the
   interval-word reducedness criterion makes `R` reduced.
3. For a deleted set `D`, interpret the complementary basis as the mixed basis
   (3.1).  Section 3 proves that its positive cone is exactly quotient closure.
4. Armstrong's criterion reduces sortedness to reducedness of all `C_a`.
   For reduced `C_a`, section 5 turns the needed coefficient into an actual
   factor-Hom dimension.  For the rightmost nonreduced `C_a`, (6.5) gives the
   canonical negative witness.  Hence quotient-closed complements are exactly
   the left-sorted supports.
5. Apply the Bruhat subword property to obtain (7.1).  Apply duality and word
   reversal to obtain (7.2) and the explicit bijection.

This architecture removes from the main proof:

- block inversion and Schur-complement manipulation;
- the formal-trace realization problem;
- claim 125 and the incoming-to-outgoing Hom comparison;
- factor-category strictness for an arbitrary candidate `E`;
- the coefficientwise graded word-mesh inverse;
- the ad hoc definition of greedy support.

It retains:

- exact AR sequences and AR duality in the effective-realization theorem;
- the local two-orbit arrow geometry;
- scalar Coxeter root heights to make reduced factors strict;
- the occurrence-sensitive first-divergence identity (6.5);
- the standard Bruhat subword theorem.

## 9. Exact residual and campaign stop

The natural next target for a completely matrix-free proof is the following.

> Construct the right adjoint `r_E` and prove `dim r_E(Y)<=dim Y` directly
> from Armstrong's left-descent scan, using actual AR morphisms, without first
> computing the mixed-basis path coefficients.

Equivalently, construct from the first Coxeter cancellation an actual
epimorphism from the current kept category onto the cancelled indecomposable,
and conversely read a first cancellation from every illegal right removal.
This would identify the categorical and Coxeter antimatroids by their minimal
forbidden extensions.

The campaign did not find such a construction.  The exact obstruction is not
ordinary reducedness: the witness can sit at an omitted repeated occurrence
which disappears from the selected principal block.  The signed reset term in
(6.5) remembers it.  Pure heaps, selected-block PDS, `0`-Hecke states, bounded
braid moves, and fixed root configurations all forget some part of that data.

This is a resolved checkpoint rather than an assertion of impossibility.
There is now a substantial categorical simplification, a categorical
realization of principal positivity, a standard discrete formulation of the
Bruhat layer, and one precisely isolated residual identity.  No further active
route in the campaign presently offers a genuinely different mechanism.

## Proposed ledger changes

- Add a durable claim for the mixed representable/simple basis, the
  restricted-Yoneda right adjoint, the projective-wall counit argument, the
  sharpened criterion (3.11), and the prescribed right-cancellation/supersolvable
  antimatroid theorem.
- Add a durable claim that every Coxeter-reduced selected set has
  `H(C/[E])=K_DD^(-1)`, with the zero-middle boundary characterized exactly.
- Update claim 93 so its preferred converse uses the new categorical closure
  theorem, and remove claim 125 from its logical dependencies.  Retain claim
  125 as a correct independent lemma.
- Update claim 123 with Armstrong sorting and the signed occurrence-path proof,
  recording (6.5) as the exact residual calculation.
- Record that claim 122's coefficientwise graded inverse is an independent
  strengthening, not load-bearing for claim 124.
- Close the active simplification campaign at this resolved checkpoint.  The
  theorem remains `proved/agent`, independently reproved; no owner-check status
  is inferred.
