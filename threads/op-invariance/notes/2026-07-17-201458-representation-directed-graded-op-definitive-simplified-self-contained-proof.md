Date: 2026-07-17T20:14:58+09:00
Agent: codex
Type: proof
Strand: representation-directed OP proof simplification
Campaign: complete proof-simplification campaign
Related strands: Hom-matrix closure, AR orbit words, Coxeter cancellation

# Representation-directed graded OP: definitive simplified self-contained proof

## Status and starting point

This note proves the following theorem at `proved/agent` status.  The proof has
been independently audited, but it has not been checked by the owner and is
not claimed as a literature theorem.

This definitive version supersedes
`2026-07-17-195822-representation-directed-graded-op-simplified-self-contained-proof.md`
and its first corrected replacement
`2026-07-17-201108-representation-directed-graded-op-corrected-simplified-self-contained-proof.md`.
The first draft used ordinary lexicographic maximality where reversal requires
colexicographic maximality and left two operator constructions implicit.  The
first replacement repaired those points but conflated label-matched transpose
coordinates with the subsequently reversed order in one display.  All four
presentation issues are repaired here; the theorem and proof mechanism are unchanged.

> **Theorem.** Let `A` be a basic finite-dimensional
> representation-directed algebra over an algebraically closed field `k`.
> Put `Omega=ind(mod A)` and `N=|Omega|`.  There are a finite simple graph
> `Delta`, its Coxeter group `W(Delta)`, and a reduced word `R` of length `N`
> spelling an element `w_A`, such that
>
> ```text
> R_Q(A;q)=R_S(A;q)=sum_(u<=w_A) q^(N-ell(u)).            (0.1)
> ```
>
> Here `<=` is Bruhat order.  Quotient-closed subcategories are the
> complements of the greedy-left reduced supports of the elements
> `u<=w_A`; submodule-closed subcategories are the complements of their
> greedy-right supports.  Matching the two supports of the same `u` gives an
> explicit size-preserving bijection.

All modules are finite-dimensional **right** `A`-modules.  The general OP
conjecture for arbitrary representation-finite algebras remains open.

The external results used as black boxes are stated precisely in Section 9.
Everything else needed for the theorem is proved below.

## 1. Definitions and the proof in three links

The algebra `A` is representation-directed if it is representation-finite and
there is no cycle of nonzero nonisomorphisms between indecomposable modules.
For `C subset Omega`, write `add C` for finite direct sums of objects of `C`
and their summands.  The subset `C` is **quotient-closed** when every
indecomposable summand of every quotient of an object of `add C` again lies in
`C`.  Equivalently,

```text
ind Fac(add C)=C.
```

Submodule-closed is defined dually.  The two rank polynomials are

```text
R_Q(A;q)=sum_(C quotient-closed) q^|C|,
R_S(A;q)=sum_(C submodule-closed) q^|C|.
```

Choose an order on `Omega` compatible with nonzero maps: if `X` and `Y` are
distinct and `Hom_A(X,Y)!=0`, place `X` before `Y`.  Such an order exists by
directedness.  Put

```text
H_(X,Y)=dim_k Hom_A(X,Y),             K=H^(-1).          (1.1)
```

For a kept set `E subset Omega`, put `D=Omega-E`.  Define the
**complementary-basis matrix** `M_D` by

```text
M_D e_j=e_j       if j in E,
M_D e_j=K e_j     if j in D.                             (1.2)
```

The whole proof is the following chain.

```text
E quotient-closed
  iff M_D^(-1)>=0
  iff D is the greedy-left reduced support of the Coxeter element it spells.
                                                               (1.3)
```

The first equivalence is representation theory; the second is Coxeter
combinatorics encoded by the Auslander--Reiten quiver.  Applying (1.3) to
`A^op` transposes the Hom matrix and reverses the word, so greedy-left becomes
greedy-right.  Finally, the Bruhat Subword Property says that the elements
spelled by reduced subwords of `R` are precisely `u<=w_A`.  A support for `u`
has `ell(u)` positions, while its kept complement has size

```text
N-ell(u).                                                (1.4)
```

This proves (0.1) once the two equivalences in (1.3) are established.

## 2. Preview: the complete `A2` example

Use the right-module convention in which the displayed quiver is

```text
1 -> 2.
```

Write

```text
a=S_1=(k -> 0),
b=S_2=(0 -> k)=P_2,
x=P_1=(k --1-> k).
```

The unique almost-split sequence is

```text
0 -> b -> x -> a -> 0,                                  (2.1)
```

and the Hom-compatible order is `(b,x,a)`.  Thus

```text
H=[1 1 0],          K=[1 -1  1].
  [0 1 1]            [0  1 -1]
  [0 0 1]            [0  0  1]                          (2.2)
```

There are two Auslander--Reiten translation orbits: `{b,a}`, since
`tau a=b`, and `{x}`.  Labelling them by `s_2,s_1`, the full word is

