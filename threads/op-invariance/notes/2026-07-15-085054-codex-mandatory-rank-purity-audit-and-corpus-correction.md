Date: 2026-07-15T08:50:54+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: native-relative-op, translation-quiver-realizability, exact-euler-characteristics

# Independent incidence/rank-purity audit and translation-quiver corpus correction

## 0. Outcome

The overlap-incidence package in
`2026-07-15-081659-codex-overlap-incidence-native-minus-one-theorem.md`
survives an independent proof audit.  In particular:

1. pointwise plus/minus cell-incidence equality localizes to each
   intersection component;
2. cross-rank purity gives one top rank in that component, after which a
   unitriangular binomial inversion recovers the complete mark-size
   histogram on each shore;
3. the native transform and its inverse are exactly

   ```text
   m^epsilon(R)=sum_(P superset R) F_P^epsilon(-1),
   F_R^epsilon(-1)=sum_(P superset R)
       (-1)^(|P|-|R|)m^epsilon(P).
   ```

Cross-rank purity itself remains open universally.  A useful exact
reformulation is obtained by fixing an intersection member `R`: incident
cells are precisely the packets whose mandatory mark is **full relative to
`R`**.  Thus rank purity is exactly a size-balance assertion for plus/minus
full relative owners over every base `R`.  This reformulation does not prove
the assertion, but it exposes a boundary-conservation problem in the
`R`-refined wall construction.

Two naive proofs fail already on hereditary `A3`: the relative full owner is
not transported by the bare simultaneous `tau^-` slide, and singleton
mandatory witnesses do not give a private vertexwise pairing.  The latter
failure is mediated by a common survivor outside both owner packets, so a
characteristic-based proof must propagate the complete support through that
common sector rather than match only the first singleton witnesses.

A new permanent verifier exhausts all connected acyclic binary exact
translation-incidence presentations through `n=6`.  All `184610` of them
(`2,12,156,3942,180498` by size) are principal on both marked sides, have
equal pointwise incidence multiplicities, and are cross-rank-pure.  The
same holds for all `5520` A0--A4 presentations and all eight A5-positive
presentations in this bounded labelled/topological enumeration.

The stored asymmetric ladder-profile corpus needs a correction.  Its `122`
records all have principal marked hypergraphs and pointwise incidence
equality, and all fail rank purity, but **none** satisfies the defining exact
translation-incidence axiom.  They are abstract malformed ladder data, not a
synthetic translation-quiver tier and not counterexamples in the realizable
scope.

## 1. Independent proof of the overlap component theorem

Let the two shores consist of Boolean intervals

```text
I_a^+=[L_a^+,U_a^+],       I_b^-=[L_b^-,U_b^-],
```

and join two opposite-shore cells when their intervals meet.  Put

```text
m^+(R)=#{a:R in I_a^+},       m^-(R)=#{b:R in I_b^-}.
```

Assume `m^+(R)=m^-(R)` for every `R` and that intersecting opposite-shore
cells have equal top rank.

### 1.1 Component localization

If `R` occurs in one cell, multiplicity equality says that it occurs on both
shores.  Every plus cell and every minus cell containing `R` intersect at
`R`, hence form a complete bipartite subgraph.  In particular all cells
incident with `R` lie in one graph component.  Therefore, for every component
`K`, the restricted incidence multiplicities still satisfy

```text
m_K^+(R)=m_K^-(R)       for every R.                          (1.1)
```

There is no hidden partition assumption here: several same-shore cells may
contain `R`, but any opposite-shore cell containing `R` joins all of them.

### 1.2 Binomial inversion

Equal top ranks propagate along edges, so every top in a connected component
`K` has one rank `r`.  On one shore, let `a_s` be the number of cells of
dimension `s=|U-L|`.  For `d>=0`, double-count incidences with Boolean members
of rank `r-d`:

```text
N_d
 = sum_(|R|=r-d) m_K(R)
 = sum_(s>=d) a_s binom(s,d).                                (1.2)
```

Indeed a dimension-`s` interval with top rank `r` contains exactly
`binom(s,d)` members of rank `r-d`.  Equation (1.1) makes every `N_d` the
same on both shores.  The matrix `(binom(s,d))_(d,s)`, ordered by increasing
`d,s`, is triangular with diagonal one, so all `a_s` agree.  For mandatory
cells

```text
I_B^epsilon=[B-sigma_B^epsilon,B],
```

the dimension is `|sigma_B^epsilon|`; hence this proves componentwise
mark-size balance and supplies a rank-and-mark preserving matching of the
two cell multisets.  Such a matching need not itself consist of intersection
edges.

### 1.3 Exact cross-intersection criterion

