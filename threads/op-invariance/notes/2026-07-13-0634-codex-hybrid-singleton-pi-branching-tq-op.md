Date: 2026-07-13 06:34 JST
Agent: codex
Type: proof

# Translation quivers with unit-singleton or projective-injective-supported meshes satisfy OP

## 0. Outcome

Let `Gamma` be a finite marked translation multiquiver
with injective partial translation `tau` and exact translation incidence

```text
mult(y -> x) = mult(tau(x) -> y)             for x in dom(tau).   (TQ)
```

Write

```text
P = V - dom(tau),       I = V - im(tau),       C = P cap I.
```

Assume every nonprojective mesh is nonempty and satisfies the hybrid
condition

```text
its total predecessor multiplicity is one,
or every predecessor belongs to C.                              (H)
```

The first alternative is called a **unit singleton mesh**, even when its
unique predecessor lies in `C`.  The remaining meshes are called
**PI-supported meshes**.  A PI-supported mesh may have several predecessors
or one repeated predecessor; its positive multiplicities are unrestricted.

> **Theorem HSP-TQ.**  Every `Gamma` satisfying `(H)` has reversal-invariant
> factor-ladder profile:
>
> ```text
> LP_Gamma(q) = LP_(Gamma^op)(q).
> ```

In pure marked-TQ scope this strictly combines the mechanisms of
`2026-07-13-0612-codex-acyclic-single-middle-tq-op.md` and
`2026-07-13-0623-codex-projective-injective-middle-tq-op.md`: different
meshes may use the two alternatives, and projective-injective branching may
coexist and interact through shared `C`-vertices with singleton wall stars.
The proof is not conditional on either prior theorem.  In particular,
acyclicity is unnecessary; the boundary sigma strings used below cannot
enter a periodic component.

For a basic representation-finite algebra over an algebraically closed
field this gives the following class theorem.

> **Corollary HSP-AR.**  Let `A` be a basic representation-finite
> finite-dimensional algebra over an algebraically closed field.  Suppose
> that the middle term of every almost-split sequence is nonzero and is either
> indecomposable, or all its indecomposable summands are projective-injective.
> Repetitions in the latter case are allowed.  Then
>
> ```text
> R_Q(A;q) = R_S(A;q).
> ```

Unit multiplicity is load-bearing only in the singleton alternative.
Arbitrary multiplicity is harmless after the entire middle support lies on
the projective-injective wall.  Section 4 proves that in an actual module
category every singleton middle under this hypothesis is automatically
projective-injective.  Thus the corollary recovers the PI-AR algebra class;
the genuine enlargement here is the pure marked-TQ theorem and its explicit
polynomial, not a larger class of algebras.

## 1. The hybrid factor ladder is still a first-layer test

Let `D subset V` be the deleted set.  The Q wall is the set `D cap P` of
**old** deleted projectives.  For `x notin P`, write `N(x)` for its
predecessor support.

First suppose the mesh is the single copy `N(x)={mu(x)}` and `x in D`.
If `mu(x)` is absent from `D`, the restricted middle is zero, the factor translation is
removed by the zero-middle rule, and the ladder dies.  If `mu(x)` is an old
projective in `D`, the first layer has reached the wall.

It remains to check the potentially dangerous case

```text
mu(x) in D-P.                                                   (1.1)
```

Translation incidence gives the arrow

```text
tau(x) -> mu(x) -> x.
```

Now `tau(x)` belongs to `im(tau)`, hence `tau(x) notin I` and in particular
`tau(x) notin C`.  Since it is a predecessor of the nonprojective
`mu(x)`, condition `(H)` forces the mesh at `mu(x)` to be one copy of one
predecessor:

```text
N(mu(x))={tau(x)}.                                              (1.2)
```

The second ladder layer therefore vanishes in both factor states:

```text
tau(x) in D:      (tau(x)-tau(x))_+ = 0;
tau(x) notin D:   both the restricted middle and factor-tau term are 0.
```

This explicitly rules out a singleton ladder feeding into a non-singleton
PI-supported mesh.  It is the point at which the projective-**injective**
hypothesis on that support, rather than merely projectivity, is used.

Next suppose `x` has a non-singleton PI-supported mesh.  Then

```text
N(x) subset C,       with arbitrary positive multiplicities.   (1.3)
```

If `D cap N(x)` is nonempty, the first layer already meets the old
projective wall.  If it is empty, the restricted middle is zero and the
ladder dies.  Consequently

