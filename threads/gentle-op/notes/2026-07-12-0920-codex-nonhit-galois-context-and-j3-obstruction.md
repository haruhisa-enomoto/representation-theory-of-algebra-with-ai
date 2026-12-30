Date: 2026-07-12 09:20 JST
Agent: codex
Type: proof

# Non-hit Galois contexts and the radical-cube-zero transpose obstruction

## Outcome

Peak/valley coverage has an exact positive formal-context form.  For every
peak occurrence `p` of a string `W`, the modules which do **not** hit `p`
form a quotient-closed halfspace.  These halfspaces generate the whole
quotient closure system by intersections.  Valley occurrences give the dual
submodule-closed halfspaces.  Consequently `R_Q` and `R_S` are owner-weighted
enumerators of the closed intents of two explicit non-hit contexts.  This
form includes generation by direct sums and aggregates all graph-map
occurrences of one isomorphism class.

This does not produce a generic transpose theorem.  Three increasingly
restrictive tests locate the obstruction.

1. A planar two-object, `dim Hom <= 1` morphism datum with one epimorphism
   has Q profile `1+q+q^2` and S profile `1+2q+q^2`.  It is the local
   two-object pattern inside a hereditary `A3` source fork before the missing
   kernel/factor objects are restored.  Thus planarity and graph-map
   transposition alone do not suffice; exact completion is load-bearing.
2. Exact completion still does not make the two formal contexts literal
   transposes.  For hereditary `A3`, which is radical-square-zero, tilted of
   type `A`, and has no repeated crossing, `L_Q` is not anti-isomorphic to
   `L_S`.  A cover-degree invariant proves this by hand below.
3. Even the scalar `A3` count replacement is not compositional in the
   radical-cube-zero class.  The seven-object bowtie component has Q count
   `21`, whereas the analogously extended valley component has count `14`;
   the tempting factor-two replacement predicts `28`.  The exact defect is
   `-7` at `q=1`.

For a quadratic gentle presentation, `J^3=0` says precisely that the live
length-two paths form a matching on the arrows.  The tests above show why
this useful matching condition is insufficient: it removes an arrow shared
by two live paths, but not a source/sink turn with several peak/valley ports.

The sharp positive boundary for this mechanism is seriality.  For a Nakayama
algebra, uniseriality makes all quotient and submodule rules unary; the top
and socle cutoff-chain lengths have the same multiset, giving an explicit
rank-preserving product-of-chains transpose.  This is an independent audit
of the existing Nakayama theorem, not a new campaign endpoint.

No OP or weak-OP counterexample for an algebra is produced.

## 1. The non-hit contexts

Let `A` be a split representation-finite string algebra, let

```text
E=ind A,
P=disjoint union_(W in E) P_W,
V=disjoint union_(W in E) V_W,
```

where `P_W` and `V_W` are the peak and valley **occurrences** of the string
of `W`.  Write `o(p)=W` for the owner of a port.

For `U,W in E`, let `A^Q_(U,W)` be the union, over all graph maps
`U -> W`, of the peak occurrences of `W` hit by the map.  Similarly let
`A^S_(U,W)` be the union, over all graph maps `W -> U`, of the valley
occurrences of `W` detected by the map.  Thus repeated occurrences of the
same isomorphism class are aggregated before any closure test.

Define the non-hit halfspaces

```text
H^Q_(W,p)={U in E : p notin A^Q_(U,W)},
H^S_(W,v)={U in E : v notin A^S_(U,W)}.               (1.1)
```

The identity of `W` hits every peak and detects every valley, so the owner
is never in its own halfspace.

### Theorem 1 (port-halfspace Galois representation)

Every `H^Q_(W,p)` is quotient closed and every `H^S_(W,v)` is submodule
closed.  Moreover,

```text
L_Q(A)={intersections of families of H^Q_(W,p)},
L_S(A)={intersections of families of H^S_(W,v)}.       (1.2)
```

The empty intersection is `E`.

### Proof on the Q side

Let `C` be contained in `H^Q_(W,p)` and suppose

```text
direct sum_i C_i ->> Y,       C_i in C.                (1.3)
```

If `Y` were not in the halfspace, some map `f:Y->W` would hit the peak
coordinate `p`.  Compose `f` with (1.3).  The resulting map from the direct
sum still hits `p`, so one component `C_i->W` has nonzero `p`-coordinate.
After expanding that component in the graph-map basis, some graph map hits
`p`.  This contradicts `C_i in H^Q_(W,p)`.  Therefore the halfspace is
closed under quotients of arbitrary direct sums.

