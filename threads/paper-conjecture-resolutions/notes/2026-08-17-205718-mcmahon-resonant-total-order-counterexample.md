# McMahon's resonant-total-order conjecture is false

Date: 2026-08-17T20:57:18+09:00
Agent: Codex (GPT-5)
Evidence status: proved/agent

## Exact paper conjecture

Jordan McMahon, *Higher support tilting I: higher Auslander algebras of
linearly oriented type A*, arXiv:1808.05184v1, defines an order relation on
distinct wide subcategories at TeX lines 561--567 and conjectures at lines
642--646 that every resonant collection of wide subcategories in the unique
`d`-cluster-tilting subcategory of the `d`-Auslander algebra of linearly
oriented type `A_n` is totally ordered by that relation.

The paper works with finitely generated left modules (line 153).  In the
notation of line 562, for distinct wide subcategories `W_1,W_2`,

```text
W_1 prec W_2
```

means that `Hom_A(N,M)=0` for every `M in W_1` and `N in W_2` with
`M` not isomorphic to `N`.

The local arXiv catalog was checked by author/title and by the exact phrases
`resonant collection of wide subcategories` and `total order on the wide
subcategories`.  It contains only the original arXiv source for this
statement and no later local resolution.  No web fetch was used.

## An overlap obstruction built into the definition

Let `U` and `V` be additive full subcategories and suppose that they share a
nonzero object `X`.  Then neither `U prec V` nor `V prec U` can hold under the
paper's definition.

Indeed, `X` and `X direct-sum X` belong to both subcategories.  They are not
isomorphic because `X` is a nonzero finite-dimensional module, while the
projection

```text
X direct-sum X -> X
```

is nonzero.  Taking `M=X` and `N=X direct-sum X` violates the required Hom
vanishing in either direction.  Thus two distinct nonzero-overlapping wide
subcategories are automatically incomparable.

There is already a self-contained `d=2` counterexample from this observation,
without relying on any calculation in the worked example.  For the paper's
`2`-Auslander algebra of type `A_3`, let `C` be its `2`-cluster-tilting
subcategory, put `U=add(P_1)` for the simple indecomposable projective
`P_1=[1]`, and put `V=C`.  The subcategory `U` is wide: maps between sums of
`P_1` are matrices over `End(P_1)=k`, so their `2`-kernels and `2`-cokernels
are split and remain in `U`, while `Ext_A^2(P_1,P_1)=0` makes every relevant
`2`-extension Yoneda split.  The subcategory `V` is wide tautologically.

The collection `(U,V)` is resonant under line 564.  Its union is `C`, which
has an additive generator `G`; because `G` contains the regular projective
module `A`, `Fac(G) intersect C=C`.  This is the standard `2`-strong torsion
class associated with the proper `2`-tilting module `A` (use the split
tilting resolution, and the zero supporting idempotent).  Since
`0 != U` is properly contained in `V`, the overlap obstruction makes `U` and
`V` incomparable.  Thus the literal conjecture already fails independently
for `d=2,n=3`.

## The paper's own nonnested resonant collection

The worked example at source lines 650--682 uses the `2`-Auslander algebra
of linearly oriented type `A_3` and its unique `2`-cluster-tilting
subcategory.  At lines 676--679 it explicitly declares the following two
wide subcategories to form a resonant collection:

```text
W_1 = add([1;2] direct-sum [1;2;3]
          direct-sum [3;5;6] direct-sum [5;6]),

W_2 = add([1] direct-sum [1;2;3]
          direct-sum [2;3,4;5] direct-sum [4;5]).
```

Here `[2;3,4;5]` abbreviates the displayed diamond module with top label
`2`, middle labels `3,4`, and bottom label `5`.  The two subcategories are
distinct and neither contains the other: `[1;2]` occurs only in the displayed
generator of `W_1`, while `[1]` occurs only in that of `W_2`.  But both
contain the nonzero indecomposable

```text
X = [1;2;3].
```

The overlap obstruction therefore shows simultaneously that

```text
not (W_1 prec W_2),    not (W_2 prec W_1).
```

Consequently the paper's explicitly resonant collection is not totally
ordered by `prec`.  This refutes the formal conjecture for `d=2` and `n=3`
over every field.  Unlike the preceding self-contained pair, these two wide
subcategories are nonnested, so deleting redundant subcategories does not
repair the statement advertised by the paper's example.

## The indecomposable-only repair also fails

The counterexample is not merely an artifact of testing decomposable
objects.  In the paper's left-module convention, the first three displayed
uniserial modules are the projectives

```text
P_1=[1],    P_2=[1;2],    P_3=[1;2;3],
```

and the arrows in the bound quiver induce nonzero inclusions

```text
P_1 -> P_3,    P_2 -> P_3.
```

Now `P_1` belongs to `W_2` and `P_3` to `W_1`, so the first map violates the
Hom vanishing required for `W_1 prec W_2`.  Likewise, `P_2` belongs to `W_1`
and `P_3` to `W_2`, so the second map violates the Hom vanishing required for
`W_2 prec W_1`.  Every module used here is indecomposable.  Hence restricting
line 562 to indecomposable objects does not restore the conjecture.

## Scope and consequence

The formal conjecture is refuted at the first genuinely higher value `d=2`,
by the paper's own nonnested worked example.  A viable replacement must
change more than the quantifier over decomposable objects: it must also
modify the treatment of overlaps, the definition of `prec`, or the class of
resonant collections.  The same permissiveness also means that the paper's
claimed bijection with resonant collections at lines 608--639 cannot be read
literally without an additional irredundancy or canonical-decomposition
condition.

## Canonical implications

- McMahon's formal resonant-total-order conjecture is `refuted` over every
  field already for the `2`-Auslander algebra of linearly oriented `A_3`.
- The target is closed for future paper-conjecture selection.
- No claim is made about a repaired conjecture using a new relation or a
  disjoint/canonical notion of resonant collection.