```text
D is Q-good iff, for every x in D-P,

  unit singleton x:  mu(x) belongs to D cap P;
  PI-supported x:    D cap N(x) is nonempty.                    (1.4)
```

There is no hidden later positive-part propagation: the singleton case
cancels at layer two, and the PI-supported case either hits the wall at layer
one or has zero middle.  Applying the same argument to the reversed TQ gives
the dual criterion.  Exact translation incidence identifies the reversed
successor support at `tau(x)` with the same set `N(x)`.

## 2. Exact deleted-set polynomial after conditioning on `C`

Let

```text
S = {x notin P : its total predecessor multiplicity is 1},
B = {x notin P : it is not in S}.
```

By `(H)`, every endpoint in `B` has predecessor support contained in `C`.

For any vertex `r`, put

```text
d_r = #{x in S : mu(x)=r}.                                    (2.1)
```

Only `d_r` with `r in P` enters the Q count.  For `T subset C`, define

```text
b(T) = #{x in B : N(x) cap T is nonempty},

H_C(t) = sum_(T subset C)
           t^|T| (1+t)^( sum_(c in T) d_c + b(T) ).             (2.2)
```

Here `T=D cap C`.  Once `T` is fixed:

1. every singleton endpoint rooted at a `c in T` is independently present
   or absent from `D`;
2. a PI-supported endpoint is independently present or absent exactly when
   its `C`-neighborhood meets `T`;
3. all other endpoints of these two kinds are forced absent.

This proves the central factor `(2.2)`.  A root `p in P-C` and its singleton
leaves form an independent block.  If `p` is absent then all leaves are
forced absent; if `p` is present then its leaves are arbitrary.  Thus the
deleted-size polynomial on the Q side is exactly

```text
F_Q(t)
 = H_C(t) product_(p in P-C) (1+t(1+t)^d_p).                    (2.3)
```

Singleton endpoints whose root is not projective are forced absent and
contribute `1`.  Formula `(2.3)` accounts for every vertex exactly once.
In particular, a projective `p=tau(x)` belonging to the reverse variable of
a PI-supported mesh is free on the Q side, as it must be; on the S side it is
paired with the constrained PI-supported endpoint while `x` supplies the
corresponding free injective boundary variable.

On the S side put

```text
e_i = #{x in S : mu(x)=i},              i in I.                 (2.4)
```

The S leaf corresponding to such an `x` is the vertex `tau(x)`, whose
successor support is `{i}`.  For `c in C`, the Q leaf `x` and S leaf
`tau(x)` have the same root `c`, so

```text
e_c=d_c                         rootwise for every c in C.       (2.5)
```

PI-supported variables are paired as `x <-> tau(x)` and have the identical
clause `N(x) cap T != empty`.  Therefore the S central factor is literally
the same `H_C(t)`, and

```text
F_S(t)
 = H_C(t) product_(i in I-C) (1+t(1+t)^e_i).                    (2.6)
```

It remains only to compare the non-`C` boundary degrees.

## 3. Singleton sigma strings pair the remaining boundary degrees

For an arrow `a:u->v` with nonprojective target, define

```text
sigma(a)=(tau(v)->u).                                          (3.1)
```

Distinguish parallel arrow copies.  Exact incidence lets us choose the
pairings in `(3.1)` so that `sigma` is a partial bijection on arrow copies;
its inverse exists precisely when `u` is noninjective.  Every component of
a partial bijection on a finite set is a finite string or a cycle.  Any
component containing an arrow with projective target has a terminal element,
so it is automatically a finite string with an initial element; injectivity
forbids a tail entering a cycle.  Thus no global acyclicity hypothesis is
needed for the boundary strings below.

An orbit containing the unit arrow from a singleton mesh contains only unit
singleton mesh arrows.  Indeed, moving forward through a nonprojective
target places some translate `tau(v) notin I` in the next predecessor
support, and moving backward places a nonprojective vertex in the preceding
support.  In either
case that vertex is outside `C`, so `(H)` forces the new mesh to be
one copy of one predecessor.  Hence a singleton sigma string cannot enter a
PI-supported mesh.

The boundary degrees off `C` are at most one.  If `p in P-C=P-I`, then
`p=tau(y)`.  Every singleton arrow `p->x` puts the nonprojective `x` in
`N(y)`; since `x notin C`, `(H)` forces `N(y)={x}`.  Thus

