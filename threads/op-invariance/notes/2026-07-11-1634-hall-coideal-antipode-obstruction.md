Date: 2026-07-11 16:34 JST
Agent: codex
Type: proof

# Hall coideals and why the obvious antipode does not retain OP rank

## Outcome

Over a finite field there is an exact coalgebraic reformulation of OP.
Quotient-closed additive subcategories are precisely the Krull--Schmidt
coordinate **right coideals** of the Hall incidence coalgebra, and
submodule-closed subcategories are precisely the corresponding left
coideals.  This makes a signed Hall antipode a natural candidate for the
rank-only cancellation which survived the earlier coordinate and flag
obstructions.

The candidate does not directly work.  The split direct-sum product is not
compatible with the exact-sequence coproduct: the hereditary `A3` diagonal
submodule gives an explicit support-level failure, so no scalar twist can
repair it.  Using Hall extension multiplication restores the familiar Hopf
architecture in hereditary settings, but the coordinate coideals are not Hall
subalgebras and the antipode immediately leaves their coordinate spans.  The
same `A3` filtration exhibits the lost indecomposable label.  In particular,
the Hopf grading is dimension-vector/composition length, whereas OP grades by
the number of allowed indecomposable isomorphism classes.

Thus the Hall coalgebra identifies exactly where a signed proof would have to
live, but a bare antipode neither defines a map between the finite OP state
sets nor preserves the variable `q`.  A surviving Hall route would require a
new projection theorem showing that the full signed antipode sum has a
coordinate-rank shadow; asserting that shadow is the missing OP cancellation.

## 1. Exact coideal dictionary

Let `A` be a finite-dimensional algebra over a finite field.  Let `H_A` be the
vector space over `Q` with basis `[M]` indexed by isomorphism classes of finite
right `A`-modules.  Define the exact-sequence incidence coproduct by

```text
Delta[M] = sum_(L <= M) [L] tensor [M/L],              (1.1)
```

where equal isomorphism-class terms are collected with their (finite)
submodule multiplicities.  Coassociativity is the double counting of flags
`L_1 <= L_2 <= M`; the zero module gives the counit.

For `C subset ind A`, put

```text
V_C = span_Q{[M] : every indecomposable summand of M lies in C}.
```

This is the coordinate span of the free commutative Krull--Schmidt monoid on
`C`.  It remembers `C` exactly through its indecomposable basis vectors.

### Proposition 1 (coideal dictionary)

With the tensor order in (1.1),

```text
C quotient-closed  <=> Delta(V_C) subset H_A tensor V_C,
C submodule-closed <=> Delta(V_C) subset V_C tensor H_A.       (1.2)
```

#### Proof

Assume `C` is quotient-closed.  If `M in add C` and `L <= M`, then
`M/L in add C`; hence every second tensor factor of `Delta[M]` belongs to
`V_C`.  Conversely, every quotient `M ->> N` with `M in add C` contributes
the nonzero term `[ker(M->N)] tensor [N]` to (1.1).  The right-coideal
condition forces `[N] in V_C`, so every indecomposable summand of `N` lies in
`C`.  This is closure under quotients of arbitrary finite direct sums, not a
single-module test.  The submodule statement is the same argument using the
first tensor factor.  QED.

Consequently Conjecture OP over finite fields asks for equality, graded by
the number of primitive Krull--Schmidt generators, of the coordinate right
and left coideals (1.2).  Vector-space duality takes this coalgebra to the
opposite algebra and recovers only the already-known `A <-> A^op` duality.

## 2. The direct-sum product fails at the direct-sum trap

The tempting product on basis elements is the split product

```text
[M] dot [N] = [M direct-sum N].                       (2.1)
```

If (1.1) were multiplicative for (2.1), a connected reduction would offer an
antipode which reverses right and left coideals.  It is not multiplicative,
even at the level of support.

Use right modules for hereditary `A3`, `1 -> 2 <- 3`, with

```text
b=S2,  x=M12,  y=M23,  t=M123.
```

There is an exact sequence

```text
0 -> b -> x direct-sum y -> t -> 0,                  (2.2)
```

where the first map is the diagonal inclusion into the two copies of the
common socle.  Therefore `Delta[x direct-sum y]` contains the term

```text
[b] tensor [t].                                       (2.3)
```

Every term in `Delta[x] Delta[y]` under (2.1), however, has the form

```text
[L_x direct-sum L_y] tensor
[(x/L_x) direct-sum (y/L_y)].                         (2.4)
```

The indecomposable quotient `t` cannot occur in (2.4).  Hence (2.3) is absent
from the product.  This is a support mismatch, so automorphism weights,
Euler-form twists, or signs cannot repair it.

This is exactly the OP ledger's direct-sum warning in coalgebraic form:
`x direct-sum y ->> t` is a genuine forcing map which cannot be assembled
from quotient data of `x` and `y` separately.  Equivalently, direct sum is
not a unique-lifting-of-factorizations monoidal structure for the
exact-sequence incidence coalgebra.