Now let `C in L_Q(A)` and let `W notin C`.  The aggregate peak-coverage
criterion says that some peak `p in P_W` is not hit by any object of `C`.
Hence

```text
C subset H^Q_(W,p),       W notin H^Q_(W,p).           (1.4)
```

Intersect, for every omitted `W`, one halfspace supplied by (1.4).  The
intersection contains `C` and omits every object outside `C`, so it equals
`C`.  Conversely intersections of quotient-closed sets are quotient closed.
This proves the Q assertion.

### Proof on the S side

Let `C subset H^S_(W,v)` and let `Y -> direct sum_i C_i` be monic.  If some
map `W->Y` detected `v`, composition with the monomorphism would remain
nonzero on the `v`-coordinate; at least one component `W->C_i` would then
detect `v`, a contradiction.  Thus every S halfspace is submodule closed.
If a submodule-closed `C` omits `W`, the aggregate valley criterion supplies
an undetected valley and hence a separating S halfspace.  The same
intersection argument proves (1.2).  QED.

This proof is not a single-source quotient/submodule test: the halfspace
closure itself is proved by composing an arbitrary direct-sum epi/mono, and
the separation step uses the aggregate coverage criteria.

## 2. Positive intent formula

Let `K_Q` be the formal context with object set `E`, attribute set `P`, and

```text
U I_Q p  iff  U in H^Q_(o(p),p).                       (2.1)
```

Its attribute extents are exactly the Q halfspaces.  Theorem 1 therefore
says that its formal extents are precisely `L_Q(A)`.  Define `K_S` from the
valley halfspaces in the same way.

For `C subset E`, its Q derivation is

```text
C'_Q={p in P : no selected U in C hits p},             (2.2)
```

the full set of uncovered peak occurrences.  If `C` is quotient closed,
then

```text
o(C'_Q)=E minus C.                                     (2.3)
```

Indeed an owner in `C` hits all its own ports by its identity, while every
omitted owner has an uncovered port by closedness.  Every closed intent `T`
is uniquely `C'_Q` for its paired closed extent `C=T'_Q`.  Hence:

### Corollary 2 (unsigned owner-weighted partition functions)

```text
R_Q(A;q)=sum_(T in Int(K_Q)) q^(|E|-|o(T)|),
R_S(A;q)=sum_(T in Int(K_S)) q^(|E|-|o(T)|).            (2.4)
```

In particular `|L_Q|` is the number of closed intents of `K_Q`, and
similarly on the S side.

Formula (2.4) is positive, unlike the marked-port inclusion-exclusion.  It
is nevertheless only an exact normal form.  Comparing the two intent
families without an independently constructed transformation is the original
global problem.

## 3. A minimal generic morphism-transpose failure

The following is a two-object abstract graph-map record.  It is intentionally
not claimed to be the full indecomposable category of an algebra.

Let `E={U,W}`.  Give `U` one peak `p_U` and two valleys `v_1,v_2`, and give
`W` one peak `p_W` and one valley `w`.  The nonzero map records are:

```text
id_U: hits p_U and detects v_1,v_2,
id_W: hits p_W and detects w,
f:U->W: hits p_W and detects v_1 but not v_2.           (3.1)
```

There are no other nonidentity maps.  This is `dim Hom <=1`, is closed under
composition with identities, and its port incidence is planar.

On the quotient side, selecting `U` covers the peak of `W`, so `U` forces
`W`; selecting `W` forces nothing else.  Thus

```text
L_Q={empty,{W},{U,W}},       R_Q=1+q+q^2.              (3.2)
```

On the submodule side, selecting `W` detects only `v_1` of `U`, so it does
not force `U`; selecting `U` does not force `W`.  Hence every subset is
closed:

```text
L_S=2^E,                      R_S=1+2q+q^2.             (3.3)
```

This record is the local pattern in the hereditary source fork: the long
source-turn string maps onto one arm, detects the surviving arm valley, and
kills the other valley.  The full module category also contains the kernel,
the other arm, and their simples.  Those omitted exact-completion objects are
precisely why (3.2)--(3.3) is not an algebra counterexample.

Therefore no generic theorem about the two peak/valley marginals of a planar
graph-map relation can prove even weak OP.  It must use the global closure of
the gentle string set under factors, images, kernels, and the other arm.