Two mandatory cells with tops `B,C` meet if and only if each lower endpoint
lies below the other top:

```text
B-C subset sigma_B^+,       C-B subset sigma_C^-.            (1.3)
```

Under (1.3), `B intersect C` is an explicit common member.  Conversely any
common member forces both containments.  Since

```text
|B|-|C|=|B-C|-|C-B|,
```

cross-rank purity is exactly

```text
|B-C|=|C-B| whenever (1.3) holds.                            (1.4)
```

This verifies all logical transitions in Theorem 1.1 of the cited note.

## 2. Independent proof of the native minus-one transform

For a fixed final packet `B`, let `h_B^epsilon(P)` be its audited Boolean
prefix indicator and let

```text
mu_B^epsilon(T)=sum_(P subset T)(-1)^(|T|-|P|)h_B^epsilon(P).
```

The mandatory-wall theorem says that this transform is zero when `B` is
inadmissible and is the delta function at `sigma_B^epsilon` when `B` is
admissible.  Therefore, for `R subset B`,

```text
1_(R in I_B^epsilon)
 = sum_(B-R subset T subset B) mu_B^epsilon(T).              (2.1)
```

After inserting the definition of `mu`, the coefficient of `h_B(P)` is

```text
sum_((B-R) union P subset T subset B)(-1)^(|T|-|P|).
```

This Boolean alternating sum vanishes unless `(B-R) union P=B`, equivalently
`R subset P`; in the surviving case it equals
`(-1)^(|B|-|P|)`.  Hence

```text
1_(R in I_B^epsilon)
 = sum_(R subset P subset B)(-1)^(|B|-|P|)h_B^epsilon(P).
                                                                  (2.2)
```

Sum (2.2) over all `B superset R`, interchange `B` and `P`, and write
`D=B-P`.  The audited native-prefix dictionary gives

```text
h_(P union D)^+(P)=1 iff D is deflation-closed in U_P,
h_(P union D)^-(P)=1 iff D is inflation-closed in U_P,
U_P=E_P/[P].                                                   (2.3)
```

Thus the inner signed sum over `D` is the corresponding native closure
polynomial at `-1`, proving

```text
m^epsilon(R)=sum_(P superset R)F_P^epsilon(-1).               (2.4)
```

Upper Boolean Moebius inversion of (2.4) gives

```text
F_R^epsilon(-1)
 = sum_(P superset R)(-1)^(|P|-|R|)m^epsilon(P).              (2.5)
```

Consequently pointwise incidence equality is equivalent to the family of
native relative minus-one identities.  This is an equivalence, not a proof
of those identities; its value is that it relocates overlap multiplicity to
Euler cancellation in the exact principal-filter models.

## 3. Fixed-base reduction to full relative owners

Fix `R subset B`, put `D=B-R`, and restrict the prefix indicator to the face
above `R`:

```text
tilde h_(B,R)^epsilon(T)=h_B^epsilon(R union T),       T subset D.
                                                                    (3.1)
```

When `B` is admissible, `h_B(P)=1_(sigma_B subset P)`.  Therefore (3.1) is
the principal upset with relative mandatory mark

```text
tilde sigma_(B,R)^epsilon
 = sigma_B^epsilon-R
 = sigma_B^epsilon intersect D.                              (3.2)
```

Now

```text
R in I_B^epsilon
 iff B-R subset sigma_B^epsilon
 iff tilde sigma_(B,R)^epsilon=D.                            (3.3)
```

Thus a cell incident with `R` is exactly a **full relative owner** `D` over
base `R`.  If plus top `B=R union D` and minus top `C=R union E` are both
incident at `R`, their rank equality is simply `|D|=|E|`.  Conversely any
pair of full relative owners gives such a cross-intersection.  Universal
cross-rank purity is therefore equivalent to:

> For each base `R`, every plus full relative owner `D` and every minus full
> relative owner `E` have equal cardinality.

This is an equivalent-strength target, but it exposes structure not visible
in the raw pair `(B,C)`: the problem becomes conservation of the number of
new mandatory boundary labels after a common base has been installed.

There is an important categorical qualification.  Wallwise, the base wall
transported to the common final factor is `W_B^epsilon(R)`, and adding
`T subset D` gives `W_B^epsilon(R union T)`.  To realize this face by factors,
one must install the `T`-relative conflation structure before quotienting by
`T`.  It is not the unrefined native iteration `U_R/[T]`.  The non-Markov
warning in
`2026-07-15-075257-codex-native-prefix-fubini-and-alternating-mode-obstruction.md`
therefore remains in force.  The unconditional content of (3.1)--(3.3) is
the Boolean restriction and the common-final-factor wall interpretation.

