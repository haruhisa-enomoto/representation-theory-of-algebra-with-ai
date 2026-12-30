# A complete component-exit criterion for first-term purity

Date: 2026-08-06T21:23:53+09:00
Agent: Codex (GPT-5)
Status: proved/agent over every field

Let `P` be a bounded finite poset with minimum `m` and maximum `M`, let
`A=KP`, and use right modules. Put

```text
D_b = P \ U(b) = {y : b is not <= y},
T = union_b Max D_b.
```

By the first-term structure theorem,

```text
I^1 = direct-sum_b direct-sum_{x in Max D_b} I(x),
```

so the distinct indecomposable types occurring in `I^1` are the `I(x)` with
`x in T`.

For `x in T`, the injective `I(x)` is the thin representation on the
principal ideal `D(x)={y:y<=x}`. Its nonzero submodules are exactly the thin
modules `K[W]` on nonempty up-sets `W` of the induced poset `D(x)`.

Fix such a `W` and `b in P`. Let `G_b(W)` be the undirected Hasse graph
induced on `W intersect D_b`. Call a connected component `C` of `G_b(W)`
closed if there is no cover

```text
u <. v  with  u in C  and  v in D_b \ W.
```

Thus a component is not closed precisely when it has an upward exit, still
inside `D_b`, from the support of `K[W]`.

## Theorem 1 (component-exit Hom formula)

For every field,

```text
dim Hom_A(K[W], P(m)/P(b))
  = number of closed connected components of G_b(W).
```

Proof. The cosyzygy `P(m)/P(b)` is the thin representation on the down-set
`D_b`. A homomorphism from `K[W]` to it is specified by a scalar `lambda_u`
at every vertex `u in W intersect D_b`. Along a cover whose two endpoints
belong to `W intersect D_b`, the morphism equation says that the two scalars
are equal. Hence there is initially one scalar per connected component of
`G_b(W)`.

If `u <. v`, with `u in W intersect D_b` and `v in D_b \ W`, then the source
arrow is the zero map `K -> 0` while the target arrow is the identity
`K -> K`; the morphism equation forces `lambda_u=0`. Consequently an upward
exit kills the scalar on its entire connected component. Covers of all other
support types impose no additional condition. The surviving basis scalars
are therefore indexed exactly by the closed components. ∎

## Theorem 2 (complete combinatorial criterion for `I^1` purity)

The term `I^1` is impure if and only if there exist `x in T` and a nonempty
up-set `W` of `D(x)` such that, for every `b in P`, every connected component
of `G_b(W)` has an upward exit in `D_b \ W`.

Equivalently, `I^1` is pure if and only if, for every such pair `(x,W)`, some
`b` makes `G_b(W)` have a closed connected component.

Proof. Lemma 6 of the poset-purity machinery gives, for every nonzero
submodule `N` of `I^1`,

```text
grade N >= 2
  iff Hom_A(N,P(m)/P(b))=0 for every b.
```

If `(x,W)` satisfies the displayed exit condition, Theorem 1 makes every one
of these Hom spaces vanish. Since `K[W]` is a nonzero submodule of the
summand `I(x)` of `I^1`, the first term is impure.

Conversely, suppose every pair `(x,W)` has a closed component for some `b`.
Let `0 != N <= I^1`. Choose a coordinate projection from the finite direct
sum `I^1` whose image `K` on `N` is nonzero. Then `K` is some `K[W] <= I(x)`.
By hypothesis and Theorem 1, there is a nonzero map `K -> P(m)/P(b)`. Its
composition with the surjection `N -> K` is nonzero. Lemma 6 now gives
`grade N=1`. Thus every nonzero submodule of `I^1` has grade one, which is
exactly purity of `I^1`. ∎

## Consequences

1. This is a field-independent finite combinatorial algorithm for deciding
   `I^1` purity. Multiplicities of the injective summands do not matter.
2. The earlier principal intervals are the special case
   `W=U(a) intersect D(x)`, which has the unique minimum `a`. Their exit-set
   criterion is therefore a restricted instance of Theorem 2.
3. The nine-element counterexample to principal-certificate completeness uses
   `x=7` and `W={3,4,7}`. Its two minimal vertices allow every component to
   acquire an exit even though no principal interval does.

## Computational consistency check

The component count in Theorem 1 was compared with QPA over `GF(2)` on every
nonzero submodule of every relevant injective for all certificate-free bounded
posets in the exact eight- and nine-element strata:

- size eight: 37 posets, 926 submodules, 7,408 module--cosyzygy pairs;
- size nine: 119 posets, 3,947 submodules, 35,523 pairs.

There were no mismatches. This check is supporting evidence; the theorem is
proved directly over arbitrary fields above. The verifier is
[`verify-i1-component-exit-hom.py`](../../../experiments/pure-injective-lattice-distributivity/verify-i1-component-exit-hom.py).

## Canonical implications

- The open target of a combinatorial characterization of `I^1` purity is
  resolved over every field.
- The correct replacement for the refuted internal Conjecture C is the
  multi-minimal component-exit criterion of Theorem 2.
