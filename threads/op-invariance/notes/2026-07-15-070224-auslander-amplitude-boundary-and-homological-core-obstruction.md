Date: 2026-07-15T07:02:24+09:00
Agent: codex
Type: theory
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: hall-reformulations, incidence-reformulations

# Auslander amplitude boundaries and a strict homological-core obstruction

## Outcome

The Auslander-coordinate formulation has a useful derived refinement.  The two
OP families are the right- and left-amplitude-one boundaries of a common,
left/right symmetric set of **homological coordinate quotients**.  This is an
exact two-way formulation, not a proof of OP, but it exposes derived embeddings,
homological-poset incidence, and symmetric `Tor` tests that are absent from the
original closure language.

The first hoped-for theorem in that context is false: the homological coordinate
set is not the union of the two OP families.  A hand-certified state for the
hereditary fork `1 -> 2 <- 3` gives a homological coordinate quotient whose ideal
is projective on neither side.  Thus an incidence or antipode argument on the
whole homological poset would have to cancel genuine interior states and compare
the two amplitude boundaries relatively; symmetry of the ambient set alone does
not count them.

There is also a terminology correction important for route P2.  OP is about
one-sided projective idempotent coordinate ideals, not about heredity ideals in
the standard sense.  A heredity ideal has the additional radical-annihilation
condition, so the standard heredity-ideal poset is much too small.

## 1. Exact coordinate-ideal equivalence

Let `A` be a basic representation-finite finite-dimensional algebra, with right
modules throughout, and choose

```text
X = ind A,              G = direct sum_(X in X) X,
Gamma = End_A(G)^op.
```

For `E subset X`, put

```text
e_E = sum_(X in E) e_X,
I_E = Gamma e_E Gamma,
B_E = Gamma/I_E.
```

The map `E -> I_E` is an order embedding.  Indeed, `e_X in I_E` says that the
identity of `X` factors through `add E`; hence `X` is a summand of an object of
`add E`, and therefore `X in E`.  The converse is immediate.  In particular the
intrinsic coordinate weight is

```text
|E| = number of primitive e_X contained in I_E.                 (1.1)
```

Iyama's right/left rejective correspondence, translated through the opposite in
the repository convention, gives

```text
E quotient-closed
  iff E is right rejective
  iff (I_E)_Gamma is projective
  iff pd_Gamma (B_E)_Gamma <= 1;

E submodule-closed
  iff E is left rejective
  iff _Gamma I_E is projective
  iff pd_(Gamma^op) _Gamma B_E <= 1.                            (1.2)
```

This uses closure under quotients of direct sums, not just quotients of each
individual member.  The exact source checks are in
`2026-07-12-2157-codex-iyama-rejective-audit.md`, with the handedness corrected
by `2026-07-13-0131-codex-auslander-coordinate-handedness-correction.md`.
The primary source gives quotient/submodule closure versus rejectivity at
`references/items/arxiv/math-0311281v1/source/CHAIN.tex`, lines 519--538, and
the idempotent-ideal/projectivity correspondence at lines 881--916.

Consequently

```text
R_Q(A;q) = sum_{E: (I_E)_Gamma projective} q^|E|,
R_S(A;q) = sum_{E: _Gamma(I_E) projective} q^|E|.               (1.3)
```

Thus graded OP is exactly equality of the two one-sided projective coordinate-
ideal enumerators, and weak OP is their equality at `q=1`.  Conversely, every
basic Auslander algebra occurs from Auslander correspondence, so the assertion
for all representation-finite `A` is equivalent to the corresponding assertion
for all basic Auslander algebras with their primitive coordinate idempotents.

### Radical-colon form, especially for weak OP

Let `J=rad Gamma`, and let

```text
i = sum_(X injective over A) e_X,
p = sum_(X projective over A) e_X.
```

For a two-sided ideal `I`, write

```text
(I :_r J) = {x in Gamma | xJ subset I},
(I :_l J) = {x in Gamma | Jx subset I}.
```

Then

```text
soc((Gamma/I)_Gamma) = (I :_r J)/I,
soc(_Gamma(Gamma/I)) = (I :_l J)/I.                             (1.4)
```

The Auslander socle criterion says that a module has projective dimension at
most one precisely when its socle does.  Under
`Gamma=End_A(G)^op=End_(A^op)(DG)`, the low-projective-dimension right simples
are exactly the vertices indexed by injective `A`-modules; on the left they are
the vertices indexed by projective `A`-modules.  This translates (1.2) into