```text
R=s_2 s_1 s_2=w_0 in W(A2).                              (2.3)
```

For a fixed reduced word, the greedy-left support of an element is the
lexicographically first position set spelling it.  The **greedy-right** support
is the colexicographically maximal support: compare the largest positions first,
then the next largest.  Equivalently, reverse the word and the position set and
take greedy-left there.

| `u` | `ell(u)` | greedy-left | greedy-right | quotient-closed complement | submodule-closed complement |
|---|---:|---|---|---|---|
| `e` | 0 | `empty` | `empty` | `{a,b,x}` | `{a,b,x}` |
| `s_2` | 1 | `{1}` | `{3}` | `{x,a}` | `{b,x}` |
| `s_1` | 1 | `{2}` | `{2}` | `{b,a}` | `{b,a}` |
| `s_2s_1` | 2 | `{1,2}` | `{1,2}` | `{a}` | `{a}` |
| `s_1s_2` | 2 | `{2,3}` | `{2,3}` | `{b}` | `{b}` |
| `w_0` | 3 | `{1,2,3}` | `{1,2,3}` | `empty` | `empty` |

Indeed, quotient closure says `x in C => a in C`, while submodule closure
says `x in C => b in C`.  Therefore

```text
R_Q(A;q)=R_S(A;q)=1+2q+2q^2+q^3.                        (2.4)
```

The matrix also sees greediness.  The support `D={3}` spells `s_2` but is not
greedy-left.  Replacing only the third identity column by the third column of
`K` gives

```text
M_D^(-1)=[1 0 -1].
           [0 1  1]
           [0 0  1]                                     (2.5)
```

The negative entry says that its complement `{b,x}` is not quotient-closed:
`x` has the missing quotient `a`.

## 3. The common Auslander--Reiten matrix

Every nonzero endomorphism of an indecomposable is invertible.  Otherwise a
noninvertible endomorphism would be a directed cycle of length one.  Since
`k` is algebraically closed, the finite-dimensional division algebra
`End_A(X)` is `k`.  In a Hom-compatible order, `H` is therefore upper
unitriangular.  In particular, `K` is integral and every principal block of
`H` has determinant one.

Let `X` be nonprojective, and write its almost-split sequence as

```text
0 -> tau X -> theta X -> X -> 0.                         (3.1)
```

The right almost-split property says that for every indecomposable `Z`, the
cokernel of

```text
Hom(Z,theta X) -> Hom(Z,X)
```

is one-dimensional when `Z=X` and zero otherwise.  Hence

```text
H(e_X-[theta X]+e_(tau X))=e_X.                          (3.2)
```

For an indecomposable projective `P`, the right almost-split inclusion
`rad P -> P` similarly gives

```text
H(e_P-[rad P])=e_P.                                      (3.3)
```

Thus `K=H^(-1)` is exactly the AR mesh matrix:

```text
K e_X=e_X-[theta X]+e_(tau X)       if X is nonprojective,
K e_P=e_P-[rad P]                   if P is projective.  (3.4)
```

Applying the left almost-split property in (3.1), now to `Hom(-,Z)`, gives
the second identity

```text
H^T(e_X-[theta X]+e_(tau X))=e_(tau X).
```

Combining this with (3.4) yields the elementary but decisive symmetry

```text
K e_X=K^T e_(tau X)                  (X nonprojective).  (3.5)
```

## 4. Closure is complementary-basis positivity

We now prove the first equivalence in (1.3).

### 4.1 Matrix form

Order rows and columns as `(E,D)` and write

```text
H=[A  B],             U=A^(-1)B,
  [C  F]

S=F-CA^(-1)B.                                           (4.1)
```

Because `A` is upper unitriangular, no separate determinant condition is
needed.  Block inversion gives

```text
K_DD=S^(-1),             K_(E,D)=-U S^(-1).              (4.2)
```

By (1.2),

```text
M_D=[I  -U S^(-1)],       M_D^(-1)=[I U].
    [0     S^(-1)]                    [0 S]               (4.3)
```

Therefore it is enough to prove

> **Closure lemma.** `E` is quotient-closed if and only if `U>=0` and
> `S>=0`, entrywise.

### 4.2 Forward implication: use the full trace

For any module `Y`, define the full trace of `add E` in `Y` by

```text
t_E(Y)=sum_(X in E, f:X->Y) im f.                        (4.4)
```

Choose bases of the finite Hom spaces.  Then `t_E(Y)` is the image of a map
from a finite direct sum of objects in `E`.  If `E` is quotient-closed, the
trace belongs to `add E`; let `u_Y` be its multiplicity vector.

Every map `X->Y` with `X in E` factors uniquely through the inclusion
`t_E(Y)->Y`.  Hence

```text
A u_Y=B_Y,                 u_Y=U e_Y>=0.                 (4.5)
```

Every map through `add E` factors through the same trace.  Consequently, for
`X,Y in D`, the factor category

```text
Cbar=(mod A)/[add E]
```

has

