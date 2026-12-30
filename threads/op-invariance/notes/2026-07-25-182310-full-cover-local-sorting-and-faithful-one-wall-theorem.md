# Full-cover local sorting and the faithful one-wall theorem

Date: 2026-07-25T18:23:10+09:00
Agent: codex
Type: proof, correction, and route delimiter
Strand: S3 equivariant covering

## Outcome and evidence status

This note makes four durable advances in the covering campaign.

1. It corrects the stable/full-orbit conflation in claim 132.  The stable
   translation quiver has finite Dynkin orbit graph, but the Coxeter graph
   relevant to the **full** Auslander--Reiten word also has the projective
   and injective boundary orbits.  It is generally infinite.  The full word
   retains a rigorous locally finite Coxeter-sorting model.
2. Under the explicit locally representation-directed hypotheses below,
   quotient-closed complements are exactly the left-locally sorted supports
   and submodule-closed complements are exactly the right-locally sorted
   supports.  This is `proved/agent`.
3. A first nontrivial faithful boundary stratum, with moving two-ended
   boundary orbits and one occurrence of each finite Dynkin-core generator
   per period, has a canonical simultaneous endpoint-swap bijection.  With
   one wall, its valid core masks are exactly the empty mask and the connected
   masks containing the attachment vertex.  With several interleaved walls,
   every selected core component must contain a selected attachment.  This is
   `proved/agent`, with exact Coxeter-root and faithful-mask audits.
4. The endpoint map does **not** extend to general faithful strata.  Exact
   genuine-category data for hereditary `D4` and the loop-with-two-exits
   radical-square-zero algebra have different Q/S multisets of full
   `tau`-orbit contents, although their ordinary faithful rank profiles
   agree.  Thus a general bijection must compensate across several moving
   boundary orbits.  This is `verified-computationally` in the scope of
   `data/faithful-coefficient/faithful_orbit_graded.json`.

The universal OP conjecture is not proved here.  The exact remaining problem
is a multiorbit circular-sorting or graded-tree network identity.

## 1. Correction: the full orbit graph is not the stable orbit graph

In Riedtmann's configuration construction, start with `Z Delta` and a
configuration `C`.  For every `c in C`, adjoin a boundary vertex `c*` and
arrows

```text
c -> c* -> tau^(-1)c,
```

with `tau` undefined at `c*`.  Thus the stable `tau`-orbit graph is the
finite Dynkin tree `Delta`, while the **full** orbit graph has:

- one vertex for each stable orbit;
- all edges of `Delta`;
- a singleton orbit `p_c={c*}` for each `c in C`;
- one edge from `p_c` to the stable orbit containing `c`.

For a cocompact infinite cover the configuration has infinitely many
translates, so the full orbit graph is normally infinite.  More generally,
finite `tau`-orbits meeting a projective or injective boundary must be kept
as full-orbit labels.  They are precisely the labels which interrupt
otherwise nonreduced repetitions in the finite Dynkin core.

A deck autoequivalence preserves projectives, injectives, irreducible maps,
and almost-split sequences.  Hence it permutes full `tau`-orbits and their
adjacency ladders, and therefore acts by length-preserving automorphisms of
the full Coxeter graph.

Consequently claim 132's old finite-length objection applies only to the
attempt to encode the full word in `W(Delta)` for the **stable** graph.  It
does not destroy the full-orbit Coxeter model.

## 2. Full-cover local sorting

Let `R` be a Hom-finite locally bounded category whose finite-dimensional
module category is locally representation-directed.  Put
`Omega=ind R`.  Assume:

1. `Omega` has a Hom-compatible total order whose closed intervals are
   finite;
2. for every `X`, only finitely many `Y` have `Hom(X,Y) != 0` or
   `Hom(Y,X) != 0`;
3. indecomposables are bricks and the ordinary AR mesh identities hold;
4. the full `tau`-orbit word has the simply-laced two-orbit ladder geometry
   of claims 121--122, so every finite order interval has its
   interval-alternating word-mesh matrix.

These are the local analogues of the hypotheses used in claim 124.  They
are stated explicitly here so that no stable/full or finite/infinite
identification is hidden in the theorem.

Choose the order and write

```text
H_(X,Y)=dim_k Hom_R(X,Y).
```

This is upper unitriangular in the incidence algebra of the locally finite
order.  Let `K` be the full AR mesh matrix.  Applying `Hom(X,-)` to the
almost-split sequence ending at `Y`, and to the radical sequence at a
projective `Y`, gives entrywise

```text
H K = I.
```

Every sum is finite, so uniqueness of an upper-unitriangular inverse in the
incidence algebra gives `K=H^(-1)`.

