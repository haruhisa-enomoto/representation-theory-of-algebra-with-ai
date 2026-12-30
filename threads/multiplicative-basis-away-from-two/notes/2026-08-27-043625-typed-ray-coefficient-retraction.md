# Typed ray tables give exact coefficient retractions

Date: 2026-08-27T04:36:25+09:00
Agent: codex
Status: proved/agent

## Statement

Let `K` be a finite thin normed category and `P` a finite ray category.  For
each nonzero Hom-space of `K`, write `b_uv` for its distinguished basis
morphism.  Let

```text
F:K→P
```

be a functor which is nonzero and injective on every nonzero Hom-set.  The
object map of `F` need not be injective.

For source morphisms

```text
p:i→u,                 q:v→j                              (0.1)
```

and an ambient ray `θ:Fu→Fv`, call the triple **forbidden** when `p,q` are
not both identities and either

```text
θ≠F(b_uv),
```

or the middle source Hom is zero, or the source product `p b_uv q` is zero.
The evident interpretation is used when the middle source morphism is an
identity.

Assume the following finite typed table condition: whenever
`K(i,j)=k b_ij`, every forbidden triple satisfies

```text
F(p) θ F(q) ≠ F(b_ij),                                    (0.2)
```

where zero on the left is allowed.

Then the linearized functor

```text
kF:kK→kP
```

has a Hom-space retraction natural in both variables.  Consequently, if
`kK` is representation-infinite, then so is `kP`.

Condition `(0.2)` is exact for the coefficient retraction.  It is weaker
than endpoint-submodule protection and, when occurrence objects repeat,
more precisely typed than an unqualified division-closure slogan.

## Proof

For every ordered pair `(u,v)`, define

```text
E_uv:kP(Fu,Fv)→K(u,v)                                    (1.1)
```

on the standard ray basis of `kP` as follows.

- If `u=v`, take the coefficient of `1_Fu` and multiply it by `1_u`.
- If `u≠v` and `K(u,v)=k b_uv`, take the coefficient of the ray
  `F(b_uv)` and multiply it by `b_uv`.
- If `K(u,v)=0`, take zero.

Injectivity on each source Hom-set makes this unambiguous, even if different
source objects have the same image.  The maps `(1.1)` retract the Hom maps of
`kF`.

We check naturality on source basis morphisms `p,q` and one ambient basis ray
`θ`; linearity then gives the result.  We must show

```text
E_ij(F(p) θ F(q))=p E_uv(θ) q.                            (1.2)
```

If `p,q` are both identities, `(1.2)` is tautological.  Suppose the outside
context is nontrivial.

If `θ=F(b_uv)` and the source product is nonzero, functoriality identifies
both sides with that product.  If the same distinguished source product is
zero, functoriality makes the left side literally zero, and the right side is
zero as well.

In every remaining case the right side of `(1.2)` is zero.  If `K(i,j)=0`,
so is the left side by definition.  Otherwise the left side can be nonzero
only if the standard ray-basis product `F(p)θF(q)` is exactly the ray
`F(b_ij)`.  Condition `(0.2)` excludes precisely that event.  Hence `(1.2)`
holds in all cases.

The `E_uv` therefore form a two-variable natural retraction.  Claim 4
transfers infinite representation type from `kK` to `kP`.

## Why the typed form matters

Suppose two source objects `c,d` both map to the same object of `P`.  An
ambient identity may then belong to `kP(Fc,Fd)` although it is not the image
of a morphism `c→d`.  The maps `E_cd` and `E_cc` are nevertheless different
coefficient maps on the same ambient vector space.  Condition `(0.2)` keeps
the source endpoints `(i,j)` fixed throughout and therefore checks exactly
the naturality equation that is actually required.

Likewise, a forbidden product may be a ray strictly above or below the
expected ray in the endpoint chain.  In the standard linearization it has
zero coefficient on the expected basis ray unless it is literally equal to
it.  Endpoint generation is therefore unnecessarily strong at this stage.

## Canonical implications

- In a standard proper ray quotient, every local finite-type certificate is
  reduced to a finite table of exact ray equalities and zeroes.
- Occurrence-object repetitions require no separate cleavage formalism.
- Claim 37 remains the corresponding algebra-level criterion before passing
  to a standard quotient; there endpoint-submodule protection is needed
  because a path product may contain lower ray terms.
