Date: 2026-07-12 13:55 JST
Agent: codex
Type: computation

# A new nonpalindromic tilted-A6 window has exactly the predicted Bruhat profile

## Outcome

The surviving aggregate tilted-window conjecture passes a fixed, genuinely
discriminating three-case battery:

```text
radical-square-zero A3,       5 indecomposables,      18 states;
tilted-A5 crossing,          13 indecomposables,     504 states;
tilted-A6 crossing tail,     18 indecomposables,   3,120 states.
```

The first two rows reverify the existing statewise sorting certificates.  The
third is new and independent.  It is the one-sided projective-tail extension
of the crossing algebra, with bound quiver

```text
star -> 1 -> 0 -> 3,
             \-> 4,
        2 -> 0,

(1->0->4)=0,       (2->0->3)=0.                            (0.1)
```

It is a tilted algebra of type `A6`: Assem's exact type-`A_n`
characterization applies because the underlying graph is a tree, the two
relations are quadratic zero-relations in the crossed pattern at the unique
four-valent vertex, the extra arrow only extends an outer arm, and no
forbidden `G_t` occurs.  Independently, the inherited monomial string/no-band
certificate proves representation-finiteness and gives exactly 18 string
modules.

This algebra is not isomorphic to its opposite.  The central vertex is the
unique four-valent vertex, and its unique non-leaf arm is
`star->1->0`, directed toward the center.  In the opposite it is directed
`0->1->star`; a bound-quiver isomorphism must fix the central vertex and
preserve vertex degrees, so it cannot identify the two orientations.

Its quotient profile is nonpalindromic:

```text
R_Q coefficients =
[1,6,20,50,102,176,263,346,405,424,398,335,252,168,98,49,20,6,1].  (0.2)
```

Exact QPA enumeration over `GF(2)` supplies all 18 dimension vectors.  The
Tits Gram matrix has determinant `7`.  Exhausting every positive `A6`
root basis with this Gram matrix gives exactly 12 bases.  In eight of them
the complete module-root set is an inversion set.  The resulting four
distinct Weyl-group elements, in one-line notation, are

```text
5764312,       6574312,       6754132,       6754213.          (0.3)
```

For every element in (0.3), exact subword dynamic programming proves

```text
|[e,w]|=3,120,

sum_(u<=w) q^length(u) =
[1,6,20,49,98,168,252,335,398,424,405,346,263,176,102,50,20,6,1].  (0.4)
```

The list in (0.4) is the coefficientwise reverse of (0.2).  Consequently,
for this new algebra and every root realization satisfying the inversion-set
hypothesis,

```text
R_Q(A;q)=sum_(u<=w) q^(18-length(u)).                         (0.5)
```

The remaining four positive Gram embeddings do **not** give inversion sets.
Thus (0.5) is not a vacuous consequence of recognizing the Tits form as
`A6`; the load-bearing inversion-set hypothesis was tested exactly.

No aggregate counterexample was found.

## Exact certificate

The paired artifacts are

```text
experiments/incidence-op/tilted_bruhat_profile_battery.py
data/incidence-op/tilted_bruhat_profile_battery.json
results/incidence-op/tilted_bruhat_profile_battery.md
```

Run from the repository root:

```text
bash tools/uv-run python experiments/incidence-op/tilted_bruhat_profile_battery.py
```

The script uses exact integer root arithmetic and exact permutations in
`S_4`, `S_6`, and `S_7`.  It regenerates the new 18-vector list through the
trusted QPA AR-knitting prefix, reconstructs the Tits form directly from
(0.1), exhausts the 12 positive `A6` Gram bases, exhausts all 5,040 elements
of `S_7` only to recognize inversion sets, and enumerates each principal
Bruhat interval via the subword property.  It reads the independently
computed Q profile and the two existing fixed sorting rows from

```text
data/op-invariance/one_point_extension_amplifier_probe.json
data/incidence-op/tilted_sorting_wall_certificate.json
```

and records both SHA-256 digests.  This is a three-case battery, not an
algebra census.

## Scope and interpretation

The new case is independent of the earlier crossing in three useful senses:

1. it has a sixth vertex and five additional indecomposables;
2. its full quotient lattice has 3,120 rather than 504 states;
3. not every positive root-lattice identification makes its module roots an
   inversion set.

The calculation proves only the aggregate formula (0.5) in this `GF(2)`
scope.  It does not identify individual quotient-closed sets with sorted
supports, and it does not prove that an AIRT splice exists in general.  It
does prove the robust conditional needed for this fixed algebra: whichever
of the exhaustive positive root bases an AIRT construction selects, **if**
its root window is `Inv(w)`, the resulting principal interval has the right
profile.

## Proposed ledger changes

- Add `verified-computationally` for the fixed tilted-`A6` crossing-tail
  algebra over `GF(2)`: all positive `A6` root realizations whose complete
  18-root set is `Inv(w)` give the coefficientwise identity (0.5).
- Cite the exhaustive counts `12` positive Gram bases, `8` inversion-set
  embeddings, and the four elements (0.3); this makes explicit that Tits-form
  recognition alone is insufficient.
- Do not record a tilted-class theorem, a statewise sorting correspondence,
  or an OP counterexample.
