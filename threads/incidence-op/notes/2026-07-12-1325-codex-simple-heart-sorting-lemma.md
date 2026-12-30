Date: 2026-07-12 13:25 JST
Agent: codex
Type: handoff

# The exact simple-heart sorting lemma now needed

This note supplements
`2026-07-12-1315-codex-tilted-sorting-wall.md`.  It isolates the precise
induction statement suggested by the three exact sorting certificates.

## 1. Sorting presentations

Let `H` be a representation-finite algebraic heart with
`ind H={X_1,...,X_N}`.  A **quotient sorting presentation** consists of

```text
an arbitrary Coxeter system (W,S),
a reduced word omega=s_(i_1)...s_(i_N),
a bijection position j <-> X_j,                              (1.1)
```

such that, for every `C subset ind H`, the missing-position word

```text
alpha_C = product_(j increasing, X_j notin C) s_(i_j)         (1.2)
```

is the lexicographically leftmost reduced subword of `omega` for its group
element if and only if `C` is quotient-closed.

Armstrong's recognition criterion makes (1.1)--(1.2) operational.  It is
equivalent to

```text
C is quotient-closed
iff for every j with X_j in C,
    s_(i_j) is not a left descent of
    product_(k>j, X_k notin C) s_(i_k).                       (1.3)
```

The exact source is
`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex:403-454`.
Thus (1.3), not equality of profiles, is the representation-theoretic bridge
which must be proved.  It is a simultaneous condition on all later missing
modules and therefore has room to encode quotients of direct sums.

## 2. Simple-HRS/APR sorting-surgery lemma

Let `H#` be a finite heart obtained from `H` by a simple HRS tilt.  In the
classical APR case let `S` be the old simple projective, `E` the new simple
injective, `Y` the Brenner--Butler image of `ind H\{S}`, and `M` the complete
mixed sector, so

```text
ind H# = Y disjoint-union {E} disjoint-union M.                (2.1)
```

The needed one-step statement is:

> **Simple-heart sorting-surgery lemma.**  If `H` has a quotient sorting
> presentation, then every representation-finite simple tilt `H#` has one.
> The construction must use the whole set (2.1), may globally relabel the
> common indecomposables, and must satisfy the descent criterion (1.3) for
> every subset.  Applied to the opposite/backward tilt, the constructed word
> is commutation-equivalent to the reverse word.

The last clause is what yields OP.  If `omega` has product `w`, its reverse
has product `w^(-1)`; inversion preserves Bruhat order and length.  Hence

```text
R_Q(H;q)=q^N sum_(v<=w) q^(-ell(v))
        =R_Q(H^op;q)=R_S(H;q).                                (2.2)
```

The lemma is deliberately stronger than an equality of the two sides of
(2.2), but it is not a pointwise module reflection.  The radical-square-zero
`A3` certificate demonstrates the permitted behavior:

```text
omega=12132  ->  omega#=121321,

old position labels: (s,p,c,b,d),
new position labels: (b,d,e,p,m,c).                           (2.3)
```

All four common modules move positions; `s` disappears and `e,m` enter.
Nevertheless (1.3) holds on both sides.  This is exactly why the known APR
common-sector obstruction and the new normal/conormal signed-fiber
obstruction do not refute sorting surgery.

## 3. Root-compatible construction target

For a tilted heart choose a derived equivalence with a hereditary algebra
`H_0`.  If `omega` is as in (1.1), its ordered inversion roots are

```text
beta_j=s_(i_1)...s_(i_(j-1))(alpha_(i_j)).                    (3.1)
```

A non-arbitrary version of the lemma should construct (1.1) so that `beta_j`
is the signed `K_0(H_0)` class of `X_j`.  At a simple tilt, mutate the simple
root basis, reorder the full old/common/mixed root list into a new inversion
sequence, and then prove (1.3).  The proof has two separate obligations:

1. **root-word obligation:** the reordered roots form the inversion sequence
   of a reduced word;
2. **trace-descent obligation:** collective trace generation of `X_j` by the
   selected modules is equivalent to the left-descent predicate in (1.3).

Happel--Ringel root uniqueness addresses only the first input (module labels
are determined by roots).  It does not prove either obligation.  The exact
trace theorem in the extremal-deletion note is the appropriate algebraic
language for the second.

## 4. From one step to the whole tilted class

For **all** representation-finite tilted algebras, the induction package is:

1. a finite-heart connectivity statement from the hereditary heart to the
   tilted heart, or a block version of the surgery lemma for the original
   tilting torsion pair;
2. the simple-heart sorting-surgery lemma at every finite step;
3. opposite compatibility in its last clause.

Intermediate hearts cannot silently be assumed representation-finite when
the hereditary type is Euclidean or wild.  If finite-step connectivity fails,
one needs the block-HRS version directly.  For incidence algebras the
canonical sincere directing module and Happel--Ringel complete slice may give
a finite AR-window construction without passing through arbitrary
intermediate hearts; this is the preferred route.

No primary source checked here proves the sorting-surgery lemma.  HRS proves
the heart construction, Happel--Ringel the tilted/slice realization, ORT the
hereditary sorting model, and Armstrong the Coxeter antimatroid theorem.  The
missing trace-descent bridge is new.

## Proposed ledger changes

- State the Simple-heart sorting-surgery lemma above as the exact new proof
  frontier, with the root-word and trace-descent obligations kept separate.
- Record that a full tilted-class induction also needs finite-heart
  connectivity or a block-HRS replacement; do not assume finite type for
  intermediate hearts.