### 2.1 Local reducedness

For a finite contiguous order interval `I`, upper-triangular block inversion
gives

```text
(K_(I,I))^(-1)=H_(I,I)>=0.                             (2.1)
```

By the full-orbit ladder hypothesis, `K_(I,I)` is the word-mesh matrix of
the corresponding finite factor of the full AR word.  Claim 122 then says
that this factor is Coxeter-reduced.  Hence:

> Every finite contiguous factor of the full infinite AR word is reduced
> in the Coxeter group of the full orbit graph.

This argument takes a principal interval of the global mesh; it does not
truncate to a finite algebra and relabel the split global `tau`-orbits.

### 2.2 The mixed incidence inverse

For an arbitrary deleted set `D subset Omega`, put `E=Omega-D` and define
the upper-unitriangular mixed matrix

```text
M_D e_x = K e_x  if x in D,
M_D e_x = e_x    if x in E.
```

Its inverse `N_D` exists in the incidence algebra.  For every finite
interval `I`,

```text
(N_D)_(I,I)=(M_D(I,I))^(-1).                           (2.2)
```

Call `D` **left-locally sorted** if its restriction to every finite
contiguous interval satisfies Armstrong's greedy-left recognition tests.
Define **right-locally sorted** dually.

The row-transport identity of claim 129 is local in the incidence algebra.
For an omitted start `a`, row `a` of `N_D` is the corresponding row of the
inverse word mesh on

```text
{a} union (D cap (a,x]),
```

and for a selected start it is the selected suffix row.  If `D` is
left-locally sorted, all these finite words are reduced, and claim 122 gives
`N_D>=0`.

Conversely, failure of local sorting occurs in a finite interval.  At the
first Coxeter cancellation, claim 123's occurrence-sensitive transport
identity gives

```text
(N_D)_(a,x)=-1-sum_e c_e (N_D)_(e,x)<0
```

with `c_e>0` and the later rows nonnegative.  Thus

```text
N_D>=0  iff  D is left-locally sorted.                 (2.3)
```

The omitted event row is essential; selected principal blocks alone do not
detect a repeated-label cancellation separated by an omitted occurrence.

### 2.3 Categorical identification

If `E` is quotient-closed, the trace `t_E(Y)` is generated by a finite
object of `add E` because only finitely many indecomposables map to `Y`.
The trace exact sequence expresses the restricted representable `P_Y` as
an effective finite combination of kept representables and deleted simple
functors.  These are exactly the mixed coordinates in column `Y`, so
`N_D>=0`.

Conversely suppose `N_D>=0`.  Evaluating the mixed expansion at a kept
object `X` gives

```text
H_(X,Y)=sum_(Z in E)(N_D)_(Z,Y) H_(X,Z).               (2.4)
```

Therefore `(N_D)_(X,Y)>0` implies `Hom(X,Y)!=0`; only finitely many such
`X` occur.  The direct restricted-lifting proof in claim 126 consequently
localizes to this finite set and constructs a map

```text
epsilon_Y:
  direct sum_(X in E) X^((N_D)_(X,Y)) -> Y
```

which is universal on `Hom(E,-)`.  If an outside `Y` were a quotient of
`add E`, this map would be epic.  Evaluation at the finitely many
projectives in the supports of its source and target yields the same
regular-module dimension wall as claim 126:

```text
dim Y - dim(source epsilon_Y)
 = sum_(P projective, P in D)(N_D)_(P,Y) >= 0.
```

Epicity gives the reverse inequality, so `epsilon_Y` is an isomorphism,
contradicting `Y notin E`.  Hence `E` is quotient-closed.  Combining with
(2.3),

```text
E quotient-closed
  iff Omega-E is left-locally sorted.                  (2.5)
```

Applying the argument to `R^op`, without assuming `R^op ~= R`, gives

```text
E submodule-closed
  iff Omega-E is right-locally sorted.                 (2.6)
```

Equations (2.5)--(2.6) are the exact infinite classification half of claim
124.  What is absent is a finite Bruhat interval pairing the two families.

## 3. Periodic carriers

For a cyclic deck action, let one fundamental block be
`(s_1,...,s_N)` and let `sigma` be the induced automorphism of the full
Coxeter graph.  A periodic support `D` has period product `u_D`; put

```text
x_D=u_D sigma in W semidirect <sigma>.
```

Then the selected word in `m` consecutive blocks is the `W`-part of

```text
x_D^m
 = u_D sigma(u_D) ... sigma^(m-1)(u_D) sigma^m.
```

It follows immediately that the selected bi-infinite word is locally
reduced iff

