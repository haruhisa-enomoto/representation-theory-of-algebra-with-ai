Date: 2026-07-17T18:52:08+09:00
Agent: codex
Type: proof
Strand: representation-directed OP audit
Related strands: Coxeter mesh words, Hom-matrix closure, killed-Green transport

# Complete audit of the representation-directed graded OP proof

## Verdict

The proof package culminating in
`2026-07-17-170538-representation-directed-graded-op-proof-synthesis.md`,
with the corrections
`2026-07-17-170853-opposite-orbit-ladders-exclusion-correction.md` and
`2026-07-17-171410-event-expansion-output-index-correction.md`, survives a
complete independent audit.

The exact conclusion remains:

> Let `A` be a basic finite-dimensional representation-directed algebra over
> an algebraically closed field, and let `N=|ind A|`. There are a finite simple
> graph `Delta`, its Coxeter group `W(Delta)`, and a reduced word `R` of length
> `N`, spelling `w_A`, such that
>
> ```text
> R_Q(A;q)=R_S(A;q)=sum_(u<=w_A) q^(N-ell(u)).
> ```
>
> Quotient-closed subcategories are the complements of the greedy-left
> reduced supports of the elements `u<=w_A`; submodule-closed subcategories
> are the complements of their greedy-right reduced supports.

Here quotient closure means closure under quotients of finite direct sums, not
only quotients of individual indecomposables. The Coxeter group can be infinite,
but the principal Bruhat interval `[e,w_A]` is finite. The theorem does not
extend the current proof to non-algebraically-closed fields or to arbitrary
representation-finite algebras. The word `basic` is a Morita normalization and
does not impose an essential restriction.

No new mathematical correction is required. The proof remains
`proved/agent`, not `proved/owner-checked` and not `proved/literature`. This
audit independently rederives all four load-bearing interfaces and supports
the marker `independently reproved: codex 2026-07-17` for claims 93 and
121--124.

## 1. Dependency structure audited

The proof is not a consequence of the earlier bounded classifications or
computations. It has four logically load-bearing parts:

1. the Hom-matrix/principal-pivot characterization of actual quotient and
   submodule closure;
2. intrinsic two-orbit ladder geometry in a finite directed
   Auslander--Reiten quiver;
3. reducedness and inverse positivity for interval-alternating word meshes;
4. the killed-Green row argument identifying the two closure families with
   greedy-left and greedy-right supports.

Once these four parts are established, the Coxeter subword theorem gives the
Bruhat formula and the explicit rank-preserving bijection. I checked each part
independently rather than using its catalog status.

## 2. Hom matrices really detect direct-sum-safe closure

Let `Omega=ind A`, let `E subset Omega` be the kept set, and put
`D=Omega-E`. Order `Omega` with `E` first and write the Hom-dimension matrix as

```text
H = [ A  B ],     U=A^(-1)B,
    [ C  F ]      S=F-CA^(-1)B.
```

For a representation-directed algebra over an algebraically closed field,
every indecomposable is Schur and a Hom-compatible order makes `H` upper
unitriangular. In particular, every principal block `A` is unimodular. The
almost-split sequences and projective radical sequences give

```text
K:=H^(-1)=I-(AR arrows)+(translation terms),
```

with the projective boundary column `[P]-[rad P]`.

### 2.1 The forward implication

If `E` is quotient-closed, its trace `t_E(Y)` belongs to `add E` for every
module `Y`: it is a quotient of a finite direct sum of objects of `E`. The
inclusion `t_E(Y)->Y` is the monic right `add E`-approximation. If `u_Y` is
the multiplicity vector of `t_E(Y)`, then

```text
A u_Y=H_(E,Y),
```

so `U>=0`. Modding out maps factoring through `add E` gives the Schur
complement `S` as a Hom-dimension matrix, hence `S>=0`. This uses the whole
trace and therefore includes direct-sum quotients. Dually, submodule closure
gives `CA^(-1)>=0` and the same `S>=0`.

