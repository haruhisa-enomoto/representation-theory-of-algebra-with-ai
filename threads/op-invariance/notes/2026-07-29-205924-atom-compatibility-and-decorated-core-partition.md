# Nonzero cores are compatible atom families, and binomial weights are spectators

Date: 2026-07-29T20:59:24+09:00
Agent: Codex
Type: proof and route reduction
Strand: direct AR wall balance
Campaign: algebraically closed OP resolution

## 1. Scope and notation

Continue the signed-core setting and atom terminology of
`2026-07-29-205414-wall-core-atomization-and-direct-ar-interface.md`.
For a Q atom `B`, write `S(B)` for the unique sink SCC of `Gamma[B]` and

```text
Z(B) = B union N^-(B).
```

The results below are finite translation-quiver combinatorics, hence apply in
particular to the multiplicity-free Auslander--Reiten quiver of every basic
representation-finite algebra over an algebraically closed field.

## 2. Pairwise compatibility

Call two distinct Q atoms `B,B'` **compatible** when

```text
S(B) cap B' = emptyset = S(B') cap B,
N^-(B) cap B' subseteq B,
N^-(B') cap B subseteq B'.
```

The last two conditions say equivalently that each atom is
predecessor-closed in `B union B'`.  Call a finite family compatible when
each pair in it is compatible.

### Theorem

For a finite family `F` of distinct Q atoms, the following are equivalent.

1. `F` is pairwise compatible.
2. Its union

   ```text
   C = union_(B in F) B
   ```

   is a nonzero Q core, and the canonical predecessor-basin atomization of
   `C` is exactly `F`.

In this case

```text
mu_Q(C) = (-1)^|F|,
C union N^-(C) = union_(B in F) Z(B).
```

Thus nonzero Q cores are exactly the independent sets in the incompatibility
graph on Q atoms, with the empty family corresponding to the empty core.
The dual statement holds for S atoms, using source SCCs,
successor-closedness, and `N^+`.

### Proof

Suppose first that `F` is pairwise compatible.  Pairwise
predecessor-closedness implies that every `B in F` is predecessor-closed in
the full union `C`: if `y->z`, with `z in B` and `y in C`, choose an atom
`B'` containing `y` and apply compatibility of `B` and `B'`.

The terminal component `S(B)` remains a sink SCC in `Gamma[C]`.  Indeed, a
path from outside `B` into `B` contradicts predecessor-closedness of `B`.
An edge from `S(B)` into another atom `B'` would, by
predecessor-closedness of `B'`, put its source in `B'`, contradicting
`S(B) cap B'=emptyset`.  Every vertex of `C` belongs to some atom and hence
has a path to that atom's sink.  Therefore the sink SCCs of `Gamma[C]` are
exactly the components `S(B)`.

For `y in B`, predecessor-closedness makes the predecessor cone of `y`
inside `C` identical to the cone inside `B`.  Ancestor-cone locality of
factor ladders gives

```text
y in Dead_Q(C) iff y in Dead_Q(B).
```

Every atom has all of its dead vertices in its sink and at least one there.
The disjointness condition on terminal components ensures that no atom's
dead sink vertex lies in another atom.  Hence all dead vertices of `C` lie
in its sink SCCs and every sink SCC contains one.  The sink-SCC theorem
gives `mu_Q(C)=(-1)^|F|`.

Finally, the predecessor basin in `C` of `S(B)` is exactly `B`.  The
inclusion `B` into the basin is the atom property.  Conversely, a vertex
outside `B` cannot have a path into `B`, by predecessor-closedness.  Thus
the canonical atomization recovers `F`.

For the converse, let `F` be the canonical predecessor-basin family of a
nonzero core.  Each basin is predecessor-closed in `C`, hence any two are
predecessor-closed in their union.  A sink SCC cannot belong to a different
sink's basin, so their terminal-component intersections are empty.  Thus
the basins are pairwise compatible.  The formula for `mu_Q` follows from
the sink-SCC theorem, and the zone formula follows from

```text
N^-(union B) = union N^-(B).
```

Arrow reversal proves the S version.

## 3. Exact atom partition formula

Let `A_Q` be the set of Q atoms, and include the empty family among the
compatible families.  For such a family put

```text
U(F) = union_(B in F) B,
Z(F) = union_(B in F) Z(B),
```

with both unions empty for `F=emptyset`.  The signed-core formula and the
theorem give the exact quotient-deletion profile

```text
F_Q(x)
 = sum_(F compatible in A_Q)
     (-1)^|F| x^|U(F)| (1+x)^(n-|Z(F)|).
```

The submodule-deletion profile has the dual formula over compatible S atoms,
with successor zones.

This is a union-weighted independence partition function.  It is not an
ordinary product over atoms: compatible atoms may overlap, so neither
`|U(F)|` nor `|Z(F)|` is additive.

## 4. Decorated-core expansion

Expand the binomial factor by choosing a **spectator set**

```text
E subseteq V(Gamma) \ Z(F).
```

Then

```text
F_Q(x)
 = sum_(F compatible) sum_(E subseteq V\Z(F))
     (-1)^|F| x^(|U(F)|+|E|).
```

Thus every coefficient is a signed count of decorated compatible atom
families `(F,E)`, graded only by the size of the atom union together with
the spectators.  The Pascal mixing seen in small wall examples is exactly
the freedom to add spectators outside the zone; it is not evidence for a
size-preserving atom bijection.

The wall correction is the same sum restricted to families whose union
meets the projective wall.  The dual S sum is restricted to families whose
union meets the injective wall.

## 5. Consequence for the direct OP route

The composite-core problem no longer requires a classification of arbitrary
cores or higher inclusion--exclusion weights.  It is exactly the equality of
two signed, union-weighted compatibility partition functions:

```text
Q predecessor atoms with projective-wall contact
        versus
S successor atoms with injective-wall contact.
```

The open step is still substantial.  The projective--injective evaluation
pairing identifies the boundary factor spaces, but no atomwise bijection is
expected: even small AR quivers redistribute a single Q atom together with
its spectator choices across several S atoms.  A proof must therefore
transport the signed decorated-family sum, or establish a recurrence for it,
rather than pair atoms term by term.

## Verification

The compatibility criterion, recovery of canonical basins, sign formula,
and zone union were checked on 28,540 nonzero cores from 500 random valid
translation quivers on 4--7 vertices, together with all compatible atom
pairs in the same sample.  This is a sanity check only; the proofs above are
the evidence.

## Canonical implications

- Replace “compatible atom systems” by the explicit pairwise compatibility
  criterion above.
- Replace the unexplained binomial/Pascal mixing by spectator decoration.
- Use the signed decorated-family partition identity as the precise current
  direct-AR target.
