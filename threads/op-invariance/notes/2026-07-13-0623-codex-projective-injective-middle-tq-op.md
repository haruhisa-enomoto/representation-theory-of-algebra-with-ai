Date: 2026-07-13 06:23 JST
Agent: codex
Type: proof

# Translation quivers with projective-injective mesh middles satisfy OP

## 0. Outcome

Let `Gamma` be a finite marked translation multiquiver with injective partial
translation `tau` and exact translation incidence

```text
mult(y -> x) = mult(tau(x) -> y)                 for x in dom(tau). (TQ)
```

Write

```text
P = V - dom(tau),       I = V - im(tau),       C = P cap I.
```

Assume

```text
every predecessor of every x notin P lies in C.                 (PI)
```

Equivalently, every vertex occurring in a genuine mesh middle is both an
old projective and an old injective.  Multiplicities and the number of middle
vertices are unrestricted, and empty meshes are allowed.

> **Theorem PI-TQ.**  Under `(PI)`, there is a cardinality-preserving
> bijection between the Q-good and S-good deleted sets.  Consequently
>
> ```text
> LP_Gamma(q) = LP_(Gamma^op)(q).
> ```

This is transverse to the single-middle theorem: here the middle of an
almost-split mesh may be arbitrarily decomposable, while the argument instead
requires all its summands to lie on both walls.  In particular it explains
the first branching diamond just outside the single-middle theorem.

For a basic split representation-finite algebra it gives the following
corollary.

> **Corollary PI-AR.**  If every indecomposable summand of the middle term of
> every almost-split sequence is projective-injective, then
> `R_Q(A;q)=R_S(A;q)`.

No acyclicity, positivity, hammock realization, or algebra realization is
used in the pure translation-quiver theorem.

## 1. Both ladder conditions are first-layer hitting conditions

For `x notin P`, let `N_x` be the set of its predecessors, ignoring positive
multiplicity:

```text
N_x = {c in C : mult(c -> x)>0}.                              (1.1)
```

Let `D subset V` be the deleted set.  If `x in D-P`, the first factor-ladder
layer is supported on `D cap N_x`.  By `(PI)` every vertex in that support is
an old projective in `D`, so a nonzero first layer has already reached the Q
wall.  If it is zero, the ladder dies before reaching the wall.  Starts in
`D cap P` are already covered.  Hence

```text
D is Q-good
iff D cap N_x is nonempty for every x in D-P.                 (1.2)
```

The formula also handles an empty mesh: then `N_x` is empty and `x` is forced
to remain outside every Q-good deleted set.

Every noninjective vertex has the unique form `z=tau(x)`.  By `(TQ)`, the
successor multiset of `z` is exactly the predecessor multiset of `x`.
All these successors lie in `C`, which is also on the old injective wall.
Applying the same first-layer argument in the opposite translation quiver
gives

```text
D is S-good
iff D cap N_x is nonempty for every tau(x) in D-I.            (1.3)
```

Thus the two sides have literally the same family of mesh-hitting clauses;
only the names of the constrained nonwall variables differ.

## 2. The explicit grade-preserving bijection

Partition the Q-side vertices as

```text
V = (V-P) disjoint_union C disjoint_union (P-I),              (2.1)
```

and the S-side vertices as

```text
V = (V-I) disjoint_union C disjoint_union (I-P).              (2.2)
```

The partial translation is a bijection

```text
tau : V-P -> V-I.                                             (2.3)
```

Also `|P|=|I|`, hence `|P-I|=|I-P|`; choose any bijection
`rho:P-I -> I-P`.  Define a permutation of the labelled vertex set, viewed
as a bijection from Q variables to S variables, by

```text
Psi(x) = tau(x)   for x in V-P,
Psi(c) = c        for c in C,
Psi(p) = rho(p)   for p in P-I.                               (2.4)
```

For a subset `D`, let `Psi(D)` be its pointwise image.  This preserves
cardinality.  The inactive Q-wall variables `P-I` occur in no `N_x` by
`(PI)`, just as the inactive S-wall variables `I-P` occur in no dual clause.
The active variables lie in `C` and are fixed by `Psi`.  Finally, the clause
indexed by `x in V-P` in `(1.2)` is sent to the clause indexed by
`tau(x) in V-I` in `(1.3)`, with the identical neighbor set `N_x`.
Therefore

```text
D is Q-good  iff  Psi(D) is S-good.                           (2.5)
```

This proves Theorem PI-TQ, including equality in each deleted-set size and
therefore in each kept-set rank.

## 3. Algebra passage and boundary check

For a basic split representation-finite algebra, the arrow multiplicity
`Y -> X` in its AR quiver is the Krull--Schmidt multiplicity of `Y` in the
middle term of the almost-split sequence ending at `X`.  The hypothesis of
Corollary PI-AR therefore gives `(PI)`.  The exact factor-ladder
characterization identifies Q-good deleted sets with quotient-closed
subcategories and S-good deleted sets with submodule-closed subcategories,
so `(2.5)` proves the corollary.

Arrows not belonging to a genuine mesh do not create a hidden condition.
The Q ladder starts at nonprojectives and reads only their incoming arrows;
the S ladder starts at noninjectives and reads only their outgoing arrows.
Those two multisets are paired exactly by `(TQ)`.  Extra arrows ending at a
projective or starting at an injective are boundary radical/coradical data
and are never read before the appropriate old wall is reached.

## 4. The branching diamond and scope boundary

For

```text
0 -> 1 -> 3,       0 -> 2 -> 3,       tau(3)=0,
```

one has `P={0,1,2}`, `I={1,2,3}`, and `C={1,2}`.  The unique mesh has the
decomposable middle `{1,2}`, entirely in `C`, so PI-TQ applies although the
single-middle theorem does not.  Its sole clause is

```text
3 deleted  =>  1 or 2 deleted
```

on the Q side, paired with

```text
0 deleted  =>  1 or 2 deleted
```

on the S side.  Both kept profiles are

```text
[1,4,5,3,1].
```

The hypothesis is not automatic for acyclic AR quivers.  For example, the
standard hereditary `A3` controls have a branching middle containing a
vertex off `P cap I`, and hereditary `D4` has the same obstruction.  Thus the
theorem resolves a real branching region but does not conceal the general
acyclic case.

## Proposed ledger changes

None without owner instruction.  If recorded, add PI-TQ and PI-AR as
`proved/agent`, explicitly distinguishing them from the single-middle class.
