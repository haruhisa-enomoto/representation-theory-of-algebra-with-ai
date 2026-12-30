Date: 2026-07-14T15:39:30+09:00
Agent: codex
Type: computation
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; root-pair contact commutator

# Exact antimatroid spectrum of the two-root contact defect

## 1. Outcome

Fix a five-ground antimatroid on

```text
S={P,R,q,a,d}
```

with the mandatory actual good bases

```text
empty, P, R, PR, Pq, Rq, PRq,                       (1.1)
```

and assume every good base containing `q` contains `P` or `R`.  This is the
literal two-root chart-cover hypothesis, without imposing the remaining
actual-AR contact restrictions.  For the contact residue

```text
delta_contact=K_<q+1/6,                              (1.2)
```

where `K_<q` is the sum of the actual localized-curvature weights of all
q-free good bases, two facts are exact and proof-level.

1. `delta_contact` depends only on the q-free feasible family, not on its
   q-containing completion.
2. If the q-free family remains the clean lower root simplex

   ```text
   empty,P,R,PR,
   ```

   then `delta_contact=0`.  A contact cannot change the availability degree
   of one of these bases without adding a q-free good base.

An exhaustive five-ground antimatroid calculation then gives a finite safe
over-approximation of all contact values:

```text
0, 1/6, 1/2, 2/3, 5/6, 1, 7/6.                      (1.3)
```

No negative value occurs.  The only inclusion-minimal nonzero q-free
changes are the collective bases `PRa` and `PRd`, with both singleton-root
faces absent; each has residue `+1/6`.  Actual AR morphology can and does
exclude abstract rows from this list, so (1.3) is a discriminator rather
than a realizability theorem.

## 2. Direct proof of completion independence

Let `L` be the q-free feasible family.  If `B in L` contains `P`, then

```text
B union Pq=Bq
```

is feasible by union closure.  The same argument uses `Rq` when `B`
contains `R`.  Conversely, if `B` contains neither root, the root-cover
hypothesis forbids `Bq`.  Thus the availability of `q` at every q-free base
is determined by `L` and the root flag.  Availability of each of the other
four elements is, by definition, determined by membership of the
corresponding one-element extension in `L`.  Hence every local weight of a
q-free base, and therefore (1.2), depends only on `L`.

For the clean lower family, the available degrees in the full five-support
are forced:

```text
P:  R,q        -> -1/6,
R:  P,q        -> -1/6,
PR: q          -> +1/6.                              (2.1)
```

The empty base has zero curvature weight.  Therefore

```text
K_<q=-1/6,       delta_contact=0.                    (2.2)
```

This sharpens the contact-stable root-Cech formula: a nonzero lower defect
is equivalent to an actual enlargement of the q-free family, not merely a
change in an unrecorded upper chart.

## 3. Exhaustive finite calculation

The permanent artifacts are

```text
experiments/op-invariance/c5_two_root_contact_antimatroid_spectrum.py
data/op-invariance/c5_two_root_contact_antimatroid_spectrum.json
results/op-invariance/c5_two_root_contact_antimatroid_spectrum.md.
```

The exact command is

```text
uv run python experiments/op-invariance/c5_two_root_contact_antimatroid_spectrum.py
```

The script encodes accessibility, union closure, the seven mandatory bases
(1.1), and the root-cover condition as finite Boolean clauses.  It performs
unit propagation and exhaustive branching, then independently rechecks all
axioms on every output family.  The run has

```text
1093 complete antimatroids,
102 distinct q-free feasible families,
0 q-free families with two different delta_contact values. (3.1)
```

The complete model multiplicities are

| `delta_contact` | models |
|---:|---:|
| `0` | `91` |
| `1/6` | `230` |
| `1/2` | `26` |
| `2/3` | `262` |
| `5/6` | `292` |
| `1` | `167` |
| `7/6` | `25` |

All `63` completions whose q-free family is exactly the clean lower simplex
have zero residue, independently confirming (2.2).

If one additionally imposes the necessary actual-rootedness filter that
every nonempty q-free good base contains `P` or `R`, then `63` q-free
families remain.  Their distinct-family spectrum is

```text
delta 0:    1 family,
delta 1/6:  8 families,
delta 2/3:  8 families,
delta 5/6: 17 families,
delta 1:   20 families,
delta 7/6:  9 families.                              (3.2)
```

The abstract `1/2` row disappears under this rootedness filter.  No claim is
made that every family in (3.2) is realized by a representation-finite AR
quiver.

The run was reproduced under a 1 GiB virtual-memory cap.  Peak RSS was
`42728` KiB and no swap was used.

## 4. Minimal collective activation rows

Order q-free changes by inclusion of their added good bases beyond
`empty,P,R,PR`.  The exhaustive list has exactly two minimal nonzero
patterns:

```text
add PRa only: delta_contact=1/6,
add PRd only: delta_contact=1/6.                      (4.1)
```

Accessibility uses the predecessor `PR`, while `Pa,Ra` (or `Pd,Rd`) remain
absent.  Union closure with `PRq` supplies the corresponding upper base.
Thus (4.1) is exactly the collective two-root activation shape in which the
pair edge is born with both singleton faces missing.  It is the cheapest
abstract witness to the previously proved non-face-closure of the actual
root-by-activation Hasse edges.

The active actual-AR contact audit must now decide which of (4.1), its
one-sided enlargements, and the larger spectra survive the finite
middle-feeder/endpoint/reverse/wall morphology.  The enumeration itself
does not perform that representation-theoretic step.

## Proposed ledger changes

- Strengthen the contact-stable root-Cech statement: the lower residue is
  determined solely by the q-free family and vanishes exactly on the clean
  lower simplex.
- Record the exact finite abstract spectrum (1.3) as
  `verified-computationally` under the displayed constraints, explicitly as
  an actual-AR over-approximation.
- Use `PRa` and `PRd` as mandatory collective-activation controls for any
  proposed colored product differential; do not infer their actual-AR
  realizability from the antimatroid calculation.
