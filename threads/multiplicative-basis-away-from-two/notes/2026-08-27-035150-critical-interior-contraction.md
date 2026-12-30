# A long critical path contracts to one four-object seam

Date: 2026-08-27T03:51:50+09:00
Agent: codex

## Statement

Let

```text
α₁α₂⋯αₙ : x₀→x₁→⋯→xₙ
```

be a critical singular path of length `n≥3`.  Choose representatives with
literal full product zero, which is possible because the path has zero ray
product.  Put

```text
α=α₁,        δ=α₂⋯α_(n-1),        β=αₙ,

b=x₀,       c=x₁,       d=x_(n-1),       a=xₙ.          (0.1)
```

In the full subcategory `M=A{b,c,d,a}`:

1. `δβ` generates `M(c,a)`;
2. `αδ` generates `M(b,d)`;
3. `δ` generates `M(c,d)` and is bitransit;
4. `δ` factors through neither `a` nor `b`; and
5. consequently the ordinary quiver of `M` has an arrow `c→d` represented
   by `δ`.

Thus every hypothetical long critical path reduces to a four-object local
seam with two one-way outer arrows and one bitransit middle arrow.

## 1. The two long end composites are full generators

By Claim 24 at the first and last cuts,

```text
α is target-only,           δβ is source-only,
αδ is target-only,          β is source-only.          (1.1)
```

Claim 29 gives

```text
α (rad End_A(c)) δβ ≠0,
αδ (rad End_A(d)) β ≠0.                         (1.2)
```

Let `γ` be a full generator of `M(c,a)`.  The lower morphism `δβ` is
not in the endpoint socle, by the first inequality in `(1.2)`.  Effective
endpoint exponents therefore show that `γ` has the same source-only port
orientation as `δβ`: a port cannot first appear on a nonterminal lower
layer, and a second port on `γ` would remain a second port there.

Suppose `δβ` did not generate the full Hom-space.  Source control of `γ`
would then give

```text
δβ = rγ,                 r∈rad End_A(c).             (1.3)
```

Combining `(1.2)` and `(1.3)` produces a nonzero product

```text
α r' r γ
```

with both `r',r` radical.  Hence both square-depth arms survive for the
inward pair `(α,γ)`, contradicting Claim 28.  Therefore `δβ` is a full
generator of `M(c,a)`.

The dual argument proves that `αδ` generates `M(b,d)`.

## 2. The interior is bitransit and full

Every arrow in `δ` is interior to the critical path and hence bitransit by
Claim 29.  Unit transport through their stable product shows that `δ` is
bitransit.

Let `η` generate `M(c,d)`.  If `δ` were in the proper endpoint-radical
submodule `R(η)`, Claim 1 says that a controlling endpoint of `η` would
express `δ` in one of the forms

```text
δ=rη,       r∈rad End_A(c),
       or
δ=ηs,       s∈rad End_A(d).                           (2.1)
```

In the first case `δβ` belongs to the source-radical submodule of
`M(c,a)` and cannot be its full generator.  In the second case `αδ`
belongs to the target-radical submodule of `M(b,d)` and cannot be its full
generator.  Both contradict Section 1.  Thus `δ` generates `M(c,d)`.

## 3. The interior does not factor through an outer endpoint

The source-only full generator `δβ` gives

```text
M(c,a)=End_A(c)(δβ).
```

If `δ` factored through `a`, every summand of such a factorization would
have the form

```text
rδβ h,
```

where `βh∈rad End_A(d)`.  Since `δ` is bitransit, the source factor `r`
can also be transported to the target.  The whole factorization would put
`δ` in

```text
δ rad End_A(d) ⊆ R(δ),
```

contradicting that `δ` is a generator of its endpoint bimodule.  Hence
`δ` does not factor through `a`.  The target-only full generator `αδ`
gives the dual exclusion through `b`.

Finally, a factorization of `δ` through `c` or `d` by nonisomorphisms lies
in `R(δ)`, while factorizations through `a,b` were just excluded.  Therefore
`δ∉rad_M²(c,d)`.  It represents an ordinary-quiver arrow `c→d` in
the four-object category `M`.

## Canonical implications

- The length-two theorem no longer has to remember the number or shape of
  the interior arrows.
- Its exact remaining local problem is a four-object seam
  `b→c→d→a`, with the middle arrow full and bitransit, both long end
  composites full, and nonzero radical sandwiches at `c,d`.
- The next obstruction is whether a first corner radical factors back across
  the middle arrow; this is now a bounded local coefficient problem.