### 2.2 The converse and the old-projective boundary

Assume `U>=0` and `S>=0`. For `Y in D`, put

```text
u=Ue_Y,        s=Se_Y,
T=direct_sum_(X in E) X^(u_X).
```

Then

```text
H(-u,e_Y)^T=(0,s)^T.
```

Thus `[X,T]<=[X,Y]` for every indecomposable `X`. If the column `s` vanished
on every projective in `D`, equality would hold on all indecomposable
projectives, including those in `E`; hence `T` and `Y` would have the same
dimension vector. Zwara's theorem converts the Hom inequalities into a
degeneration `T<=_deg Y`. Directedness and algebraic closedness give
`End(Y)=k`, while orbit dimensions then force `T` and `Y` to be isomorphic.
This contradicts `T in add E` and `Y notin E`. Therefore every column meets
the old projective boundary strictly.

The remaining equivalence is the ambient principal-cone criterion. In the
factor category `(mod A)/[add E]`, the principal matrix `K_DD` is the factor
mesh Euler matrix unless a retained translation has zero retained middle.
A positive vector solving the old-projective boundary equation rules out such
a zero-middle pair. It is then a positive right additive function. Iyama's
right-additive-function theorem makes the finite factor mesh category strict,
so `K_DD^(-1)` is its nonnegative Hom matrix. Its sum over old projective
rows is nonzero at `Y` exactly when

```text
Hom_(factor)(A,Y) = Y/t_E(Y)
```

is nonzero. This holds for every `Y notin E` exactly when `E` is
quotient-closed. The dual argument uses old injectives.

### 2.3 Principal-basis form

For a deleted set `D`, define the complementary-basis matrix

```text
M_D=[e_i : i notin D | K e_j : j in D].
```

Put

```text
G_D=K_DD^(-1),        N_D=K_(D^c,D)G_D.
```

In the order `(D^c,D)`,

```text
M_D^(-1) = [ I  -N_D ].
             [ 0   G_D ]
```

The preceding characterization therefore gives the exact predicate

```text
D^c is quotient-closed  iff  G_D>=0 and N_D<=0.       (Q)
```

Applying the transpose gives submodule closure. This proves that the matrix
stage is not merely an OP-equivalent renaming: it has an independently proved
categorical converse.

## 3. Intrinsic two-orbit ladders

Let `Gamma` be the Auslander--Reiten quiver of a connected
representation-directed algebra. It is finite and acyclic. Every
nonprojective almost-split sequence has nonzero middle, and ASS IV.4.9 gives
no multiple Auslander--Reiten arrows in the present algebraically closed
scope.

Each `tau`-orbit is path-totally ordered: if `z` and `tau^(-1)z` are
consecutive, a nonzero middle supplies a path

```text
z -> middle -> tau^(-1)z.
```

Translation pairs every arrow with the next arrow of an alternating ladder.
Every ladder has one representative ending at the projective end of one
orbit. There is no ladder from an orbit to itself, since it would close a
path along that orbit.

Two parallel ladders are impossible. If their projective-boundary arrows are
`x->p` and `y->p`, with `y=tau^(-d)x`, then translation gives
`p->tau^(-1)x`, and the orbit path from `tau^(-1)x` to `y` closes an
oriented cycle. The correction note supplies the equally necessary
antiparallel case: arrows `x->p_Y` and `y->p_X` would combine with the two
orbit paths into

```text
p_X -> ... -> x -> p_Y -> ... -> y -> p_X.
```

Thus the orbit graph `Delta` is simple and two adjacent orbits support one
ladder. After indexing from their projective ends, its arrows are

```text
a_r -> b_r -> a_(r+1)
```

whenever those vertices exist. The two-letter occurrence word alternates
except possibly for one initial and one terminal constant run. Consequently:

- equal or adjacent orbit labels are path-comparable;
- consecutive members of one orbit see precisely their actual mesh middles
  from each adjacent orbit;
