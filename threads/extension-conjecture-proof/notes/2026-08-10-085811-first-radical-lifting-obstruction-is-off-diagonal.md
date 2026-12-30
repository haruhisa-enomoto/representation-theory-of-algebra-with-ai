# The first radical lifting obstruction is off-diagonal

Date: 2026-08-10T08:58:11+09:00
Agent: codex
Type: idempotent refinement of the terminal radical-depth obstruction

## Statement

Retain Claims 68--69 and suppose the terminal projection

```text
epsilon_B:P_bullet tensor_A B -> P_bullet tensor_A B,
B=A/(AfA+rad(A)^2),
```

lifts across the bridge-linear stage to `P^(2)=P_bullet tensor_A A/J^2`.
Then it has an idempotent chain lift `epsilon_2`. At every later successful
radical lifting stage, the lift may again be chosen idempotent.

Consequently, if `r>=2` is the first radical stage at which lifting fails,
there are decompositions of complexes

```text
P^(r)=E_r direct-sum F_r
```

and an idempotent graded lift `tilde epsilon` to `A/J^(r+1)` whose nonzero
commutator obstruction is purely off-diagonal. Relative to the lifted graded
decomposition it has the form

```text
[d,tilde epsilon] = [ 0  u ]
                      [ v  0 ],                         (1)
```

with coefficients in `J^r/J^(r+1)` and at least one of `u,v` nonzero. Thus
the first radical-depth failure is a cross-extension between the selected
terminal summand and its complement, never an internal defect of either
summand. This is characteristic-free.

## Idempotent lift at the bridge-linear stage

By Claim 69, a lift to `A/J^2` is equivalent to a family of finite matrices
`X_(i,w)` which intertwine every arrow-coefficient matrix:

```text
X_(i-1,v) D_(i,a)=D_(i,a) X_(i,u).                      (2)
```

For each `X_(i,w)`, split its finite-dimensional `k[t]`-module into its
`(t-1)`-primary part and the direct sum of all other primary parts. Every
intertwiner in (2) preserves this decomposition: there are no maps between
finite `k[t]`-modules supported at the coprime ideals `(t-1)` and `g(t)`.
Therefore the projection onto the generalized `1`-primary part still
satisfies (2).

This argument is pointwise in `(i,w)`, so the possibly infinite length of
the resolution does not require one global projection polynomial. It also
works over an arbitrary field. On the prescribed marked spaces the original
matrices are already the projection onto `ker(ell_M)` in degree `M` and zero
in every other degree. Their generalized-`1` projections are themselves.
The resulting family therefore defines the required idempotent chain lift
`epsilon_2`.

## Idempotents exist at every successful radical stage

Suppose `x_r` is any chain lift of `epsilon_B` to `P^(r)`. Apply the same
generalized-`1` primary projector degree by degree to the finite-dimensional
linear operators underlying `x_r`. The differential and the quotient map
to `P_bullet tensor_A B` are intertwiners. Functoriality of primary
decomposition therefore makes these projectors a chain endomorphism and
makes its reduction the generalized-`1` projector of `epsilon_B`, namely
`epsilon_B` itself. Since each `x_r` is `A_r`-linear, the primary summands
are `A_r`-submodules and the projector is `A_r`-linear. Thus every stage to
which `epsilon_B` lifts also admits an idempotent lift; no compatibility
choice at preceding stages is required.

For completeness, compatible idempotent lifting also holds whenever a
specified idempotent chain lift has some lift to the next layer. If `x` is
that lift, then `delta=x^2-x` lies in the square-zero chain-endomorphism
ideal with coefficients in `J^r/J^(r+1)` and commutes with `x`. The formula

```text
x' = x+(1-2x)delta
```

gives an idempotent chain lift. It uses only `delta^2=0` and is valid in
every characteristic.

## The first failed commutator is off-diagonal

Let `r` be maximal and choose an idempotent graded lift
`tilde epsilon` of `epsilon_r` across the square-zero ideal
`J^r/J^(r+1)`. Idempotents lift across nilpotent ideals degree by degree, so
such a graded lift exists. Put

```text
o=[d,tilde epsilon].                                    (3)
```

Claim 69 shows that `o` is a literal nonzero matrix with coefficients in
`J^r/J^(r+1)`. Applying the mapping-complex differential to
`tilde epsilon^2=tilde epsilon` gives

```text
o=o tilde epsilon+tilde epsilon o.                      (4)
```

Multiplying (4) on both sides by `tilde epsilon`, and then by
`1-tilde epsilon`, yields

```text
tilde epsilon o tilde epsilon=0,
(1-tilde epsilon)o(1-tilde epsilon)=0.                  (5)
```

Equations (3)--(5) give (1). Since `o!=0`, at least one cross-component is
nonzero. This proves the assertion.

## Boundary exposed

The radical branch of Claim 69 is not an arbitrary path-layer correction.
After all lower layers have split, the first failure is one of two directed
maps between the lifted terminal complex and its complementary complex.
The next propagation step can therefore treat the two directions separately:
one must compare with the reverse-pairing cokernel in Claim 66, and the other
with the away-supported block stabilization in Claim 57.

The theorem does not yet show that either cross-component forces a later
marked return.

## Canonical implications

- A solvable bridge-linear system has an idempotent solution over any field.
- Idempotent terminal lifts persist through every successful radical layer.
- The first radical-depth obstruction has no diagonal component.
