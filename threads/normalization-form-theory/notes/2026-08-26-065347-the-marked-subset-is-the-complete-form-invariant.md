# The marked subset is the complete form invariant

Date: 2026-08-26T06:53:47+09:00
Agent: codex
Status: proved/agent for representation-finite marked forms and unmarked
isomorphisms among realizable subsets; universal representation-finiteness of
all subsets remains open

## Proposition 173

Fix a ray category `P` which occurs for a basic finite-dimensional
representation-finite algebra in characteristic two.  For a distributive
representation-finite category `B` equipped with an identification

```text
i:P→ray(B),
```

define

```text
Y(B,i)={R∈R(P) | the product of the two seam-arrow rays of R is nonzero in B}.
                                                               (173.1)
```

Then `(B,i)` is equivalent, as a marked form, to

```text
(kP_Y,id_P),                    Y=Y(B,i),                    (173.2)
```

and `Y` is unique.  Consequently the representation-finite marked forms are
classified by the subsets `Y⊆R(P)` for which `kP_Y` is
representation-finite.  Once Proposition 172 is strengthened by preservation
of representation-finiteness, this becomes the full power set of `R(P)`.

For unmarked algebra isomorphism, two realizable forms `kP_Y` and `kP_Z` are
isomorphic exactly when an automorphism of `P` sends `Y` to `Z`.  Hence
unmarked isomorphism classes are the `Aut(P)`-orbits of the realizable
subsets.

## Proof

The zero or nonzero status in `(173.1)` is independent of the chosen nonzero
representatives of the two arrow rays: changing a representative by endpoint
units cannot turn a zero product into a nonzero one.  It is also preserved by
an equivalence inducing the identity on `P`.  Thus `Y(B,i)` is a marked-form
invariant.

Apply the characteristic-two normalization of claims 60--63 to `B`.  It
produces a marked base `P_Y` where a site is marked exactly when its seam
product is nonzero.  Claim 71 removes the remaining scalar cocycle, giving
the marked equivalence `(173.2)`.  In `kP_Y`, equation `(172.2)` shows
directly that the seam product is nonzero precisely for `R∈Y`; hence no two
different subsets can define equivalent marked forms.  This proves existence
and uniqueness for every representation-finite marked form.

The empty subset has no changed products, so

```text
P_∅=P,                         kP_∅=kP.                   (173.3)
```

It is therefore exactly the standard marked form.

Finally, an algebra isomorphism `kP_Y→kP_Z` induces an isomorphism of the
associated ray categories.  After identifying both with `P`, this is an
automorphism `phi∈Aut(P)`.  The zero/nonzero seam test gives
`phi(Y)=Z`.  Conversely, any automorphism with `phi(Y)=Z` relabels objects
and ray-basis morphisms and respects every ordinary and marked product, so it
linearizes to an algebra isomorphism.  This proves the orbit statement.

## Canonical implications

- Completeness and uniqueness of the marked invariant are proved for every
  representation-finite form.
- The empty subset is precisely standardness.
- The unmarked classification is reduced exactly to `Aut(P)`-orbits.
- The sole missing form-theory theorem is now
  `kP_Y` representation-finite for every `Y⊆R(P)`; no normalization,
  associativity, scalar, uniqueness, or automorphism step remains.