```text
ell(x_D^m)=m|D/G|  for every m>=1.                     (3.1)
```

Thus the carrier is a twisted-straight element.  Moving the cut conjugates
it: if `u_D=vy`, then the new carrier is
`v^(-1)x_Dv=y sigma(v) sigma`.

Straightness is not the desired pairing theorem.  Left and right local
sorting also impose respectively the left-ascent and right-ascent tests at
every omitted occurrence.  Even on the radical-square-zero infinite
Nakayama cover, applying the finite claim-124 bijection to one period can
fail those periodic tests.  The intrinsic problem is circular rather than
finite sorting.

## 4. Faithful endpoint swap for one moving wall

Let `Delta` be a connected simply-laced Dynkin tree, choose an attachment
vertex `s`, and fix a Coxeter order

```text
c=t_1...t_r.
```

For every integer `i`, adjoin a fresh leaf `p_i` at `s`.  Suppose its two
occurrences in the ordered cover word are a projective endpoint `P_i` and
an injective endpoint `I_i`, with blocks

```text
P_i, c, I_i.
```

Distinct `p_i` are distinct generators and deck translation shifts the
blocks and leaf labels.  Each core generator occurs once per period.

On the faithful quotient side, injectives are kept, so in the nonempty
boundary sector `(P_i,I_i)=(1,0)` in deleted coordinates.  On the faithful
submodule side, projectives are kept and the corresponding sector is
`(P_i,I_i)=(0,1)`.  Let `T subset Delta` be the periodic deleted core mask
and `c_T` its subword.  The selected label words are

```text
L_T = ... p_i c_T p_(i+1)c_T ...,
R_T = ... c_T p_i c_T p_(i+1) ... .
```

### Theorem

The following are equivalent:

1. the Q-side mask is left-locally sorted;
2. `T` is empty, or `Delta[T]` is connected and contains `s`;
3. the S-side endpoint-swapped mask is right-locally sorted.

Endpoint swap is therefore a deck-equivariant, orbit-rank-preserving
bijection on this faithful one-wall sector.

### Proof

First use the finite-Dynkin orbit-hitting lemma.  For the Coxeter order on a
connected core and

```text
beta_j=t_1...t_(j-1)(alpha_(t_j)),
```

the positive part

```text
beta_j, c beta_j, ..., c^(q_j-1) beta_j
```

of its `c`-orbit meets the support of every simple root.  Indeed, with
`omega_j` the corresponding fundamental weight,

```text
beta_j=(1-c)omega_j,
c^(q_j)omega_j=w_0 omega_j=-omega_(j*),
```

so

```text
sum_(0<=k<q_j)c^k beta_j=omega_j+omega_(j*).           (4.1)
```

The inverse Cartan matrix of a connected finite Dynkin diagram is strictly
positive.  Every coefficient on the right of (4.1) is therefore positive,
while the roots on the left have nonnegative simple-root coefficients.
At least one root before the first sign change has positive `alpha_s`
coefficient.

Assume now that `T` is connected and contains `s`.  In a finite prefix of

```text
(p_1 c_T)(p_2 c_T)...,
```

consider an inversion root of a core occurrence.  Until a fresh leaf acts,
its states at preceding block boundaries are its positive Coxeter-orbit
string.  Before the first negative state, (4.1) finds a positive
`alpha_s` coefficient.  Reflection at the corresponding fresh leaf creates
a positive coefficient at that new leaf.  No earlier letter can change
that coefficient, so sign-coherence keeps the final root positive.  An
inversion root of a fresh leaf already has coefficient one at that leaf,
which no earlier letter changes.  Hence every finite factor of `L_T`, and
therefore of the cut-shifted word `R_T`, is reduced.

If `T` has a nonempty component not containing `s`, its generators commute
with every selected generator outside that component, including the fresh
leaves.  The component contributes arbitrarily high powers of a Coxeter
word in a finite parabolic group, which cannot remain reduced.  This proves

```text
L_T locally reduced
 iff T=empty or T is connected and contains s
 iff R_T locally reduced.                              (4.2)
```

It remains to check omitted positions.  At every omitted Q-side core
position, that generator is absent from the selected suffix; at an omitted
`I_i`, its only selected mate `P_i` lies earlier.  Thus the selected suffix
lies in the parabolic omitting the tested generator.  Prepending a generator
absent from a parabolic reduced word raises length by one.  All left
Armstrong tests follow.  The reversed argument applies to the S-side
prefixes: omitted core labels are absent, and at omitted `P_i` the selected
mate `I_i` lies later.  This proves the theorem.