## 4. Literal context transpose fails inside `J^3=0` tilted type A

Transposing a formal context reverses its concept lattice.  Consequently, if
`K_S` were equivalent to `K_Q^T` after any of the standard deletion of
duplicate or reducible rows/columns, one would necessarily have

```text
L_S(A) isomorphic to L_Q(A)^op.                         (4.1)
```

This already fails for hereditary

```text
1 -> 2 <- 3.                                           (4.2)
```

It is radical-square-zero, a gentle tree (hence iterated tilted of type
`A_3`), and has only one turn, so no repeated crossing is involved.  Write

```text
a=S1, b=S2, c=S3, x=M12, y=M23, t=M123.
```

The complete Horn rules are

```text
Q: x->a, y->c, t->a, t->c, {x,y}->t;   b isolated,
S: t->x, t->y, x->b, y->b;             a,c isolated.   (4.3)
```

Both systems have profile `[1,3,5,6,5,3,1]` and 24 states, but their
inclusion lattices are not anti-isomorphic.

On the Q side the state `{a,c}` has exactly two lower covers, `{a}` and
`{c}`, and exactly four upper covers, obtained by adjoining respectively
`b,x,y,t`.  Thus its cover-degree pair is

```text
(lower,upper)=(2,4).                                    (4.4)
```

On the S side the nontrivial four-variable factor has the six states

```text
empty, {b}, {b,x}, {b,y}, {b,x,y}, {b,x,y,t},           (4.5)
```

with cover-degree pairs

```text
(0,1),(1,2),(1,1),(1,1),(2,1),(1,0).                   (4.6)
```

The independent Boolean coordinates `a,c` contribute `(r,2-r)` for Boolean
rank `r=0,1,2`.  To have four lower covers one must use `(2,1)` from (4.6)
and `r=2`, which gives upper degree one, not two.  Hence no S state has
cover-degree `(4,2)`, the degree required for the image of (4.4) under an
anti-isomorphism.  This proves the failure of (4.1) without a machine.

Thus exact abelian completion repairs the **number** in the minimal datum,
but not by identifying the two non-hit contexts under formal transpose.  The
obstruction already satisfies both `J^3=0` and the strongest possible
no-repeated-crossing test.

## 5. Why the `J^3=0` live-path matching is not enough

Let `A=kQ/I` be gentle in the standard quadratic monomial convention, and
let

```text
mathcal P={alpha beta : alpha beta notin I}             (5.1)
```

be its live composable length-two paths.

### Lemma 3 (radical-cube-zero matching)

`J^3=0` if and only if no arrow belongs to two members of `mathcal P`, once
as the second arrow and once as the first.  Equivalently, the live pairs
form a matching on the arrow set.

### Proof

Gentleness already gives at most one live predecessor and at most one live
successor for each arrow.  If `alpha beta` and `beta gamma` are both live,
then neither quadratic subpath of `alpha beta gamma` lies in the monomial
ideal, so the length-three path survives and `J^3 !=0`.  Conversely every
surviving length-three path supplies exactly such two live pairs.  QED.

This structural reduction excludes the adjacent-crossing `A4` overlap of the
08:40 notes: its central live arrow has both a live predecessor and a live
successor.  It does not exclude inverse source/sink turns, and those are
already enough for Section 4.

There is also an exact scalar obstruction in the same radical-cube-zero
scope.  The free `A3` turn admits the accidental unmarked replacement

```text
R(H_peak;q)=[2]_q R(H_valley;q).                        (5.2)
```

Extend both boundary arms by one unary predecessor.  The peak fragment is
the seven-object bowtie with rules

```text
u->x->a, v->y->b, t->a, t->b, {x,y}->t,                (5.3)
```

and the extended valley fragment has rules

```text
t->x,y, u->x, v->y, x->b, y->b.                        (5.4)
```

Direct deletion of `t` in (5.3), and ordinary ideal enumeration in (5.4),
give

```text
R_bow(q)=[1,2,3,5,4,3,2,1],
R_ext-valley(q)=[1,1,2,3,3,3,1],                       (5.5)

R_bow(q)-[2]_q R_ext-valley(q)
 =-2q^4-3q^5-2q^6.                                    (5.6)
```

At `q=1`, this is

```text
21 - 2*14 = -7.                                        (5.7)
```

The bowtie is realized by the gentle presentation with arrows

```text
a:1->3, b:2->3, c:3->1, d:3->2
```

