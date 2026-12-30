Date: 2026-07-11 18:38 JST
Agent: codex
Type: correction

# Separable-cubic audit of the valued `[6]_q` compensation theorem

## Reason for the audit

The explicit `G2` matrices in
`2026-07-11-1824-radicial-marked-descent-cage.md` use the derivation of a
purely inseparable cubic field.  The factor theorem in
`2026-07-11-1831-valued-simple-injective-compensation.md` is stated for every
three-dimensional residue division algebra.  Such a division algebra is a
cubic field, but it can be separable.  This note independently closes that
scope gap.

For every separable cubic field extension `L/k`, the rank-two species

```text
H=[ k  L ]
  [ 0  L ]                                               (0.1)
```

has the same exact closure chains as the purely inseparable `G2` species:

```text
R_Q(H;q)=R_S(H;q)=[2]_q[6]_q.                            (0.2)
```

Thus the arbitrary-field `[6]_q` theorem in the valued compensation note is
correct.  This is a supporting correction, not a change to its statement.

## 1. Split the cubic vertex and identify all six types

Let `K/k` be a finite Galois extension containing the normal closure of `L`.
Then

```text
K tensor_k L = K times K times K,                       (1.1)
```

and scalar extension of (0.1) is the center-source hereditary `D4` algebra

```text
             1
             ^
             |
        2 <- 0 -> 3.                                    (1.2)
```

The Galois group acts transitively on the three leaves.  Its image is either
`C3` or `S3`; both have the same six orbits on the twelve positive-root
modules of `D4`.

Write the six rank-two indecomposables downstairs as

```text
S_0=(k,0),             S_1=(0,L),
X_r=(k^r,L; U_r)       (r=1,2,3),
Y of dimension (3,2),                                  (1.3)
```

where `U_1` is a line, `U_2` a plane, and `U_3=L`.  Multiplication by `L^x`
is transitive on the lines and on the planes: the plane statement follows
because `Hom_k(L,k)` is one-dimensional as an `L`-space, so the nonzero
annihilating functionals form one orbit.  The standard rank-two reflection
sequence gives the final type `Y` and exhausts the six `G2` roots.

The scalar extensions in (1.3) can be read off without any general orbit
descent theorem.  Label the `D4` indecomposables as follows:

```text
c       center simple;
l_i     leaf simple at i;
a_i     one-arm module on {0,i};
b_i     two-arm module on {0,1,2,3}-{i};
u       all-arm module of dimension (1;1,1,1);
h       highest-root module of dimension (2;1,1,1).     (1.4)
```

Then direct scalar extension gives

```text
S_0,K = c,
S_1,K = l_1 direct-sum l_2 direct-sum l_3,
X_1,K = u,
X_2,K = h,
X_3,K = a_1 direct-sum a_2 direct-sum a_3,
Y_K   = b_1 direct-sum b_2 direct-sum b_3.              (1.5)
```

Here `X_3,K` follows by splitting the regular `K^3` at both vertices.
The modules `X_1` and `X_2` have endomorphism ring `k`, so their scalar
extensions remain indecomposable and the unique possible `D4` roots are
`u,h`.  The remaining dimension vector `(3,2)` must give the orbit of the
three `b_i`; alternatively this follows by applying the same reflection
sequence after base change.  Thus (1.5) is an explicit list, not an appeal to
surjectivity in the general Galois theorem.

## 2. Direct invariant trace calculation in split `D4`

Use the standard coordinate models for (1.4).  The module `u` is

```text
K -> K,K,K
```

with all three maps the identity.  The highest-root module `h` is

```text
K^2 -> K,K,K
```

with three pairwise nonproportional nonzero linear forms.  Each `a_i` retains
one leaf and each `b_i` retains two leaves.

Take traces from complete Galois orbits, exactly as required by (1.5).
Componentwise row reduction gives the Q implications

```text
u -> {b_1,b_2,b_3}
  -> h
  -> {a_1,a_2,a_3}
  -> c.                                                (2.1)
```

