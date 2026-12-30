# Defect-excess rank and three-mesh switch acyclicity

Date: 2026-08-31T12:17:37+09:00

Agent: Codex (GPT-5.6)

## Scope and status

This note extracts a scalar rank from Claim 77's two-branch defect identity.
The rank is constant along every ordinary two-middle fixed-charge smoothing
and strictly decreases when the farther term of a nonlocal three-middle
cover switches to either complementary escape.  The same scalar works in
both colour directions because Auslander's defect formula identifies the
composition lengths of the covariant and contravariant defects of a short
exact sequence.

The result is `proved/agent` and cover-free.  It rules out every directed
closed alternating occurrence walk made from Claims 73--75's ordinary
smoothings and farther-to-escape switches.  It does not by itself prove
Claim 71's boundary-leaf inequality: the minimal-deficiency extraction and
the injection of all demands into distinct terminal leaves still have to be
made precise.

## 1. One intrinsic defect length

For a nonsplit short exact sequence

```text
epsilon: 0 -> K --l-> B --h-> C -> 0,
```

write

```text
epsilon^* = Coker Hom(-,h),
epsilon_* = Coker Hom(l,-).
```

Both are finite-length functors because the algebra is representation
finite.  Auslander's defect formula gives

```text
D epsilon^*(Z) isomorphic to epsilon_*(tau Z)          (1)
```

for every nonprojective indecomposable `Z`; the first defect vanishes on
projectives and the second on injectives.  Auslander--Reiten translation is
an equivalence from the projectively stable category to the injectively
stable category.  Consequently `(1)`, pointwise duality, and precomposition
with `tau` form an exact duality between the finite-length subcategories
containing the two defects.  In particular they have the same composition
length.  Define

```text
D(epsilon)=length(epsilon^*)=length(epsilon_*).         (2)
```

For an irreducible monomorphism `f:M->N`, its occurrence sequence is

```text
0 -> M --f-> N --q-> C -> 0,
```

so its contravariant defect is `Coker Hom(-,q)`.  For an irreducible
epimorphism `g:M->N`, its occurrence sequence is

```text
0 -> K --kappa-> M --g-> N -> 0,
```

so its contravariant defect is `Coker Hom(-,g)`.  Formula `(2)` permits us
to use the contravariant realization at a monic-to-epic switch and the
covariant realization at the dual epic-to-monic switch without changing the
numeric rank.

Source locator for `(1)`: the statement
`D delta^*(C) isomorphic to delta_*(tau C)` is recalled at
`references/items/arxiv/2406.19952v2/source/main.tex`, TeX lines 982--985,
citing Henning Krause, *A short proof for Auslander's defect formula*.

## 2. Defect excess is nonnegative

Let `v` be a fixed-cokernel monic occurrence or a fixed-kernel epic
occurrence.  Orient its finite total factor order from the unique near
extremum: on the monic side this is the endpoint having the largest image
subfunctor, and on the epic side use the dual factorization subfunctor.  For
a nonsimple charge this is Claim 32's canonical one-middle anchor; for a
simple charge no identification with a particular AR-boundary arrow is
needed.  Let `d(v)` be the number of covers from `v` to this near extremum.
Define

```text
g(v)=D(v)-d(v)-1.                                      (3)
```

Then

```text
g(v)>=0.                                               (4)
```

On the monic side, if `q_far=q_near s`, then

```text
Im Hom(-,q_far) is properly contained in Im Hom(-,q_near).
```

Properness follows from Claim 31: equality of the image functors would give
factorizations in both directions and hence equivalent occurrences.  For a
nonsimple charge the anchor quotient is minimal right almost split, so its
defect is the simple top of `Hom(-,C)`.  In general the near extremum still
has nonzero defect because its occurrence sequence is nonsplit.  The `d(v)`
strict inclusions from that extremum to `v`, together with this nonzero final
quotient, give `D(v)>=d(v)+1`.

On the epic side use the covariant defect.  If the farther kernel inclusion
factors through the nearer one, the subfunctors of `Hom(K,-)` consisting of
maps which factor through these inclusions form the same strict nested
chain.  For a nonsimple charge the canonical minimal left almost-split
inclusion has simple covariant defect; in general the near extremum again has
nonzero defect.  Formula `(2)` then gives the identical estimate.  This
proves `(4)` for simple as well as nonsimple charges.

