# Efficient tackles meet essential contours at the boundary

Date: 2026-08-27T08:25:56+09:00
Agent: codex
Status: proved/agent

## 1. Definitions

Work in the finite mild ray category `P=ray(A)`.  A **low chain segment** is
a finite alternating source--sink sequence of nonzero nonprofound rays with
the four neighboring nonfactorizations used in Claim 42.  A **tackle** is a
low chain segment whose last ray `τ` is irreducible.  We call `τ` a hook when
it is the last ray in the source-to-sink orientation and a cohook in the
opposite orientation.

The depth `d(μ)` of a nonzero ray is the maximum length of an arrow path
with ray `μ`.  It is finite.  Read the depths of the successive rays of a
tackle from its root to its last ray and order these finite words
lexicographically, with a proper extension larger when the common entries
agree.  A tackle rooted at `y` is **efficient** if its depth word is maximal
among tackles rooted at `y`.

There is a uniform bound on the lengths of tackles at one root.  Indeed, an
unbounded family over the finite set of ray states would yield an infinite
low zigzag by the finitely branching tree argument, contrary to Claim 42.
There are therefore only finitely many tackles, and efficient tackles exist
whenever a tackle does.

An irreducible ray is called **essential** if it occurs exactly once on one
side of some essential contour.  Only efficient tackles with essential last
ray will be used below.

## 2. Boundary lemma

### Lemma

Let `(v,w)` be an essential contour.  If

```text
v=p τ u                                                   (2.1)
```

and `τ` is the hook of an efficient tackle, then `p` is an identity path.
Dually, if `τ` is the cohook of an efficient tackle, its suffix in the
displayed contour side is an identity.

### Proof in the hook orientation

Write the fixed efficient tackle as

```text
T=(ρ₁,σ₁,ρ₂,σ₂,…,ρ_(n−1),σ_(n−1),τ),        τ=ρₙ.       (2.2)
```

Successive entries share alternately a source and a target, and no
neighboring pair factors through the other.  Suppose that `p` in `(2.1)`
is nonidentity.  Write the other contour side as

```text
w=α q ζ                                                    (2.3)
```

with its first and last arrows displayed; identity middle pieces are
allowed.

We now run one fixed finite zigzag backwards through `(2.2)`.  The first
step is representative of all later steps, so we record both alternating
forms.

1. The arrow `ζ` is not a right factor of `τu`, since such a factorization
   would give the two contour paths a common nonidentity terminal context.
   The ray `τu` is not a left factor of `σ_(n−1)`, because cancellation
   would make the irreducible `τ` factor through its tackle neighbor.
   Both new rays are low.  The composite `τu` has the nonzero left context
   `p` from `(2.1)`.  The boundary arrow `ζ` has a nonzero neighbor on the
   other contour side; that side cannot consist only of `ζ`, since its
   irreducible ray would then equal the ray of the distinct, longer path
   `v`.  If the alternating sequence obtained from `T` by replacing its last
   ray by the two successive rays `τu,ζ` were a tackle, its depth word would be
   strictly larger than that of `T`.  Efficiency excludes this.  The two
   factorization failures just noted leave exactly the opposite neighbor
   failure, so

   ```text
   τu=σ_(n−1)u_(n−1)                                    (2.4)
   ```

   for a nonidentity path `u_(n−1)`.

2. Choose an arrow path `S_(n−1)` for `σ_(n−1)`.  The path
   `p S_(n−1) u_(n−1)` is interlaced with `v`, by `(2.4)`, but not with
   `w`.  Therefore `α` is not a left factor of `pσ_(n−1)`.  Also
   `pσ_(n−1)` is not a right factor of `ρ_(n−1)`, since cancellation would
   violate the next tackle nonfactorization.  The two candidate rays are
   low: `pσ_(n−1)` has the nonzero right context `u_(n−1)` from `(2.4)`,
   while the boundary arrow `α` has a nonzero neighbor on the first contour
   side.  Replacing the tail of `T` by `pσ_(n−1),α` would again increase its
   efficiency if it were a tackle.
   Hence its remaining neighbor condition must fail, and

   ```text
   pσ_(n−1)=p_(n−2)ρ_(n−1)                              (2.5)
   ```

   for a nonidentity path `p_(n−2)`.

Equations `(2.4)` and `(2.5)` are the two transition rules.  Starting with
`i=n−1` and applying them alternately, finite downward induction produces
nonidentity paths `u_i,p_(i−1)` such that

```text
ρ_(i+1)u_(i+1)=σ_i u_i,
p_i σ_i=p_(i−1)ρ_i,                         1≤i≤n−1,    (2.6)
```

where every path obtained by substituting one equality in `(2.6)` is
interlaced with `v` and not with `w`.  Every composite inserted in this
induction has a displayed nonzero context furnished by the neighboring
transition equation, so every efficiency comparison remains among low
tackles.  At each stage the two excluded
factorizations are exactly the contour-side common-context factorization
and the adjacent tackle factorization; thus `(2.6)` exhausts the induction
and does not hide another branch.

At `i=1`, the same efficiency comparison applied to the candidate ending
in `ρ₁u₁,ζ` forces `ζ` to be a right factor of `ρ₁u₁`.  Substitution in the
bottom equality of `(2.6)` then produces a path interlaced with `v` by the
zigzag and with `w` by the common terminal arrow `ζ`.  Transitivity
interlaces `v` and `w`, a contradiction.

Thus `p` is an identity.  Reversing all arrows and the order of products
gives the cohook statement.

The proof is finite: its induction has exactly the number of alternating
pairs in the fixed tackle.  Its only inputs are efficiency, the four local
nonfactorizations in the definition of a chain, and interlacement by a
proper common context.

## 3. Three-arrow replacement

### Lemma

Let `β,γ,δ` be three arrows starting at one object, and suppose their joins
form one of the configurations allowed by Claim 71 (including the case in
which only the two joins involving `γ` exist).  If `γ` is the hook of an
efficient tackle rooted at `y`, then `β` or `δ` is the hook of an efficient
tackle with the same root and the same preceding chain.  The cohook dual
holds at a fixed target.

### Proof

Let `σ` be the ray immediately preceding `γ` in the tackle.  Replacing the
last hook by another arrow can fail the chain condition only if that arrow
lies below `σ`.  Indeed, the only new comparison is with `σ`; if instead
`σ≤β` for an irreducible arrow `β`, irreducibility forces equality, which
also gives `β≤σ`.  The same applies to `δ`.

Both replacement arrows are low.  Each has a proper nonzero upper context
in its join with `γ`; taking the first arrow of that context supplies a
nonzero irreducible multiplication.  Suppose neither replacement works.
Then

```text
β≤σ,                       δ≤σ.                          (3.1)
```

Thus `β∨δ` exists and lies below `σ`.  This already contradicts the
two-join configuration in which `β∨δ` does not exist.  In each of the other
join configurations, Claim 71 says that `γ` lies below `β∨δ`; hence

```text
γ≤β∨δ≤σ,
```

contrary to the neighbor nonfactorization of the original tackle.
Therefore one replacement is a tackle.  Its depth word agrees with the old
one: the common prefix is unchanged and both last rays are arrows of depth
one.  It is consequently efficient as well.

The fixed-target assertion is the order-dual argument.

## Canonical implications

- An efficient essential hook or cohook is exposed at the corresponding
  boundary of every essential contour in which it occurs.
- With at most three arrows at one endpoint, an efficient last arrow can be
  replaced by an outer branch whenever the local two-class correction needs
  a companion arrow.
- Together with Claims 71--72, these lemmas supply the complete geometric
  input for the residue induction proving contour-function exactness.