```text
dim Hom_Cbar(X,Y)
 =H_(X,Y)-H_(X,E)u_Y
 =S_(X,Y)>=0.                                           (4.6)
```

This is exactly why the full trace is used: it includes simultaneous images
from arbitrary direct sums.

### 4.3 Two-sided Hom rigidity

The converse rests on the following lemma.

> **Hom-rigidity lemma.** Let `Y` be indecomposable and let `T` have no
> summand isomorphic to `Y`.  It is impossible that
>
> ```text
> [X,T]<=[X,Y]  for every indecomposable X,
> [P,T]= [P,Y]  for every indecomposable projective P.   (4.7)
> ```

Here `[X,Y]=dim_k Hom_A(X,Y)`.

**Proof.** Put `v=e_Y-[T]` in the split Grothendieck basis and `d=Hv`.
The first condition gives `d>=0`; the second says that `d` is supported on
nonprojectives.  By (3.5),

```text
v=Kd
 =sum_(X nonprojective)d_X K e_X
 =K^T sum_(X nonprojective)d_X e_(tau X).                (4.8)
```

Multiplying by `H^T` gives `H^T v>=0`, or

```text
[T,Z]<=[Y,Z]                    for every Z.             (4.9)
```

The module `T` is nonzero, because equality at the projective generator `A`
would otherwise give `Hom(A,Y)=0`.  Choose an indecomposable summand `Z` of
`T`.  The inclusion and projection of this summand give

```text
[Z,Y]>=[Z,T]>0,             [Y,Z]>=[T,Z]>0.
```

Since `Z` is not isomorphic to `Y`, these are nonzero nonisomorphisms in both
directions, contradicting representation-directedness.  This proves the
lemma.  In particular, modules of the same dimension vector satisfy equality
in (4.7) at projectives, so incoming Hom dominance against an indecomposable
forces isomorphism. `square`

### 4.4 The old projective boundary cannot disappear

Assume now that `U,S>=0`.  For `Y in D`, put

```text
u=Ue_Y,
T_Y=direct_sum_(X in E) X^(u_X),
s=Se_Y.
```

Block multiplication gives

```text
H(e_Y-[T_Y])=(0,s)>=0.                                  (4.10)
```

Let `alpha` be the indicator vector of the original indecomposable
projectives.  If the `Y`-column of `S` vanished at every projective in `D`,
then the top zero block in (4.10) would give equality at all projectives.
The Hom-rigidity lemma would contradict `T_Y in add E` and `Y notin E`.
Since `S>=0`, every column must therefore meet the old projective boundary:

```text
y:=alpha_D^T S>0                         entrywise.      (4.11)
```

### 4.5 The factor mesh and its one possible anomaly

We use two tailored results of Iyama.  First, the additive factor of a finite
`tau`-category is a `tau`-category.  Its mesh is obtained by restricting the
old mesh, except in this one situation:

```text
tau X and X survive, every summand of theta X is killed;
then the factor drops the translation term and makes X projective.          (4.12)
```

Second, a finite Hom-finite `tau`-category equivalent to `pr Gamma` and
carrying a positive right additive function is strict.  Here right additive
means that the mesh defect is zero at nonprojective meshes and nonnegative at
projective boundaries.

By (4.2) and (4.11),

```text
y K_DD=alpha_D^T.                                       (4.13)
```

If anomaly (4.12) occurred, the principal `X`-column of `K_DD` would be
`e_X+e_(tau X)`, while `X` was not an original projective.  The `X`-coordinate
of (4.13) would say

```text
y_X+y_(tau X)=0,
```

contradicting `y>0`.  Thus the factor mesh is exactly `K_DD`.

The factor is Hom-finite and has an additive generator, so it is equivalent
to `pr Gamma` for a finite-dimensional algebra `Gamma`.  Moreover,
`End_Cbar(X)=k`: if a nonzero scalar identity factored through `add E`, then
`X` would be a summand of `add E`.  Equation (4.13) makes `y` a positive right
additive function.  Iyama's strictness theorem therefore makes the factor
mesh sequences exact, and applying all Hom functors gives

```text
H_Cbar K_DD=I.
```

Together with (4.2),

```text
H_Cbar=S.                                                (4.14)
```

### 4.6 Recovering actual quotient closure

For an outside indecomposable `Y`, (4.11) and (4.14) give

```text
0<y_Y
 =sum_(P original projective in D) dim Hom_Cbar(P,Y)
 =dim Hom_Cbar(A,Y).                                    (4.15)
```

Evaluation at `1 in A` identifies

```text
Hom_Cbar(A,Y)
 =Hom_A(A,Y)/[E](A,Y)
 ~=Y/t_E(Y).                                             (4.16)
```

Thus `t_E(Y)!=Y`: no outside indecomposable is a quotient of an object of
`add E`.  If a quotient of an object of `add E` had an outside
indecomposable summand, projection onto that summand would make it such a
quotient.  Hence every quotient stays in `add E`, and `E` is quotient-closed.

