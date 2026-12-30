Date: 2026-07-11 16:16 JST
Agent: codex
Type: computation

# Equivariant folding hunt: eight targeted quadratic actions, no mismatch

## Outcome

This is the EQUIVARIANT-FOLDING-HUNT route of the approved OP campaign.  It
uses the finite-field brick-orbit descent theorem of
`2026-07-11-1553-galois-orbit-descent-control.md` as an exact counterexample
engine.  It is not a generic census.

I tested two mandatory controls and six theoretically selected diagram
involutions.  Seven rows satisfy the full descent hypotheses; the crossed
bowtie is retained only as an explicitly uncertified diagnostic because two
indecomposables are not bricks.  Every row has equal invariant orbit-weighted
Fac and Sub profiles.  Thus no descended OP counterexample was found.

The strongest negative-search result is the crossing fold.  Its split profile
is non-palindromic,

```text
[1,5,14,30,51,71,83,82,69,49,29,14,5,1],
```

but its certified descended profile is

```text
[1,3,5,7,8,7,5,3,1].
```

The non-palindromic cycle bowtie also has a certified all-brick descent,
independently backed by its no-band string certificate; its orbit profile is

```text
[1,2,3,4,4,3,2,1].
```

All seven certified orbit profiles are palindromic cyclotomic products.  This
is an exact observation in the stated scope, not a general folding theorem.
It explains the practical obstruction encountered by this hunt: in every
dangerous non-palindromic specimen, the chosen diagram symmetry removes the
asymmetric sectors rather than exposing an equivariant Q/S discrepancy.

## 1. Descent criterion and what was actually counted

Let `K=GF(4)`, `k=GF(2)`, and let the nontrivial Galois element act on scalars
by `lambda -> lambda^2` and on a split bound quiver by the displayed diagram
involution.  Under the brick-split hypotheses proved in
`2026-07-11-1553-galois-orbit-descent-control.md`, indecomposables of the fixed
`k`-algebra are the Galois orbits of split indecomposables, and

```text
R_Q(A;q) = sum_{C in L_Q(B)^G} q^|C/G|,
R_S(A;q) = sum_{C in L_S(B)^G} q^|C/G|.               (1.1)
```

For an invariant set under an involution,

```text
|C/G| = (|C| + |C intersect Fix(ind B)|)/2.            (1.2)
```

Thus this is a genuinely equivariant/fixed-object refinement of split OP;
ordinary equality `R_Q(B)=R_S(B)` does not imply (1.1).

The computation uses:

1. QPA enumeration over both `GF(2)` and `GF(4)`;
2. the semilinear twist constructed from every module's full arrow matrices;
3. `IsomorphicModules` to identify the induced permutation (never dimension
   vectors alone);
4. exact all-Hom-image Fac Horn rules, hence quotients of direct sums;
5. exact joint-kernel Sub Horn rules;
6. enumeration only of unions of module orbits, graded by the number of
   selected orbits.

Every presentation action is audited at the arrow endpoints and on the exact
relation set.  The fork Auslander presentation has one redundant relation
whose image is only equal modulo the ideal; the explicit ideal calculation in
the original descent note is retained as the manual certificate.  All other
seven actions preserve the displayed relation sets literally.

## 2. Exact scope and results

| action | split indecs | module orbits | descent status | invariant Q/S sets | orbit profile |
|---|---:|---:|---|---:|---|
| hereditary `D4`, swap two leaves | 12 | 9 | certified control | 48 / 48 | `[1,3,5,7,8,8,7,5,3,1]` |
| `Aus(k(1->2<-3))`, swap arms | 18 | 12 | certified control | 200 / 200 | `[1,4,9,16,24,30,32,30,24,16,9,4,1]` |
| crossing, swap both input/output pairs | 13 | 8 | certified | 40 / 40 | `[1,3,5,7,8,7,5,3,1]` |
| cycle bowtie, swap arms | 11 | 7 | certified | 20 / 20 | `[1,2,3,4,4,3,2,1]` |
| crossed bowtie, swap arms | 11 | 7 | **diagnostic only** | 20 / 20 | `[1,2,3,4,4,3,2,1]` |
| commutative square, swap arms | 11 | 8 | certified | 40 / 40 | `[1,3,5,7,8,7,5,3,1]` |
| `star_tail`, swap the two short arms | 14 | 11 | certified | 144 / 144 | `[1,4,9,15,20,23,23,20,15,9,4,1]` |
| commutative-square tail, swap arms | 18 | 14 | certified | 288 / 288 | `[1,4,9,16,24,32,38,40,38,32,24,16,9,4,1]` |

The first two rows reproduce the mandatory control polynomials exactly; the
script aborts if either changes.

### Presentation actions

- Crossing: `1<->2`, `3<->4`, `a<->b`, `c<->d`; the zero paths `ad` and
  `bc` are exchanged.
- Both bowties: `2<->3`, `a1<->a2`, `a3<->a4`; the four monomial relations
  are permuted.
- Commutative square and its tail: the two middle vertices and both arm-arrow
  pairs are swapped; the commutativity relation changes sign, while the tail
  is fixed.
- `star_tail`: the two short arms are swapped while the killed long path `ad`
  is fixed.

