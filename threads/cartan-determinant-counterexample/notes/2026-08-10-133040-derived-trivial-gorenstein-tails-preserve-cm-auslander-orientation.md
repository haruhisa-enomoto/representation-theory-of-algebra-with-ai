# Derived-trivial Gorenstein tails preserve CM-Auslander orientation

Date: 2026-08-10T13:30:40+09:00

Agent: codex

## Status

The derived-invariance statement and the explicit tilting complex are
proved/agent.  The identification of the hereditary tensor product as a
1-Iwanaga--Gorenstein algebra and of its Gorenstein-projectives with a
monomorphism category is proved/literature.  The finite-type assertion for
the four-layer `k[x]/(x^3)` case is proved/literature.  No Cartan
counterexample is obtained.

## 1. Derived invariance of the CM-Auslander determinant

Let `R` and `R'` be split basic, CM-finite, Iwanaga--Gorenstein
finite-dimensional algebras which are derived equivalent.  Write

```text
Gamma_R  = End_R(G_R)^op,
Gamma_R' = End_(R')(G_R')^op
```

for their CM-Auslander algebras, where the generators contain one copy of
every indecomposable Gorenstein-projective module.  Then

```text
det C(Gamma_R)=det C(Gamma_R').                         (1)
```

Indeed, a derived equivalence restricts to an equivalence of perfect
categories.  The Euler matrix on the standard indecomposable-projective
basis is the Cartan matrix up to transpose.  Changing between the two
projective bases is an integral unimodular congruence, so

```text
det C(R)=det C(R').                                    (2)
```

The derived equivalence also descends to an equivalence of singularity
categories.  The Buchweitz equivalences for the two Gorenstein algebras give
a triangle equivalence

```text
stable Gproj(R) ~= stable Gproj(R').                    (3)
```

It permutes indecomposable objects and carries Auslander--Reiten triangles
to Auslander--Reiten triangles.  Hence the two stable mesh matrices are
related by simultaneous permutation of rows and columns and have the same
determinant:

```text
det M_R=det M_R'.                                      (4)
```

Claim 75 gives

```text
det C(Gamma_R)  det M_R  = det C(R),
det C(Gamma_R') det M_R' = det C(R').
```

Equations (2) and (4) prove (1).  Thus the CM-Auslander Cartan determinant
can distinguish Frobenius boundaries inside one stable category only when
those boundaries are not related by an ordinary derived equivalence of their
hosts.

## 2. The radical-square-zero line is derived hereditary

Let `B_L` be the radical-square-zero algebra on the line

```text
L-1 -> L-2 -> ... -> 1 -> 0,
```

and let `H_L` be the path algebra of the same line without the
radical-square-zero relations.  Work with right modules and denote the
simple `B_L`-module at `i` by `S_i`.  Its minimal projective resolution gives

```text
Ext^d_(B_L)(S_i,S_j) = k  if d=i-j>=0,
                     = 0  otherwise.                  (5)
```

The Yoneda product of the adjacent degree-one generators is the nonzero
generator in every group in (5).  Consequently

```text
T_L = direct_sum_(i=0)^(L-1) S_i[-i]                  (6)
```

has no self-Hom in a nonzero degree, generates the perfect derived category,
and satisfies

```text
End_(D^b(B_L))(T_L) isomorphic_to H_L                 (7)
```

up to reversing the line orientation.  Hence `T_L` is a tilting complex and

```text
B_L derived_equivalent_to H_L.                        (8)
```

For any finite-dimensional algebra `A`, the complex `A tensor_k T_L` is a
tilting complex over `A tensor_k B_L`: its terms are projective, its
self-Hom groups factor as `End_A(A) tensor Hom_(B_L)(T_L,T_L[n])`, and it
generates `A tensor_k B_L`.  Its endomorphism algebra is
`A tensor_k H_L`, again up to reversing the line.  Therefore

```text
A tensor_k B_L derived_equivalent_to A tensor_k H_L.  (9)
```

This is the structural reason the long tail in Claim 86 could not change
orientation.  Its apparently large Gorenstein dimension is removed by a
tilting change of heart.

## 3. Closure for every selfinjective tensor core

Let `A` be split selfinjective and put

```text
R_L=A tensor_k B_L,
R'_L=A tensor_k H_L.
```

The algebra `R'_L` is 1-Iwanaga--Gorenstein and

```text
Gproj(R'_L)=mono(A_L,A).
```

This is the standard monomorphism-category theorem.  Suppose `R_L` is
CM-finite.  Derived equivalence (9) makes `R'_L` CM-finite as well.  If `A`
is nonsemisimple, the stable Gorenstein-projective category is nonzero, so
Claim 75's Gorenstein-dimension-at-most-two theorem gives

```text
det C(CM-Aus(R'_L))=1.
```

If `A` is semisimple, `R'_L` has finite global dimension and the same
identity is immediate.  Applying (1) in both cases yields

```text
det C(CM-Aus(A tensor_k B_L))=1                       (10)
```

whenever the left-hand CM-Auslander algebra is defined by a finite additive
generator.

Literature locator: Kvamme, *An introduction to monomorphism categories*,
arXiv:2407.17147v1, source lines 259--272, records that `A tensor kQ` is
1-Iwanaga--Gorenstein for selfinjective `A` and that its
Gorenstein-projectives are precisely the monomorphic representations.

## 4. The proposed `k[x]/(x^3)` four-layer host

Take

```text
A=k[x]/(x^3),     L=4.
```

The ordinary monomorphism category `mono(A_4,A)` is representation-finite:
the complete uniserial finite-type list contains `(Loewy length, line
length)=(3,4)`.  This is recorded in Kvamme, arXiv:2407.17147v1, source
lines 416--435, with the classification attributed there to Plahotnikova and
the explicit Auslander--Reiten quiver to Xiong--Zhang--Zhang.

It follows from (9) that `A tensor B_4` is CM-finite.  It is
3-Iwanaga--Gorenstein, but (10) proves that its CM-Auslander algebra has
Cartan determinant one.  Thus the first non-semisimple stable-core candidate
is closed without enumerating its Gorenstein-projective modules or computing
their full Hom matrix.

## 5. Strategic consequence

Increasing Gorenstein dimension by a derived-trivial tail cannot make the
CM-Auslander compiler negative.  This applies even when the stable core has
nontrivial morphisms between distinct nonprojective indecomposables, so the
successor criterion from Claim 86 must be strengthened.

A viable CM-Auslander host must not be derived equivalent to a CM-finite
Gorenstein algebra of dimension at most two.  In particular, the next route
must alter the derived class of the projective boundary, not merely its
presentation or its numerical Gorenstein dimension.  Nonstandard Frobenius
realizations and the noncanonical partial-generator compiler remain live;
tensoring a selfinjective core with further radical-square-zero line tails is
closed at every rank and Loewy length.

## Canonical implications

- The CM-Auslander Cartan determinant is invariant among split CM-finite
  Gorenstein hosts in one derived-equivalence class.
- Every CM-finite host `A tensor B_L` with `A` split selfinjective has
  CM-Auslander Cartan determinant one.
- The four-layer `k[x]/(x^3)` candidate is CM-finite but positive.
- A successful higher-Gorenstein boundary must be genuinely new up to
  derived equivalence, rather than a derived inflation of a low-Gorenstein
  model.