## 3. Ordinary two-middle moves preserve the excess

Consider the two-middle almost-split sequence

```text
0 -> T --(a_1,a_2)^T-> M_1 direct_sum M_2
  --(b_1,b_2)-> X -> 0.                                (5)
```

Suppose `b_1` is monic, let `q:X->C` be its quotient, and put
`r=q b_2`.  The opposite monic occurrence `a_2` has quotient `r`, and it is
the next term farther from the fixed-cokernel anchor.  If

```text
W=Im Hom(-,q),                  W'=Im Hom(-,r),
```

then the projective cover `Hom(-,X)->W` carries
`rad Hom(-,X)` onto `rad W`.  The two components in `(5)` generate that
radical, while `q b_1=0` and `q b_2=r`.  Hence

```text
rad W=W',                       W/W' isomorphic to S_X. (6)
```

Therefore

```text
D(far)=D(near)+1.                                      (7)
```

Factor depth also increases by one, so `(3)` is unchanged.  Dualizing `(5)`
and using the covariant defects proves `(7)` for an ordinary fixed-kernel
epic smoothing.  Thus

```text
g(far)=g(near)                                         (8)
```

for every two-middle factor-order cover, in either colour.

## 4. A three-middle switch strictly lowers the excess

At a nonlocal monic cover use Claim 77's notation.  Let `q` be the near
occurrence, `q'` the farther occurrence, and let `a_i,a_k` be its two epic
escapes.  Put

```text
d=d(q),       e_i=d(a_i),       e_k=d(a_k),
xi=length((H_i intersection H_k)/Im Hom(-,q')).
```

Claim 77 gives

```text
D(q')=D(q)+1+D(a_i)+D(a_k)+xi.                         (9)
```

Since `d(q')=d+1`, subtraction of depth and the anchor unit gives

```text
g(q')=g(q)+D(a_i)+D(a_k)+xi.                           (10)
```

For either escape, say `a_i`, equations `(3)` and `(10)` yield

```text
g(q')-g(a_i)
  =g(q)+D(a_k)+xi+e_i+1
  >0.                                                   (11)
```

No comparison between `e_i` and `d+1` is used.  Auslander's defect formula
turns the dual of Claim 77 into the same numerical identity, so `(11)` also
holds at every nonlocal epic cover and either of its lower monic escapes.

It follows that an occurrence walk with the following directed transitions
cannot close:

1. an ordinary two-middle move along a fixed-charge order toward its anchor;
2. at a nonlocal cover, replacement of the far-to-near step by the
   farther-to-escape colour switch of Claims 74--75.

Indeed, `g` is constant on transitions of the first kind and strictly
decreases on transitions of the second kind.  Any alternating closed walk
contains a colour switch.  Thus the directed alternating transition graph is
acyclic.  Recorded mixed-hook and AR-boundary transitions are exits rather
than internal edges and do not affect this conclusion.

This eliminates the equality-word residue left by the proposed depth
transfer `(DT)`: no switch can preserve `g`, including the depth-equality
cases.  It does not prove `(DT)` itself, which remains a separate and now
unnecessary strengthening for this acyclicity purpose.

## 5. Remaining global obligation

Claims 72--75 and `(8)--(11)` now provide privacy, complete local transition
rules, and a terminating scalar rank.  To obtain `(BL)`, one must still
start from a minimal deficient broad demand--leaf incidence system and prove
that its alternating continuation really induces the directed occurrence
walk above, with every terminal occurrence landing at a distinct one-mesh or
mixed-hook leaf and with one leaf left unused.  Acyclicity alone does not
give this capacity or the strict `+1`.

The next exact target is therefore the **leaf extraction lemma**, not another
local bridge-depth comparison.

## Canonical implications

- Add the common defect length, nonnegative excess `g`, two-middle
  invariance, and strict three-middle switch descent to the claim catalog.
- Mark directed alternating occurrence cycles as excluded cover-free.
- Demote `(DT)` from the active proof target; it is stronger than the rank
  needed for acyclicity.
- Make the minimal-deficiency-to-distinct-leaves extraction the sole live
  step for the factor-order route to Claim 71's `(BL)`.