The JSON records, for every row, the full zero-based permutation of QPA
indecomposables, all dimension and top-dimension vectors, all endomorphism
dimensions over both fields, presentation-action audit, Horn hashes and rule
counts, closed-family preservation flags, and both invariant profiles.

## 3. Certification audit

For `D4`, the fork Auslander algebra, crossing, the commutative square,
`star_tail`, and the commutative-square tail, the `GF(2)` and `GF(4)` module
lists have the same pairwise-distinct dimension vectors in the same order and
all indecomposables over both fields have one-dimensional endomorphism
algebra.  This is the scalar-extension shortcut proved in the descent note;
Hom base change transports the exact Horn systems.

The cycle bowtie has repeated dimension vectors, but its eleven pairs

```text
(dimension vector, top dimension vector)
```

are pairwise distinct.  QPA obtains the same ordered signature list over
`GF(2)` and `GF(4)`, and every indecomposable over both fields is a brick.
Hom base change therefore keeps every `GF(2)` indecomposable indecomposable;
the distinct signatures and equal counts identify and exhaust the `GF(4)`
list.  This gives the same scalar-extension shortcut with top data resolving
the repeated dimension vectors.

Independently, the existing exact certificate

```text
data/counterexamples/bowtie_cycle_rank_fail.json
```

proves that it is a representation-finite monomial string algebra with no
band and exactly eleven string modules.  Strings and the graph-map
trace/joint-kernel rules are field-independent.  Thus the top-signature and
string arguments give two independent certificates for the field alignment;
neither identifies modules by dimension vector alone.

The crossed bowtie has the same exact no-band string certificate, but QPA
finds endomorphism dimension `2` for zero-based indecomposables `1` and `2`
over both fields.  It fails the Brick-split hypothesis and is therefore not a
descended-algebra claim.  Its matching fixed-family profile is diagnostic
only; no Schur-index or stabilizer-form assertion is made.

All certified rows have:

```text
presentation action certified                 = true,
semilinear module action an involution         = true,
Fac and Sub closed families action-invariant   = true,
finite-field descent hypotheses                = true.
```

## 4. Exact cyclotomic collapse in this scope

Put

```text
B=1+q, C=1+q^2, F5=1+q+q^2+q^3+q^4,
Phi3=1+q+q^2, Phi6=1-q+q^2.
```

The invariant profiles factor as follows:

```text
D4 control             B^3 C Phi6 Phi3,
fork Auslander         B^2 C F5^2,
crossing               B^2 C F5,
cycle bowtie           B C F5,
commutative square     B^2 C F5,
star_tail              B^3 C Phi6 Phi3^2,
comm-square tail       B^4 C Phi6^2 Phi3^2.           (4.1)
```

The crossed-bowtie diagnostic has the same factor `B C F5`.  In particular,
the split crossing, cycle bowtie, fork Auslander, commutative square, and
commutative-square tail profiles are non-palindromic, while their invariant
orbit profiles are palindromic.  The fold is not merely inheriting split rank
symmetry.

Equation (4.1) is not promoted to a class theorem.  The actions were selected
because their fixed sectors were plausible failure loci, and the calculation
instead found that those sectors have unusually rigid cyclotomic products.
A new hunt would need a symmetry whose invariant module orbits retain an
unsealed asymmetric Horn interface; adding more symmetric arms of the same
types would only repeat the mechanism tested here.

## 5. Reproduction and artifacts

Run from the repository root:

```text
bash tools/uv-run python experiments/op-invariance/galois_orbit_profile_probe.py
```

Artifacts:

- script: `experiments/op-invariance/galois_orbit_profile_probe.py`;
- machine certificate: `data/op-invariance/galois_orbit_profile_probe.json`;
- readable result: `results/op-invariance/galois_orbit_profile_probe.md`.

The command regenerates the Horn systems in temporary files, reruns both
field enumerations and all module twists, checks the mandatory controls, and
rewrites the paired JSON/Markdown outputs.  No cached invariant profile is
used.

## 6. Verdict

No mismatch occurred, so no counterexample artifacts beyond the paired
targeted computation are required.  The brick-orbit descent engine remains a
mathematically clean counterexample mechanism, but the first seven certified
forms show a concrete search obstruction: the most natural arm symmetries of
the known non-palindromic specimens project to palindromic cyclotomic fixed
sectors.

I stopped after the two predeclared symmetric-attachment cases.  Extending
this to a generic automorphism census would violate the campaign mandate and
would add evidence without a new mechanism.

## Proposed ledger changes

1. Extend the scoped equivariant-descent computation from two to seven
   certified quadratic actions: the mandatory `D4`/fork controls plus
   crossing, cycle bowtie, commutative square, `star_tail`, and the
   commutative-square tail.  Record exact orbit profiles and that no mismatch
   occurs.
2. Keep the crossed bowtie explicitly diagnostic/unpromoted because
   Brick-split fails at two indecomposables.
3. Record the exact negative-search obstruction, not a conjecture: all seven
   certified orbit profiles in this scope are palindromic cyclotomic products,
   even when the split profile is non-palindromic.
4. Do not claim an equivariant OP theorem or a new algebra class.  Any renewed
   hunt should target an actual symmetry retaining an unsealed asymmetric
   interface, not widen these symmetric-arm families.
