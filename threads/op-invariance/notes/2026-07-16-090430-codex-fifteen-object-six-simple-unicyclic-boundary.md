Date: 2026-07-16T09:04:30+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, Tits-roots, radical-square-quotients

# The fifteen-object six-simple unicyclic boundary

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a connected
> basic representation-directed finite-dimensional `k`-algebra with exactly
> fifteen indecomposable modules and six simple modules. If the underlying
> graph of the ordinary quiver of `A` contains a cycle, then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

Together with the six-simple tree theorem and the seven-simple theorem, this
proves:

> Every representation-directed algebra over an algebraically closed field
> with exactly fifteen indecomposable modules and at least six simples
> satisfies graded OP.

Consequently every fifteen-object counterexample is connected and has at most
five simple modules.

The exact orientation, radical-square quotient, relation-space, and closure
certificate is

```text
experiments/op-invariance/representation_directed_n15_six_unicyclic.py
data/op-invariance/representation_directed_n15_six_unicyclic.json
results/op-invariance/representation_directed_n15_six_unicyclic.md.        (0.1)
```

## 1. Reduction to six unicyclic graphs

Write `m` for the arrow count and

```text
W(Q)=sum_v ( C(indeg(v),2)+C(outdeg(v),2) ).                (1.1)
```

As before, the ordinary quiver is acyclic, simple, and triangle-free, and

```text
15=|ind A| >= 6+m+W(Q).                                    (1.2)
```

If the underlying graph contains a cycle, then `m>=6`, and every orientation
of a graph cycle contributes at least two same-handed wedges. Thus `m>=8` is
impossible directly from (1.2). For `m=7`, an exact enumeration of the four
connected triangle-free six-vertex graphs gives `W>=4`, again contradicting
(1.2). Thus `m=6`; the underlying graph is one of the six connected
triangle-free unicyclic graphs on six vertices:

1. a square with two pendants at the same cycle vertex;
2. a square with pendants at adjacent cycle vertices;
3. a square with pendants at opposite cycle vertices;
4. a square with a length-two tail;
5. a pentagon with one pendant; or
6. the six-cycle.

Now `W<=3`. If `W=3`, equality holds in (1.2), so the projective-exhaustion
lemma gives `rad^2 A=0`; graded OP follows from the radical-square-zero theorem.
It remains to classify `W=2`.

Up to graph automorphism and opposite, the six graph shapes have respectively

```text
0, 1, 1, 2, 2, 3                                             (1.3)
```

wedge-count-two orientations. Thus only nine oriented radical-square
quotients must be screened.

## 2. The radical-square quotient screen

Put

```text
B=A/rad^2 A.                                                (2.1)
```

The category `mod B` is a full subcategory of `mod A`. Hence `B` is also
representation-directed. Its Tits form is weakly positive, and the
dimension-vector map bijects `ind B` with its nonnegative `1`-roots.

For each of the nine orientations, (0.1) performs the weak-positive additive
root closure proved in the preceding tree note. It also explicitly enumerates
every connected thin radical-square-zero module: choose a connected active
arrow graph and forbid two consecutive active arrows. The exact screen is:

| orientation type | additive roots | explicit thin modules | Hom graph |
|---|---:|---:|---|
| square, adjacent pendants | 12 | 15 | cyclic |
| square, opposite pendants | 14 | 14 | acyclic |
| square with tail, type I | 14 | 14 | acyclic |
| square with tail, type II | 12 | 15 | cyclic |
| pentagon with pendant, type I | 14 | 15 | cyclic |
| pentagon with pendant, type II | 14 | 14 | acyclic |
| six-cycle, type I | 15 | 15 | cyclic |
| six-cycle, type II | 14 | 14 | acyclic |
| six-cycle, type III | 14 | 14 | acyclic |

The first, fourth, and fifth rows already contradict the
representation-directed dimension-vector theorem: each has more explicit
indecomposables than positive roots. The seventh row has the correct root
count but is not directed. With arrows

```text
0->1, 0->5, 1->2, 2->3, 3->4, 4->5                      (2.2)
```

and all length-two paths zero, it contains the field-independent nonzero-Hom
cycle

```text
S_1
 -> M(0->1,0->5)
 -> M(0->5)
 -> M(0->5,4->5)
 -> M(3->4)
 -> M(2->3)
 -> M(1->2)
 -> S_1.                                                    (2.3)
```

Here `M(...)` denotes the thin module whose listed arrows are the nonzero
maps. Every arrow in (2.3) is witnessed by a simple-supported image, so the
cycle is valid over every field.

Thus only five acyclic fourteen-root quotient orientations remain. One of the
six-cycle orientations has no source-sink pair permitted by the uniqueness
argument below and is also excluded. Four quotient orientations reach the
non-radical boundary.

## 3. The unique projective-injective outsider

In any remaining case `B` has exactly fourteen indecomposables. Since `A` has
fifteen and is not radical-square-zero, there is a unique indecomposable

