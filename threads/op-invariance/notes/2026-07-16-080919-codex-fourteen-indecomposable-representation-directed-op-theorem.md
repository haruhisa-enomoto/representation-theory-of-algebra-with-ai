Date: 2026-07-16T08:09:19+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, no-band-strings, radical-square-zero

# Graded OP for representation-directed algebras with fourteen indecomposables

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a basic
> representation-directed finite-dimensional `k`-algebra with exactly
> fourteen isomorphism classes of indecomposable modules. Then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

Together with claim 80, graded OP holds for every representation-directed
algebra over an algebraically closed field with at most fourteen
indecomposables. Any representation-directed counterexample has at least
fifteen indecomposables.

The six- and seven-simple cases were proved in
`2026-07-16-074959-codex-fourteen-object-six-simple-boundary.md`. The only
remaining connected zone has five simples and a cyclic underlying graph.
After the radical-square-zero cases and two non-directed presentations are
removed, exactly two non-radical representation-directed algebras survive:

1. a monomial five-cycle whose two source-sink arms have lengths two and
   three; and
2. a commutative diamond with a pendant source and exactly one surviving
   pendant composite.

Their profiles are respectively

```text
[3]_q^2[4]_q^2[5]_q
= [1,5,15,33,58,85,106,114,106,85,58,33,15,5,1],          (0.1)

[1,5,15,33,57,82,100,105,96,76,52,30,14,5,1].             (0.2)
```

The exact field-independent closure calculation and independent GF(2)/GF(3)
controls are preserved in

```text
experiments/op-invariance/representation_directed_n14_five_cyclic.py
data/op-invariance/representation_directed_n14_five_cyclic.json
results/op-invariance/representation_directed_n14_five_cyclic.md.         (0.3)
```

## 1. Reduction to five-simple cyclic quivers

The preceding note proves OP for every connected fourteen-object algebra with
at least six simples. The five-simple tree cases are also already covered:
the `A_5,D_5` trees are Dynkin-quiver quotients; the balanced four-arm star is
self-opposite; the one-in/three-out star is radical-square-zero or has at
least fifteen indecomposables; and the remaining star orientations violate
the simple/arrow/wedge bound.

For a connected five-simple algebra write `m` for the arrow count and

```text
W(Q)=sum_v ( C(indeg(v),2)+C(outdeg(v),2) ).                (1.1)
```

The ordinary quiver is acyclic, simple, and triangle-free, and

```text
14=|ind A| >= 5+m+W(Q).                                    (1.2)
```

A triangle-free connected graph on five vertices with six edges is
`K_{2,3}`. Every acyclic orientation of `K_{2,3}` has `W>=4`, so its basic
count is at least `5+6+4=15`; thus `m=6` is impossible. For `m=5`, the
underlying graph is either `C_5` or a four-cycle with one pendant edge. Every
cycle contributes at least two wedges. If `W=4`, equality holds in (1.2), so
the projective-exhaustion lemma gives `rad^2 A=0`. If `W>4`, the case is
impossible. It remains to analyze `W=2,3`.

Put

```text
B=A/rad^2 A.                                                (1.3)
```

Every indecomposable `B`-module is an `A`-module. If `rad^2 A` is nonzero,
some indecomposable projective of `A` is not annihilated by `rad^2 A`, hence
is an additional indecomposable outside `mod B`. This observation makes the
tight module counts below independent of a choice of relations in higher
degree.

## 2. Wedge count three

Only the pendant square has `W=3`; up to graph symmetry and opposite it has
three orientations. In each orientation `B` has at least fourteen
indecomposables: the thirteen simple/arrow/wedge modules and an additional
radical-square-zero module.

For the two orientations with an ordinary four-vertex zigzag, the extra is
the thin module on that zigzag. For the remaining orientation, locally

```text
3 -> 0 -> 1,4
```

