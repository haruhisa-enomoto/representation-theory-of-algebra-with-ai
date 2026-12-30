Date: 2026-07-12 14:30 JST
Agent: codex
Type: counterexample

# Hall support is the exact categorical bridge, but arbitrary PBW/PDS and one-sided symmetry both fail in type A3

## Outcome

There is an unconditional, field-free Hall-support characterization of
quotient closure which handles quotients of arbitrary direct sums exactly.
For a representation-directed category in Hom-forward order it becomes a
finite family of PBW straightening implications.

This does **not** identify those implications with positive/PDS diagrams for
an arbitrary reduced word.  The proposed general PBW lemma fails already for

```text
omega = 123212 = w_0(A3).
```

For this word there are 24 positive/PDS diagrams but only 22 raw coordinate
PBW right-ideal diagrams.  More sharply, the right and left diagram profiles
are different, and literal word reversal exchanges the two profiles.  Thus a
second proposed bypass—universal equality of right/left or
right/reversed-right PBW profiles—also fails in type `A3`.

The failure is only a failure of the proposed bridges.  No module category
realizing this exceptional PBW word as a Hom-adapted heart is asserted, so
this is not a counterexample to OP for an algebra class.

The durable certificate is:

```text
experiments/incidence-op/a3_pbw_one_sided_counterexample.g
data/incidence-op/a3_pbw_one_sided_counterexample.json
results/incidence-op/a3_pbw_one_sided_counterexample.md
```

## 1. Boolean Hall support semiring

Let `A` be representation finite over an arbitrary field.  Let
`Iso(A)` be the isomorphism classes of finite-dimensional modules and let

```text
H_B(A) = finite subsets of Iso(A).
```

Addition is union.  On singleton classes put

```text
{[M]} star {[N]}
 = { [E] : there is an exact sequence 0 -> N -> E -> M -> 0 },       (1.1)
```

and extend by unions.  The support in (1.1) is finite: the dimension vector
of `E` is fixed, and a representation-finite category has only finitely many
Krull--Schmidt multiplicity vectors of that dimension.

The multiplication is associative.  Both bracketings of

```text
[L] star [M] star [N]
```

describe exactly the modules having a filtration with successive factors
`N,M,L`; pullback or quotient by the first filtration term converts one
bracketing into the other.  Thus `H_B(A)` is an idempotent Hall semiring.  It
retains existence of extensions without Hall coefficients, cancellation, a
finite ground field, Hall polynomials, or constructible Euler
characteristics.

For `C subset ind A`, put `D=(ind A)\C` and define

```text
I_D = { [M] : M has an indecomposable summand in D }.                 (1.2)
```

### Theorem 1.1 (Hall right-ideal criterion)

```text
add C is quotient closed  iff  I_D is a right ideal of H_B(A).       (1.3)
```

### Proof

Assume `add C` is quotient closed.  Let `Q` have a summand in `D`, and
consider `0 -> K -> E -> Q -> 0`.  If `E` belonged to `add C`, quotient
closure would put `Q` in `add C`, a contradiction.  Hence every class in
`[Q] star [K]` lies in `I_D`, proving right-ideal closure.

Conversely, if `add C` is not quotient closed, choose an epimorphism

```text
E ->> Q,    E in add C,    Q indecomposable in D.                    (1.4)
```

One can take `Q` indecomposable by projecting any offending quotient onto an
outside indecomposable summand.  If `K` is the kernel, then
`[E] in [Q] star [K]`.  Right-ideal closure would put `[E]` in `I_D`,
contrary to `E in add C`.  This proves (1.3).  In particular, (1.3) sees
collective epimorphisms from arbitrary direct sums; it is not a
single-source approximation.  QED

## 2. Hom-forward PBW form and the finite straightening clauses

Let `X_1,...,X_N` be a Hom-forward order of the indecomposables of a
representation-directed algebra:

```text
Hom(X_i,X_j) != 0  implies  i <= j.                                  (2.1)
```