```text
M in ind A minus ind B.                                    (3.1)
```

Every indecomposable projective not annihilated by `rad^2 A` lies outside
`mod B`, and the same is true of every such indecomposable injective. Hence
there are unique vertices `s,t` with

```text
M ~= P_s ~= I_t.                                           (3.2)
```

If a length-two path `u->v->w` is nonzero in `A`, then `P_u` and `I_w` lie
outside `mod B`; (3.2) forces `u=s,w=t`. Therefore every nonzero length-two
path has the same origin `s` and terminus `t`. A nonzero length-three path
would have two nonzero length-two subpaths with different origins or termini,
so

```text
rad^3 A=0.                                                  (3.3)
```

Let `d=dim_k e_s rad^2(A)e_t`, in the path convention of (0.1). The coordinate
of `P_s` at `s` and that of `I_t` at `t` are one, while the opposite endpoint
coordinates are `d`. Isomorphism (3.2) gives `d=1`. Comparing their remaining
coordinates gives the exact neighbor condition

```text
N^+(s)=N^-(t).                                              (3.4)
```

Conversely, (3.4) is the finite placement screen used in (0.1).

If (3.4) has one intermediate vertex, its sole path `s->v->t` survives and
all other length-two paths are zero. If it has two intermediate vertices,
the two paths span a two-dimensional path space and the relation space must
have codimension one. A coordinate relation would make `P_s` and `I_t`
nonisomorphic: on the killed branch, the second arrow is zero in `P_s` while
the first arrow is zero in `I_t`. Thus both coefficients of the relation are
nonzero. Arrow rescaling normalizes it to

```text
(s->u->t)=(s->v->t).                                       (3.5)
```

There are no further parameters. Every other length-two path is zero, and all
longer relations follow from (3.3). The four quotient orientations give
twelve raw `(s,t)` placements; graph automorphisms and passage to the opposite
identify these into exactly eight presentations:

- six monomial presentations with one live length-two path; and
- two binomial presentations with the commutative diamond (3.5).

## 4. The eight profiles

Each presentation has the fourteen thin modules of `B` plus the single thin
module `M` in (3.2). In a monomial case `M` is the three-vertex path module; in
a binomial case it is the four-vertex commutative diamond.

All six monomial presentations have

```text
R_Q(A;q)=R_S(A;q)=[3]_q^3[4]_q^3,                           (4.1)

coeff=[1,6,21,53,105,171,234,273,273,234,171,105,
       53,21,6,1].                                         (4.2)
```

Both binomial-diamond presentations have

```text
R_Q(A;q)=R_S(A;q)
 =[2]_q[3]_q^3[4]_q(q^5+q^4+q^3+2q^2+q+1),                (4.3)

coeff=[1,6,21,52,100,157,207,234,229,195,144,91,
       48,20,6,1].                                         (4.4)
```

The coefficient sequence (4.4) is not palindromic; OP asserts equality of the
two shores, not self-reciprocity of either common profile.

## 5. Field independence and direct-sum safety

All fifteen modules in every survivor are thin, with arrow maps zero or one.
For modules `X,Y`, naturality places one scalar at each common support vertex
and imposes only equality and forced-zero equations. Thus all morphism-image
supports are independent of the field, including the commutative-diamond
cases after the normalization (3.5).

As in the tree certificate, the trace of a selected family covers a thin
target precisely when the union of all morphism-image supports covers every
target vertex. Dually, the maps from a thin source to the selected family are
jointly injective precisely when they detect every source vertex. Exhausting
all `2^15` kept sets therefore includes arbitrary finite direct sums on both
shores. It gives (4.1) and (4.3) and verifies an acyclic nonzero-Hom graph for
each survivor.

QPA over `GF(2)` and `GF(3)` independently reproduces fifteen distinct
dimension vectors and both profiles in all eight cases. Those finite-field
runs are controls only; the algebraically closed theorem rests on the checked
Tits-root theorem, the projective-injective argument, and the symbolic thin
module calculation.

## 6. Global fifteen-object consequence

Claim 83 handles the six-simple tree layer, and the theorem above handles its
cyclic layer. Claim 82 handles all connected cases with at least seven simples.
If an algebra with fifteen indecomposables is disconnected, every component
has at most fourteen indecomposables and claim 81 gives OP componentwise; the
profiles multiply. Hence every fifteen-object counterexample is connected and
has at most five simple modules.

## Proposed ledger changes

1. Add the full fifteen-object at-least-six-simple theorem as a durable claim,
   citing this note, claim 83, and the certificate triplet (0.1).
2. Narrow the first possible counterexample to the connected `n=15`, at-most-
   five-simple zone.
3. Replace the six-simple unicyclic task in the realizable-search route by the
   five-simple graph/relation classification, retaining the exact
   projective-injective outsider and weak-positive root descent mechanisms.