```text
E is quotient-closed
  iff (I_E :_r J)(1-i) subset I_E;

E is submodule-closed
  iff (1-p)(I_E :_l J) subset I_E.                              (1.5)
```

The socle theorem is checked in
`references/items/arxiv/1608.01239v1/source/main.tex`, lines 112--122 and
202--223; the opposite-ring vertex translation above is the step that fixes the
old side-label ambiguity.  Therefore weak OP is exactly

```text
#{E | (I_E :_r J)(1-i) subset I_E}
  = #{E | (1-p)(I_E :_l J) subset I_E}.                         (1.6)
```

This is target-equivalent, but it is not being discarded for that reason: the
colon form and the derived form below supply genuinely different tools.

## 2. The common homological coordinate core

Define

```text
H_coord(Gamma)
  = {E subset X | Gamma -> B_E is a homological ring epimorphism}
  = {E subset X | Tor_j^Gamma(B_E,B_E)=0 for all j>0}.          (2.1)
```

Because `I_E^2=I_E`, one always has
`Tor_1^Gamma(B_E,B_E)=I_E/I_E^2=0`.  Since an Auslander algebra has global
dimension at most two, (2.1) is equivalently the single symmetric test

```text
Tor_2^Gamma(B_E,B_E)=0.                                        (2.2)
```

### Lemma 2.1 (one-sided projectivity lies in the homological core)

For every coordinate state `E`, either of the conditions

```text
(I_E)_Gamma projective,       _Gamma(I_E) projective
```

implies `E in H_coord(Gamma)`.

**Proof.**  If `(I_E)_Gamma` is projective, then

```text
0 -> I_E -> Gamma -> B_E -> 0
```

is a projective resolution of the right module `B_E`.  Tensoring with the left
module `B_E` gives `I_E tensor_Gamma B_E = I_E/I_E^2=0`; hence all positive
`Tor` groups vanish.  The proof from left projectivity is the same, using the
left resolution.  This also proves the assertion without invoking any stronger
stratifying-ideal theorem.  QED

Thus the two OP families are boundary strata in one symmetric ambient set:

```text
partial_r H = {E in H_coord | pd_Gamma (B_E)_Gamma <= 1},
partial_l H = {E in H_coord | pd_(Gamma^op) _Gamma B_E <= 1},   (2.3)

R_Q(A;q) = sum_(E in partial_r H) q^|E|,
R_S(A;q) = sum_(E in partial_l H) q^|E|.                        (2.4)
```

Equivalently, `H_coord` parametrizes coordinate quotient embeddings whose
restriction functor is fully faithful on derived categories, while
`partial_r H` and `partial_l H` impose right or left Tor-amplitude at most one.
This is the exact two-way **amplitude-boundary formulation** of OP/weak OP.

### Why these are not “heredity ideals”

In standard terminology, a heredity ideal `H` must be idempotent, projective on
one specified side, and satisfy `H J(Gamma) H=0`; see
`references/items/papers/tsukamoto-strongly-qh-algebras-and-rejective-subcategories/source/main.tex`,
lines 279--294.  The OP family has no radical-annihilation requirement.  For
example, the top coordinate state has `I_X=Gamma` and is counted on both OP
sides, whereas `Gamma J(Gamma) Gamma=J(Gamma)` is nonzero whenever `Gamma` is
nonsemisimple.  Hence neither the standard heredity-ideal poset nor heredity
chains enumerate the states in (1.3).  The correct objects are one-sided
projective idempotent coordinate ideals, or the amplitude boundaries (2.3).

## 3. A3 fork: the homological core has genuine interior

Let `A=kQ` for

```text
Q: 1 -> 2 <- 3.
```

Write `P_1,P_2,P_3` for the indecomposable projectives.  Here `P_2=S_2`, and
the other indecomposables are `S_1,S_3,I_2`.  The Auslander mesh quiver for
`Gamma=End_A(G)^op` has arrows

```text
P_2 -> P_3,        P_2 -> P_1,
P_3 -> I_2,        P_1 -> I_2,
I_2 -> S_1,        I_2 -> S_3,                              (3.1)
```

and minimal mesh relations, up to nonzero scalar choices,