- if an adjacent orbit misses a mesh interval, all its occurrences lie on
  one side of that interval.

These are exactly the local facts used later. A global embedding of `Gamma`
into one repetition quiver is neither assumed nor required.

## 4. Split words and interval-alternating mesh positivity

Choose a linear extension of the arrow order and label each AR vertex by its
`tau`-orbit. The resulting word is `R`. Incomparable vertices have distinct
nonadjacent labels, so changing the linear extension only interchanges
commuting generators.

For a selected set `D`, split each old orbit at omitted vertices. The maximal
selected runs become new Coxeter labels. Join two run labels precisely when
an inherited AR arrow joins them, and call the resulting word `R_D^split`.

### 4.1 Reduced old support implies a reduced split word

First add every possible edge between runs lying over adjacent old labels.
Mapping each run generator to its old generator defines a Coxeter-group
homomorphism. If the old `D`-subword is reduced of length `|D|`, its split
preimage also has length `|D|` and is reduced. A nonactual added edge joins
two run intervals whose occurrences are separated. Deleting such an edge
preserves reducedness: in the root calculation, one side has no occurrence
of the other generator, so the changed Cartan entry is sampled only against
a zero coordinate. Deleting all nonactual edges proves that
`R_D^split` is reduced in the actual run graph.

The two-orbit ladder description also gives, column by column,

```text
K(R_D^split;t)=K_DD(t),
```

where ordinary arrows have degree one and translation terms degree two.
Every two-letter projection of the split word is interval-alternating.

### 4.2 The interval-alternating theorem

Let `Q=(i_1,...,i_m)` be an interval-alternating word and put

```text
beta_r=s_(i_1)...s_(i_(r-1))(alpha_(i_r)).
```

If `Q` is reduced, every `beta_r` is a positive root. For consecutive
occurrences `p<q` of the same label, the reflection telescope gives

```text
beta_p+beta_q=sum_(p<r<q, i_r adjacent to i_q) beta_r.
```

Interval alternation makes the right side exactly the mesh middle. At a
first occurrence the boundary defect is `alpha_i` plus earlier positive
roots, hence has strictly positive height. Root height is therefore a
positive right additive function on the finite word-mesh category.

The mesh category is a `tau`-category, and Iyama's theorem says that a
finite projective category with a right additive function is strict. Its
homogeneous mesh resolutions give

```text
H_Q(t)K_Q(t)=I,
```

so `K_Q(t)^(-1)=H_Q(t)` is coefficientwise nonnegative.

Conversely, at the first nonreduced position `q`, the cancellation root is
negative. Pairing the new inverse column against the positive root-height
vector gives a negative scalar supported only on first-occurrence rows.
Hence `K_Q(1)^(-1)` has a negative entry. Therefore

```text
Q reduced
  iff K_Q(1)^(-1)>=0
  iff K_Q(t)^(-1) is coefficientwise nonnegative.       (IA)
```

For the full AR word, `K_R(1)^(-1)=H` is the nonnegative Hom matrix. The
converse in `(IA)` proves that `R` itself is reduced. For every reduced old
support `D`, the split construction and the forward implication prove

```text
G_D=K_DD^(-1)>=0.                                      (gamma1)
```

## 5. Killed-Green transport and greedy supports

The most delicate audit was the passage from `G_D>=0` to the off-diagonal
condition `N_D<=0` in `(Q)`.

### 5.1 Row automaton

Triangular solution of `N_D K_DD=K_(D^c,D)` gives a local automaton. Start
at a position `u` with the simple coordinate vector of its orbit. At a
deleted position, update its coordinate by the corresponding reflection,
using only actual middle occurrences. At a kept position, zero that
coordinate. If an adjacent orbit has no occurrence in the current mesh
interval, omit its stale coordinate. Denote the output by `phi_u`. Direct
substitution in the triangular equations gives

```text
N_D[u,z]=-phi_u(z)                  for u outside D,
G_D[z,x]= phi_z(x)                  for z,x in D, z<=x.
```

