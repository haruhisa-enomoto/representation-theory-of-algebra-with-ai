# Two-arm smoothings are covers in the fixed-charge factor order

Date: 2026-08-29T19:33:05+09:00
Agent: Codex (GPT-5.6)

## Scope

Continue with the factor orders of Claim 31.  This note proves the adjacency
part of the proposed charge argument.  It applies over an arbitrary Artin
algebra and uses no covering theory.

Write an almost-split sequence with two indecomposable middle summands as

```text
0 -> A --(f_1,f_2)--> B_1 direct_sum B_2 --(g_1,g_2)--> C -> 0.    (1)
```

The sign convention is `g_1 f_1+g_2 f_2=0`.  The square

```text
A   --f_1-->  B_1
| f_2           | g_1
v               v
B_2 --(-g_2)->  C
```

is both a pullback and a pushout.

## 1. Opposite epi occurrences are adjacent

Suppose that the opposite components `f_2:A->B_2` and `g_1:B_1->C`
are epimorphisms.  The bicartesian square identifies their kernels.  After
choosing this identification, write their exact sequences as

```text
E_0: 0 -> K --i_0--> A   --f_2--> B_2 -> 0,
E_1: 0 -> K --i_1--> B_1 --g_1--> C   -> 0,
```

with `i_1=f_1 i_0`.  Claim 31 orders such kernel inclusions by
factorization.  I claim that `E_0` and `E_1` are consecutive in this order.

Assume that another exact sequence with irreducible epi lies between them:

```text
E: 0 -> K --j--> M --q--> N -> 0,                       (2)
```

where `M,N` are indecomposable.  There are maps `a:A->M` and `b:M->B_1`
such that

```text
j=a i_0,                     i_1=b j.                   (3)
```

Since `i_1=f_1 i_0`, the difference `f_1-ba` kills `i_0(K)`.  Hence it
factors through the cokernel `f_2`:

```text
f_1-ba=w f_2                                             (4)
```

for some `w:B_2->B_1`.  The maps `a` and `b` induce maps on the cokernels,

```text
B_2 --a_bar--> N --b_bar--> C.
```

Applying `g_1` to `(4)` and using the mesh relation gives

```text
b_bar a_bar=-(g_2+g_1 w).                               (5)
```

The map `g_2+g_1 w:B_2->C` is irreducible.  Indeed, precomposing the
minimal right almost-split map `(g_1,g_2)` by the triangular automorphism of
`B_1 direct_sum B_2` with off-diagonal entry `w` replaces its second
component by `g_2+g_1 w`; every component from an indecomposable summand of
a minimal right almost-split map is irreducible.

Equation `(5)` factors this irreducible map through the indecomposable `N`.
Thus `a_bar` is a section or `b_bar` is a retraction.  In the first case
`a_bar` is an isomorphism because `B_2` and `N` are indecomposable; in the
second case `b_bar` is an isomorphism because `N` and `C` are
indecomposable.  The corresponding morphism of short exact sequences has
the identity on `K`, so the short five lemma makes `a` or `b` an
isomorphism.  Therefore `(2)` is equivalent to `E_0` or `E_1`, proving the
claim.

Duality proves the same statement for opposite monomorphisms with a fixed
cokernel: their quotient maps are consecutive in the dual factor order.

## 2. The one-arm occurrence is an order extremum

There is a second immediate order fact.  If the almost-split sequence
starting at an indecomposable noninjective `K` has one middle summand, its
first map `K->B` is left almost split.  Every other nonsplit kernel inclusion
`K->M` therefore factors through `K->B`.  The canonical one-arm epi
occurrence is an extremum of the kernel-inclusion order.

Dually, if the almost-split sequence ending at `C` has one middle summand,
its map `B->C` is right almost split.  Every other cokernel quotient to `C`
factors through it, so the canonical one-arm mono occurrence is an extremum
of the quotient order.

## 3. Why unrestricted three-arm extremality is false

The preceding proof does not make every three-arm incidence extremal.  A
small exact diagnostic separates the boundary exception.  Over `GF(2)`, let
`Lambda` have a loop `a` at vertex `1`, arrows `b:1->2` and `c:2->3`, and
relations

```text
a^3=0,                    a^2 b=0,                    a b c=0.       (6)
```

AR knitting exhausts at 24 indecomposables.  This algebra is already
terminal: all projective-injectives are simple.  Its counts are

```text
E_1=10,                    E_3=4,                     ell=3.
```

The exact factor orders contain seven nonextremal three-arm incidences, all
on boundary labels.  Two boundary labels each occur at four three-arm
incidences.  By contrast, every nonboundary label in this example has at
most two incidences, all extremal; the four three-arm meshes have respectively
`3,3,4,4` distinct nonboundary labels.  The standalone verifier is

[`verify_charge_factor_order_boundary_exception.py`](../../../experiments/magnitude-module-categories/verify_charge_factor_order_boundary_exception.py),

with its manifest and output in
[`charge-factor-order-boundary-exception.md`](../../../results/magnitude-module-categories/charge-factor-order-boundary-exception.md).

Thus an argument at the arbitrary-Artin level of Claims 31--32 must remove
the `ell` boundary labels before using extremality.  The example refutes the
unrestricted arbitrary-Artin capacity-two assertion.  Since `GF(2)` is not
algebraically closed, it does not by itself refute a statement restricted to
the campaign's field hypothesis; no field-specific mechanism is presently
known that would make the unrestricted assertion useful there.

## 4. Refined remaining order theorem

The surviving sufficient theorem is now precise.

1. Normalize every epi kernel `K` by the one-arm label `tau^(-1)K` and every
   mono cokernel `C` by the one-arm label `C`, including a proof that the
   simple exceptional charges are assigned to boundary labels.
2. Prove that the labels met by injective/projective ends form exactly `ell`
   boundary labels.
3. Prove that every remaining label occurs at no more than two three-arm
   incidences.  Section 1 supplies the required consecutiveness at every
   two-arm smoothing; what remains is to show that any nonextremal
   three-arm incidence forces the label to reach the AR boundary.
4. Prove that every three-arm mesh has at least three distinct nonboundary
   labels.

Items 2--4 give

```text
3E_3 <= 2(E_1-ell),                                      (7)
```

and hence the required `E_1>=ell+E_3`.  They remain open.  The terminal
inequality would still leave the separate task of lifting equality through
the rejected four-middle meshes.

## Canonical implications

- Record the factor-order cover theorem and the canonical one-arm extrema as
  Claim 32.
- Replace unrestricted three-arm extremality by the nonboundary statement in
  Section 4.
- Keep `(7)` open.
