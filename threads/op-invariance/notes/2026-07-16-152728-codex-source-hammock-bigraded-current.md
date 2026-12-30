Date: 2026-07-16T15:27:28+09:00
Agent: codex
Type: theory
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: hammocks, one-point-extension, mesh-ladders, graded-cancellation

# Source-hammock totalization has a positive one-dimensional grade current on the mandatory controls

## Outcome

Fix the full composition-hammock deletion of claim 95,

```text
ind A = O disjoint_union R,
O=ind(A/Ae_iA),
R={X:[X:S_i]>0},
```

and refine the closure enumerators by

```text
F_Q(x,z)=sum_(E quotient-closed) x^|E intersect O| z^|E intersect R|,
F_S(x,z)=sum_(E submodule-closed) x^|E intersect O| z^|E intersect R|.
                                                               (0.1)
```

There is an exact, number-free target for the packetwise totalization forced
by the hereditary `D4` tensor obstruction.  Namely, ask for a polynomial

```text
C_A,S(x,z) in N[x,z]
```

such that

```text
F_Q(x,z)-F_S(x,z)=(z-x)C_A,S(x,z).                     (0.2)
```

This is stronger than OP, not a proof of it: setting `z=x` gives OP.  Its
advantage is that it states precisely what the complete Iyama
characteristics have to do after totalization.  A monomial of `C` carries
one unit of selected-coordinate weight from the old grading to the hammock
grading.  The associated current is unique, and its nonnegativity is exactly
a stochastic tail condition on the two closure families.  This gives a
checkable filtration for the proposed characteristic comparison rather than
another pointwise tensor matching.

The exact current exists with nonnegative coefficients on:

1. the mandatory inward hereditary `A3` source-deletion control;
2. the hereditary `D4` one-point extension which refutes tensorwise
   transport in claim 99;
3. one equioriented hereditary `A4` source-deletion regression control.

This is deliberately not an indecomposable-number census.  The `A3/D4`
controls test the two exact mechanisms already forced by the campaign, and
`A4` is one regression beyond them.

On `D4`, positivity does **not** come from a literal bijection which replaces
one old selected object by one hammock selected object.  The corresponding
bipartite graph on the `192+192` closure states has `98` isolated Q states,
`110` isolated S states, and maximum matching only `66`.  Thus (0.2) really
does require an aggregate characteristic or complex current, in agreement
with the length-two end-wall obstruction of claim 99.

The permanent certificate is

```text
experiments/op-invariance/source_hammock_bigraded_current.py
data/op-invariance/source_hammock_bigraded_current.json
results/op-invariance/source_hammock_bigraded_current.md.
```

## 1. The bigraded Stokes lemma

Write

```text
q_(a,b)=#{Q-closed E: |E intersect O|=a, |E intersect R|=b},
s_(a,b)=#{S-closed E: |E intersect O|=a, |E intersect R|=b}.
```

For fixed total size `n`, put

```text
d_(n,b)=q_(n-b,b)-s_(n-b,b).                           (1.1)
```

### Proposition 1.1 (unique grade current)

The following are equivalent.

1. There is a polynomial `C in N[x,z]` satisfying (0.2).
2. For every `n`, the total Q and S counts in degree `n` agree, and for every
   `h>=1`,

   ```text
   #{Q-closed E: |E|=n, |E intersect R|>=h}
   >=
   #{S-closed E: |E|=n, |E intersect R|>=h}.           (1.2)
   ```

When these conditions hold, `C` is unique.  Its coefficient at
`x^(n-h)z^(h-1)` is exactly the difference of the two tails in (1.2).

### Proof

Write the part of `C` in total degree `n-1` as

```text
C_(n-1)=sum_(b=0)^(n-1) c_(n-1,b)x^(n-1-b)z^b,
```

and set `c_(n-1,-1)=c_(n-1,n)=0`.  Comparing the coefficient of
`x^(n-b)z^b` in (0.2) gives

```text
d_(n,b)=c_(n-1,b-1)-c_(n-1,b).                        (1.3)
```

Summing (1.3) over `b=h,...,n` telescopes to