### 5.2 Corrected event expansion

Compare this pruned automaton with the honest Coxeter root walk which
reflects at every deleted position and never zeros a kept coordinate. The
difference-of-products identity for the two sequences of linear operators
gives an exact Duhamel expansion. At a kept event `e`, let `c_e>0` be the
honest coordinate erased there. At a missing-middle event `p`, let `d_p` be
the sum of the honest adjacent coordinates omitted there. At an output
position `x`, the correct scalar formula is

```text
phi_u(x)=honest_u(x)
          -sum_(kept e<x) c_e phi_e(x)
          -sum_(mask p<x) d_p phi_p(x)
          -d_x.                                           (E)
```

The final `-d_x` is the term supplied by
`2026-07-17-171410-event-expansion-output-index-correction.md`.

Suppose the honest walk first cancels at the deleted position `x`. Before
that reflection it is the simple root of the label of `x`, and afterward it
is its negative. A missing adjacent label at an earlier mesh interval lies
entirely on one side by the ladder theorem. If it has not yet occurred, its
coordinate never started; if it has already ended, its coordinate is frozen.
A nonzero frozen coordinate is incompatible with reaching a simple root at
`x`. Thus every mask coefficient through `x`, including `d_x`, is zero.
Formula `(E)` specializes to

```text
phi_u(x)=-1-sum_e c_e phi_e(x),       c_e>0.              (C)
```

### 5.3 The three sign consequences

If `D` is reduced but not greedy-left, strong exchange supplies an unused
start `u` whose honest walk cancels at some `x in D`. In `(C)`, either some
`phi_e(x)<0`, giving `N_D[e,x]>0`, or all event terms are nonnegative, giving
`phi_u(x)<=-1` and hence `N_D[u,x]>0`. Therefore

```text
D reduced and not greedy-left  =>  N_D has a positive entry.
```

If `D` is nonreduced, the deletion property supplies an internal start
`z in D` which cancels at a later `x in D`. When `G_D>=0`, the left side of
`(C)` is `G_D[z,x]>=0`, so some event has `phi_e(x)<0`, again giving a
positive entry of `N_D`. Hence

```text
G_D>=0 and D nonreduced  =>  N_D has a positive entry.
```

Finally suppose `D` is greedy-left and reduced. For each `u outside D`, the
word consisting of `u` followed by the deleted positions after `u` is
reduced; otherwise strong exchange would move the support left. Applying
`gamma1` to this word and using one-row block inversion gives
`-N_D[u,-]>=0`. Thus `N_D<=0`.

Combining these statements with `(Q)` proves

```text
D^c is quotient-closed  iff  D is the greedy-left reduced support
                               of its Coxeter element.     (L)
```

Applying the same argument to `A^op` reverses the AR word and transposes the
mesh matrix. Greedy-left in the reversed word is greedy-right in `R`, so

```text
D^c is submodule-closed iff D is the greedy-right reduced support. (R)
```

## 6. Bruhat conclusion

The full word `R` is reduced and spells an element `w_A` of length `N`.
The Coxeter subword theorem identifies the elements admitting reduced
supports in `R` with the Bruhat interval `[e,w_A]`. Every such element has
one greedy-left and one greedy-right support, both of cardinality `ell(u)`.
Equations `(L)` and `(R)` therefore give

```text
R_Q(A;q)=R_S(A;q)=sum_(u<=w_A) q^(N-ell(u)),
```

and the explicit bijection

```text
Omega-left_R(u)  ->  Omega-right_R(u).
```

Disconnected algebras follow by products. Morita equivalence transports the
two closure families and their ranks, so the basic hypothesis is only a
normalization.

## 7. Adversarial audit

The proof passed the active ledger checklist as follows.

1. **Direct sums:** handled by the full trace `t_E` and the right/left
   rejective characterization, not by individual quotient tests.
2. **Handedness and grading:** the proof uses right modules; `A^op` reverses
   the word; deleted support length `ell(u)` becomes kept rank `N-ell(u)`.