The completely empty deleted support is a separate fixed point.  A nonempty
periodic core support with no boundary leaf would lie in finite
`W(Delta)` and could not be locally reduced.

### Exact audit

`coxeter_orbit_hitting.py` checked every Coxeter order, attachment vertex,
and root strand in `A4,A5,D4,D5,E6`: respectively
`384,3000,384,3000,25920` strings, with zero failures.
`faithful_endpoint_swap_census.py` checked eleven blocks and all relevant
masks in `A3,A4,D4`: `48,768,1536` faithful masks, again with zero
failures.  These computations audit conventions; the proof is above.

### Simultaneous period-one walls

The same argument has an exact multiwall extension.  For each wall family
`a`, let `p_i^a` be a fresh leaf attached at `s_a`.  Suppose it has exactly
two ambient occurrences, a projective `P_i^a` and a later injective
`I_i^a`; different wall families and the core letters may interleave
arbitrarily.  A faithful Q-mask selects `P_i^a` and omits `I_i^a` for each
chosen wall family `a`, and the S-mask swaps all these endpoint choices.

> Simultaneous endpoint swap preserves left/right local validity.  If the
> core mask `T` is nonempty, the two carriers are locally reduced exactly
> when every connected component of `Delta[T]` contains `s_a` for at least
> one selected wall family.  If `T` is empty, every wall choice is valid.

Necessity is the finite-parabolic argument above: an unanchored core
component commutes with the rest and contributes an arbitrarily high power
in a finite Coxeter group.  For sufficiency, choose one wall meeting each
component and apply the one-wall root argument componentwise.  Insert all
other fresh wall generators one at a time.  If `p` does not occur in a
reduced word `AB`, then `ApB` is reduced: `A(alpha_p)` is positive because
`A` lies in the parabolic omitting `p`, and every later inversion root is
its old positive root plus a nonnegative multiple of `A(alpha_p)`.  Thus
fresh insertions preserve reducedness.  The terminal/initial occurrence
argument then certifies every omitted-position test.

The theorem does not cover a boundary orbit with more than two occurrences,
several core phases or repeated core labels in a deck period, or a
noncyclic deck quotient without a global period-one block.

## 5. Two complementary delimiters

### 5.1 Stable recurrence cannot model a locally bounded failure

Let `V` be a nonempty word on a fixed finite stable alphabet and suppose
`V^infinity` is reduced.  In the word-mesh inverse of `V^n`, the rows at the
first occurrence of each generator give the inversion-root coordinates

```text
s_(v_1)...s_(v_(j-1))(alpha_(v_j)).
```

Every arbitrarily late column is a nonzero positive root.  Since there are
only finitely many boundary rows, one fixed row is nonzero in infinitely
many columns.  The inverse is therefore not locally bounded.

Hence a periodic left-valid endpoint-reflection failure carried solely by a
fixed finite stable alphabet cannot be the Hom matrix of a locally bounded
selected factor.  This does not exclude moving-wall failures: when deck
translation sends `p_i` to a fresh `p_(i+1)`, positive root mass can escape
through infinitely many new rows.

The previously proposed eight-vertex mixed-phase endpoint witness is
invalid and is retracted.  If its positions `0` and `4` are declared
`tau`-mates, it has

```text
mult(3 -> 4)=1 != 2=mult(tau(4)=0 -> 3),
```

so it violates translation incidence.  Its positive ladder was not an AR
Hom recurrence.

### 5.2 Genuine covers rule out a universal endpoint reflection

For hereditary `D4`, the exact faithful strata contain `104` Q-states and
`104` S-states with the same ordinary size profile.  Its full `tau`-orbits
in the stored numbering are

```text
[1,9,5], [2,10,6], [3,11,7], [4,12,8].
```

The multisets of orbit-content vectors disagree in ranks `7,8,9`.
The minimal faithful Q-core `{5,6,7,8}` and S-core `{1,2,3,4}` do reflect
along the four chains, but the higher states cannot all do so.

The same phenomenon occurs for

```text
A=kQ/(x^2,xa,xb),
```

where `Q` has a loop `x` at the source and exits `a,b`.  This is a
representation-finite radical-square-zero algebra, and its monomial
relations do not identify the loop in the bound-quiver fundamental group,
so its universal cover is a genuine connected cocompact locally bounded
cover.  The faithful strata have `52` states on each side and equal
ordinary profiles, but their full-orbit content multisets disagree in
ranks `7,8`; the downstairs `tau`-orbits are

```text
[1,8,7,11,4], [2,9,5], [3,10,6].
```

Any map reflecting endpoints **within each full `tau`-orbit** preserves the
content vector.  An involutive endpoint reflection together with the equal
cardinalities would therefore give a content-preserving bijection,
contradicting either exact census.

