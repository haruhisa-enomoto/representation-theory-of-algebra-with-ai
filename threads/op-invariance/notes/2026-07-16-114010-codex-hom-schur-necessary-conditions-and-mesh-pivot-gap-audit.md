Date: 2026-07-16T11:40:10+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed-op-algebraically-closed
Strand: mesh-pivots
Related strands: mesh-ladders, auslander-coordinate-defects

# Hom--Schur necessary conditions and the exact mesh-pivot gap

## Outcome

The new inherited response
`2026-0716-113300-chatgpt-independent-new-response.md` contains a valid
number-free necessary-condition package which is compatible with the directed
triangular approximation theorem.  For a quotient-closed coordinate set, the
upper block factor of its principal Hom-matrix decomposition is a nonnegative
integer matrix; for a submodule-closed coordinate set, the lower block factor
is nonnegative; both have the same nonnegative Schur complement.  In a
representation-directed category, the inverse Hom matrix is exactly the AR
mesh matrix.

The proposed converses and principal-pivot reciprocity are not proved.  The
unimodular-approximation converse is precisely the assertion that a numerical
condition kills the kernel or cokernel objects in the exact coordinate
approximation resolutions.  Thus it is a useful secondary discriminator, but
not a replacement for the active mesh-surplus comparison.  The response's
reported experiments have no permanent script/certificate in the repository
and are not promoted to `verified-computationally` here.

## 1. The proved Hom--Schur boundary

Order `ind A={X_1,...,X_n}` and let

```text
H_(i,j)=dim_k Hom_A(X_i,X_j).
```

For `E subset ind A`, write

```text
H = [ A  B ]
    [ C  D ],              A=H_(E,E),

S_E=D-C A^(-1) B.                                      (1.1)
```

Assume first that `E` is quotient-closed.  It is then right rejective by
Iyama, Proposition 1.5.2.  The trace

```text
t_E(Y)=sum_(X in E, f:X->Y) im f
```

is a quotient of a finite direct sum of objects of `E`, hence belongs to
`add E`.  Its inclusion into `Y` is the monic right `add E`-approximation.
If `u_Y` is its multiplicity column, then for every `X in E`

```text
Hom(X,t_E(Y)) -> Hom(X,Y)
```

is an isomorphism, and therefore

```text
A u_Y = H_(E,Y),        u_Y=A^(-1)H_(E,Y)>=0.          (1.2)
```

Moreover every map through `E` factors uniquely through `t_E(Y)`, so for
surviving `X,Y`

```text
dim Hom_(mod A/[E])(X,Y)
 = H_(X,Y)-H_(X,E)A^(-1)H_(E,Y).                      (1.3)
```

Thus `S_E` is the nonnegative Hom matrix of the additive factor category.

The finite subcategory `add E` is functorially finite.  Iyama's same
proposition gives the appropriate one-sided `E`-resolution dimension at most
one, while his Proposition 1.1.1 bounds the global dimension of the functor
category by two more.  Hence `End_A(direct_sum E)` has finite global
dimension on the corresponding side.  Its Cartan matrix is `A` up to
transpose, so its Euler matrix is integral and

```text
det A = +/-1.                                           (1.4)
```

The dual argument for submodule-closed `E` uses the epic left approximation

```text
Y -> ell_E(Y)=Y/intersection_(f:Y->E) ker f
```

and gives

```text
H_(Y,E) A^(-1) >=0,      S_E>=0,       det A=+/-1.     (1.5)
```

This proves the necessary inclusions into the two numerical families stated
in the inherited response.

## 2. The inverse Hom matrix is the mesh matrix

Let `K=H^(-1)`.  If `Z` is nonprojective and

```text
0 -> tau Z -> theta Z -> Z -> 0                        (2.1)
```

is its almost-split sequence, then for every indecomposable `X`

```text
dim Hom(X,tau Z)-dim Hom(X,theta Z)+dim Hom(X,Z)
 = delta_(X,Z).                                        (2.2)
```

Indeed, the first three terms compute
`Hom(X,Z)/rad(X,Z)`, which is one-dimensional exactly at `X=Z` because the
category is directed and `k` is algebraically closed.  Thus the `Z`-column
of `K` is the split-Grothendieck vector

```text
[tau Z]-[theta Z]+[Z].                                 (2.3)
```

At a projective `P`, the boundary column is `[P]-[rad P]`.  Hence the
principal-pivot formulae in the inherited response really are formulae in
the AR mesh matrix, not arbitrary matrix positivity.

## 3. Why the converse is still the approximation defect

Let

```text
b_Y:E^Y -> Y
```

be the minimal right `add E`-approximation from the directed reverse scan,
and put `K_Y=ker b_Y`.  If `t_Y` is the multiplicity vector of `E^Y`, the
approximation property gives an exact sequence on `Hom(X,-)` for `X in E`
and therefore

```text
A t_Y-H_(E,Y)
 = (dim Hom(X,K_Y))_(X in E) >=0.                      (3.1)
```

The set `E` is quotient-closed exactly when every `b_Y` is monic, equivalently
when every `K_Y` vanishes.  The numerical candidate

```text
u_Y=A^(-1)H_(E,Y)                                      (3.2)
```

only specifies the multiplicity vector that a monic approximation would
have.  Nonnegativity of (3.2) and of the Schur complement does not by itself
construct such a monomorphism; it must force the genuine kernel in (3.1) to
vanish.  By the exact coordinate resolution,

```text
direct_sum_Y Hom(-,K_Y)
 = Omega^2_(left Gamma)(B_E),                          (3.3)
```

so the missing numerical-to-categorical implication is exactly the
Q-shore second-syzygy vanishing theorem.  Dually, the S-shore converse must
kill all cokernels of the minimal left approximations.

Writing `[Y]-[T_Y]` as a nonnegative combination of mesh columns proves only
a split-Grothendieck/Hom-dimension identity.  Ordering that combination into
an actual monomorphism is the substantive knitting lemma; without it, the
argument is equivalent to eliminating (3.3).

## 4. Status of the secondary route

Two number-free statements remain independently falsifiable and potentially
useful:

1. **Directed unimodular approximation:** the Hom--Schur inequalities force
   the coordinate approximation defects (3.3) and their duals to vanish.
2. **Mesh principal-pivot reciprocity:** the two numerical admissibility
   families defined by the upper and lower boundary factors of an AR mesh
   matrix have the same Hamming enumerator.

Neither statement is proved by the inherited response.  Even if the first is
proved, the second remains an OP-strength matrix theorem; arbitrary
nonnegative unimodular matrices do not satisfy it.  The active
projective/injective hammock pairing supplies a possible mechanism for
transposing the boundary factors, while the interior coordinate-realization
lemma remains the bridge back from annihilators to coordinate ideals.

## Proposed ledger changes

1. Add the Hom--Schur necessary conditions and the AR-mesh formula for
   `H^(-1)` as a proved/agent secondary route.
2. Record the inherited numerical characterization and mesh
   principal-pivot reciprocity only as open targets; do not inherit its
   unaudited computational scope.
3. Cross-reference the unimodular-approximation gap with the exact kernel and
   cokernel defect objects from the directed triangular approximation claim.
