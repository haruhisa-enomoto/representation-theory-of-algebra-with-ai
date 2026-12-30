# Factorization posets have controlled joins

Date: 2026-08-27T08:16:31+09:00
Agent: codex
Status: proved/agent

## Statement

Let `P=ray(A)` be the finite mild ray category in the zero-detecting
minimal-counterexample setting.  For an
object `x`, order the nonzero rays starting at `x` by right divisibility:

```text
α≤β                 ⇔                 β=αξ              (0.1)
```

for a ray `ξ` of the indicated type.

1. Two rays with a common upper bound have a least common upper bound.
2. If three rays `α,β,γ` are pairwise incomparable and all three pairwise
   joins exist, the three joins cannot be pairwise incomparable.  More
   precisely, one of them is above the other two.

The left-divisibility dual holds for rays ending at one fixed object.

The proof uses only finiteness, ray cancellation, and the low-crown
criterion already proved in Claim 42.  These are the four- and six-crown
exclusions needed by the later contour-cohomology argument.

## 1. Two minimal upper bounds give a low four-crown

Let `α:x→a` and `β:x→b` be incomparable and suppose that `u,v` are two
distinct minimal common upper bounds.  Choose factorizations

```text
u=αp=βq,                   v=αr=βs.                     (1.1)
```

The four residual rays form the bipartite cycle

```text
                 p              q
             a ----→ target(u) ←---- b
             |                         |
             | r                     s |
             v                         v
                  target(v).                              (1.2)
```

At the source `a`, the rays `p,r` are incomparable.  For example,
`p=rξ` would give `u=vξ`, hence `v≤u`; minimality of the two common
upper bounds would force `u=v`.  The reverse factorization and the pair
`q,s` are identical.

At the sink `target(u)`, the incoming rays `p,q` are incomparable.  If
`p=ηq`, then `(1.1)` gives

```text
αηq=βq≠0.
```

Right cancellation from Claim 36 gives `αη=β`, contradicting the
incomparability of `α,β`.  The reverse factorization and the sink at `v`
are the same.

Every displayed residual ray is nonprofound.  For instance `p` admits a
nonzero multiplication on the left: because `α` is nonidentity, write it as
an arrow path and let `a` be its last arrow.  Then `ap` is a suffix of the
nonzero product `αp=u`.  The same argument applies to `q,r,s`, using the
nonidentity rays `β,α,β` respectively.  Thus `(1.2)` is a low four-crown in
the sense of Claim 42, which is impossible.  There is at most one minimal
common upper bound.  The poset is
finite, so every common upper bound lies above some minimal one; the unique
minimal common upper bound is therefore the least one.  This proves part 1.

## 2. Three incomparable joins give a low six-crown

Let `α:x→a`, `β:x→b`, and `γ:x→c` be pairwise incomparable, and write

```text
u=α∨β,                   v=β∨γ,                   w=γ∨α.
```

Assume first that `u,v,w` are pairwise incomparable.  Factor them as

```text
u=αp=βq,       v=βr=γs,       w=γt=αℓ.                 (2.1)
```

The six residual rays form the alternating cycle with sources `a,b,c` and
sinks `target(u),target(v),target(w)`.

At source `a`, a factorization between `p` and `ℓ` would make `u` and `w`
comparable; the other two sources are the same.  At the sink of `u`, a
factorization between `p` and `q`, followed by cancellation in `(2.1)`,
would make `α` and `β` comparable; the other two sinks are the same.  Each
residual ray is nonprofound for the same reason as in Section 1: it has a
nonzero multiplication by the last arrow of one of `α,β,γ`.  Hence the six
rays form a low crown.  Claim 42 excludes it.

Therefore two of `u,v,w` are comparable.  Suppose, for example, that
`u≤v`.  Since `u` is above `α` and `v` is above `u`, the ray `v` is also a
common upper bound of `α,γ`.  The defining leastness of `w=α∨γ` gives

```text
w≤v.
```

Thus the larger of one comparable pair is above the third join as well.
This proves part 2.

## 3. Duality

Apply the same argument to `Pᵒᵖ`.  It gives greatest common lower bounds in
the left-divisibility order on nonzero rays with fixed target, and the dual
three-ray conclusion.

## Canonical implications

- Fixed-source and fixed-target factorization orders contain no four- or
  six-crowns of the residual form above; their residual rays are
  automatically low.
- The local three-arrow configurations in an efficient-tackle proof follow
  from one join calculation, rather than from a separate diagram list.
- The remaining cohomological work is the efficiency/boundary lemma and its
  exact correction induction; the order-theoretic branch geometry is now
  complete.