There is no conflict with the stable recurrence.  Claim 127 realizes the
selected principal inverse as a Hom matrix in the selected factor, whose
rows are transient by local boundedness.  But left/right sorting also tests
the mixed inverse row based at an **omitted** occurrence.  That row is not a
Hom row of the selected factor.  Controlling all one-letter augmented
factors would control it, but that condition is essentially the entire
left/right sorting problem.  The genuine failures therefore live in the
moving-wall omitted rows and require compensation across orbits.

## 6. A finite-tree circular theorem

There is one useful positive theorem at the purely periodic-word level.
Let `Gamma` be a finite simply-laced tree and let `R` be a full-support
cyclic word whose projection to the occurrences of the endpoints of every
edge strictly alternates.  Then the periodic left- and right-local
Armstrong masks have the same multigraded enumerator, preserving the number
of selected occurrences of every generator.

Indeed edge alternation and connectedness imply that every generator occurs
a common number `r`.  The trace-monoid projection criterion makes `R`
commutation-equivalent, up to a cyclic cut, to `c^r` for a Coxeter word
`c`.  All orientations of a finite tree are connected by source-to-sink
clicks; a click is implemented on `(sv)^r` by the cut change
`(sv)^r -> (vs)^r`, with commuting swaps choosing the linear extensions.
Thus `R` is torically equivalent to `R^rev`.  Periodic commuting swaps
preserve every local Armstrong test and every generator count, while
reflection of positions identifies left tests in `R^rev` with right tests
in `R`.

This theorem does not solve the cover problem: the full orbit graph is
usually an infinite tree with moving boundary labels, and its occurrence
phases need not descend through the deck quotient.  A reversal gauge on the
universal tree can acquire nonzero `H^1` holonomy on the quotient.

## 7. Exact remaining problem

Claims 131 and (2.5)--(2.6) reduce standard OP, under the hypotheses of
Section 2, to

```text
sum_(D G-periodic left-locally sorted) q^(N-|D/G|)
 =
sum_(D G-periodic right-locally sorted) q^(N-|D/G|).   (7.1)
```

The period-one wall theorem proves (7.1) when all moving boundary data have
two occurrences and the Dynkin core appears once per period.  The `D4` and
loop-with-two-exits controls show that the next theorem cannot act
independently inside each full `tau`-orbit once genuine multiphase data
appear.
In the Bongartz--Gabriel graded-tree model the projective phases vary across
the tree; (7.1) must therefore be a network identity which transports
defect between adjacent boundary orbits while preserving only total orbit
rank.

Finite-window sorting does not supply that identity because claim 132's
bijection is not restriction-compatible.  Self-opposite stable fabric does
not supply it because the full boundary configuration can be chiral.  The
next discriminator is an exact graded-tree or `0`-Hecke transfer law for
the cross-orbit compensation visible in the `D4` faithful strata.

## Canonical implications

- Correct claim 132: retain canonicity and failure of finite-window
  restriction, but replace the false assertion that the Coxeter model
  disappears upstairs by the full-orbit local sorting theorem.
- Correct claim 133: reversal transfers S on `R` to Q on `R^op`; it becomes
  an internal transpose argument only when there is an actual
  deck-compatible anti-isomorphism.  Equality of Riedtmann type does not
  imply `A ~= A^op`.
- Remove standard self-injective algebras from the table of trivially
  self-opposite proved classes.  Claim 12 supplies only the conditional
  minimal-counterexample reduction through proper quotients.
- Add the local sorting and faithful one-wall package as claim 139.
- Leave universal OP `open`.

## Evidence

- full local proof package:
  `.research-scratch/op-invariance/equivariant-sorting/periodic-full-orbit-sorting.md`
- faithful theorem and audits:
  `.research-scratch/op-invariance/anchor-heaps-20260725/FAITHFUL_ENDPOINT_SWAP_THEOREM.md`
- finite-tree toric theorem:
  `.research-scratch/op-invariance/mesh-reciprocity-20260725/finite-tree-toric-click-proof.md`
- stable recurrence and malformed-model correction:
  `.research-scratch/op-invariance/mesh-reciprocity-20260725/carrier-recurrence-excludes-endpoint-failures.md`
- exact genuine-category orbit-content census:
  `data/faithful-coefficient/faithful_orbit_graded.json`

Dependencies: `op-invariance:12`, `op-invariance:21`,
`op-invariance:121`--`op-invariance:124`, `op-invariance:126`,
`op-invariance:127`, `op-invariance:129`, `op-invariance:131`,
`op-invariance:132`, `op-invariance:133`
