Date: 2026-07-12 11:29 JST
Agent: codex
Type: correction

# The affine-D5 root-position labeling does not identify the n6 deletion antimatroid with the sorting antimatroid

## Outcome

For the hard six-point incidence algebra and the affine-`D5` word in
`2026-07-12-1255-codex-affine-d5-bruhat-certificate.md`, the most canonical
statewise strengthening is false already in missing rank one.

The inversion root at the second position of the displayed word labels an
indecomposable which cannot be deleted from the full quotient-closed class.
But the singleton containing the second position is an Armstrong-sorted
support.  Hence the unique position-to-module bijection obtained by matching
inversion roots with dimension roots does **not** carry sorted supports to
complements of quotient-closed subcategories.

This does not affect the exact numerical identity

```text
R_Q(q)=sum_(u<=w) q^(38-length(u)).
```

It refutes only the proposed root-compatible statewise explanation of that
identity.  In particular, it is not an OP counterexample.

## Minimal witness

Use the simple-root basis from the affine certificate:

```text
alpha1=e4,    alpha2=e1,
```

and recall that the word begins

```text
s1 s2 s1 s3 ... .
```

The second inversion root is therefore

```text
beta2=s1(alpha2)=alpha1+alpha2=e1+e4.             (1)
```

Thus root matching sends position `2` (one-based) to the unique
indecomposable `X` of vertex dimension vector

```text
dim X=(0,1,0,0,1,0).                              (2)
```

It is the thin interval representation on the comparable pair `1<4`.

On the Coxeter side, `{2}` is a sorted support: it represents `s2`, and
position `2` is the first occurrence of the letter `s2` in the word.  Hence
the lexicographically first reduced subword for `s2` is precisely this
singleton.

On the representation side, let `Y` be the thin representation on the fork

```text
1<4,   1<5,
```

with both nonzero structure maps equal to the identity.  Its dimension vector
is

```text
dim Y=(0,1,0,0,1,1).                              (3)
```

The simple subrepresentation supported at the maximal point `5` has quotient
`X`, so there is an epimorphism

```text
Y ->> X.                                           (4)
```

Consequently the full indecomposable set with `X` deleted is not
quotient-closed: it still contains `Y` but omits the quotient `X`.  Thus the
missing singleton `{X}` is not feasible in the deletion antimatroid, whereas
the corresponding position singleton `{2}` is feasible in the sorting
antimatroid.

In the exact QPA/Horn ordering used by
`canonical_matrix_transpose_battery.py`, `Y` and `X` have zero-based indices
`1` and `19`; the dumped rule is the unary implication

```text
{1} -> 19.
```

The hand quotient (4) makes the obstruction independent of that transient
indexing and of the finite-field computation.

## Scope of the correction

The failure is specifically for the root-sequence labeling dictated by the
unimodular affine basis and the fixed reduced word.  It does not rule out:

- a non-root-compatible relabeling of the same abstract sorting antimatroid;
- a different reduced word for the same or another Coxeter element;
- a Coxeter construction which explains only the rank polynomial rather than
  the complete closure system.

Any future sorting-surgery theorem must therefore not assert that inversion
root position alone identifies a module and its deletion coordinate in the
naive way used above.

## Proposed ledger changes

- Record as `refuted` the candidate claim that, for the fixed n6 affine-`D5`
  certificate, inversion-root matching sends the complete Armstrong sorting
  antimatroid to the quotient-deletion antimatroid.  Cite the missing-rank-one
  witness (1)--(4).
- Retain the graded Bruhat-interval identity unchanged; this correction does
  not challenge its exact 39-coefficient verification.