```text
sum_(b=h)^n d_(n,b)=c_(n-1,h-1).                      (1.4)
```

The left side is precisely the tail difference in (1.2).  Thus a
nonnegative `C` implies (1.2), while the sum with `h=0` is zero and gives
degreewise OP.  Conversely, degreewise equality and (1.2) define all
coefficients of `C` by (1.4), and reversing the telescoping proves (1.3) and
hence (0.2).  Formula (1.4) also proves uniqueness.  QED

There is a literal Stokes interpretation.  In total degree `n`, take the
directed path with vertices `b=0,...,n`, where `b` records the number of
selected hammock objects.  Put `c_(n-1,b)` units on the edge

```text
b -> b+1.
```

The endpoint-minus-source polynomial of this edge is

```text
x^(n-b-1)z^(b+1)-x^(n-b)z^b
=(z-x)x^(n-b-1)z^b.
```

Thus (0.2) says exactly that `F_Q-F_S` is the boundary of the unique
nonnegative integral current on these grade paths.  This current lives in
selected-coordinate grading, not on the arrows of the AR quiver.  Therefore
the hereditary `A4` no-go for unweighted AR-edge tangent currents does not
apply to it.

## 2. Structural boundary consequences

The no-hammock states on both sides are exactly the closure states of the old
algebra `B=A/Ae_iA`.  Hence, if OP is already known for `B`, then

```text
[z^0](F_Q-F_S)=0.                                      (2.1)
```

If a current (0.2) exists, (2.1) forces

```text
[z^0]C=0,
```

so `C` is divisible by `z`.  Equivalently, the first tail in (1.2), counting
all non-old states, is an equality.  The nontrivial positive current starts
only between the strata with one and two hammock objects.  This explains the
factor `z` in all three controls without fitting it from their coefficients.

Accordingly, an inductive proof through simple vertices can be stated as the
following filtered characteristic target.

> Totalize the complete Q arrow-image characteristics and the complete S
> arrow-image characteristics in a filtration by the number of selected
> hammock coordinates.  Construct a filtered comparison whose grade
> boundary is nonnegative, with zero current across the old/non-old edge.

The zero edge is the old-algebra OP input.  The higher current allows the
extra wall terms in a Q characteristic to reappear one hammock filtration
step later on the S side.  This is exactly the kind of packetwise
cancellation which tensorwise duality could not supply.

## 3. Exact hereditary controls

All families below are reconstructed from their exact Hom matrices using the
proved Hom--Schur criterion of claim 93.

### 3.1 Inward `A3`

For `0->1<-2`, delete source `0`.  The old indecomposables are
`S_1,S_2,P_2`, and the hammock is `S_0,P_0,M_(012)`.  There are `24` Q states
and `24` S states; the old algebra has `6` on each side.  The exact difference
is

```text
F_Q-F_S
=z(z-x)(x+1)(xz+x+1).                                  (3.1)
```

Thus

```text
C=z(x+1)(xz+x+1) in N[x,z].                            (3.2)
```

This is the control where a hammock trace and unary shadows did not determine
closure; the current nevertheless survives after aggregating all old bases.

### 3.2 Inward `D4`

Use the one-point extension of claim 99.  In the stored exact labels,

```text
O={2,3,4,6,7,9},
R={0,1,5,8,10,11}.
```

There are `192` states on each side, and `24` old states on each side.  One
has

```text
F_Q-F_S=z(z-x)(x+1)P_(D4)(x,z),                        (3.3)
```

where

```text
P_(D4)=
 x^4z^4+2x^4z^3+x^4z^2+x^4z+x^4
 +x^3z^4+3x^3z^3+5x^3z^2+5x^3z+2x^3
 +x^2z^3+3x^2z^2+5x^2z+3x^2
 +2xz+3x+1.                                            (3.4)
```

Every coefficient is positive.  The diagonal polynomial is

```text
(x+1)^4(x^2+1)^2(x^2-x+1)(x^2+x+1).                  (3.5)
```

This is the decisive mechanism check: the individual Q tensor
`rad_B(-,I_1)` has no opposite S arrow-image tensor and needs both injective
end-wall terms, but the complete closure packet has a positive grade current.

