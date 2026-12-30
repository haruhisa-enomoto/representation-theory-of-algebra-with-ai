Date: 2026-08-25T00:06:22+09:00
Agent: codex
Type: correction

# The relative relator Jacobian is not the positive gauge complex

## The surviving statement

Let `L` be the multiplicative base category and `P=vec(kL)`.  The canonical
epimorphism

```text
pi_1(P) --> pi_1(L)
```

and the description of its kernel by the additional singular-product
relations remain correct.  If

```text
sigma *_P rho = 0,              sigma *_L rho = tau != 0,
```

then one such relation is represented by

```text
p_sigma p_rho ~ p_tau.
```

What is false is the previous identification of the full relative Fox
Jacobian of this relation with the strictly ray-lowering gauge differential.

## The missing filtration restriction

At the first positive layer write the two products on their common
ray-indexed vector space as

```text
m_L = m_P + c + deeper terms.
```

A permitted change of coordinates has the form `T=1+h`, where `h` sends each
ray to a strictly lower parallel ray.  Its first variation is

```text
(d h)(sigma,rho)
  = h(sigma) rho + sigma h(rho) - h(sigma *_P rho).
```

For a singular pair the last term is absent because
`sigma *_P rho=0`.  In particular, the coefficient of the first singular
output `tau` cannot be changed through `h(tau)`; every permitted value of
`h(tau)` is strictly lower than `tau`.

By contrast, differentiating the base-category relation

```text
z_tau-z_sigma z_rho=0
```

in the unrestricted relation space produces the formal term `d z_tau` with
coefficient one.  At the singular output this is the diagonal direction
`tau -> tau`, not a positive ray-lowering direction.  It is therefore not a
column of the filtered gauge complex.  Circuit stabilization may add and
remove unit blocks only after the allowed filtration degrees have been fixed;
it cannot legitimize this forbidden diagonal column.

This distinction is already forced by the Riedtmann penny.  Retaining the
formal `d z_tau` unit would make its singular relator primitive and would
remove the obstruction in characteristic two.  The actual positive block has
Smith factor `2`, so the unrestricted relative Jacobian and the positive
gauge matrix cannot be equivalent.

Evidence status: **proved/agent**.

## Consequence for the campaign

The free-group quotient remains useful descriptive topology, but freeness of
`pi_1(P)` and Nielsen--Whitehead primitivity do not solve standardness.  The
load-bearing matrix is obtained only after deleting all diagonal directions;
equivalently it is the singular-path Fox matrix in the associated ray-lowering
graded piece.  Its endpoint-sensitive overlap/assembly problem remains the
same one isolated before the relative-relator detour.

The power identity

```text
d(w^q)=(1+w+...+w^(q-1))d(w)
```

still explains the integer `q` once a genuine folded positive return has
already been identified.  It does not prove that every non-collapsible
positive component is a power return.

## Canonical implications

- Retain the fundamental-group quotient and its kernel description.
- Retract the claimed equivalence with simultaneous primitivity of the full
  relative relator family.
- Return the active target to the filtered singular-path Fox/interval
  assembly lemma.