with both composites zero, the `D_4` highest-root module with dimension two
at `0` and dimension one on the three leaves is an extra. These constructions
are valid over every algebraically closed field.

If `rad^2 A` were nonzero, the projective outside `mod B` would give at least
fifteen indecomposables. Therefore every fourteen-object `W=3` case is itself
radical-square-zero and satisfies OP by claim 4.

## 3. Wedge count two: radical-square-zero baselines

Up to symmetry and opposite there are four `W=2` orientations. Direct
separated-quiver inspection gives the following radical-square-zero counts.

| graph/orientation | source-sink shape | `|ind B|` |
|---|---|---:|
| `C_5` | arms `1+4` | 13 |
| `C_5` | arms `2+3` | 12 |
| pendant square | adjacent cycle source/sink, pendant into source | 13 |
| pendant square | diamond, pendant into source | 12 |

In the two thirteen-object baselines, the extra beyond the twelve
simple/arrow/wedge modules is an explicit thin zigzag module. The two
twelve-object baselines have no further indecomposable. This is also the
four-orientation radical-square-zero calculation used in the earlier
thirteen-object theorem.

We now ask when turning on radical-square paths can add only the one or two
modules allowed by the table.

## 4. The five-cycle with arms `1+4`

Write

```text
s -> u -> v -> w -> t,       s -> t.                         (4.1)
```

The baseline `B` has thirteen indecomposables. Hence a non-radical
fourteen-object algebra may have only one indecomposable outside `mod B`.
Every surviving length-two subpath supplies a thin path module outside
`mod B`; two survivors are already impossible. If an end subpath survives,
its thin module and the projective at `s` (or dually the injective at `t`)
are distinct outsiders. Thus the only module-count survivor has

```text
(suv)=0,       (vwt)=0,       (uvw) nonzero.                 (4.2)
```

It has fourteen strings, but it is not representation-directed. Let `X` be
the thin path module on `u->v->w`, and let `Y` be the thin module with active
arrows

```text
s->u,       s->t,       w->t.                                (4.3)
```

There is a nonzero map `X->Y` with image `S_u` and a nonzero map `Y->X` with
image `S_w`. Thus `X,Y` form a two-cycle of nonzero nonisomorphisms. This
eliminates the `1+4` orientation from the representation-directed boundary.

## 5. The five-cycle with arms `2+3`

Write

```text
s -> a -> t,          s -> b -> c -> t.                      (5.1)
```

The radical-square-zero baseline has twelve indecomposables. An elementary
projective/injective comparison leaves, up to opposite, one fourteen-object
non-radical presentation:

```text
(s a t)=0,       (s b c)=0,       (b c t) nonzero.           (5.2)
```

Indeed:

- if both consecutive subpaths on the long arm survive, their two thin path
  modules and the source projective give at least three outsiders, whether or
  not the length-three composite is killed;
- if the short-arm composite survives, its thin path module and the unequal
  source-projective/sink-injective extensions force at least three outsiders
  unless all other composites vanish, and that remaining case still has at
  least sixteen indecomposables;
- if the short-arm composite and one long-arm subpath both survive, the two
  path modules plus one of those extensions again give at least three; and
- a genuine relation between the two complete source-sink paths requires
  both long-arm subpaths to survive; their thin modules and the source
  projective already give at least three outsiders. If a long-arm subpath is
  zero, the relation merely forces the short complete path to zero and
  reduces to (5.2).

The algebra (5.2) is branch-separated. Its two maximal strings have three and
four positions and meet at two vertices. Claim 5 therefore gives

```text
R_Q=R_S=[4]!_q[5]!_q/[2]_q^2
         =[3]_q^2[4]_q^2[5]_q,                              (5.3)
```

which is (0.1). Its nonzero-Hom graph is acyclic, so it is an actual
representation-directed case.

## 6. The pendant square with adjacent source and sink

Use arrows

```text
4 -e-> 0 -a-> 1 -b-> 2 -c-> 3,       0 -d-> 3.              (6.1)
```