This proves the closure lemma and, by (4.3),

```text
E quotient-closed iff M_D^(-1)>=0.                       (4.17)
```

For `A^op`, vector-space duality exchanges quotients with submodules.  In
label-matched coordinates,

```text
H_(A^op)=H^T,       U_(A^op)=V^T,       S_(A^op)=S^T,   (4.18)
```

where `V=CA^(-1)`.  To restore an upper-triangular Hom-compatible order,
conjugate these matrices by the relevant reversal permutation; entrywise
nonnegativity is unchanged.  Thus the transpose complementary-basis predicate
is exactly submodule closure.

### 4.7 Why individual quotients are insufficient

For the inward hereditary quiver

```text
1 -> 3 <- 2,
```

take

```text
E={S_1,S_2,P_1,P_2},        D={S_3,I_3}.
```

Every quotient of each individual indecomposable in `E` stays in `E`, but

```text
0 -> S_3 -> P_1 direct_sum P_2 -> I_3 -> 0              (4.19)
```

is exact.  Thus `E` is not quotient-closed.  In the displayed block order,

```text
S=[1 -1],
  [0  1]
```

and the negative entry records the overlap between the two simultaneous
images.  This is the smallest reason the proof must use the full trace.

## 5. From the AR quiver to one Coxeter word

We now prepare the second equivalence in (1.3).

### 5.1 Translation orbits and their ladders

Partition the vertices of the AR quiver into `tau`-orbits.  Each finite orbit
starts at a projective and ends at an injective.  For consecutive members
`tau X,X`, the nonzero middle of (3.1) contains a path

```text
tau X -> Z -> X.
```

Therefore each orbit is totally ordered by directed paths.

The translation-quiver rule pairs each arrow `Z->X` with an arrow
`tau X->Z`.  Starting with any arrow between two orbits and propagating this
pairing until a projective boundary produces an alternating ladder.  After
indexing the two orbits from their projective ends, one orientation has the
form

```text
X_(d+r) -> Y_r -> X_(d+r+1)                             (5.1)
```

whenever the displayed vertices exist.

There is only one ladder between an unordered pair of orbits.  Indeed:

- a ladder from an orbit to itself closes a directed path along that orbit;
- two parallel ladders, ordered at one boundary, translate the earlier one
  across the other and close a directed cycle;
- two antiparallel ladders, together with the two directed orbit paths, form
  a directed cycle.

Literal repeated arrows are excluded by ASS Proposition IV.4.9.  Consequently
the **orbit graph** `Delta`, whose vertices are `tau`-orbits and whose edges
are ladders, is a finite simple graph.  In the projection to two adjacent
orbit labels, occurrences alternate, except that a constant run may occur at
the beginning or end.  A neighboring orbit missing from one mesh window lies
entirely on one side of that window.

No global embedding of the AR quiver in a repetition quiver is being assumed.

### 5.2 The orbit word and its local mesh

Use the Hom-compatible order fixed in Section 1.  Every AR arrow is a nonzero
morphism, so this order is automatically a linear extension of the AR arrow
order.  Conversely, in the finite directed category a nonzero morphism between
distinct indecomposables has a nonzero class in some radical layer and therefore
yields a path of irreducible maps; an AR-arrow linear extension would give the
same class of Hom-compatible orders.  List the orbit label of each object.  This
gives a word

```text
R=(i_1,...,i_N)                                         (5.2)
```

in the simple generators of `W(Delta)`.  Objects in the same orbit or in
adjacent orbits are path-comparable.  Hence incomparable objects have
distinct nonadjacent labels; changing the linear extension only swaps
commuting adjacent generators.

For any word `Q=(j_1,...,j_m)` in a simple graph, define its local word-mesh
matrix `K_Q` as follows.  Let `p(q)` be the preceding occurrence of `j_q`, if
there is one.  For each label adjacent to `j_q`, take its last occurrence
after `p(q)` and before `q`; these positions form `middle(q)`.  If `q` is a
first occurrence, take instead the last earlier occurrence of every adjacent
label.  Set

```text
K_Q e_q=e_q-sum_(r in middle(q))e_r+e_(p(q))             (5.3)
```

with the last term omitted at a first occurrence.

The unique-ladder description identifies (5.3) with (3.4), including the
projective-radical boundary.  Therefore

```text
K_R=K=H^(-1).                                            (5.4)
```

Call a word **interval-alternating** when every adjacent two-letter
projection alternates except for a possible initial and terminal constant
run.  The full AR word `R` is interval-alternating.

## 6. Reduced supports have nonnegative principal mesh inverse

### 6.1 Splitting selected runs

Let `D` be a set of positions in `R`.  Along each old orbit label, split the
selected occurrences at every omitted occurrence.  Each maximal selected run
becomes a new label.  Join two run labels when an inherited AR arrow joins
their selected vertices, and let `Q_D` be the word in these run labels.

The unique two-orbit ladders give

```text
Q_D is interval-alternating,          K_(Q_D)=K_DD.      (6.1)
```

