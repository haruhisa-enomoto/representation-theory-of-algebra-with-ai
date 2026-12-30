Date: 2026-07-12 10:50 JST
Agent: codex
Type: correction

# Field-independence audit for the type-A relative OP certificate

## Point requiring repair

The field-independence sentence in
`2026-07-12-1040-codex-dynkin-type-a-relative-op.md` cited one-dimensional
`Hom`/`Ext^1` spaces and normalization of nonzero components.  That explains
why one support pattern represents every joint map, but by itself it does not
exclude characteristic-dependent kernel or cokernel decompositions.  This note
supplies the missing argument.  The certified conclusion does **not** need to be
narrowed to GF(2).

## Hom-character lemma

Let `Q` be any orientation of a Dynkin diagram of type A over an arbitrary
field `k`.  Write `I,J,W` for indecomposable interval representations.

The following standard interval facts are elementary from the thin
representations.

1. `End(I)=k` and `dim Hom(I,J) <= 1`.
2. A nonzero interval map has a canonical representative whose nonzero vertex
   components are identities.
3. A composition of two canonical interval maps is either zero or the
   canonical nonzero map.  This is decided by the supports and arrow directions;
   no sum of scalar terms occurs.
4. The type-A module category is representation-directed.  Ordering its
   indecomposables compatibly with nonzero radical maps makes the Hom matrix

   ```
   H[W,U] = dim Hom(W,U)
   ```

   unitriangular.  Hence the full Hom-dimension vector of a module uniquely
   determines its Krull--Schmidt multiplicity vector.

Consider first a morphism

```
f : X = direct-sum_U U^{m_U} -> Z
```

with `Z` indecomposable.  Since each `Hom(U,Z)` has dimension at most one, a
change of basis in each isotypic block `U^{m_U}` reduces its coefficient row to
either zero or `(1,0,...,0)`.  Thus the morphism, up to an automorphism of `X`,
is determined by the set of indecomposable types on which it is nonzero.

For every interval `W`, left exactness gives

```
dim Hom(W, ker f)
  = dim Hom(W,X) - rank(Hom(W,f)).                     (1)
```

The target of `Hom(W,f)` is `Hom(W,Z)`, of dimension at most one.  Its rank is
one exactly when at least one canonical composition

```
W -> U -> Z
```

from a supported component is nonzero; otherwise it is zero.  By fact 3 this
test is field-independent.  Therefore the entire Hom-dimension vector of
`ker f` is field-independent.  Unitriangularity of `H` then makes every
indecomposable multiplicity in `ker f` field-independent.

Dually, for

```
g : Z -> Y = direct-sum_U U^{m_U},       C = coker g,
```

apply `Hom(-,W)` to obtain

```
dim Hom(C,W)
  = dim Hom(Y,W) - rank(Hom(g,W)).                       (2)
```

Again the target `Hom(Z,W)` has dimension at most one, and the rank is one
exactly when some canonical composition `Z -> U -> W` is nonzero.  The matrix
with entries `dim Hom(U,W)` is the transpose presentation of the same
unitriangular Hom character, so (2) uniquely and field-independently determines
the Krull--Schmidt multiplicities of `C`.

Finally, epi/mono status is also field-independent: the indecomposable root is
thin, so every relevant vertex map has target or source dimension at most one.
It has rank one precisely when the selected interval components cover that
vertex.  Thus the complete joint deflation and inflation production tables for
a fixed additive object set are independent of `k`.

This argument avoids any assertion that an arbitrary 0/1 matrix has
characteristic-independent rank.  Only the induced Hom-character maps occur,
and their ranks are forced to be zero or one.

## Field-independence of the torsion(-free) object sets

It remains to check that the exact categories being tested are the same interval
subsets over every field.  In Dynkin finite type every torsion class is
functorially finite and is `Fac M` for its basic support-tau-tilting generator.
For a split type-A path algebra:

- the interval AR quiver and `tau` are combinatorial;
- tau-rigidity is decided by the vanishings `Hom(M,tau M)=0`, hence by the same
  field-independent interval Hom table;
- membership in `Fac M` is existence of a joint epi onto an interval, hence by
  the field-independent support/coverage test above.

Consequently the basic support-tau-tilting objects and their torsion-class
interval subsets are independent of the field.  Torsion-free classes follow by
vector-space duality over the opposite orientation.  This also explains why the
same Catalan class lists are obtained over GF(2) and over an arbitrary field;
the computation did not use a field-specific extension-closure accident.

Combining this observation with the Hom-character lemma proves that every
profile in the A2--A4 certificate is the same over every field.  In particular,
the statement in `2026-07-12-1040-codex-dynkin-type-a-relative-op.md` remains
valid for split `kQ` over arbitrary `k`.

## Artifact clarification and reruns

The live experiment documentation and regenerated JSON/Markdown outputs now
include the Hom-character justification:

- `experiments/relative-program/dynkin_type_a_relative_op.py`
- `data/relative-program/dynkin_type_a_relative_op_a2_a4_v1.json`
- `results/relative-program/dynkin_type_a_relative_op_a2_a4_v1.md`

The full certificate was rerun with

```
bash tools/uv-run python experiments/relative-program/dynkin_type_a_relative_op.py
```

and again returned 318/318 graded matches, with every internal assertion
passing.

The three unit-anchor functions were independently rerun exactly as follows:

```
bash tools/uv-run python -c "import subcat.test_type_a_exact as t; t.test_a2_nonsplit_sequence_and_ambient_profiles(); t.test_zigzag_junction_class_profile(); t.test_vector_duality_swaps_all_productions(); print('type_a_exact anchors: 3 passed')"
```

Output:

```
type_a_exact anchors: 3 passed
```

## Proposed ledger changes

- When recording the A2--A4 computational result proposed in
  `2026-07-12-1040-codex-dynkin-type-a-relative-op.md`, cite this correction for
  the field transfer.  The scope remains arbitrary fields for the split type-A
  path algebra; do not narrow it to GF(2).
- Record the Hom-character kernel/cokernel lemma as the certification mechanism:
  one-dimensional interval Hom spaces reduce the induced Hom maps to
  field-independent ranks zero or one, and the unitriangular Hom character
  recovers the complement multisegment.