```text
d_p in {0,1}.                                                   (3.2)
```

Dually, let `i in I-C=I-P`.  Every singleton arrow `i->x` gives a
predecessor `tau(x) notin C` of `i`.  The mesh at the nonprojective `i` is
therefore singleton, and injectivity of `tau` shows that at most one such
`x` exists.  Thus

```text
e_i in {0,1}.                                                   (3.3)
```

If `d_p=1`, the sigma string containing the unique arrow `p->x` terminates
at the projective wall `p` and begins at an injective vertex `i`.  Its first
arrow is a singleton arrow rooted at `i`, so `e_i=1`.  This `i` cannot lie
in `C`: if it were also projective, the string would have only the two
arrows around that same projective-injective root and its terminal root
would be `i=p`, contrary to `p notin I`.  Hence `i in I-C`.

Reversing a sigma string gives the converse construction from every
positive `e_i`.  Distinct positive roots give distinct strings by
`(3.2)`--`(3.3)`.  Finally, partial injectivity of `tau` gives

```text
|P|=|I|,       hence |P-C|=|I-C|.
```

The positive roots and then the zero roots are paired, proving

```text
multiset{d_p:p in P-C}=multiset{e_i:i in I-C}.                  (3.4)
```

Equations `(2.3)`, `(2.5)`, `(2.6)`, and `(3.4)` give

```text
F_Q(t)=F_S(t).                                                  (3.5)
```

Since kept size is `|V|-|D|`, the common ladder profile is

```text
LP_Gamma(q)=q^|V| F_Q(q^(-1)),                                 (3.6)
```

which proves Theorem HSP-TQ.

## 4. Algebra passage collapses to PI-AR

For a basic representation-finite algebra over an algebraically closed
field, the Krull--Schmidt multiplicities in the middle term of the
almost-split sequence ending at `X` are the arrow multiplicities into `X`.
The hypothesis of Corollary HSP-AR therefore gives `(H)` in the AR quiver:
an indecomposable middle is one copy of one predecessor, while all
multiplicities in a PI-supported middle are allowed.  The factor-ladder
characterization is
direct-sum safe and identifies Q-good and S-good deleted sets with quotient-
closed and submodule-closed additive subcategories.  Equality `(3.5)` at
every deleted size is exactly graded OP.

There is, however, no genuinely larger algebra class hidden in this
corollary.  Take the full deleted set `D=ind A`, whose complement is the
empty quotient-closed and submodule-closed subcategory.  If `x` has a unit
singleton middle `mu(x)`, criterion `(1.4)` applied to full `D` forces

```text
mu(x) in P.
```

Applying the reversed criterion to the corresponding noninjective vertex
`tau(x)` forces the same singleton middle to lie in `I`.  Hence

```text
mu(x) in P cap I = C.                                          (4.1)
```

Thus every singleton almost-split middle allowed by `(H)` is already
projective-injective, and every nonsingleton middle is PI-supported by
hypothesis.  All almost-split middle summands are therefore
projective-injective.  Corollary HSP-AR is exactly a recovery of the PI-AR
scope proved in `2026-07-13-0623-codex-projective-injective-middle-tq-op.md`,
now seen through the larger pure polynomial mechanism.

## 5. Obstruction beyond the theorem

The proof also identifies the next obstruction sharply.  It fails as soon
as a non-singleton mesh contains a non-projective-injective predecessor.
Then a singleton sigma string can enter the off-wall support, and after factor
restriction the positive-part difference

```text
selected predecessors - translate
```

may leave a surviving term instead of either hitting `C` or cancelling.
Likewise, a repeated non-projective-injective singleton is not in either
alternative: its second layer replaces exact cancellation by a positive
multiple.  Repetitions wholly on `C` are already covered.  Controlling the
remaining propagated branching packets is not contained in the present
theorem.

No permanent computation is used as proof input.  The separate exhaustive
acyclic scratch probe reported by the campaign coordinator through six
vertices is only diagnostic and is intentionally not promoted here.

## Proposed ledger changes

None without owner instruction.  If recorded, add HSP-TQ as `proved/agent`,
with the exact finite, nonempty, unit-singleton or arbitrary-multiplicity
projective-injective-support hypotheses above.  The algebra corollary should
be recorded only as a recovery of the already proved PI-AR scope, not as a
new algebra class.