We also need reducedness to survive the split.  First join every pair of runs
whose old labels are adjacent, even if no actual selected arrow joins those
particular runs.  Mapping each run generator to its old generator defines a
Coxeter homomorphism.  If the old `D`-subword is reduced of length `|D|`, its
preimage word must also have length `|D|`; hence the run word is reduced in
this complete blow-up graph.

Now delete the added edges one at a time.  The endpoints of a spurious edge
are separated in the unique ladder order: every occurrence of one precedes
every occurrence of the other.  We use this elementary lemma.

> **Separated-edge lemma.** If a word is reduced and all occurrences of `a`
> precede all occurrences of `b`, then deleting the Coxeter edge `a--b`
> preserves reducedness.

**Proof.** Write the word as `uv`, with no `b` in `u` and no `a` in `v`.
The factor `v` of a reduced expression is reduced.  Prefix roots formed
inside `u` have zero `b`-coordinate and do not see the deleted Cartan entry.
Roots formed inside `v` have zero `a`-coordinate.  After applying `u`, either
such a root has positive `b`-coordinate, which prevents the real root from
being negative, or its `b`-coordinate is zero and the changed entry is never
sampled.  Every prefix root remains positive, so the new word is reduced.
`square`

Deleting all spurious edges proves

```text
old D-subword reduced  =>  Q_D reduced.                 (6.2)
```

### 6.2 The interval-word inverse lemma

> **Interval-word lemma.** For every interval-alternating word `Q`,
>
> ```text
> Q is reduced iff K_Q^(-1)>=0.                          (6.3)
> ```
>
> If `Q` first becomes nonreduced at position `q`, the `q`th inverse column
> has a negative entry in a first-occurrence row.

**Proof: reduced implies nonnegative.**  Let

```text
beta_q=s_(j_1)...s_(j_(q-1))(alpha_(j_q))                (6.4)
```

be the inversion root at position `q`.  For two consecutive occurrences
`p<q` of a label `i`, reflection telescoping gives

```text
beta_p+beta_q
 =sum_(p<r<q, j_r adjacent to i) beta_r.                 (6.5)
```

Interval alternation makes the right side precisely the middle in (5.3).  At
a first occurrence of `i`, the corresponding boundary telescope is

```text
beta_q-sum_(last earlier neighbor r)beta_r
 =alpha_i+sum_(earlier nonlast neighbor r)beta_r.        (6.6)
```

If `Q` is reduced, every `beta_r` is a positive root.  Let `l_r` be its
height, the sum of its simple-root coefficients.  Equations (6.5)--(6.6)
say that `l^T K_Q` is zero at repeated occurrences and strictly positive at
first occurrences.  Thus `l` is a positive right additive function on the
word mesh.

Here is the translation quiver underlying that word mesh.  Its vertices are the
positions of `Q`; put an arrow `r->q` whenever `r in middle(q)`, and at a
repeated occurrence put `tau q=p(q)`.  Let `p<q` be consecutive occurrences of
one label.  If `r->q`, then `r` is the neighboring occurrence between `p,q`,
and `p` is the last occurrence of its label before `r`; hence `p->r`.
Conversely, if `p->r` and `q` is the next occurrence of the label of `p`, then
`r<q` (otherwise `p` would not be last before `r`), and interval alternation
makes `r` the unique neighboring occurrence between them, so `r->q`.
Thus

```text
p->r  iff  r->q,
```

which is the translation pairing.  All arrows point forward, so this quiver is
finite and acyclic.  With its standard unvalued `k`-modulation it is a
`tau`-species.  Its mesh category is Hom-finite, and its additive hull is
equivalent to `pr End(T)^op`.  Iyama's mesh-category and strictness theorems
therefore apply.  The mesh sequences are exact, so their Hom matrix `H_Q`
satisfies

```text
H_Q K_Q=I.
```

Therefore `K_Q^(-1)=H_Q>=0`.

**Proof: the first cancellation forces a negative entry.**  Let `q` be the
first bad position, so the preceding prefix is reduced and `beta_q` is a
negative root.  The label of `q` has occurred before; otherwise its own
simple-root coefficient remains one.  Let `K_0` be the mesh matrix of the
preceding prefix, let `p` be the preceding occurrence of `j_q`, and let `h`
be the part above the diagonal in the new inverse column.  Block inversion
and (6.5) give

```text
K_0 h=sum_(r in middle(q))e_r-e_p.                       (6.7)
```

Let `l_r=height(beta_r)>0` on the reduced prefix and put

```text
b^T=l^T K_0.
```

By (6.5)--(6.6), `b>=0` and is supported on first occurrences.  Pairing
(6.7) with `l` gives

```text
b^T h=height(beta_q)<0.                                  (6.8)
```

Hence `h` has a negative first-occurrence coordinate.  Appending later
positions to an upper-unitriangular matrix does not change the inverse of its
leading principal block, so the negative entry persists.  This proves
(6.3). `square`

