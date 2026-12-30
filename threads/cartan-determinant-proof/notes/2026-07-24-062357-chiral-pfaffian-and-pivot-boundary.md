# Chiral Pfaffian, local-degree, and pivot boundary

Date: 2026-07-24T06:23:57+09:00
Agent: codex

## Outcome

Simultaneous Gaussian and Pfaffian constructions exhibit a sharp dichotomy:

```text
chiral construction      -> det P, but no preferred component;
self-dual construction   -> det(P)^2, so the sign disappears.
```

Here `P=I-chi(V)=C(A)^(-1)` at the finite minimal-cobar endpoint.  The
normalized Pfaffian of the chiral skew double is exactly `det P`, but a
nondegenerate real path from the standard form to that double exists if and
only if `det P>0`.  Supplying the path is therefore equivalent to the
missing orientation theorem.

Complex local intersection theory is positive only because realification
squares the coefficient determinant.  Real local degree retains the sign
and can be negative even for a finite minimal commutative complete
intersection.  Ordered principal quasideterminants likewise telescope to
`det P`; their factors depend on the vertex order, can be singular in
positive examples, and need not admit any all-positive order under the
available matrix hypotheses.

Consequently ordinary Berezin localization, self-dual symplectic doubling,
complex orientation, real complete-intersection degree, and order-only
Gaussian elimination cannot orient the Cartan sign.  The surviving target
is a coordinate-independent homotopy-coherent chiral orientation built
from the noncommutative multiplication and differential.

## Chiral Gaussian and Pfaffian detectors

For an invertible real `n x n` matrix `P`, fermionic Gaussian integration
with paired odd variables gives

```text
integral exp(sum_(i,j) bar_psi_i P_ij psi_j)=det P.    (1)
```

The formula is simultaneous and invariant under dual changes of the two
odd bases.  It detects a negative endpoint without making it positive.
Pairing with the transpose or adjoint gives instead

```text
det(P)det(P^T)=det(P)^2,
det(P^*P)=|det(P)|^2.                                  (2)
```

Thus the standard positivity repair erases exactly the required sign.

The same dichotomy has a coordinate-free skew-form expression.  On the
polarized real double `U direct_sum U^*`, put

```text
J=
 [ 0  I]
 [-I  0],

J_P=
 [ 0   P^T]
 [-P    0].
```

With the common orientation,

```text
pf(J)=(-1)^(n(n-1)/2),
pf(J_P)=(-1)^(n(n-1)/2)det P,

pf(J_P)/pf(J)=det P.                                   (3)
```

The natural self-dual action

```text
G_P=diag(P,P^(-T))
```

preserves `J` and has determinant one.  It acts on a determinant line and
its dual simultaneously, so it cannot retain the sign.  The chiral action

```text
H_P=diag(P,I)
```

sends `J` to `J_P` and has determinant `det P`.

On a fixed oriented real `2n`-space, the sign of the Pfaffian labels the
two connected components of nondegenerate skew forms.  Hence

```text
J and J_P are joined through nondegenerate real skew forms
iff det P>0.                                           (4)
```

Equation (4) is a precise orientation target, not a consequence of
doubling.  Over `C`, the nondegenerate locus is connected, but the
underlying real determinant of a complex-linear map is `|det_C P|^2`;
complex connectivity has forgotten the integral sign.

## Real local degree can remain negative

Let

```text
P_-=
 [-4  3]
 [ 3 -2],

F(x,y)=P_-(x^3,y^3)^T.
```

Since `P_-` is invertible,

```text
(F_1,F_2)=(x^3,y^3).
```

The commutative Koszul DGA

```text
K=R[x,y] tensor Lambda(eta_1,eta_2),
d(eta_i)=F_i
```

is minimal, has no negative cohomology, and has

```text
H^0(K)=R[x,y]/(x^3,y^3),
dim_R H^0(K)=9.                                        (5)
```

The coordinatewise cube is an orientation-preserving real homeomorphism,
so

