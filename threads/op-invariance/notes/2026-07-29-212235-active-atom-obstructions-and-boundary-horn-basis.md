# Active atoms are the exact obstructions, and their boundaries give a Horn basis

Date: 2026-07-29T21:22:35+09:00
Agent: Codex
Type: proof and route reduction
Strand: direct AR wall balance
Campaign: algebraically closed OP resolution

## 1. Setup

Use the Q-atom terminology of
`2026-07-29-205414-wall-core-atomization-and-direct-ar-interface.md`.
Thus a Q atom `B` has a unique sink SCC `S(B)`, at least one Q-dead
vertex in `S(B)`, and no dead vertex outside `S(B)`.  Put

```text
partial^-(B) = N^-(B) minus B,
Z^-(B)       = B union partial^-(B).
```

For a deleted set `D`, say that `B` is **active in `D`** when

```text
B subseteq D,                 D cap partial^-(B)=emptyset.       (1.1)
```

Equivalently, `B` is predecessor-closed in `D`.  The dual definitions use
S atoms and the successor boundary `partial^+(B)`.

The first two theorems below hold in the finite translation-quiver ladder
setting.  Section 4 then uses the additional structure of an actual
representation-finite module category.

## 2. Exact obstruction theorem

### Theorem 2.1

A deleted set `D` is Q-deletable if and only if no Q atom is active in
`D`.

### Proof

If an atom `B` is active, it is predecessor-closed in `D`.  The predecessor
cone of every vertex of `B` is therefore the same whether computed in `B`
or in `D`.  Ancestor-cone locality preserves the atom's dead vertex, so
`D` is not deletable.

Conversely, suppose `D` is not deletable.  Choose

```text
x in Dead_Q(D)
```

so that its predecessor cone

```text
B=cl_D^-({x})
```

has minimum cardinality among the predecessor cones of all dead vertices of
`D`.  Every vertex of `B` reaches the SCC containing `x`, so this SCC is the
unique sink SCC of `Gamma[B]`.  Locality makes `x` dead in `B`.

If a dead vertex `y` of `B` lay outside the sink SCC, then
`cl_D^-({y})` would be a proper subset of `B`.  It would still be dead by
locality, contradicting the choice of `x`.  Hence all dead vertices of `B`
lie in its unique sink SCC and at least one lies there.  Thus `B` is an
atom.  By construction it is predecessor-closed in `D`, so it is active.

## 3. Simultaneous atoms and ordinary inclusion--exclusion

Let

```text
E_B={D subseteq V : B is active in D}.
```

For two distinct Q atoms `B,B'`, the following are equivalent:

1. `E_B cap E_B'` is nonempty;
2. their boundaries do not enter the other atom:

   ```text
   partial^-(B) cap B' = emptyset
     = partial^-(B') cap B;                              (3.1)
   ```

3. `B,B'` are compatible in the sense of note `2026-07-29-205924`.

The equivalence of (1) and (2) is immediate: the union `B union B'` itself
realizes both events exactly when (3.1) holds.  Condition (3.1) says that
each atom is predecessor-closed in their union.

It remains only to check that the terminal-SCC clauses in the old
compatibility definition follow automatically for atoms.  Suppose, for
example, that `S(B)` meets `B'`.  Since every vertex of `B` reaches every
vertex of `S(B)`, predecessor-closedness of `B'` forces `B subseteq B'`.
For distinct atoms this inclusion is proper.  A dead vertex in `S(B)`
remains dead in `B'`, because `B` is predecessor-closed there.  It cannot
lie in the unique sink SCC of `B'`: a vertex of `B' minus B` cannot reach
`B` without violating predecessor-closedness of `B`.  Thus `B'` would have
a dead vertex outside its sink SCC, contradicting that it is an atom.  The
other terminal condition is symmetric.

Consequently, for every finite atom family `F`,

```text
cap_(B in F) E_B is nonempty
  iff F is pairwise compatible.                         (3.2)
```

For a compatible family put

```text
U(F)=union_(B in F) B,
Z(F)=union_(B in F) Z^-(B).
```

Its common event consists exactly of

```text
D=U(F) disjoint-union E,       E subseteq V minus Z(F). (3.3)
```

Theorem 2.1 and ordinary inclusion--exclusion for the union of the bad
events `E_B` now give

```text
sum_(D Q-deletable) x^|D|
 = sum_(F pairwise compatible)
     (-1)^|F| x^|U(F)| (1+x)^(n-|Z(F)|),               (3.4)
```

including the empty family.  This is a second proof of the decorated atom
partition formula.  It shows that its signs and compatibility graph are not
formal remnants of the SCC calculation: they are the literal
inclusion--exclusion data of the exact obstruction events.

The entire discussion dualizes to S atoms and successor boundaries.

## 4. Immediate-boundary trace and reject localization