For example, `u` has every `b_i` as a quotient; the images of maps from the
three `b_i` jointly span both the two-dimensional center and all three leaf
spaces of `h`; the maps from `h` jointly generate every `a_i`; and every
`a_i` has quotient `c`.  Failure of any implication in (2.1) leaves either
the center or one leaf component unspanned, so there is no additional
multi-source forcing rule.  The orbit `{l_1,l_2,l_3}` is an independent Q
toggle because leaf simples contribute no center image.

Therefore the invariant Q-closed orbit sets are one independent toggle times
the six-state chain

```text
empty
 < {c}
 < {c,a}
 < {c,a,h}
 < {c,a,h,b}
 < {c,a,h,b,u},                                        (2.2)
```

where `a,b` denote the full three-element module orbits but each has rank one
after descent.

Stacking the same coordinate maps and taking joint kernels reverses the
chain:

```text
{a_1,a_2,a_3} -> h -> {b_1,b_2,b_3} -> u
 -> {l_1,l_2,l_3}.                                    (2.3)
```

The center simple `c` is an independent S toggle.  Hence the invariant
S-closed orbit sets are the other six-state chain times that toggle.  Both
orbit-rank profiles are exactly `[2]_q[6]_q`.

Finally, scalar extension commutes with the full trace and with the full
joint-kernel evaluation.  Applying (1.5) therefore transports (2.2)--(2.3)
back to the six downstairs indecomposables and proves (0.2).  Multiplicities
in (1.5) are irrelevant to `add`; no single-module quotient criterion is
used.

The argument works for both possible Galois images.  A transposition in `S3`
does not merge any two of the six `C3` orbits in (1.4), so the orbit partitions
and invariant closed sets are identical for `C3` and `S3`.

## 3. Disposition

Combining this note with the purely inseparable calculation gives the
degree-three chain over every field: a cubic field extension is either
separable or, in characteristic three, purely inseparable.  Hence the use of
`[6]_q` for an arbitrary three-dimensional residue division ring in
`2026-07-11-1831-valued-simple-injective-compensation.md` is fully justified.

## Proposed ledger changes

- Treat this as the separable-cubic scope audit supporting the valued
  simple-injective compensation theorem.  No separate ledger row is needed
  if that theorem is recorded with both supporting notes cited.

## Audit addendum: the `(3,2)` scalar extension

There is a second decomposition with the same raw split dimension vector as
`Y_K`, namely `h direct-sum u`.  Thus dimension alone is not a valid reason
for the last line of (1.5).  The reflection argument cited there supplies the
needed stronger invariant, as follows.

The rank-two reflection equivalences take the old simple `S_1`, whose
endomorphism division ring is `L`, to `Y`; hence

```text
End_H(Y)=L.                                               (A.1)
```

Hom base change gives

```text
End_(H_K)(Y_K)/rad = K tensor_k L = K times K times K.   (A.2)
```

Therefore `Y_K` has exactly three distinct indecomposable isomorphism types
in its Krull--Schmidt decomposition.  The candidate `h direct-sum u` has only
two and is excluded.  The only `D4` decomposition with three types, the
correct dimension vector, and a transitive leaf action is

```text
Y_K=b_1 direct-sum b_2 direct-sum b_3.
```

This proves the final line of (1.5) without the invalid dimension-only
shortcut.  All closure calculations in Section 2 already use the corrected
three-summand decomposition.

## Proposed ledger changes (unchanged)

- Treat this as the separable-cubic scope audit supporting the valued
  simple-injective compensation theorem.  No separate ledger row is needed
  if that theorem is recorded with both supporting notes cited.

## Independent audit addendum

An independent orbit-by-orbit audit sharpened (A.2) to the exact identity

```text
End_(H_K)(Y_K)=K tensor_k L=K times K times K,
```

not merely an identity after quotienting by the radical.  It therefore forces
three pairwise nonisomorphic multiplicity-one summands.  Together with the
transitive leaf action and the dimension vector, this selects precisely
`b_1 direct-sum b_2 direct-sum b_3`.

The same audit enumerated the full split `D4` Hom-image and joint-kernel Horn
systems.  On complete Galois orbits there are no additional conjunction
rules beyond (2.1) and (2.3).  Finally, faithful flatness reflects both
`trace=target` and `joint kernel=0`, so the descent argument is an equivalence
of closure tests rather than only a preservation statement.
