# Composition support and the parallel-arrow boundary

Date: 2026-08-05T17:45:29+09:00
Agent: Codex (GPT-5)

## Result

The perfect matching sought in the top supports of

```text
D Ext_A^{grade S}(S,A)
```

always exists if `top` is replaced by full composition support. Thus the
remaining theoretical bridge is specifically a radical-to-top problem, not a
rank or counting problem.

An exact `GF(2)` sweep also found no counterexample among all 245 admissible-
ideal presentations on connected three-vertex forward quivers with at most
two parallel arrows per vertex pair. The six cases left unresolved by the
initial dimension-cap ordering all have a wrong-grade later coresolution term
and therefore fail purity without submodule enumeration.

## 1. Full composition supports have a matching

Assume `A` has finite global dimension and every simple right module `S_i` is
perfect. Write `g_i=grade S_i=pd S_i` and

```text
E_i = Ext_A^{g_i}(S_i,A).
```

Since `S_i` is perfect, its derived dual has only one cohomology module:

```text
RHom_A(S_i,A) = E_i[-g_i].
```

Finite global dimension makes derived duality a contravariant equivalence
between the bounded derived categories of finite right and left modules.
Consequently its induced map on Grothendieck groups sends the basis of right
simple classes to the signed classes

```text
(-1)^{g_i}[E_i].
```

These signed classes therefore form an integral basis of the Grothendieck
group of finite left modules. Let `C=(c_iu)`, where `c_iu` is the composition
multiplicity of the left simple `D U` in `E_i`, equivalently the multiplicity
of the right simple `U` in `D E_i`. The preceding basis statement gives

```text
det C = +/- 1.
```

In the determinant expansion, at least one permutation has a nonzero product
of entries. Hence the bipartite graph

```text
S_i -- U  iff  U is a composition factor of D E_i
```

has a perfect matching.

Claim 2 needs the same statement with `U` a quotient of `D E_i`, because the
top-degree Ext epimorphism in arXiv:2608.03856 is applied to an epimorphism
`D E_i -> U`. A matched composition factor lying in the radical is therefore
not enough. This pinpoints the missing implication:

```text
purity must promote enough matched composition factors into the tops.
```

The 70 recorded non-Auslander terminal survivors illustrate the distinction.
Whenever all their simples are perfect, their full composition supports have
a perfect matching as above, while their top supports do not. Their local
purity failures are therefore concrete witnesses to exactly the missing
promotion mechanism.

## 2. Exact parallel-arrow stratum

For three vertices in topological order, the sweep considered every arrow-
multiplicity triple in `{0,1,2}^3` whose underlying undirected quiver is
connected. For each quiver it enumerated every `GF(2)` subspace of the paths
of length at least two and retained exactly the subspaces stable under
primitive-idempotent projection and left and right arrow multiplication.
These are precisely its admissible ideals. Presentations were not quotiented
by isomorphism.

The 245 resulting presentation strata have outcomes:

| outcome | count |
|---|---:|
| a simple is not perfect | 210 |
| a regular coresolution term has the wrong grade | 34 |
| Auslander regular by the simple/injective criterion | 1 |
| non-Auslander purity candidate | 0 |

No case remained unenumerated at the configured dimension cap of 10. In six
double-arrow-chain cases, `I^0` has dimension 16, but the dimension-free first
pass detects that `I^1` has grade two rather than one. The earlier gate had
stopped at the large degree-zero term before examining this decisive later
term.

Exact commands, scope, software, and data filenames are in the
[parallel-arrow computation manifest](../../../results/pure-coresolution-auslander-regularity/parallel-three-vertex-stratum.md).

## Canonical implications

- Full grade-image composition supports always satisfy Hall's condition; only
  the restriction to their tops remains open.
- The exact three-vertex, at-most-double-arrow `GF(2)` stratum contains no
  counterexample.