and relations `ad=bc=ca=db=0` (paths read left-to-right).  Its live pairs
are `ac` and `bd`, a matching, and every path of length three meets `ca` or
`db`; hence `J^3=0`.  The full algebra still satisfies OP (it is
self-opposite after relabelling).  Equation (5.6) says only that the local
scalar context replacement is not compositional, even in the matched-live-
turn class.

## 6. The serial boundary where the mechanism closes

Suppose `A` is a basic Nakayama algebra.  Write its indecomposables as

```text
M(i,l)=P_i/rad^l P_i,       1<=l<=c_i=length(P_i).      (6.1)
```

Every target is uniserial with simple top.  If a direct sum maps onto it,
some component hits the top and is already epic.  Dually, if a uniserial
source embeds in a direct sum, one coordinate is monic: otherwise all
coordinate kernels are nonzero and contain the unique simple socle.  Thus
there are no collective peak/valley rules.

The quotient-closed choices are independent prefix cutoffs in the chains
with fixed top, while the submodule-closed choices are independent prefix
cutoffs in the chains with fixed socle.  If `d_j=length(I_j)`, then

```text
R_Q(A;q)=product_i [c_i+1]_q,
R_S(A;q)=product_j [d_j+1]_q.                            (6.2)
```

For completeness, the equality of the chain-length multisets has a short
threshold proof.  Put `e_i=i+c_i-1`, using a periodic integer lift in the
cyclic case.  Kupisch admissibility makes `e_i` nondecreasing.  The intervals
ending at a fixed `j` form a terminal block, so for every `r>=1`,

```text
d_j>=r  iff  e_(j-r+1)>=j  iff  c_(j-r+1)>=r.            (6.3)
```

Translation `i -> i+r-1` therefore bijects the indices with `c_i>=r` and
those with `d_j>=r`.  Equality of all threshold counts gives

```text
multiset_i(c_i)=multiset_j(d_j).                        (6.4)
```

Pair top and socle chains of equal length and match equal cutoff levels.
This is an explicit rank-preserving product-of-chains transpose and proves
graded OP.  The argument is field-independent and works componentwise; it
independently reproduces
`2026-07-11-2202-nakayama-legal-rooted-theorem.md` with the disconnected
clarification in
`2026-07-11-2207-nakayama-disconnected-zero-heart-correction.md`.

The important structural input is uniseriality, not merely `J^3=0` or the
absence of repeated crossings.  The source/sink `A3` turn is the first
multiport object and already destroys literal Galois transpose.

## 7. Route verdict

Theorem 1 and Corollary 2 are useful positive normal forms: they replace the
signed port expansion by concrete closed halfspaces and an unsigned
owner-weighted intent enumerator.  They also make the transpose obligation
precise.

The tested generic continuations are closed:

- graph-map marginal transpose fails before exact completion by (3.2)--(3.3);
- exact formal-context transpose fails on radical-square-zero hereditary
  `A3` by (4.4)--(4.6);
- scalar local count replacement fails composition inside `J^3=0` by
  (5.6).

A surviving nonserial proof must therefore transform several exact-completion
objects together and may not preserve the concept lattice or individual
context cells.  In `J^3=0` language it must couple the inverse-turn path
cells globally across the matching of live pairs.  Merely asserting a
count-preserving transformation of the complete intent families would be
equivalent in strength to weak OP and is not presented as progress.

## Proposed ledger changes

- Add Theorem 1 and Corollary 2 as `proved/agent`: peak/valley non-hit
  halfspaces are respectively Q/S closed, generate the whole closure systems
  by intersections, and give the unsigned owner-weighted intent formulas.
- Add a dead end: generic planar graph-map/morphism transpose fails on the
  two-object record (3.1), with profiles `1+q+q^2` and `1+2q+q^2`; exact
  factor/kernel completion is necessary.
- Add a stronger dead end: literal formal-context transpose fails even for
  radical-square-zero hereditary `A3`, hence `J^3=0`, tilted type `A`, and
  no repeated crossing do not suffice.  The cover-degree certificate is
  (4.4)--(4.6).
- Record Lemma 3 and the radical-cube-zero bowtie defect (5.6): live paths
  form an arrow matching, but the scalar `A3` replacement is not
  compositional even in this scope.
- Record serial/Nakayama uniseriality as the exact positive boundary for this
  context mechanism; the class theorem itself is already proved in the
  cited op-invariance notes.