## 4. Why the first two transports fail

### 4.1 Bare relative `tau^-` slide

The tempting fixed-base rule sends a plus full owner `D` to
`tau^-(D)` while retaining `R`.  It succeeds on the minimal `A2` control:

```text
R={1},   B={0,1},   D=sigma_B^+={0},
tau^-D={2},   C={1,2},   sigma_C^-={2}.
```

It already fails on the inward hereditary `A3` fork.  With the exact mesh
numbering in `data/op-invariance/ladder_law_full_verification_v1.json`,

```text
R={0},   B={0,1},   D=sigma_B^+={1}.
```

Here `tau^-D={4}`, but `{0,4}` is not minus-admissible.  The actual minus
full relative owner at the same base is

```text
E={3},   C={0,3},   sigma_C^-={3}.
```

Both owners have size one, so rank purity holds while the raw slide fails.
This is the fixed-base instance of the widespread full-packet slide failures
recorded in Section 6 of
`2026-07-15-070746-codex-cumulative-mandatory-wall-mobius-theorem.md`.

### 4.2 Singleton witnesses are coupled through a common survivor

The equioriented hereditary `A3` mesh gives the first two-label obstruction
to a private-witness matching.  Its exact presentation is

```text
n=6,
tau={3:5, 4:1, 5:2},
arrows: 4->3, 5->4, 0->4, 1->5, 1->0, 2->1.
```

Take

```text
R={0},       D={1,2},       B={0,1,2},   sigma_B^+=D,
E={3,4},     C={0,3,4},     sigma_C^-=E.
```

The only vertex outside `R union D union E` is the common survivor
`F={5}`.  The direct positive-part radical-support calculation gives the
following witness supports and mandatory hyperedges.

| side and top | witness | support | edge in the owner |
|---|---:|---|---|
| plus, `{0,1,2}` | `3` | `{3,4}` | `{1}` |
| plus, `{0,1,2}` | `4` | `{4,5}` | `{1,2}` |
| plus, `{0,1,2}` | `5` | `{5}` | `{2}` |
| minus, `{0,3,4}` | `1` | `{1,5}` | `{3,4}` |
| minus, `{0,3,4}` | `2` | `{1,2}` | `{4}` |
| minus, `{0,3,4}` | `5` | `{5}` | `{3}` |

On the plus side, the singleton witnesses assign `1 -> 3` and `2 -> 5`;
on the reversed/minus side they assign `3 -> 5` and `4 -> 2`.  The same
outside survivor `5` certifies one mandatory label on each shore, while the
remaining singleton witnesses lie on different supports.  Hence identity of
the first private witness cannot pair all of `D` with all of `E`.  The mixed
edges `{1,2}` and `{3,4}` also show that the full hitting problem is not the
disjoint union of singleton problems.

This does not refute rank purity.  It identifies what a witness-transport
proof must retain: the complete alternating/Nakayama characteristic through
the common survivor sector `F`, with a conservation statement at its two
boundaries.  Shell-by-shell translation or identity of singleton witnesses
throws away precisely that coupling.

## 5. Exhaustive exact translation-quiver audit through `n=6`

The permanent verifier is

```text
experiments/op-invariance/mandatory_rank_purity_tq_audit.py
```

with paired artifacts

```text
data/op-invariance/mandatory_rank_purity_tq_audit.json
results/op-invariance/mandatory_rank_purity_tq_audit.md.
```

It was run from the repository root by

```text
uv run python experiments/op-invariance/mandatory_rank_purity_tq_audit.py
```

in `304.5` seconds.

### 5.1 Enumeration convention

For each `n=2,...,6`, the verifier enumerates all partial injective
translations `tau` on the fixed vertex set.  The defining equations

```text
mult(y->x)=mult(tau(x)->y)
```

partition ordered pairs into equality orbits.  It retains the orbits all of
whose arrows point forward in the fixed topological labelling, assigns each
such orbit multiplicity zero or one, and retains the weakly connected
presentations.  Every connected acyclic binary translation quiver admits a
topological labelling of this form.  The count is of presentations, not
isomorphism classes: an object with several topological labellings is
duplicated.

For every presentation and every killed packet, the verifier reconstructs
the plus and reversed/minus radical supports, cut walls, admissible packets,
mandatory marks, and all cell memberships.  Nonprincipal marked hypergraphs
would stop the run.  It then checks pointwise multiplicity equality and every
cross-intersection for top-rank equality.  The A0--A4 and positive-additive
A5 filters are the same bounded translation-quiver filters used in the
existing orbit audit; the floating feasibility witness for A5 is
rationalized and checked exactly.