The radical-square-zero baseline has thirteen indecomposables. As in Section
4, only one module outside the baseline is allowed. Comparing the projective
at the start and injective at the end of each length-two path shows that only

```text
ab=bc=ed=0,       ea nonzero                                (6.2)
```

can add just one module. A relation between the two paths from `4` to `3`
does not create a further case: if the long path survives, it already has at
least two surviving length-two subpaths; if it is zero, the relation simply
forces `ed=0`.

Presentation (6.2) has fourteen strings but is not representation-directed.
Let `X` be the arrow module on `1->2`. Let `Y` be the thin module on the four
cycle vertices whose active arrows are

```text
0->1,       2->3,       0->3                              (6.3)
```

(the map on `1->2` is zero). There are nonzero maps `X->Y` and `Y->X` with
images `S_1` and `S_2`, respectively. Hence this orientation also contains a
two-cycle of nonzero nonisomorphisms and is excluded.

## 7. The pendant diamond

Write the diamond and pendant arrow as

```text
4 -e-> 0 -a-> 1 -c-> 2,
          \-b-> 3 -d-> 2.                                  (7.1)
```

The radical-square-zero baseline has twelve indecomposables. Relations
between the two paths from `0` to `2` are classified by a subspace of
`span{ac,bd}`.

- Dimension zero leaves the affine diamond subalgebra and is
  representation-infinite.
- Dimension two kills both paths. Zero, one, or two surviving pendant
  composites give respectively twelve, thirteen, or at least fifteen
  indecomposables; with two survivors the two thin paths and their joint
  source extension are three outsiders.
- A coordinate line, say `ac=0`, leaves `bd` nonzero. It produces two sincere
  indecomposables with the same dimension vector and is not
  representation-directed; adding pendant composites cannot repair this.
- A line with both coefficients nonzero is, after rescaling, the commutative
  relation `ac=bd`. With both pendant composites zero it gives the
  thirteen-object algebra from the preceding theorem. With both nonzero it
  has at least three outsiders. With exactly one nonzero, it gives the unique
  fourteen-object representation-directed survivor

```text
ac=bd,       ea=0,       eb nonzero,                         (7.2)
```

up to swapping the arms and taking opposites.

There are exactly fourteen indecomposables in (7.2). The old commutative
diamond has eleven. An `A`-module with nonzero coordinate at vertex `4` maps
into `ker a` at vertex `0`. Among the old diamond indecomposables this kernel
is nonzero only for `S_0` and the arrow module on `b`. All other old summands
split off. On the support `{4,0,3}` one has the hereditary line
`4->0->3`; hence the only new indecomposables are

```text
S_4,       M(e),       M(eb).                               (7.3)
```

This proves completeness over every algebraically closed field and also
shows directedness directly from the old diamond order and the new line.

All fourteen modules are thin. For two such modules `X,Y`, naturality puts a
scalar at each common vertex and imposes only equations `f_u=f_v` and
`f_u=0`. Thus the supports of all morphism images are field-independent. The
trace and joint-kernel criteria then reduce both closure systems to a finite
Horn calculation on `2^14` subsets, including arbitrary direct sums. The
exact calculation (0.3) gives (0.2) on both sides.

## 8. Disconnected algebras

If `A` is disconnected with fourteen indecomposables, each connected
component has at most thirteen. Claim 80 gives OP componentwise, and the rank
profiles multiply. This completes the theorem.

## Proposed ledger changes

1. Add the fourteen-object theorem and raise the first possible size of a
   representation-directed counterexample from fourteen to fifteen.
2. Record the two genuine non-radical five-simple cyclic boundary profiles
   (0.1)--(0.2), citing the certificate triplet (0.3).
3. Record the two field-independent Hom-cycle eliminations in Sections 4 and
   6 so that future size sieves do not treat all fourteen-module
   presentations as representation-directed.
