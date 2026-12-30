Date: 2026-07-16T10:32:20+09:00
Agent: codex
Type: computation
Campaign: representation-directed-op-algebraically-closed
Strand: hammocks
Related strands: common-core-operators, acyclic-branch-interaction

# Scheuer transport has full capacity before channel multiplication

## Outcome

The owner-directed pivot away from `n=16,n=17,...` has produced a first
number-free AR discriminator with a positive answer.

The earlier common-core channel first multiplied

```text
U J_A J_x,                         J_y J_B V
```

and only then tried to use Scheuer's hammock boundary map.  That direct
boundary construction is deficient by claim 75.  Instead retain the
three-factor tensor domains

```text
U(s,p) tensor J_A(p,q) tensor J_x(q,m),                (Q-bar)
J_y(n,r) tensor J_B(r,u) tensor V(u,t).                (S-bar)
```

Permit a cross block from Q middle `m` to S middle `n` exactly when
Scheuer's canonical hammock boundary map contains `m -> n`.  On deterministic
state-column bases, generic cross coefficients give total filtered ranks

| control | relative dimension | lifted linear | lifted plus all-fork |
|---|---:|---:|---:|
| crossing `7961` | 19 | 18 | 19 |
| hereditary D5 `519186` | 41 | 41 | 41 |
| commutative square `1934` | 13 | 12 | 13 |

Every full block has a displayed nonzero determinant and a checked two-sided
inverse over `F_1000003`.  Thus the Scheuer-supported unreduced bar plus the
already canonical relative exterior fork term is the first tested hammock
lift with full filtered capacity on all three directed controls.

This is not an OP proof.  The cross coefficients and pivot-column bases are
interpolation data.  The result identifies the correct location of the
missing information and leaves the exact naturality problem: replace those
coefficients by the adjunction unit/counit connecting maps.

## 1. Exact literature datum: an adjunction extension whose pullback is AR

For a convex idempotent `e`, Scheuer uses restriction

```text
R_e(X)=Xe
```

with left and right adjoints

```text
F_e=- tensor_(eAe) eA,             G_e=Hom_(eAe)(Ae,-).
```

The natural maps `F_e R_e X -> X -> G_e R_e X` are respectively surjective
and injective.  At a source-side one-point extension and for
`X in S(A,a)`, the restriction `tau X` lies over the deleted vertex algebra,
and the adjunction inclusion has canonical cokernel `I(a)`:

```text
0 -> tau X -> G_e(tau X) -> I(a) -> 0.                 (1.1)
```

Scheuer's proof displays the pullback square

```text
0 -> tau X -> E_X       -> X    -> 0
       ||       |q          |p_X
0 -> tau X -> G_e(tau X)-> I(a) -> 0,                 (1.2)
```

where the upper row is the almost-split sequence and `p_X` is the unique
nonzero component map up to scalar.  Consequently the AR extension class is
the pullback of the canonical adjunction extension `(1.1)` along `p_X`.

This was checked visually on permanent rendered page

```text
references/derived/pages/
  the-canonical-decomposition-of-the-poset-of-a-hammock_p8.png
```

and against the permanent extracted source

```text
references/derived/text/
  scheuer-canonical-decomposition-hammock-layout-check.txt
```

at the Theorem 5.1 proof, lines 347--429.  The scan was not extracted to a
temporary directory.  The load-bearing rendered page was added permanently
under `references/derived/pages/`, as required by the literature workflow.

Applying `Hom(Z,-)` to `(1.1)` produces the connecting map

```text
Hom_A(Z,I(a)) -> Ext^1_A(Z,tau X),                     (1.3)
```

whose value on `p_X` is the almost-split class.  The dual coextension gives
the corresponding pushout connecting map.  These maps, not the boundary
object permutation and not their ranks, are therefore the precise remaining
source of a natural bar pairing.

## 2. Component-Hom ranks are provably too coarse

Let

```text
h_a(X,Y)=dim im[Hom_A(X,Y) -> Hom_k(X_a,Y_a)]
```

be the numerical shadow of Scheuer's vector-space category at ordinary
vertex `a`.  Before constructing the bar lift, the strongest crossed
bilinear numerical contraction tested was

```text
sum_(m,a,b) z_(m,a,b)
  sum_(x,s,y,t) p_A(x,s,m) q_B(y,m,t) h_a(x,t)h_b(s,y),       (2.1)
```

with an independent coefficient for every middle and pair `(a,b)`.  For
each coefficient, the permanent verifier forms its exact matrix.  The column
space of every linear combination lies in the sum of the basis-matrix column
spaces, and its row space lies in the analogous row sum.  Exact rational
row reduction therefore gives a rigorous rank upper bound for the whole
family, not a failed random specialization.

