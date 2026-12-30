Date: 2026-07-11 18:46 JST
Agent: codex
Type: correction

# Separable-quadratic audit of the valued `[4]_q` compensation theorem

## Scope gap and outcome

The explicit `B2` matrices in
`2026-07-11-1824-radicial-marked-descent-cage.md` treat a purely
inseparable quadratic field.  The factor theorem in
`2026-07-11-1831-valued-simple-injective-compensation.md` is stated for
every two-dimensional residue division algebra.  Such a division algebra is
a quadratic field, but it may be separable.  This note closes that remaining
scope gap.

Let `L/k` be a separable quadratic field extension and put

```text
H=[ k  L ]
  [ 0  L ].
```

Then, with right modules and full direct-sum closure,

```text
R_Q(H;q)=R_S(H;q)=[2]_q[4]_q.                         (0.1)
```

Together with the purely inseparable calculation, this proves the `[4]_q`
rank-two factor over every field.

## 1. Split to the two-arm `A3` quiver

Take `K=L`.  Since `L/k` is separable quadratic, it is Galois and

```text
K tensor_k L = K times K.
```

Thus `H_K` is the hereditary center-source quiver

```text
1 <- 0 -> 2,                                             (1.1)
```

and the nontrivial Galois element swaps the two leaves.  Write its six
indecomposables as

```text
c                    center simple,
l_1,l_2              leaf simples,
a_1,a_2              one-arm modules,
u                    the all-arm module.                (1.2)
```

The valued-`B2` root classification gives four indecomposables downstairs:

```text
S_0=(k,0),                 S_1=(0,L),
X_1=(k,L; image a k-line), X_2=(k^2,L; image L).        (1.3)
```

Multiplication by `L^x` is transitive on the `k`-lines of `L`, so the type
`X_1` is independent of the chosen line.  Their scalar extensions are

```text
S_0,K = c,
S_1,K = l_1 direct-sum l_2,
X_1,K = u,
X_2,K = a_1 direct-sum a_2.                            (1.4)
```

For completeness, the endomorphism rings remove any decomposition
ambiguity.  A scalar in `L` preserving the line defining `X_1` lies in `k`,
so `End_H(X_1)=k`; hence `X_1,K` remains indecomposable and is `u`.
Identifying the structure map of `X_2` with a `k`-linear isomorphism
`k^2 -> L` gives `End_H(X_2)=L`.  Therefore

```text
End_(H_K)(X_2,K)=K tensor_k L=K times K,
```

and `X_2,K` is the multiplicity-one sum of the exchanged one-arm modules.
This proves (1.4) without a Schur-index assumption.

## 2. Exact invariant trace and joint-kernel chains

In the coordinate representations of (1.1), quotienting `u` by either leaf
gives the corresponding `a_i`, and quotienting `a_i` by its leaf gives `c`.
Taking complete Galois orbits, the full trace implications are exactly

```text
u -> {a_1,a_2} -> c,                                  (2.1)
```

while `{l_1,l_2}` is an independent Q toggle.  Direct coordinate row
reduction shows that there is no additional conjunction rule.  Hence the
invariant Q-closed orbit sets are the four-state chain

```text
empty < {c} < {c,a} < {c,a,u}                         (2.2)
```

times the free leaf orbit.

Dually, `u` embeds in `a_1 direct-sum a_2` by the diagonal center map, and
the two leaf simples are submodules of `u`.  The full joint-kernel
implications are exactly

```text
{a_1,a_2} -> u -> {l_1,l_2},                          (2.3)
```

with `c` an independent S toggle.  Thus the invariant S-closed orbit sets
are the reverse four-state chain times that free center coordinate.

Scalar extension commutes with every Hom space, every trace sum, and the
full joint-evaluation map.  Faithful flatness reflects both `trace=target`
and `joint kernel=0`.  Using (1.4), the two orbit calculations therefore
descend in both directions to the four indecomposable types in (1.3).
Orbit multiplicities disappear in `add`, while each orbit has rank one
downstairs.  Consequently both rank polynomials are

```text
(1+q)(1+q+q^2+q^3)=[2]_q[4]_q,
```

which proves (0.1).

## 3. Disposition

A two-dimensional division algebra over `k` is necessarily a quadratic
field: in

```text
dim_k Delta=[Z(Delta):k] (degree_Z Delta)^2
```

the square factor must be one.  The field is either separable, handled here,
or purely inseparable in characteristic two, handled in the radicial note.
Thus the arbitrary-field `[4]_q` clause of the valued simple-injective
compensation theorem is now fully supported.

## Adversarial audit

- The Q calculation uses complete trace sums, and the S calculation uses the
  full joint-evaluation kernel; neither is a single-copy test.
- The split ranks are not used as downstairs ranks.  Each complete Galois
  orbit in (1.4) is one downstairs indecomposable coordinate.
- The exact endomorphism identities rule out hidden multiplicities and
  Schur-index effects.
- Faithful flatness supplies reflection, not only preservation, of both
  closure conditions.

## Proposed ledger changes

- Treat this as the separable-quadratic scope audit supporting the valued
  simple-injective compensation theorem.  No separate ledger row is needed
  if that theorem is recorded with the quadratic and cubic support notes.
