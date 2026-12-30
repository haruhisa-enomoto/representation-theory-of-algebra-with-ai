Date: 2026-07-29T22:18:05+09:00
Agent: Codex
Type: correction
Campaign: universal-op-resolution
Strand: E-orthogonality

# The two-brick gate is coevaluation, not trace

## Outcome

The two-brick Theorem B in
`2026-07-17-020103-claude-eorth-stratum-theorems-and-lstar-reduction.md`
uses the wrong canonical map when

```text
c = dim_k Hom_A(X,Y) > 1.
```

The restricted-representable gate is controlled by the coevaluation

```text
gamma : X -> Y^c,
```

not by the trace evaluation `X^c -> Y`.  Consequently the asserted
equivalence

```text
(A1) for {X,Y}  <=>  t_X(Y)=Y
```

is correct for `c=1`, but false in general.  The corrected exact statement
is

```text
(A1) for {X,Y}  <=>  gamma:X->Y^c is epic.             (1)
```

The old trace-based open lemma `(L*)` must therefore be replaced, for
`c>1`, by the coevaluation-dominance lemma

```text
[X,M] >= c[Y,M] for every M  =>  gamma:X->Y^c is epic. (2)
```

Statement (2) remains open for representation-finite algebras.  It is an
exact two-object form of the non-directed E-orthogonality gate, rather than
a proof of OP.

## 1. Exact calculation

Let `A` be a finite-dimensional algebra over a field `k`, and let `X,Y` be
bricks such that

```text
Hom_A(Y,X)=0,             c=dim_k Hom_A(X,Y)>=1.
```

Choose a basis `f_1,...,f_c` of `Hom_A(X,Y)` and define

```text
gamma=(f_1,...,f_c):X->Y^c.                            (3)
```

Changing the basis postcomposes (3) with an automorphism of `Y^c`, so
epicness is basis-independent.  Put `C=coker gamma`.

For every module `M`, the arrow map in the restricted representable

```text
F_M=Hom_A(-,M)|_(add(X direct-sum Y))
```

is the aggregate composition map

```text
Theta_M:
Hom_A(Y,M) tensor_k Hom_A(X,Y) -> Hom_A(X,M),
(phi,f) |-> phi f.                                    (4)
```

After using the selected basis to identify
`Hom_A(Y^c,M)` with `Hom_A(Y,M)^c`, map (4) is exactly
`Hom_A(gamma,M)`.  The right-exact sequence

```text
X --gamma--> Y^c -> C -> 0
```

therefore gives

```text
ker Theta_M = Hom_A(C,M).                              (5)
```

The endomorphism algebra of `X direct-sum Y` is the `c`-arrow triangular
algebra.  Its projective representations are precisely those for which
(4) is injective: an injective (4) splits the representation into copies
of `F_Y`, together with a complement consisting of copies of the simple
projective `F_X`.  Hence

```text
F_M is projective for every M
<=> Theta_M is injective for every M
<=> Hom_A(C,M)=0 for every M
<=> C=0.                                               (6)
```

The last converse may be tested at `M=C`.  As in the old note, `F_M` is
projective exactly when the kernel of the minimal right
`add(X direct-sum Y)`-approximation of `M` is right-orthogonal to
`add(X direct-sum Y)`.  This proves (1).

The Hom matrix is

```text
H_E = [[1,c],[0,1]],
```

so its effective first coordinate is

```text
u_X(M)=[X,M]-c[Y,M].                                   (7)
```

Thus G1 is exactly the hypothesis in (2).  Epicness of gamma implies (7)
by applying `Hom_A(-,M)`.  The open direction says that, in finite
representation type, the pointwise dimension inequalities force the
specific natural transformation (4) to be injective.

## 2. A Dynkin D4 witness against the trace formulation

The distinction is real even in finite representation type.  Use the usual
representation convention for the Dynkin quiver

```text
1 -> 0 <- 2,       3 -> 0
```

and put `A=kQ`.  Let `Y` have a one-dimensional space at every vertex and
identity arrow maps.  Let `X` have space `k^2` at vertex `0`, space `k` at
each leaf, and arrow images

```text
v_1=e_1,       v_2=e_2,       v_3=e_1+e_2.
```

(Passing to the opposite quiver translates this verbatim to the thread's
right-module convention.)  Both modules are bricks: an endomorphism of `X`
must preserve the three displayed lines in `k^2`, hence is scalar.  Direct
calculation gives

```text
Hom_A(Y,X)=0,              Hom_A(X,Y)=(k^2)^*,
```

so `c=2`.

Every functional `ell:k^2->k` defines a morphism `X->Y`, with leaf
components `ell(v_i)`.  For a basis `ell_1,ell_2` of `(k^2)^*`, the trace
evaluation

```text
X^2 -> Y
```

is surjective at the central vertex and at every leaf, because each
`v_i` is nonzero.  Therefore

```text
t_X(Y)=Y.                                              (8)
```

By contrast, the coevaluation `gamma:X->Y^2` has at every leaf a map
`k->k^2` of rank one.  It is not epic.  In fact it is an isomorphism at
the central vertex, and

```text
coker gamma ~= S_1 direct-sum S_2 direct-sum S_3.      (9)
```

Equations (5)--(6) show that (A1) fails despite (8).  This is a
mathematical counterexample to the old equivalence, not a harness or
computation error.

It does not refute the corrected gate: for the module `C` in (9),

```text
[X,C]=3 < 6=2[Y,C],
```

so G1 fails visibly.

## 3. What survives and what changes

The Hom-orthogonal theorem, indecomposable-kernel reduction, Auslander-corner
reformulation, and minimality obstruction in the old note do not use the
mistaken identification and survive.  Its two-brick theorem and `(L*)`
survive as written when `c=1`; this includes its Nakayama application,
where the note separately proves `c=1`.

The later representation-directed E-orthogonality theorem
`2026-07-17-095145-codex-eorthogonality-for-representation-directed-algebras.md`
also survives.  Its proof uses the aggregate composition map (4) and an
independent oriented-cycle contradiction; it does not rely on trace
evaluation.

The standard Hom-order-equals-degeneration theorem does not immediately
prove (2): that theorem compares modules with the same `K_0` class, while
G1 supplies only the one-sided inequalities (7).  The exact local source
and the equal-class hypothesis are recorded at
`references/derived/text/zwara-degenerations-representation-finite.txt`,
lines 50--70 and 109--119.  Any degeneration proof of (2) needs an
additional construction that equalizes classes without destroying the Hom
inequalities.

## Canonical implications

- Replace the trace-based description of the live two-brick Gate-A residue
  by the coevaluation-dominance lemma (2).
- Do not use Theorem B or `(L*)` from the 2026-07-17 note for `c>1`; cite
  this correction instead.
- Claim 11 (perpendicular corepresentability) and the established
  representation-directed theorem are unaffected.