## 3. Extension multiplication does not preserve coordinate states

The usual Hall product instead sums middle terms of extensions.  In
hereditary finitary categories its suitably twisted/extended form is
compatible with the Green coproduct and has an antipode.  This does not solve
the present problem: `V_C` need not be closed under Hall multiplication,
because quotient/submodule closure imposes no extension closure.

The smallest example is hereditary `A2`.  The coordinate set containing its
two simples and omitting their nonsplit extension is quotient-closed, but the
Hall product of the two simple basis elements has the omitted extension in
its support.  Thus even where a Hall antipode exists, the OP coordinate
coideals are not Hopf subobjects.

More sharply, return to (2.2) and take the quotient-closed `A3` set

```text
C = {S1,S3,x,y,t},                                    (3.1)
```

which omits `b`.  It is closed by the exact Horn rules
`x->S1`, `y->S3`, `{x,y}->t`, `t->S1,S3`.  The module
`x direct-sum y` belongs to `add C`, but its filtration (2.2) has the omitted
factor `b`.  Every standard antipode expansion by nontrivial exact flags
therefore contains a contribution built from `[b]` and `[t]`.  The antipode
of the coideal span is a left coideal in a genuine Hopf setting, but it is not
the span `V_D` of a subset `D subset ind A` determined by (3.1).

This failure is consistent with the independent campaign killers:

- hereditary `A3` has no permutation identifying the Q and S closed
  families;
- hereditary `D4` has different right/left coordinate-ideal flag counts;
- the full derived/grade dual leaves the coordinate locus already in `A2`.

The Hall antipode is signed and non-coordinate, as desired, but it carries the
wrong grading.  Its natural grading is dimension vector (or composition
length).  OP assigns the monomial `q^|C|` to the **set of permitted
indecomposable types**, independent of the dimensions and multiplicities of
the modules appearing in an antipode flag.  No Hall identity automatically
recovers this exponent.

## 4. Scope and remaining possibility

The coideal dictionary (1.2) is exact and may still be useful: it identifies
OP as a left/right coordinate-coideal enumerator inside one coassociative
object.  It also explains why a signed, rather than incidence-preserving,
mechanism is plausible.

What has been ruled out is the immediate Hopf shortcut:

1. split multiplication loses diagonal subobjects/quotients and is not a
   bialgebra product;
2. Hall extension multiplication does not preserve the coordinate coideals;
3. antipode flags introduce omitted indecomposable types and do not preserve
   `|C|`.

A viable continuation would need an independently defined projection or
localization of the signed Hall antipode which sends its total contribution
back to the Krull--Schmidt coordinate rank.  The `A3` term (2.3) must cancel
only after all flags are summed, and the projection must survive the D4 and
bowtie attachments.  Merely postulating equality of those projected totals
is the original OP identity in new notation.

No OP theorem or counterexample is claimed here.

## Proposed ledger changes

1. Add the finite-field Hall-coideal dictionary (1.2) as `proved/agent`:
   quotient-closed and submodule-closed additive subcategories are exactly
   the Krull--Schmidt coordinate right and left coideals of the exact-sequence
   incidence coalgebra.
2. Record the support-level obstruction to the split-product antipode:
   `0->S2->M12+M23->M123->0` contributes a coproduct term which cannot occur
   in the product of the two individual coproducts.
3. Record the scope of a Hall-antipode route: Hall multiplication does not
   preserve the OP coordinate spans, and antipode flags do not retain the
   number-of-indecomposable-types grading.  Reopening requires an independent
   signed projection theorem, not an unspecified antipode.

## Audit correction: chain support is not the final antipode support

The wording in Section 3 that the `A3` filtration makes the **final**
antipode image non-coordinate is stronger than what was proved.  The exact
conclusion is only at the expansion/termwise level: a standard antipode
expansion has flag terms involving the omitted `b`, and `V_C` is not a Hall
subalgebra.  Different flag terms can cancel after taking the signed total.
No coefficient calculation above rules out the possibility that the final
antipode happens to carry `V_C` to some coordinate left coideal by a nonlinear
mechanism.

Accordingly, read the route verdict as follows.

1. The coideal dictionary and the split-product support obstruction are
   proved.
2. A restriction-of-antipode-to-a-coordinate-Hopf-subobject proof is blocked,
   because the coordinate spans are not Hall subalgebras.
3. The genuinely aggregate question remains open: compute the final Hall
   antipode on these coordinate coideals, or construct a signed projection,
   and test whether its coordinate-rank shadow is preserved.  Such a theorem
   would be new information rather than a consequence established here.

This correction supersedes the stronger sentences in Section 3 and item 3 of
the proposed ledger changes; do not record final non-coordinate antipode
support without that additional calculation.