### 3.3 Equioriented `A4`

For `0->1->2->3`, delete source `0`.  The old objects are the six interval
modules `[i,j]` with `i>0`, and the four hammock objects are `[0,j]`.  There
are `120` states on each side and `24` old states on each side.  The exact
difference is

```text
F_Q-F_S=z(z-x)P_(A4)(x,z),                             (3.6)
```

where

```text
P_(A4)=
 3x^5z^2+5x^5z+3x^5
 +5x^4z^2+9x^4z+6x^4
 +6x^3z^2+10x^3z+7x^3
 +5x^2z^2+8x^2z+6x^2
 +3xz^2+4xz+3x+z^2+z+1.                              (3.7)
```

Again every coefficient is positive.  This one regression shows that the
current is not tied to the inward-fork orientation or to the `D4` symmetry.

## 4. Literal coordinate exchange is refuted

A tempting reading of `(z-x)C` is that there is a bijection between Q and S
closure states of each total size such that each nonfixed pair differs by
replacing one selected old object on the S side by one selected hammock
object on the Q side.  The hereditary `D4` packet refutes this.

Form the bipartite graph whose shores are the `192` Q and `192` S closure
states, joining states when either

1. they are identical; or
2. their symmetric difference consists of one old S coordinate and one
   hammock Q coordinate.

Exact augmenting-path matching gives

```text
edges                         193,
common states                  35,
isolated Q / isolated S     98 / 110,
maximum matching               66.                    (4.1)
```

In particular, no literal one-swap matching exists.  Polynomial positivity
is only the projection of a possible complex-level current to the grade
line.  This sharpens the claim-99 pivot: selected-coordinate provenance must
be carried on characteristic terms, but it cannot mean that the endpoint
closure sets themselves differ in one coordinate.

## 5. Relation to the earlier characteristic-flow no-go results

The current here is not the complete-unweighted singleton-hammock tangent
current refuted on hereditary `A4`.  That proposal assigned a zero-chain to
vertices of the ambient AR quiver and asked it to be the boundary of a
nonnegative AR-arrow current.  Its exact obstructions were nonzero component
augmentation and successor-closed cuts.

Here the vertices are the possible hammock-count grades inside one fixed total
selected rank.  Their graph is a path, so the cut inequalities are precisely
the tail inequalities (1.2).  The complete Iyama characteristic is supposed
to produce the projected path current only after its interior mesh and
end-wall terms have been totalized.  No claim is made that those terms are
individually AR-edge boundaries, module-`K_0` charges, or opposite arrow-image
functors; all three stronger assertions are already refuted.

## 6. Status and next exact gate

- `proved/agent`: Proposition 1.1, including uniqueness and the grade-path
  Stokes interpretation.
- `verified-computationally`: (3.1)--(3.7), exact positivity of every current
  coefficient, and all stated tail inequalities on inward `A3`, inward `D4`,
  and equioriented `A4`.
- `verified-computationally`: the `D4` one-swap graph and maximum matching
  (4.1).
- `refuted`: literal realization of the `D4` grade current by identical or
  one-old-for-one-hammock exchanges of closure states.
- `open`: universal source-hammock current positivity, its construction from
  totalized Iyama characteristics, and OP.

The next proof task is no longer to search for an S tensor paired with the
`D4` functor `D rad_B(-,I_1)`.  Attach a hammock-filtration degree to every
term of its length-two Iyama characteristic and to the characteristics of all
other packet targets.  The required theorem is that the totalized boundary
has zero component at the old/non-old edge and a nonnegative component at
every higher filtration edge.  Proposition 1.1 then turns that chain-level
statement directly into graded OP, with no induction on `|ind A|`.

## Proposed ledger changes

1. Add the unique source-hammock grade-current/Stokes criterion as the precise
   filtered form of packetwise characteristic totalization.
2. Record its exact nonnegative verification on the mandatory inward `A3`,
   tensor-obstruction `D4`, and one equioriented `A4` regression control.
3. Record the `D4` maximum-matching refutation of literal one-coordinate
   exchange; retain only characteristic-level filtered cancellation.
4. Keep universal current positivity and OP open.