```text
(P_3 -> I_2 -> S_1) = 0,
(P_1 -> I_2 -> S_3) = 0,
(P_2 -> P_3 -> I_2) + (P_2 -> P_1 -> I_2) = 0.                (3.2)
```

Take the coordinate subset

```text
E = {P_1, P_3, I_2}.                                         (3.3)
```

The quotient `B_E` retains precisely the three vertices

```text
{P_2,S_1,S_3}.
```

There are no arrows between these vertices, so `B_E` is isomorphic to `k^3`.
Moreover, no relation in (3.2) has both its starting and ending vertex among
the retained three.  Therefore, for the three corresponding simple
`Gamma`-modules `T_u,T_v`,

```text
Ext_Gamma^1(T_u,T_v)=Ext_Gamma^2(T_u,T_v)=0.
```

All higher Ext groups vanish because `gl.dim Gamma <= 2`.  Since every
`B_E`-module is semisimple, restriction along `Gamma -> B_E` preserves all Ext
groups and is fully faithful on derived categories.  Hence

```text
E in H_coord(Gamma).                                          (3.4)
```

On the other hand, `P_1` has quotient `S_1`, which is not in `E`; thus `E` is
not quotient-closed.  It also has submodule `S_2=P_2`, which is not in `E`;
thus `E` is not submodule-closed.  By (1.2),

```text
(I_E)_Gamma is not projective,       _Gamma(I_E) is not projective. (3.5)
```

Equations (3.4)--(3.5) prove the strict containment

```text
partial_r H union partial_l H  proper-subset  H_coord(Gamma)   (3.6)
```

already on the mandatory hereditary A3 fork.  This proof is intrinsic to the
displayed mesh presentation and does not depend on a bounded census.

## 4. Route assessment and literature audit

The reformulation has real leverage: homological epimorphisms and
`k`-idempotency provide a left/right symmetric ambient poset, derived
restriction, and a single `Tor_2` test.  It is not a mere renaming of (1.6).
However, (3.6) refutes the simplest independent lemma that would have made the
ambient symmetry count the OP states.  A viable incidence/Hall-antipode theorem
must now be **relative to the two amplitude boundaries**, with signed
cancellation of interior homological states; an antipode of the whole ambient
poset is blind to the distinction.

Targeted primary-source searches checked Iyama's rejective correspondence,
Li--Zhang's socle criterion, the homological `k`-idempotent framework, and
Tsukamoto's strongly quasi-hereditary/rejective-chain results.  No theorem was
located that equates the numbers, or rank enumerators, of the two amplitude-one
coordinate boundaries of an arbitrary Auslander algebra.  Tsukamoto's source
also confirms why ordinary heredity-chain machinery is narrower: the defining
extra condition is at lines 279--294, while the paper's global-dimension and
Auslander/Nakayama chain statements are at lines 245--256 and 1298--1315.

No new statewise bijection is asserted.  The obstruction itself is on the A3
fork.  The ledger's D4 coordinate-flag mismatch, A3/D4 colon-nullity mismatch,
bordered-Jacobi A3 zero obstruction, and Hall-antipode support failures continue
to rule out upgrading (2.4) to an inclusion-poset duality, a statewise transpose,
a principal-minor orientation rule, or a direct Hall antipode.

Correctness status:

- (1.2) is literature-audited with the corrected repository handedness;
- Lemma 2.1, the amplitude-boundary formulation, the heredity terminology
  correction, and the A3 strict-containment proof are `proved/agent`;
- graded OP and weak OP remain open.

## Proposed ledger changes

- Record the exact P2 amplitude-boundary formulation (2.3)--(2.4), together
  with the handed colon criteria (1.5)--(1.6).  This equivalent formulation is
  active because it exposes the symmetric homological-coordinate poset and
  derived/Tor machinery.
- Replace “hereditary coordinate ideals” in the P2 route by “one-sided
  projective idempotent coordinate ideals”; standard heredity ideals impose
  `H J(Gamma) H=0` and do not enumerate OP states.
- Record the proved A3 obstruction (3.3)--(3.6): the homological coordinate
  core strictly contains the union of the right/left amplitude-one boundaries.
  Thus whole-poset homological incidence symmetry is insufficient; only a
  relative signed boundary identity remains viable.
- Record that the targeted L1 audit found no existing aggregate boundary-count
  theorem.  Leave graded OP and weak OP open.
