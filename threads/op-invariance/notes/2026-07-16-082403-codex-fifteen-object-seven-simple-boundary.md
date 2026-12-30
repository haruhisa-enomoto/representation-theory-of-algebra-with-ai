Date: 2026-07-16T08:24:03+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: low-size-sieve, branch-separated, Tits-roots

# The fifteen-object boundary with at least seven simples

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a connected
> basic representation-directed finite-dimensional `k`-algebra with exactly
> fifteen indecomposable modules. If `A` has at least seven simple modules,
> then graded OP holds.

There are two new seven-simple presentations. Both have the common profile

```text
[2]_q[3]_q^4[4]_q^2
= [1,7,27,73,152,256,358,422,422,358,256,152,73,27,7,1].   (0.1)
```

The classification, exact symbolic trace/joint-kernel calculation, and
independent GF(2)/GF(3) checks are preserved in

```text
experiments/op-invariance/representation_directed_n15_seven_simple.py
data/op-invariance/representation_directed_n15_seven_simple.json
results/op-invariance/representation_directed_n15_seven_simple.md.         (0.2)
```

## 1. Eight simples

Use the established notation `r,m,W(Q)`. The basic bound is

```text
15=|ind A| >= r+m+W(Q),        m>=r-1.                      (1.1)
```

Thus `r<=8`. If `r=8`, then `m=7,W=0`; the connected quiver is the coherently
oriented `A_8` path, so the Dynkin-quotient theorem applies.

## 2. Seven-simple graph reduction

Let `r=7`. A cycle would give `m>=7,W>=2` and violate (1.1), so `m=6` and the
underlying graph is a tree with `W<=2`. Dynkin trees are covered by claim 34.
If a non-Dynkin tree has `W=2`, equality holds in (1.1), so the corrected
projective-exhaustion lemma makes the algebra radical-square-zero and claim 4
applies.

It remains to take `W<=1`. A tree with a vertex of degree at least four has
minimum wedge count two, and two trivalent vertices also contribute at least
two. Hence there is exactly one trivalent vertex. Its three positive arm
lengths sum to six. The partitions

```text
(1,1,4),       (1,2,3),       (2,2,2)                       (2.1)
```

give respectively `D_7`, `E_7`, and the unique non-Dynkin possibility. Thus
only the three-arm tree with arm lengths `(2,2,2)` remains.

The trivalent vertex already contributes one wedge. Therefore every internal
degree-two vertex is a flow, and up to arm permutation and opposite the
orientation is unique: one arm points into the center and two point out.
Here

```text
r+m+W=7+6+1=14.                                             (2.2)
```

At fifteen objects at most one directed length-two path can survive, since
each survivor supplies a distinct thin path module beyond the fourteen basic
modules. No longer path survives. Because the underlying graph is a tree, all
relations are monomial.

## 3. The four zero/one-survivor presentations

Up to graph automorphism and opposite there are four presentations:

1. every length-two path is zero;
2. the sole survivor lies internally in an outgoing arm;
3. the sole survivor crosses the trivalent center; or
4. the sole survivor lies internally in the incoming arm.

They contain respectively `14,16,15,15` explicit zero-one Tits roots. The
sixteen-root case has sixteen actual thin indecomposables and is impossible at
`n=15`. The radical-square-zero presentation belongs to the fourteen-object
layer. Thus cases 3--4 are the exact new boundary.

Use vertices and arrows

```text
0->1->2,       0->3->4,       6->5->0.                     (3.1)
```

All unlisted length-two paths are zero. The two survivors are

```text
5->0->1        (cross-center),
6->5->0        (incoming-arm internal).                     (3.2)
```

For the cross-center presentation, the Tits form is positive definite. The
exact inverse-matrix bound

```text
x_i^2 <= (M^{-1})_(ii) q(x)                                (3.3)
```

gives finite coordinate bounds for every positive root; exhaustive enumeration
then gives exactly fifteen roots, all zero-one. Their connected thin modules
avoid every zero relation and exhaust the indecomposables by the
representation-directed dimension-vector theorem.

The incoming-arm presentation is branch-separated: every path through the
trivalent branch vertex is zero. Its maximal strings have position lengths
`2,2,3,3` and there are three meeting vertices. Claim 5 therefore gives

```text
R_Q=R_S=[3]!_q^2[4]!_q^2/[2]_q^3
         =[2]_q[3]_q^4[4]_q^2.                              (3.4)
```

## 4. The cross-center profile

The fifteen cross-center modules are thin. For thin modules `X,Y`, a
morphism places one scalar at each common support vertex, and arrow naturality
imposes only scalar equalities and zero constraints. Thus the union of all
image supports, trace coverage from arbitrary direct sums, joint-kernel
detection, and the nonzero-Hom graph are field-independent.

The exact `2^15` subset calculation in (0.2) gives (0.1) on both sides. It also
shows that the nonzero-Hom graph is acyclic, so the presentation is genuinely
representation-directed. The same symbolic calculation independently
reproduces (3.4) for the incoming-arm case. QPA over GF(2) and GF(3) gives
fifteen distinct dimension vectors and the same two profiles in both cases.

## Consequence

At `n=15`, any representation-directed counterexample is connected and has at
most six simples. The next realizable zone is therefore the six-simple tree
and unicyclic classification.

## Proposed ledger changes

1. Record that every fifteen-object representation-directed algebra with at
   least seven simples satisfies graded OP.
2. Add the two new seven-simple profiles (0.1) and cite (0.2).
3. Narrow the active `n=15` boundary to connected algebras with at most six
   simples.