3. **No equivalent-strength gap:** the matrix predicate has a categorical
   converse, and every remaining Coxeter sign assertion is independently
   proved.
4. **Scope:** algebraic closedness is used for unvalued arrows and Schur
   endomorphism rings. No finite-field or general representation-finite
   extension is asserted.
5. **Realizability and valuations:** the theorem uses the actual AR quiver;
   ASS removes multiple arrows in this scope. It does not infer the result
   from arbitrary synthetic translation quivers.
6. **Boundary terms:** first/projective occurrences and the projective
   radical columns are retained; the proof does not use an unmarked
   principal restriction.
7. **Composition and termination:** the global word is finite, exchange is
   the full unbounded Coxeter exchange, and greedy supports are unique.
8. **Canonicality:** changing the linear extension swaps only commuting
   labels, so the spelled element and the greedy subcategories are unchanged.
9. **Prior corrections:** both the antiparallel-ladder exclusion and the
   output mask `-d_x` are necessary. After insertion, neither changes the
   downstream conclusion.

As a finite regression check, I reran

```text
SUBCAT_RESEARCH_ROOT=<local-path> \
  uv run python \
  experiments/op-invariance/representation_directed_d5_bruhat_control.py
```

The run completed successfully and left the repository unchanged. It again
gives 492 adapted words and 840 quotient-closed and 840 submodule-closed
states in the fixed nonhereditary fifteen-object `D5` control. This is a
check on conventions and interfaces, not an input to the universal proof.

## 8. Exact literature checks

The load-bearing imported facts match their use.

- ASS, *Elements of the Representation Theory of Associative Algebras I*,
  Proposition IV.4.9: no multiple arrows for representation-finite
  algebras; local extraction
  `references/derived/text/assem-simson-skowronski-elements-I.txt`, lines
  10204--10229. The orbit-quiver definition is at lines 28986--29000.
- Iyama, *tau-Categories I*: a mesh category of a `tau`-species is a
  `tau`-category; local extraction
  `references/derived/text/iyama-tau-categories-i.txt`, lines 302--315.
- Iyama, *The relationship between homological properties and representation
  theoretic realization of artin algebras*: right additive functions and
  strictness, `references/items/arxiv/math0307392v1/source/TAU4new.tex`,
  lines 403--405, 454--467, and 555--557.
- Zwara, *Degenerations for modules over representation-finite algebras*:
  Hom order equals degeneration order in the representation-finite scope,
  with the incoming/outgoing conversion at fixed Grothendieck class;
  `references/derived/text/zwara-degenerations-representation-finite.txt`,
  lines 50--70 and 109--119.
- Bjorner--Brenti, *Combinatorics of Coxeter Groups*: strong exchange and the
  Bruhat subword property;
  `references/derived/text/bjorner-brenti-combinatorics-coxeter-groups.txt`,
  lines 1208--1256 and 2006--2010.

These exact source checks support only the imported lemmas. The assembled OP
theorem remains an agent proof rather than a literature theorem.

## 9. Evidence-hygiene finding

Several intermediate Claude phase notes refer to the ignored directory
`.research-scratch/op-invariance/claude-rr-20260717/`, which is no longer
present. Those missing scratch paths must not be treated as permanent proof
evidence. The permanent synthesis notes contain the proof architecture, and
the argument in Sections 3--5 above independently reconstructs the
load-bearing ladder, event-expansion, and sign proofs. Thus this is a record
quality issue, not a surviving mathematical gap.

## Proposed ledger changes

- Retain claim 124 at `proved/agent`, with exactly its existing
  representation-directed algebraically closed scope.
- Add this note as a complete independent audit and record
  `independently reproved: codex 2026-07-17` for claims 93 and 121--124.
- Treat the two existing correction notes as incorporated and complete; add
  no new correction or open proof obligation.
- Do not treat the vanished scratch deliverables as evidence; use the
  permanent synthesis, correction notes, and this audit.