### 5.2 Certified counts

| n | connected exact TQ presentations | principal | incidence equal | rank pure | A0--A4 | A5 |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 2 | 2 | 1 | 0 |
| 3 | 12 | 12 | 12 | 12 | 4 | 1 |
| 4 | 156 | 156 | 156 | 156 | 26 | 0 |
| 5 | 3942 | 3942 | 3942 | 3942 | 296 | 1 |
| 6 | 180498 | 180498 | 180498 | 180498 | 5193 | 6 |

Thus there is no cross-rank-purity failure in this exact bounded sector.
This is `verified-computationally` only through `n=6`; it is neither an
unbounded translation-quiver theorem nor an AR-realizability theorem.

## 6. Correction to the asymmetric ladder-profile corpus

The verifier also revalidates all `122` stored mismatch records from

```text
data/op-invariance/ladder_profile_translation_quivers.json
data/op-invariance/ladder_profile_translation_quivers_ax_seed101.json
data/op-invariance/ladder_profile_translation_quivers_ax_seed202.json
data/op-invariance/ladder_profile_translation_quivers_ax_seed303.json
data/op-invariance/ladder_profile_translation_quivers_ax_seed404.json
data/op-invariance/ladder_profile_translation_quivers_ax_seed505.json.
```

The corrected status is:

```text
records                                      122
valid exact translation quivers                0
principal marked records                     122
pointwise incidence multiplicity equal       122
cross-rank-pure records                         0
```

The smallest recorded rank failure has `n=7` and is source index `16` in
the seed-505 file:

```text
tau={5:3,6:1},
arrows: 1->2, 1->3, 3->4, 4->5, 2->6, 3->6.
```

At `R={4}`, the plus top `{3,4}` has mark `{3}` and rank two, while the minus
top `{4}` has empty mark and rank one.  But the mesh at `x=5`, `tau(x)=3`
violates translation incidence at `y=6`:

```text
mult(6->5)=0 != 1=mult(3->6).
```

This single missing counterpart already excludes the record from the exact
translation-quiver scope.  The same defining check fails on every record,
even where stored A0--A4 flags are true.  The corpus remains a useful abstract
counterexample to deriving rank purity from principality plus pointwise
incidence equality alone, but it supplies no translation-quiver, AR-quiver,
or algebra counterexample.

## 7. Status and next exact gap

- The incidence component theorem, the cross-intersection criterion, the
  native minus-one transform, and upper inversion are independently
  reproved here; their status is `proved/agent`.
- Cross-rank purity is `verified-computationally` on all connected acyclic
  binary exact translation-incidence presentations through `n=6`, including
  the stated A0--A4/A5 strata.  It remains `open` universally.
- No counterexample survives the exact translation-incidence check.  The
  `122` asymmetric ladder records must not be cited as synthetic translation
  quivers.
- The fixed-base full-relative-owner formulation is exact and potentially
  useful despite being equivalent in strength to rank purity.  Its remaining
  categorical content is a boundary-conservation law for whole
  alternating/Nakayama characteristics through the common survivor sector.
  Neither raw `tau^-` shell motion nor independent singleton witnesses can
  establish that law.
- The native/non-Markov distinction is load-bearing: no argument may replace
  the relative-conflation-refined face above `R` by the unrefined iteration
  `U_R/[T]`.

## Proposed ledger changes

- Record an independent `proved/agent` audit of the multiplicity-weighted
  component theorem and of
  `m^epsilon(R)=sum_(P superset R)F_P^epsilon(-1)` with its upper Boolean
  inverse.
- Add the exact fixed-base reformulation: a cell incident with `R` is a full
  relative owner over `R`, and cross-rank purity is precisely equality of the
  cardinalities of every opposite-shore pair of such owners.  Preserve the
  relative-conflation/non-Markov qualification.
- Add `verified-computationally`: all connected acyclic binary exact
  translation-incidence presentations through `n=6` are principal,
  pointwise incidence-equal, and cross-rank-pure, with counts
  `2,12,156,3942,180498`; the A0--A4 counts are `1,4,26,296,5193` and the A5
  counts are `0,1,0,1,6`.
- Correct the asymmetric ladder-profile corpus: all `122` marked records are
  principal and incidence-equal and all are rank-mixed, but `0/122` satisfy
  exact translation incidence.  Treat them only as abstract malformed ladder
  data, not translation-quiver counterexamples.
- Keep universal cross-rank purity open.  The next structural gap is a
  conservation theorem for full alternating/Nakayama characteristics across
  a common base and survivor sector; record the inward-`A3` bare-slide and
  equioriented-`A3` singleton-witness failures as obstructions to weaker
  transports.