For the full word, (5.4) gives `K_R^(-1)=H>=0`.  The converse in (6.3) shows
that `R` itself is reduced.  Combining (6.1)--(6.3) gives the fact needed
below:

```text
D reduced in the old word  =>  K_DD^(-1)>=0.             (6.9)
```

## 7. Greedy supports are exactly the nonnegative complementary bases

We now prove the second equivalence in (1.3).

> **Greedy complementary-basis theorem.** For every set `D` of positions in
> the full AR word,
>
> ```text
> M_D^(-1)>=0
>   iff D is the greedy-left reduced support of the element it spells. (7.1)
> ```

### 7.1 The row recurrence

Write

```text
psi_a(x)=(M_D^(-1))_(a,x).
```

The equation `M_D^(-1)M_D=I`, applied to the `x`th column, gives

```text
psi_a(x)=delta_(a,x)                                  if x notin D,

psi_a(x)=delta_(a,x)
          +sum_(r in middle(x))psi_a(r)
          -psi_a(p(x))                                if x in D,     (7.2)
```

with the final term omitted at a first occurrence.  Thus a selected position
performs the local simple-reflection update; an unselected occurrence resets
its orbit coordinate to zero, except when it is the starting row `a`.

After ordering positions as `(D^c,D)`, block inversion also shows

```text
M_D^(-1)=[I  -K_(D^c,D)K_DD^(-1)].
           [0             K_DD^(-1)]                    (7.3)
```

In particular, rows indexed by `D` form the principal inverse in (6.9).

### 7.2 The one transport lemma

Fix a starting position `a` and use the fixed state space

```text
L=Z^(Delta_0),
```

one coordinate for each old orbit label.  Immediately after `a`, start with
`e_(i_a)`.  For every later position `r`, let the honest operator `T_r` be the
simple reflection `s_(i_r)` when `r in D` and the identity when `r notin D`.
In simple-root coordinates the reflection changes only coordinate `i=i_r`:

```text
z_i -> -z_i+sum_(j--i)z_j.                           (7.3a)
```

Let the pruned operator `P_r` set `z_(i_r)=0` when `r notin D`.  When `r in D`,
it uses (7.3a) but only with the neighboring labels represented in the actual
`middle(r)`.  The other coordinates are unchanged.  Reading the latest
coordinate of each orbit, induction in `r` from (7.2) shows that the
`i_x`-coordinate of the pruned state after processing `x` is `psi_a(x)`.
More generally, injecting the unit vector `e_(i_e)` immediately after an event
`e` and propagating it by the pruned suffix gives the response `psi_e(x)`.

| Event | honest root walk | recurrence (7.2) |
|---|---|---|
| selected position, complete mesh window | uses the simple reflection | uses the same reflection |
| unselected occurrence | retains the current coordinate | erases that orbit coordinate |
| selected position with a missing neighboring orbit | uses the neighbor coordinate | omits that coordinate |

Suppose the honest walk first cancels at a selected position `x`.  A simple
reflection can take a positive root to a negative root only when the root
immediately before it is `alpha_(i_x)`; the output is then
`-alpha_(i_x)`.

> **First-cancellation lemma.** There are unselected event positions `e`
> with positive integers `c_e` such that
>
> ```text
> psi_a(x)=-1-sum_e c_e psi_e(x).                        (7.4)
> ```

**Proof.** Write `honest_a(x)` for the `i_x`-coordinate of the honest state
after processing `x`.  Compare the two sequences of linear update operators.
At an unselected event `e`, evaluated on the honest prefix state,

```text
(P_e-T_e)state=-c_e e_(i_e);
```

at a missing-neighbor event `p` the corresponding difference is
`-d_p e_(i_p)`.  The response observation above turns their later pruned
propagation into `-c_e psi_e(x)` and `-d_p psi_p(x)`.  Formally, for any
operators `P_r,T_r`,

```text
P_m...P_1-T_m...T_1
 =sum_r P_m...P_(r+1)(P_r-T_r)T_(r-1)...T_1.            (7.5)
```

At an unselected occurrence `e`, let `c_e` be the honest coordinate erased
there.  At a selected position `p` whose actual mesh window omits neighboring
orbits, let `d_p` be the sum of the omitted honest coordinates.  Substituting
the displayed event differences into (7.5), and taking the `i_x`-coordinate,
gives the exact identity

```text
psi_a(x)=honest_a(x)
 -sum_(unselected e<x)c_e psi_e(x)
 -sum_(missing-neighbor p<x)d_p psi_p(x)
 -d_x.                                                   (7.6)
```

The output term `-d_x` is part of the formula.

At first cancellation, every missing-neighbor coefficient through `x`
vanishes.  Indeed, the unique two-orbit ladder puts a missing neighboring
orbit wholly on one side of the mesh window.  If that orbit has not begun by
time `p`, its coordinate has never been activated and is zero.  If it has
ended, its coordinate is frozen because no later reflection has that label;
a nonzero frozen coordinate would still be present immediately before `x`
and would prevent the root from being the simple root `alpha_(i_x)`.  The
same argument at the output gives `d_x=0`.

