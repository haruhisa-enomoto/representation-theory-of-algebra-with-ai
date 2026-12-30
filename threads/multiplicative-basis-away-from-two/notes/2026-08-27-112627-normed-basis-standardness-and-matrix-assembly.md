# Normed basis, standardness, and matrix assembly

Date: 2026-08-27T11:26:27+09:00
Agent: codex
Status: proved/agent

## Theorem

Let `k` be algebraically closed with `char(k)≠2`.

1. If `A` is a basic finite-dimensional representation-finite `k`-algebra
   and `P=ray(A)`, there is one representative `b_r` of every nonzero ray
   such that

   ```text
   b_r b_s = 0        if rs=0,
   b_r b_s = b_(rs)   if rs≠0.                           (0.1)
   ```

   The primitive identities and the radical representatives form a normed
   multiplicative basis `B`.  For every `n≥0`,

   ```text
   B ∩ rad(A)^n  is a basis of rad(A)^n.                  (0.2)
   ```

   The basis map is an algebra isomorphism `kP→A`.

2. Every finite-dimensional representation-finite `k`-algebra, without a
   basicness or connectedness assumption, has an explicit normed
   multiplicative basis compatible with every radical power.  It is obtained
   by decorating rectangular matrix units with the basic ray basis.

## 1. Minimal-counterexample closure

It is enough first to treat a basic connected algebra.  Suppose, for a
contradiction, that a counterexample of least dimension exists.  Claim 3
chooses ordinary-quiver arrow representatives whose path evaluation detects
exactly the zero ray products.  Claim 4 then applies the minimality
hypothesis to every nonzero proper ray ideal: the corresponding algebra
quotient is standard and representation-finite.  Hence `P` is mild in the
exact sense required by Claims 5 and 7.

Claim 6 changes only same-ray arrow representatives.  It preserves every
zero path and makes the two sides of every nondeep contour proportional.
Because the resulting presentation is still zero-detecting, Claim 3 makes
every deep contour proportional as well.  Claim 4 now says that any two
paths with the same nonzero ray have proportional values.

For parallel stable paths `p,q`, define the unique scalar

```text
ε(p)=c(p,q) ε(q),             c(p,q)∈k×.                 (1.1)
```

Associativity and zero detection give

```text
c(p,q)c(q,r)=c(p,r),
c(up,uq)=c(p,q)=c(pv,qv)                                  (1.2)
```

whenever the displayed products are nonzero.  Thus `c` is a `k×`-valued
contour function.  Claim 7 gives an arrow function `a` with

```text
c(p,q)=a(p)a(q)⁻¹,        a(p)=∏_(α occurring in p)a(α). (1.3)
```

Rescale each arrow value by

```text
ε'(α)=a(α)⁻¹ ε(α).                                      (1.4)
```

Then `(1.1)--(1.3)` give `ε'(p)=ε'(q)` for every two paths
with the same nonzero ray.  Multiplication by pathwise nonzero scalars does
not change which paths evaluate to zero, so the presentation remains
zero-detecting.

For each nonidentity nonzero ray `r`, choose any arrow path `p_r` with ray
`r` and put

```text
b_r=ε'(p_r);                                             (1.5)
```

take primitive identities for the identity rays.  Formula `(1.5)` is
independent of the chosen path.  For composable rays, the concatenated path
immediately gives `(0.1)`: it evaluates to zero exactly when the ray product
is zero, and otherwise its value is the chosen value of the product ray.

Claim 1 says that every ray transversal is a vector-space basis and that its
intersection with every radical power is a basis of that power.  It applies
to the transversal `(1.5)`, proving `(0.2)`.  The linear map

```text
kP → A,                    r ↦ b_r                       (1.6)
```

is bijective by this basis statement and multiplicative by `(0.1)`.  This
contradicts the choice of `A`.  Induction proves the theorem for every basic
connected algebra.  Taking the union of the bases of the connected direct
factors proves the basic disconnected case.

The proof establishes the normed basis and standardness together; neither is
used as an input for the original algebra.  Standardness of smaller proper
quotients is only the ordinary minimal-counterexample induction hypothesis.

## 2. Rectangular matrix amplification

Let `B` be the basic algebra in the Morita class of an arbitrary algebra
`A`.  Choose primitive idempotents `e_i` of `B`.  For positive multiplicities
`n_i`, Morita theory gives

```text
A ≅ End_B(⊕_i (e_iB)^(n_i))ᵒᵖ.                          (2.1)
```

Write `C_ji=C∩e_jBe_i` for the part of the basic normed basis in one block.
For matrix positions `u,v`, let `E_uv(b)` be the rectangular matrix with
the sole entry `b∈C_ji`.  Choose the index convention so that composable
blocks multiply in the same left-to-right order as `B`.  Then

```text
E_uv(b) E_vw(d) = E_uw(bd),
E_uv(b) E_zw(d) = 0                 if v≠z.              (2.2)
```

Since `bd` is zero or one member of `C`, all decorated matrix units form a
normed multiplicative basis of `A`.  In particular, decorating `e_i` gives
the usual full matrix-unit basis of the `i`th simple block; the diagonal
members are primitive idempotents.

Let `J=rad(B)`.  The Jacobson radical of `(2.1)` is the generalized block
matrix ideal

```text
rad(A)=⊕_(i,j) M_(n_j×n_i)(e_j J e_i).                  (2.3)
```

For `i≠j` all of `e_jBe_i` lies in `J`; for `i=j`, `(2.3)` removes precisely
the scalar matrix-unit block.  Multiplying block ideals gives

```text
rad(A)^m=⊕_(i,j) M_(n_j×n_i)(e_j J^m e_i).              (2.4)
```

The inclusion from left to right follows by multiplying entries.  Conversely,
write an element of `e_jJ^m e_i` as a sum of products through intermediate
primitive idempotents and choose any one of the nonempty intermediate matrix
position sets; each summand is a product of `m` elements from `(2.3)`.

By `(0.2)`, the decorated units `E_uv(b)` with `b∈J^m` form a basis of the
right side of `(2.4)`.  Thus the amplified normed basis is compatible with
every radical power.  Morita equivalence preserves representation-finiteness,
so this covers the stated nonbasic scope.

## 3. Dependency closure

The endgame uses only the following active packages:

- Claims 1 and 8 for ray transversals and the presentation-first scalar
  reduction;
- Claims 3 and 4 for zero detection, deep scalarity, and mild quotient
  induction;
- Claim 6 for simultaneous nondeep normalization when `2` is invertible;
  and
- Claims 5 and 7 for weak zigzags and the self-contained scalar exactness
  theorem.

No BGRS multiplicative-basis theorem, standardness theorem, Bongartz
structure theorem, Jans theorem, or Lean theorem is a load-bearing input.

## Canonical implications

- The characteristic-not-two normed multiplicative-basis and standardness
  targets are proved/agent for basic representation-finite algebras.
- Radical-power compatibility and the nonbasic matrix-unit transport are
  explicit consequences, not separate classification inputs.
- The remaining campaign obligations are canonical pruning and an
  independent whole-closure audit.