After adjoining the all-fork matrix, the total upper bounds are

```text
crossing:             16 < 19,
hereditary D5:        40 < 41,
commutative square:   12 < 13.                         (2.2)
```

Thus collapsing the adjunction vector-space categories to component-Hom
dimensions cannot supply the linear companion in this natural crossed
family.  Actual maps or connecting morphisms must be retained.

## 3. The unreduced bar feature

For a common core `K`, a Q state `A`, and fixed `(x,m)`, define the labelled
tensor domain

```text
B^Q_(x,m)(A)
 = direct sum_(s,p,q)
     U(s,p) tensor J_A(p,q) tensor J_x(q,m).            (3.1)
```

Since `J_A subset J_K`, there is a coordinatewise inclusion

```text
B^Q_(x,m)(A) -> B^Q_(x,m)(K).                          (3.2)
```

Dually put

```text
B^S_(y,n)(B)
 = direct sum_(t,r,u)
     J_y(n,r) tensor J_B(r,u) tensor V(u,t),            (3.3)
```

again with inclusion into the common-top domain.  Equations `(3.1)--(3.3)`
are canonical tensor objects.  The computation decategorifies them to their
top-centred labelled dimension columns only in order to test whether enough
information survives.

For each middle, take the exact state-column space of these features.  If
`gamma_a(m)=n` for some ordinary vertex `a`, allow arbitrary linear maps
between the Q column space at `m` and the S column space at `n`.  The script
uses deterministic pivot columns and deterministic modular coefficients;
full determinant is therefore an existence certificate for a cross map with
the prescribed Scheuer support.

The position of the repaired data is visible already on crossing.  At kept
rank seven, the Q bar feature has full state rank three at middle `m=0`, while
the S bar feature has full rank three at middle `n=3`.  Scheuer's exact
boundary reconstruction contains the pair `0 -> 3`.  A same-middle tensor
cannot use this information, but the lifted hammock transport can and gives
rank `3/3`.  At kept rank five, the lifted linear map still has the familiar
corank one; the relative exterior all-fork term raises it to `6/6`.

On the commutative square, the same pattern occurs at kept rank six:
lifted linear rank `2/3`, lifted plus fork rank `3/3`.  On hereditary D5 the
lifted linear bar is already full in every grade.

## 4. Exact status boundary and next construction

What is now canonical:

1. the unmultiplied bar tensor objects `(3.1)` and `(3.3)` and their
   common-top inclusions;
2. Scheuer's allowed middle transport and its one-point
   extension/coextension decomposition;
3. the relative exterior cross-effect complexes and coefficient-one fork
   normalization from claim 74; and
4. the exact fact that these supports have enough filtered capacity on the
   three hard directed controls.

What remains interpolated is the map between the column spaces.  Scheuer's
pullback square identifies the correct replacement.  For every source
insertion vertex `a`, use the connecting maps `(1.3)` and their duals on each
bar factor, assemble them with the bar multiplication differential, and then
take relative exterior cross-effects.  The first exact test is:

```text
Does the unit/counit connecting-map operator reproduce ranks
19/19, 41/41, and 13/13 without fitted coefficients?          (4.1)
```

If yes, the next proof obligation is compatibility with insertion of a new
source and with the tensor recursion of `Cr_r`.  If no, the generic capacity
result shows that the failure is normalization/naturality rather than lack of
bar information.

## Reproduction

- Script:
  `experiments/op-invariance/scheuer_unreduced_bar_channel.py`
- Command:
  `bash tools/uv-run python experiments/op-invariance/scheuer_unreduced_bar_channel.py`
- Certificate:
  `data/op-invariance/scheuer_unreduced_bar_channel.json`
- Summary:
  `results/op-invariance/scheuer_unreduced_bar_channel.md`
- Recorded run: `2026-07-16T10:32:01+09:00`

## Proposed ledger changes

1. Retire size-layer search O11 by the owner's pivot, retaining claim 87 only
   as a boundary theorem and control battery.
2. Add a new finite-control mechanism claim: the crossed component-Hom-rank
   family `(2.1)` has the exact deficient upper totals `(2.2)`, while Scheuer
   middle transport on unmultiplied bar domains has ranks `18/19`, `41/41`,
   and `12/13`, repaired by the canonical all-fork term to `19/19`, `41/41`,
   and `13/13`.
3. Replace O12's next discriminator by the actual adjunction connecting-map
   operator from `(1.3)`, acting on the unreduced bars before multiplication.
4. Keep the result at `verified-computationally` for the stated controls and
   do not infer OP, a natural partial inverse, or a general source-insertion
   theorem.