Before the first cancellation all honest roots are positive, so every
nonzero erased coordinate `c_e` is a positive integer.  Finally
`honest_a(x)=-1`.  Removing zero terms from (7.6) gives (7.4). `square`

This is the only occurrence-level transport statement retained in the
simplified proof.

### 7.3 Strong Exchange and greediness

For a reduced support `D`, let `D_(>a)` denote its positions after `a`.
Strong Exchange gives the criterion

```text
D is greedy-left
 iff {a} union D_(>a) is reduced for every a notin D.    (7.7)
```

To see the forward implication, if the displayed suffix were nonreduced,
Strong Exchange would delete a later selected letter and replace it by the
earlier position `a`, producing a lexicographically earlier support of the
same element.  Conversely, compare `D` with an earlier reduced support at
their first differing position and apply the same exchange to the common
prefix.  It produces a nonreduced suffix of the form in (7.7).

The root form of the Deletion Condition also says:

```text
if D is nonreduced, some selected start z has a selected suffix
whose first cancellation occurs at a later selected position x.            (7.8)
```

Choose the earliest bad endpoint and apply Strong Exchange to the preceding
reduced prefix.

### 7.4 Proof of the theorem

Assume first that `D` is greedy-left.  It is reduced, so (6.9) gives
`K_DD^(-1)>=0`, which handles the selected rows of (7.3).  For every
`a notin D`, (7.7) says that `{a} union D_(>a)` is reduced.  Apply (6.9) to
this principal set.  Its first inverse row is exactly row `a` of
`M_D^(-1)` on the later selected columns; earlier entries vanish by
triangularity and unselected columns form the identity.  Hence

```text
M_D^(-1)>=0.                                             (7.9)
```

Conversely, assume (7.9).  If `D` were nonreduced, choose `z,x` from (7.8).
Both `psi_z(x)` and every event-row value in (7.4) would be nonnegative, but
(7.4) says their combination equals a negative integer.  Contradiction.
Thus `D` is reduced.

If this reduced `D` were not greedy-left, (7.7) would give an unselected
start `a` whose honest walk first cancels at some selected `x`.  In (7.4),
either an event row is negative or all event rows are nonnegative and
`psi_a(x)<=-1`.  Both alternatives contradict (7.9).  Therefore `D` is
greedy-left.  This proves (7.1).

### 7.5 Why run splitting alone cannot replace transport

In the standard type-`A3` word

```text
R=(1,2,3,1,2,1),
```

take `D={1,6}`.  The old-label word is `s_1s_1` and is nonreduced, but the
two selected occurrences are distinct split runs and `K_DD=I`.  The omitted
position `4` retains the old orbit label and gives

```text
(M_D^(-1))_(4,6)=-1.                                    (7.10)
```

Thus the principal split mesh cannot see old-label folding cancellation.
The first-cancellation lemma is exactly the extra information needed.

## 8. Bruhat order, the opposite algebra, and the polynomial

The full AR word `R` is reduced by Section 6 and spells `w_A` of length `N`
in the possibly infinite Coxeter group `W(Delta)`.  Combining (4.17) with
(7.1) gives

```text
D^c quotient-closed
 iff D is the greedy-left reduced support of its element. (8.1)
```

Vector-space duality gives a contravariant equivalence

```text
mod A -> mod A^op
```

which exchanges quotients with submodules, reverses the AR quiver, and sends
the mesh matrix to `K^T` in label-matched coordinates (or to `J K^T J` after
conjugating by the reversal permutation `J`).  The orbit word becomes
`R^rev`, the reverse of `R`, and spells `w_A^(-1)`.  If a support in `R`
spells `u`, its reversed support in `R^rev` spells `u^(-1)`.  Define

```text
right_R(u)=reverse(left_(R^rev)(u^(-1))).             (8.2a)
```

This is precisely the colexicographically maximal support in `R`.  Bruhat
inversion identifies `[e,w_A]` with `[e,w_A^(-1)]`.  Applying (8.1) to
`A^op` and relabelling `u^(-1)` by `u` gives

```text
D^c submodule-closed
 iff D is the greedy-right reduced support of its element. (8.2)
```

The Bruhat Subword Property says

```text
u<=w_A
 iff some reduced expression of u occurs as a subword of R. (8.3)
```

Among the finitely many supports of a fixed `u`, there is one greedy-left
and one colexicographically maximal greedy-right support, each of cardinality
`ell(u)`.  Equations
(8.1)--(8.3) give a bijection

```text
Omega-left_R(u)  ->  Omega-right_R(u)                   (8.4)
```

between a quotient-closed and a submodule-closed set, both of size
`N-ell(u)`.  Summing over `u<=w_A` proves (0.1).

If `A` is disconnected, all matrices, orbit graphs, Coxeter groups, closure
families, and polynomials split as products over the connected components.
The theorem follows componentwise.

