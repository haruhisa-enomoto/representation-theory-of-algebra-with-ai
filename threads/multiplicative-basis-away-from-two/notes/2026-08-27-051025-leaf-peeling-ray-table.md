# Hereditary tree occurrences need only maximal-branch checks

Date: 2026-08-27T05:10:25+09:00
Agent: codex
Status: proved/agent

## Statement

Let `K=kQ`, where `Q` is a finite acyclic quiver whose underlying graph is a
tree, and let

```text
F:K→P
```

be a ray functor which sends every source path to a nonzero ray and no source
arrow to an identity.  Object repetitions are allowed.

At a branching source, take two different arrows `a,b` starting there and a
source path `μ` which begins with `b` and is maximal under extension to the
right.  Require

```text
F(μ) does not factor through F(a).                         (0.1)
```

Impose the left--right dual condition at every branching sink: a maximal
path ending through one incoming arrow does not factor through another
incoming arrow.

Then `F` satisfies the exact typed coefficient table of Claim 38.  Hence the
coefficient projection `kP→kK` is a natural Hom-space retraction.

Thus a hereditary tree diagram is certified by its finitely many maximal
wrong-branch factorizations.  Linear naturality squares, internal
factorizations along one branch, and occurrence-object repetitions require no
separate checks.

## Proof

Assume the table of Claim 38 fails and choose a forbidden equality

```text
F(p) θ F(q)=F(ν)≠0                                      (1.1)
```

with the sum of the source lengths of `p,q,ν` minimal.  Here `ν` is the
unique source path between its endpoints, since the underlying graph is a
tree.

Suppose first that `p` is nonidentity, and let `a` be its first arrow.  If
`ν` also begins with `a`, write `ν=aν'` and `p=ap'`.  Claim 36 cancels the
common nonzero outside ray `F(a)` in `(1.1)` and gives a shorter forbidden
equality.  The only way the shortened equality ceases to be forbidden is
that its ambient middle ray is exactly the distinguished residual source
path and its source product is nonzero; restoring `a` then says the original
triple was the genuine source factorization as well, contrary to its being
forbidden.  Hence minimality rules out this case.

Therefore `ν` begins with a different arrow `b`.  Extend `ν` on the right to
a maximal source path `μ=νt`.  Functoriality and the hypothesis that all
source paths survive give

```text
0≠F(μ)=F(p) θ F(qt),                                     (1.2)
```

so `F(μ)` factors through `F(a)`.  This contradicts `(0.1)`.

If `q` is nonidentity, the dual argument uses its last arrow and the maximal
left extension of `ν`.  At least one of `p,q` is nonidentity, so the two cases
exhaust every forbidden triple.  Claim 38 now supplies the coefficient
retraction.

## Canonical implications

- Every affine-tree source in the contour census needs only a sparse list of
  branch-factor exclusions.
- Those exclusions are literal ray equalities and can be checked by a small
  symbolic certificate.
- The two trees in the remaining self-return analysis have one exceptional
  branch equation each; all other table entries follow by leaf peeling.
