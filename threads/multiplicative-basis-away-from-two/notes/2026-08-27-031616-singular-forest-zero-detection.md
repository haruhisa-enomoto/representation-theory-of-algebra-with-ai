# Singular-pair forests are enough for zero detection

Date: 2026-08-27T03:16:16+09:00
Agent: codex

## Result

Let `A` be a basic representation-finite algebra over an algebraically closed
field, let `Q` be its ordinary quiver, and use the ray category constructed in
Claim 9.  Call an arrow path:

- **stable** if its product is nonzero for every choice of representatives;
- **singular** if its product is nonzero for some choices and zero for
  others; and
- **universally zero** if its product is zero for every choice.

A singular path is **critical** if its prefix obtained by deleting the last
arrow and its suffix obtained by deleting the first arrow are stable.

For each object `y`, form the **singular-pair incidence graph** `Γ_y`:

- its left vertices are arrows ending at `y` which occur first in a singular
  path of length two;
- its right vertices are arrows starting at `y` which occur second in such a
  path; and
- join `α:x→y` to `β:y→z` exactly when `αβ` is singular.

Assume:

```text
(C) every critical singular path has length two;
(F) every graph Γ_y is a forest.
```

Then the ordinary-quiver arrows have representatives for which every
ray-zero path evaluates literally to zero.  In other words, `A` has a
zero-detecting arrow presentation.

This replaces the classical arrow-disjointness theorem by the strictly
weaker acyclicity condition `(F)`.  No characteristic assumption is used.

## 1. Stability is the same as nonzero ray product

If an arrow path has nonzero ray product, representative independence in
Claim 9 makes every ordinary evaluation nonzero.  Conversely, suppose its
ray product is zero.  We show by induction on path length that some ordinary
evaluation is zero.  The binary case is Claim 24.  For a longer path, if the
prefix obtained by deleting the last arrow has zero ray product, kill that
prefix by induction.  Otherwise its product is a nonzero ray `r`.  Claim 24
gives representatives `f` of `r` and `g` of the last-arrow ray with `fg=0`.
Start with any representatives along the stable prefix.  Their product `f₀`
has ray `r`, so `f=uf₀v` for endpoint units `u,v`.  Multiplying the first
and last prefix arrows by these outer units realizes `f` as the literal
prefix product; choose `g` for the final arrow.  The whole path then
evaluates to zero.  Thus

```text
stable path  ⇔  nonzero ray product.                         (1.1)
```

This also shows that a path with zero ray product is either singular or
universally zero, with the meanings above.

## 2. Every singular path contains a critical one

Let `p` be singular and choose a contiguous singular subpath `q` of minimum
length.  Choose representatives for which the product along `q` is nonzero.
The prefix and suffix of `q` then have nonzero ordinary products.  Neither
can be singular, by the minimality of `q`, and neither can be universally
zero.  Hence both are stable.  The path `q` is critical.

Under assumption `(C)`, `q` has length two.  Therefore

```text
every singular path contains a singular adjacent pair.          (2.1)
```

Notice that uniqueness of this pair is unnecessary.

## 3. The incidence graphs really are bipartite port graphs

Claim 24 says that a singular pair `αβ` is inward: `α` has only its
target port at `y`, and `β` has only its source port at `y`.  In particular,
one arrow cannot occur as the second member of one singular pair and the
first member of another.  Those roles would require it to be simultaneously
source-only and target-only.

It follows that the displayed left and right vertex sets are disjoint.  An
arrow belongs to at most one of the graphs `Γ_y`: its role fixes the relevant
endpoint.  Thus representative choices made in different `Γ_y` do not
compete.

## 4. Root propagation on a singular tree

Fix one tree component of `Γ_y`, choose a root vertex, and choose an
arbitrary representative of its arrow.  Direct all graph edges away from
the root.  Proceed one edge at a time from parent to child.

Suppose the parent arrow has already been fixed and the child has not.  For
the corresponding inward singular pair, Claim 24 gives

```text
f(1-r)g=0,                 r∈rad End_A(y).                  (4.1)
```

If the child is the left vertex `f`, replace it by `f(1-r)`.  If the child is
the right vertex `g`, replace it by `(1-r)g`.  Both are same-ray changes and
preserve the ordinary arrow class modulo `rad² A`.  Formula `(4.1)` kills
the parent edge while leaving the already fixed parent representative
unchanged.

Each nonroot vertex is fixed exactly once.  Later steps change only arrows
farther from the root, so no previously treated edge is revisited.  On
finishing the traversal, every singular pair in the tree has literal product
zero.  Applying this independently to all components and all objects gives
one presentation killing every singular pair of length two.

## 5. All ray-zero paths now vanish

Take a path with zero ray product.  If it is universally zero, it vanishes
for the constructed presentation automatically.  If it is singular, `(2.1)`
gives a singular adjacent pair; Section 4 made that pair literally zero, so
the whole path evaluates to zero by associativity.

Thus path evaluation detects precisely the zero products of the ray category.

## Canonical implications

- For zero detection, the classical uniqueness of the singular adjacent pair
  is unnecessary.
- The classical theorem that two singular pairs never share an arrow can be
  replaced by the weaker assertion that every `Γ_y` is acyclic.
- The remaining structural obligations are now `(C)` and `(F)`.  Once they
  are proved, Claim 23 immediately unlocks induction on ray ideals.