```text
deg_(R,0)(F)=sign(det P_-)=-1.                         (6)
```

Over `C`, the same isolated complete intersection has positive
multiplicity nine.  The coefficient matrix has underlying real determinant

```text
|det_C P_-|^2=1,
```

so its complex orientation has squared away (6).

This is not a counterexample to the noncommutative tensor-cobar statement:
the exterior Koszul generators resolve a commutative regular sequence,
whereas the free associative model retains additional word syzygies.  It
does prove that passing to an ordinary representation scheme, commutative
derived zero locus, or real local-degree theorem cannot provide the missing
orientation under finite minimal complete-intersection hypotheses alone.

## Ordered principal pivots do not orient the endpoint

For a vertex order `pi=(pi_1,...,pi_n)`, define

```text
Delta_m=det P_{ {pi_1,...,pi_m} },
q_m=Delta_m/Delta_(m-1),       Delta_0=1.
```

When defined, the `q_m` are the commutative principal
quasideterminant/Gaussian pivots and

```text
product_m q_m=det P.                                   (7)
```

Thus positivity of every pivot would be stronger than the conjecture, while
a negative determinant forces a negative pivot in every admissible order.
The order supplies no invariant orientation.

The exact endpoint tests are:

- for the cyclic Nakayama algebra, `56` of `120` orders have all positive
  pivots and `64` become singular; its literal vertex order is singular;
- for the actual six-vertex global-dimension-two ADR algebra, `524` of
  `720` orders are all positive, four have signs
  `(+,+,-,-,+,+)`, and `192` are singular;
- the nonnegative unimodular Cartan-shaped matrix

  ```text
  C_0=
   [1 1 1]
   [1 1 2]
   [2 1 1]
  ```

  has determinant one, but `P_0=C_0^(-1)` has four orders with signs
  `(-,-,+)` and two singular orders.  No order is all positive.

The matrix `C_0-I` is entrywise nonnegative and is realized by a
radical-square-zero algebra of infinite global dimension.  Its inverse
`P_0 in SL_3(Z)` is also realized by the smooth proper minimal Orlov models
of Claim 8 once degree-zero concentration is removed.  Hence nonnegative
Cartan shape, unimodularity, smoothness, properness, and minimality do not
imply existence of a positive pivot order.  Any order-selection theorem
would have to use the actual ordinary heart and differential.

Claim 28 explains the failed induction: the last one-vertex Schur factor is
always `1/C_ii>0`, while the complementary block carries the entire sign
and generally leaves the Cartan-inverse class.

## Exact remaining chiral burden

The normalized Pfaffian in (3) packages the nonsquared sign in one
simultaneous object.  A successful proof must construct from the finite
minimal cobar a trivialization of its chiral orientation line which is:

1. relative between the matched projective and simple lattices;
2. invariant under formal coordinate changes;
3. sensitive to the noncommutative multiplication and differential;
4. compatible with linear pairs created by corner reduction;
5. forced by finite cohomology concentrated in degree zero; and
6. absent for Claim 12 and the commutative cubic model.

Equivalently, it must produce the path in (4).  Claim 27 rules out a strict
multiplicative retract and an ordinary two-sided cap: the former supplies no
return operation and the latter gives the square in (2).  The remaining
candidate is a homotopy-coherent one-sided cyclic diagonal whose vacuum
class orients the chiral Pfaffian line.

## Verification

The symbolic verifier

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  simultaneous-matrix-orientation/verify_pfaffian_degree_pivots.py
```

checks the normalized Pfaffians and self-dual doubles, the local cubic
model, the Nakayama and ADR order censuses, the no-positive-order matrix,
and the nonminimal perturbation stress value.

## Canonical implications

- Add Claim 30: chiral Pfaffian doubling detects the nonsquared sign, while
  self-dual and complex constructions square it.
- Exclude commutative local-degree positivity and order-only
  quasideterminant induction from the active proof routes.
- Retain a homotopy-coherent chiral orientation as the exact simultaneous
  matrix target.