Auslander--Reiten duality shows

```text
Ext^1(X_i,X_j) != 0  implies  j < i.                                 (2.2)
```

Indeed, unless `X_i` is projective, a nonzero extension gives a nonzero
stable map `X_j -> tau X_i`, followed by an AR path from `tau X_i` to
`X_i`; directedness and (2.1) force `j<i`.  Self-extensions vanish as well.
Consequently the increasing Boolean Hall products are singletons:

```text
[X_1]^(a_1) star ... star [X_N]^(a_N)
   = { [ direct-sum_i X_i^(a_i) ] }.                                 (2.3)
```

For `k<l`, let `Mid(l,k)` be the middle terms of

```text
0 -> X_k -> E -> X_l -> 0.                                           (2.4)
```

Writing each `E` in the ordered form (2.3) gives the Boolean PBW
straightening relation for `[X_l] star [X_k]`.

The coordinate set (1.2) is a right ideal if and only if

```text
for every l in D, every k<l, and every E in Mid(l,k),
supp(E) intersects D.                                                 (2.5)
```

Necessity follows by multiplying `[X_l] in I_D` on the right by `[X_k]`.
For sufficiency, use the relations (2.4) to straighten a word.  A nonsplit
middle term has only summands `X_t` with `t<l`: every summand has a nonzero
component under `E -> X_l`; a zero component would split the kernel
inclusion, while a summand isomorphic to `X_l` would split the epimorphism.
Thus straightening terminates by the lexicographic vector of multiplicities
from index `N` down to `1`, refined by inversion number.  Every local rewrite
preserves the presence of a `D` letter precisely by (2.5).  This proves the
criterion.

This is the useful exact replacement for the numerical Hall-algebra idea:
all collective quotient traces are encoded, and there is no field-transfer
gap.

## 3. Exact A3 counterexample to `PDS = raw right diagram`

Take the type-`A3` reduced word

```text
omega = 1 2 3 2 1 2.
```

Its convex roots in position order are

```text
beta_1,...,beta_6 = 100,110,111,001,011,010.                         (3.1)
```

The set

```text
D={2,5}                                                              (3.2)
```

is positive/PDS.  This can be checked without quantum algebra: for positions
`j=6,5,4,3,2,1`, prepend the letter at `j` to the selected suffix from
`D`; the resulting words are respectively

```text
2, 1, 21, 31, 21, 121,
```

of lengths `1,1,2,2,2,3`, always one more than the selected suffix.

QuaGroup's exact generic PBW arithmetic gives

```text
E_5 E_1 = q E_1 E_5 + (1-q^2) E_2 E_4 + q^2 E_3.                   (3.3)
```

The last coefficient is nonzero and its PBW support `{3}` is disjoint from
`D`, although `5 in D`.  Hence the raw coordinate span `J_D` is not a right
ideal.  Exhaustive enumeration gives

```text
positive/PDS profile = [1,3,5,6,5,3,1]   (24),
right-ideal profile  = [1,3,4,5,5,3,1]   (22).                     (3.4)
```

This also shows why Cauchon theory cannot be substituted here.  Positive
diagrams index torus primes after deleting derivations; the original prime is
generally not the raw PBW coordinate span `J_D`.

## 4. Exact A3 counterexample to one-sided/reversal profile symmetry

For the same word, the raw left-ideal profile is

```text
left-ideal profile = [1,3,5,6,5,3,1]   (24),                       (4.1)
```

so right and left profiles already differ.  The literal reverse word is

```text
reverse(omega)=212321,
```

and has

```text
right profile = [1,3,5,6,5,3,1],
left profile  = [1,3,4,5,5,3,1].                                  (4.2)
```

Thus an anti-isomorphism can exchange right diagrams for `omega` with left
diagrams for the reverse coordinates, but there is no universal equality of
the two one-sided rank enumerators.

The durable script checks all 16 reduced words for `w_0(A3)`.  Exactly four
are asymmetric:

```text
123212, 212321, 232123, 321232.                                    (4.3)
```

The other 12 have the Weyl profile on both sides.

## 5. What is true for hereditary adapted words

The exceptional word `123212` is not sink/source adapted to any orientation
of `A3` (the same is true of its reverse).  This is the relevant distinction.

For a representation-finite hereditary species, Ringel proves that an
AR/Hom-admissible order of the positive roots gives the indecomposable Hall
classes as a PBW generating sequence, and that the sequence comes from a
sink sequence under Lusztig braid operators.  See Claus Michael Ringel,
*PBW-bases of quantum groups*, J. Reine Angew. Math. 470 (1996), 51--88:

```text
references/derived/text/ringel-pbw-bases-quantum-groups.txt:89-108
references/derived/text/ringel-pbw-bases-quantum-groups.txt:372-424
references/derived/text/ringel-pbw-bases-quantum-groups.txt:676-708
references/derived/text/ringel-pbw-bases-quantum-groups.txt:1326-1368
```

Oppermann--Reiten--Thomas identify the missing sets of quotient-closed
subcategories with the leftmost reduced subwords in the orientation-adapted
`c^infinity` word; see Theorem 2.2 at

```text
references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex:453-500.
```

They also state explicitly that AR-compatible readings differ only by
commutations and give the same quotient-closed correspondence at lines
`3227-3241`.

Combining those results with Theorem 1.1 proves, in the hereditary Dynkin
scope,

```text
D positive/PDS
  iff D is a quotient-deletion set
  iff the raw Hall-PBW coordinate span I_D is a right ideal.          (5.1)
```

As an independent sanity check, exact QuaGroup enumeration found zero
mismatches for all eight type-`A4` orientation-adapted `c`-sorting words
(120 diagrams each) and all 24 Coxeter-order `c`-sorting words tested in type
`D4` (192 diagrams each).  This is only a check; (5.1) already follows from
the cited hereditary theorems.

## 6. The sharply isolated tilted-heart gap

For a representation-directed tilted or incidence algebra with a Hom-forward
inversion word, Theorem 1.1 and criterion (2.5) are unconditional.  The exact
remaining claim is:

> **Hall-support/PDS rooted-circuit lemma.**  For the Hom-adapted heart word,
> the positive/PDS supports are exactly the subsets satisfying all Hall
> straightening clauses (2.5).

This is stronger than having the right root set, a Hom-forward order, or a
quantum Schubert-cell PBW presentation.  Section 3 proves those data do not
force the lemma.  In hereditary type the missing ingredient is supplied by a
complete BGP sink sequence.  Across a tilted wall, the exceptional boundary
condition in the APR/Bautista analysis is precisely the additional local
phenomenon that must be matched to the Coxeter rooted circuits.

Therefore the strongest safe bridge theorem at present is conditional on the
Hall-support/PDS rooted-circuit lemma.  The numerical Hall embedding,
Cauchon-prime identification, field transfer, and universal one-sided
symmetry should not appear as claimed steps.

## Proposed ledger changes

- Add `proved/agent`: the Boolean Hall-support right-ideal criterion,
  Theorem 1.1, valid over arbitrary fields and exact for quotients of direct
  sums.
- Add `proved/agent`: in a Hom-forward representation-directed category,
  quotient-deletion sets are characterized by the finite Hall straightening
  clauses (2.5).
- Add `refuted`: the arbitrary-reduced-word assertion
  `positive/PDS diagrams = raw coordinate PBW right-ideal diagrams`, by the
  type-`A3` word `123212` and support `{2,5}`.
- Add `refuted`: universal equality of raw coordinate PBW right/left profiles,
  equivalently the proposed right/reversed-right graded bypass.
- Keep the Hall-support/PDS rooted-circuit lemma `open` for tilted/incidence
  Hom-adapted heart words; record hereditary Dynkin as the known adapted
  model, not as evidence for arbitrary PBW words.
