Date: 2026-07-15T14:01:23+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-Morse-cancellation, multi-anchor-overlap, Schur-gradient-paths

# Overlapping projective branch replacements commute up to cubical homotopy, but not strictly

## Outcome

The cubical chain-map theorem in
`2026-07-15-135657-codex-branching-operator-is-a-cubical-chain-map.md`
also resolves the order part of overlapping projective boundaries.

After the common inverse total-translation transport, let

```text
K_P=sum_y m(y,P)(u_y)_# d_P
```

be the radical replacement at a projective coordinate `P`.  On a packet
containing several projective coordinates, every order of applying the
corresponding `K_P` is a cubical chain map.  Any two orders are chain
homotopic on the full ambient cube.  This is integral and retains the actual
AR multiplicities.

Strict commutation is false already for the hereditary equioriented `A_4`
projective chain.  If

```text
rad P_1=P_2,             rad P_2=P_3,
```

then on the packet `{P_1,P_2}` the two orders give `{P_2,P_3}` and `{P_3}`.
Their difference is the boundary of the `P_2` edge based at `{P_3}`.  Thus a
literal order-independent set replacement is refuted, while the Schur/Morse
homotopy is exact.

This closes formal order confluence for any fixed allocated set of boundary
vertices.  It does not choose that allocation.  Different ownership or
inclusion-exclusion coefficients can change augmentation and are not made
homotopic by the theorem.  Anchor-relative homotopies remain subject to the
relative `H_0/H_1` gates in the parent note.

## 1. Augmented cube contraction

Let `Cub_*(V)` be the normalized cubical complex and let

```text
epsilon:Cub_0(V)->Z
```

be augmentation.  Fixing the coordinate order gives an integral cubical
contraction `s` onto one root vertex:

```text
partial s+s partial=id-iota epsilon.                    (1.1)
```

The following standard consequence is the useful form here.

### Lemma 1.1

If `F,G:C_*->Cub_*(V)` are chain maps satisfying

```text
epsilon F=epsilon G,
```

then they are chain homotopic.  Explicitly,

```text
H=s(F-G)
```

satisfies

```text
partial H+H partial=F-G.                                (1.2)
```

### Proof

Since `F-G` is a chain map, (1.1) gives

```text
partial s(F-G)+s(F-G)partial
 =(id-iota epsilon)(F-G)=F-G.
```

The last equality uses `epsilon(F-G)=0`.  QED

## 2. All branch-replacement orders are homotopic

For an indecomposable projective `P`, put

```text
r_P=sum_y m(y,P),                                       (2.1)
```

the total multiplicity of the indecomposable radical summands.  On the upper
`P` face, the cubical branch operator is

```text
K_P=sum_y m(y,P)(u_y)_#d_P.                             (2.2)
```

On vertices, every summand has augmentation one, counted with its
multiplicity.  Hence

```text
epsilon K_P=r_P epsilon.                                (2.3)
```

Now let `S` be a finite set of distinct projective coordinates and restrict
to their common upper face.  Applying `K_Q` leaves every other projective
coordinate fixed to one, so every ordered composite

```text
K_(P_a)...K_(P_1),             {P_1,...,P_a}=S,          (2.4)
```

is defined.  By (2.3), every such order has augmentation

```text
(product_(P in S)r_P)epsilon.                            (2.5)
```

### Theorem 2.1 (multi-boundary order homotopy)

Any two orders in (2.4) are integrally chain homotopic in the full ambient
cube.  With the fixed contraction `s`, a homotopy between ordered composites
`F` and `G` is `s(F-G)`.

### Proof

Each `K_P` is a chain map by the parent cubical theorem, so `F,G` are chain
maps.  Equation (2.5) gives `epsilon F=epsilon G`; apply Lemma 1.1.  QED

In particular, every adjacent branch-order commutator is null-homotopic.
The result is stronger than choosing one global order: its homotopy class is
independent of that choice.

## 3. Exact hereditary `A_4` strict-order obstruction

Let `A=k(1->2->3->4)` and use right projectives `P_i=e_iA`.  The uniserial
projective chain gives

```text
rad P_1=P_2,             rad P_2=P_3.                    (3.1)
```

Consequently

```text
K_(P_1)=u_(P_2)d_(P_1),
K_(P_2)=u_(P_3)d_(P_2).                                 (3.2)
```

On the zero-cell `C={P_1,P_2}` one order gives

```text
K_(P_1)K_(P_2)(C)
 =K_(P_1)({P_1,P_3})
 ={P_2,P_3},                                             (3.3)
```

whereas the reverse order gives

```text
K_(P_2)K_(P_1)(C)
 =K_(P_2)({P_2})
 ={P_3}.                                                 (3.4)
```

Thus strict order commutation fails.  With the standard edge orientation,

```text
[P_2,P_3]-[P_3]=partial[{P_3};P_2].                     (3.5)
```

Equation (3.5) is the degree-zero component of Theorem 2.1's homotopy.  The
failure is caused exactly by the projective-to-projective radical branch
`P_2->P_1`: replacing `P_2` before `P_1` permits `K_(P_1)` to reinsert it,
while the opposite order deletes that insertion.

More generally, two elementary replacement terms commute strictly unless a
radical branch for one replacement is the other projective coordinate.  Such
cross branches are therefore the precise support of strict commutators, but
Theorem 2.1 kills all of them homotopically.

## 4. Exact remaining gap

For a **fixed allocated set** of projective boundary replacements, neither
branch multiplicity collisions nor replacement order is a remaining ambient
cubical obstruction.  The open issues are narrower.

1. A terminal packet meeting several boundary faces still needs a canonical
   ownership or inclusion-exclusion coefficient.  Two allocations with
   different augmentation are not covered by Lemma 1.1.
2. The contraction `s` may cross reserved anchor vertices or nonterminal
   cells.  Staying in an allowed subcomplex requires the relative component
   and `H_1` conditions from the parent note.
3. The formal ambient homotopy must be realized inside a terminal augmented
   complex whose boundary is the actual wall-charge difference.
4. The remaining critical Nakayama anchors still need a reversal-compatible
   relay.

Hence a further search over literal branch orders would be redundant.  The
next actual discriminator should target allocation on the first packet which
contains two live projective boundaries and a reserved anchor.

## Status

- `proved/agent`: Lemma 1.1 and Theorem 2.1.
- `proved/agent`: the hereditary-`A_4` strict-order countercalculation
  (3.3)--(3.5).
- `refuted`: strict order-independent set replacement, even in hereditary
  type A.
- `open`: allocation coefficients, anchor-relative homotopy, terminal
  realization, critical relay, cyclic terminal reversal, weak OP, and OP.

## Proposed ledger changes

1. Extend row 70 by multi-boundary order confluence up to integral cubical
   chain homotopy for every fixed allocated projective set.
2. Record hereditary equioriented `A_4` as the minimal displayed strict-order
   obstruction; require Schur/homotopy rather than literal set equality.
3. Narrow O10 further to ownership/allocation on overlapping boundary faces,
   anchor-relative `H_0/H_1`, terminal augmented realization, and the critical
   Nakayama relay.