Now let `A` be a basic representation-finite algebra over an algebraically
closed field, let `V=ind A`, and let `C subseteq V`.  Define

```text
partial^-(C)
 = {Y outside C : Irr_A(Y,Z) != 0 for some Z in C},

partial^+(C)
 = {Y outside C : Irr_A(Z,Y) != 0 for some Z in C}.
```

### Theorem 4.1

For every `X in C`,

```text
t_(V minus C)(X) = t_(partial^-(C))(X),                (4.1)
r_(V minus C)(X) = r_(partial^+(C))(X).                (4.2)
```

In particular,

```text
X is Q-dead in C
  iff X in Fac(add partial^-(C)),

X is S-dead in C
  iff X in Sub(add partial^+(C)).                       (4.3)
```

### Proof

The radical of the finite Krull--Schmidt category `ind A` is nilpotent and
is generated, modulo successive radical powers, by irreducible morphisms.
Hence every morphism between distinct indecomposables is a sum of paths of
irreducible morphisms.

Take a morphism from `Y outside C` to `X in C`.  On every irreducible path
appearing in it, choose the first arrow which enters `C`.  The source of
that arrow lies in `partial^-(C)`, and the path factors through that source.
Thus every map from the complement to `X` factors through
`add partial^-(C)`.  The reverse inclusion is immediate because the boundary
is contained in the complement.  This proves (4.1).

Dually, every map from `X` to an object outside `C` factors through the
target of the first irreducible arrow which leaves `C`, an object of
`partial^+(C)`.  A vector killed by all maps to the successor boundary is
therefore killed by all maps to the complement, and conversely.  This proves
(4.2).

The trace/reject characterization from note `2026-07-29-205414` now gives
(4.3).  Notice that finite direct sums and all linear combinations of paths
are retained; this is not a single-path reachability assertion.

## 5. Canonical boundary Horn bases

For every Q atom `B` and every `x in Dead_Q(B)`, form the implication

```text
partial^-(B)  ==>  x.                                  (5.1)
```

For a kept set `K subseteq V`, interpret (5.1) in the usual way:

```text
partial^-(B) subseteq K  implies  x in K.
```

### Theorem 5.1

The quotient-closed subsets of `ind A` are exactly the models of all
implications (5.1).  Dually, the submodule-closed subsets are exactly the
models of

```text
partial^+(B) ==> x
```

over all S atoms and their dead vertices.

### Proof

By Theorem 4.1, the premise of (5.1) generates `x`.  Every quotient-closed
set must therefore satisfy the implication.

Conversely, if `K` is not quotient-closed, its deleted complement
`D=V minus K` is not Q-deletable.  Theorem 2.1 supplies an active atom
`B`.  Then `partial^-(B) subseteq K`, while every dead vertex of `B` lies
outside `K`.  Thus one of (5.1) is violated.  The S proof is dual.

This basis need not be irredundant.  Its point is that it is canonical,
local at an atom boundary, and derived from actual trace/reject
factorization.  It compresses the active-atom clause

```text
B subseteq D and partial^-(B) subseteq K
```

to the ordinary definite Horn implication (5.1).

## 6. New direct proof target

The direct algebraically closed OP problem can now be stated without core
weights:

```text
the Q boundary-implication theory and the S boundary-implication theory
have the same Hamming-weight model enumerator.           (6.1)
```

The first nontrivial transport object is concrete.  For (5.1), trace
saturation gives a right-minimal epimorphism

```text
direct-sum_(Y in partial^-(B)) Y^(m_Y) ->> x.           (6.2)
```

Its kernel embeds in the same boundary sum and hence supplies dual
S-implications.  Conversely, every successor-boundary monomorphism has a
cokernel supplying Q-implications.  The missing theorem is a
weight-preserving elimination calculus for these kernel/cokernel packets.
It must be aggregate: the minimal implication systems already differ on the
hereditary `A_3` fork, just as the atom systems do.

This is a direct module-category route.  It invokes neither covering theory
nor the representation-directed Coxeter proof.

## Verification

The obstruction theorem and the equivalence between simultaneous activity
and pairwise compatibility were checked on:

```text
513 finite translation quivers,
48,352 deleted subsets,
173,661 unordered atom pairs,
0 failures.
```

The thirteen realizable control meshes through 13 vertices were included.
The canonical boundary Horn basis was separately checked on every subset of
those thirteen controls, with zero failures.  These checks are sanity tests;
the proofs above are the evidence.

## Canonical implications

- Interpret atoms as the exact minimal obstruction patterns to deletability.
- Simplify atom compatibility to mutual boundary avoidance; the former
  terminal-SCC clauses are redundant once both objects are atoms.
- Replace the opaque decorated-core target by the weighted model-count
  identity (6.1) for canonical immediate-boundary Horn theories.