Changing the chosen AR linear extension only swaps adjacent commuting
generators.  The corresponding commuting swap transports subword supports
and their module labels, so the element `w_A`, formula (0.1), and the
resulting intrinsic closed subcategories do not depend on that choice.

## 9. Exact external inputs

The proof uses the following literature results as black boxes.

### 9.1 Standard Auslander--Reiten facts

- Every nonprojective indecomposable has an almost-split sequence (3.1).
- Its maps represent the simple covariant and contravariant functors used in
  (3.2) and (3.5).
- For an indecomposable projective, `rad P->P` is right almost split.

These are the standard existence and functor-exactness theorems for
almost-split sequences; see Auslander--Reiten--Smalø,
*Representation Theory of Artin Algebras*, the almost-split-sequence chapter
(local OCR).

### 9.2 No multiple AR arrows

ASS, *Elements of the Representation Theory of Associative Algebras I*,
Proposition IV.4.9, states that a representation-finite algebra has no
multiple arrows in its AR quiver
(local text, lines 10204--10229).

### 9.3 Iyama's `tau`-category package

- The mesh category of a `tau`-species is a `tau`-category: Iyama,
  *tau-Categories I*, lines 302--315
  (local text).
- An additive factor is again a `tau`-category, with the restricted-mesh and
  zero-middle rule used in (4.12): Iyama, *tau-Categories II*, Proposition
  1.4(2)--(3), lines 395--436
  (local text).
- For a finite category equivalent to `pr Gamma`, a positive right additive
  function makes a `tau`-category strict: Iyama, `TAU4new.tex`, lines
  403--405, 454--467, and 555--557
  (local TeX).

The proof does **not** use Zwara's degeneration theorem.

### 9.4 Coxeter facts

Bjorner--Brenti, *Combinatorics of Coxeter Groups*, supplies:

- a word is reduced exactly when all its inversion roots are positive;
- Strong Exchange and the Deletion Condition;
- the Bruhat Subword Property.

The checked local ranges are 1208--1256, 2006--2010, and 5473--5485
(local text).

## 10. What was simplified, and what remains genuinely difficult

The new closure proof replaces Hom-order degeneration, orbit dimensions,
rejective determinants, and an ambient coverage theorem by the one-line AR
symmetry (3.5) and the Hom-rigidity lemma.  This is a strict reduction in both
dependencies and proof length.

On the Coxeter side, the proof retains only:

1. the intrinsic two-orbit ladder;
2. the interval-word inverse lemma;
3. the first-cancellation identity (7.4).

The auxiliary coefficientwise mesh grading, three separate sign packages,
general row automaton, global repetition-quiver embedding, bounded braid
sorting, and BGP-admissibility route are unnecessary.

Two tempting further compressions are false.  Equation (7.10) shows that
split runs alone lose old-label cancellation.  In the word `(0,1,0,2,0)`, a
fixed old root walk also retains a neighboring coordinate after the actual
ladder has ended; away from cancellation the output term `-d_x` in (7.6) is
nonzero.  Thus occurrence-level transport cannot simply be replaced by a
fixed root configuration.

Removing Iyama's strictness theorem would require rebuilding exact mesh Hom
sequences by a longer path or radical-layer argument.  No shorter valid proof
was found.  The present decomposition is therefore the shortest one that
keeps both difficult interfaces visible and checkable.

## 11. Verification and scope limits

The argument above is a proof; finite computations are not used as evidence
for its generality.  As convention checks:

- all subsets of the words `(1,2,1)`, `(1,2,3,1,2,1)`, and `(0,1,0,2,0)`
  give respectively `6`, `24`, and `18` nonnegative complementary bases,
  exactly the greedy-left supports;
- the deterministic nonhereditary fifteen-object `D5` calculation again
  gives 492 compatible AR readings and 840 quotient-closed and 840
  submodule-closed sets
  ([result](../../../results/op-invariance/representation_directed_d5_bruhat_control.md)).

The proof was audited for direct sums, right-module handedness, the
opposite-algebra transpose, projective boundaries, the antiparallel-ladder
case, the factor zero-middle anomaly, the first-cancellation sign, and the
output-position term in (7.6).  The complete campaign audit is
[here](2026-07-17-195502-representation-directed-op-proof-simplification-audit.md).

The exact conclusion remains limited to basic finite-dimensional
representation-directed algebras over an algebraically closed field.  The
status remains `proved/agent` until the owner checks it.

## Proposed ledger changes

- Use this definitive note as the owner-readable primary proof source for the simplified
  claim-124 theorem package.
- Add the reusable Hom-rigidity lemma as claim 125 and update the closure
  criterion to use it instead of Zwara.
- Present the Coxeter interface as the greedy complementary-basis theorem,
  while preserving the detailed earlier proof lineage and corrections.
- Make no status or scope upgrade: retain `proved/agent`, independently
  reproved, in the algebraically closed representation-directed scope.


