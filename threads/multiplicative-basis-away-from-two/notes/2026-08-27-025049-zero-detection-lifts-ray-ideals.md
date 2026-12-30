# Zero detection makes ray ideals honest algebra ideals

Date: 2026-08-27T02:50:49+09:00
Agent: codex
Status: proved/agent

## Result

Let `A` be a basic representation-finite algebra over an algebraically closed
field, put `P=ray(A)`, and suppose an arrow presentation

```text
ε:kQ→A                                                     (0.1)
```

detects zero paths:

```text
ε(p)=0    ⇔    p̄=0 in P.                                 (0.2)
```

Then every proper ideal `I` of the ray category `P` lifts canonically to a
two-sided ideal `J_I` of `A`, and

```text
ray(A/J_I)≅P/I.                                           (0.3)
```

Consequently, in a minimal-dimensional counterexample to standardness away
from characteristic two which already satisfies `(0.2)`, every nonzero
proper ray quotient `P/I` is representation-finite.  Thus `P` is mild in the
abstract ray-category sense needed for a contour structure theorem.

This identifies the correct order of the local proof:

```text
simultaneous zero detection in A
  → exact induction on ray ideals
  → abstract mild-contour classification in P.            (0.4)
```

Without `(0.2)`, `(0.3)` can fail because a product which is zero in `P` may
be a nonzero lower morphism in `A`.

## 1. Ray ideals are tails in every Hom chain

Let `I` be a proper ray ideal.  If a nonzero ray `s:x→y` belongs to `I`, then
every lower ray in the endpoint-generated bimodule of `s` also belongs to
`I`.  Indeed, Claim 9 and endpoint control express each such lower ray as a
nonzero product

```text
ρ^a s  or  s ρ^b,                                        (1.1)
```

with a positive endpoint-corner ray.  Ideal closure puts `(1.1)` in `I`.
Hence `I∩P(x,y)` is a tail of the linearly ordered ray chain.

Choose for every nonzero ray `s` a quiver path `p_s` with composite ray `s`
and put

```text
b_s=ε(p_s).                                               (1.2)
```

Claim 9 says that the identities and all `b_s` form a basis adapted to the
ray chains and to every radical power.  Define

```text
J_I(x,y)=span_k{b_s:s∈I∩P(x,y)}.                          (1.3)
```

Because the set in `(1.3)` is a ray-chain tail, this subspace is the
intrinsic endpoint subbimodule determined by that tail.  In particular it is
independent of the selected paths in `(1.2)`.

## 2. Zero detection proves ideal closure

It is enough to multiply basis elements.  Take rays `r,s` with `s∈I`.

- If `rs=0` in `P`, the concatenated path `p_rp_s` has zero ray product, so
  `(0.2)` gives `b_r b_s=0`.
- If `rs≠0`, then `rs∈I`.  The product `b_r b_s` has leading ray `rs`; when
  expanded in the ray-adapted basis, all remaining terms have lower rays.
  Section 1 puts those lower rays in `I` as well.  Hence
  `b_r b_s∈J_I`.

The right-multiplication argument is identical.  By bilinearity, `J_I` is a
two-sided ideal of `A`.

The use of `(0.2)` in the zero-product branch is essential.  Without it, the
ordinary product could survive in a lower ray which the abstract ideal axiom
does not see.

## 3. The quotient ray category

The images in `A/J_I` of the `b_s` with `s∉I`, together with the identities,
form a basis.  If `rs` is zero or belongs to `I`, the quotient product is
zero.  If `rs∉I`, its leading term `b_(rs)` survives and all possible lower
terms behave exactly as the remaining tail of the quotient Hom chain.
Therefore the nonzero rays and their leading composition table are precisely
those of `P/I`.  This proves `(0.3)`.

## 4. Minimal-counterexample consequence

Assume `char(k)≠2` and choose a representation-finite counterexample to
standardness of minimal dimension which has a zero-detecting presentation.
Let `0≠I⊊P` be a ray ideal.  Then `J_I` is a nonzero proper ideal, so
`A/J_I` is representation-finite and has smaller dimension.  Minimality gives

```text
A/J_I ≅ k ray(A/J_I) ≅ k(P/I).                            (4.1)
```

Thus `k(P/I)` is representation-finite.  Full subcategories of it are also
representation-finite.  In particular every finite decisive subcategory of
every nonzero quotient used in the definition of a mild contour is
representation-finite.

This lets a later proof use an abstract, purely ray-combinatorial contour
classification after zero detection has been established, without assuming
standardness of `A` itself.

## Canonical implications

- Simultaneous zero detection is the exact bridge from algebra induction to
  abstract ray-category methods.
- Before that bridge, treating arbitrary ray ideals as algebra ideals is
  invalid because of singular products.
- The first local target is therefore zero-path normalization; contour
  proportionality may be handled afterward in the mild ray category.
