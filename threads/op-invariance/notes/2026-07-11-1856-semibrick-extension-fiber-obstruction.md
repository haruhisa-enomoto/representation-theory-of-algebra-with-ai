Date: 2026-07-11 18:56 JST
Agent: codex
Type: proof

# Extension closure has exact semibrick interval fibers, but the paired fiber identity fails in hereditary A3

## Outcome

There is a clean, field-independent decomposition of both OP profiles through
extension closure.  If `S` is a semibrick, put

```text
T(S) = Filt(Fac S),        F(S) = Filt(Sub S).
```

For a representation-finite algebra, semibricks index the torsion classes by
`S -> T(S)` and the torsion-free classes by `S -> F(S)`.  The corresponding
extension-closure fibers are exactly the lattice intervals

```text
{C in L_Q : Filt(C)=T(S)} = [Fac S, T(S)] in L_Q,       (0.1)
{D in L_S : Filt(D)=F(S)} = [Sub S, F(S)] in L_S.       (0.2)
```

Consequently

```text
R_Q(A;q) = sum_S  sum_{C in [Fac S,T(S)]} q^|C|,
R_S(A;q) = sum_S  sum_{D in [Sub S,F(S)]} q^|D|.        (0.3)
```

This is the strongest natural same-semibrick fiber formulation.  Its hoped-for
termwise identity is false already for the hereditary zigzag `A3`.  For

```text
A = k(1 -> 2 <- 3),       S={M[1,3]},
```

one has

```text
Fac S = T(S) = {S_1,S_3,M[1,3]},
Sub S = F(S) = {S_2,M[1,2],M[2,3],M[1,3]}.
```

Thus both fibers are singletons, but their rank polynomials are respectively
`q^3` and `q^4`.  Even the bottom ranks `|Fac S|` and `|Sub S|` need not agree.
This kills the semibrick-paired fiber route at first contact.  Summing (0.3)
after this failure is exactly OP again; it is not an independent reduction.

The earlier note `2026-07-11-1815-weakop-bilinear-structure.md` had already
refuted the coarser torsion-pair fiber-size multiset on `A3`, `D4`, lollipop,
and crossing controls.  The result here identifies the exact interval fibers
and tests the more promising same-semibrick pairing, which is different from
pairing a torsion class with its Hom-orthogonal torsion-free class.

## 1. Extension closure maps quotient closure to torsion closure

Let `C` be quotient-closed and let `X` have a finite `C`-filtration

```text
0=X_0 subset X_1 subset ... subset X_r=X.
```

For an epimorphism `X -> Y`, put `Y_i=im(X_i -> Y)`.  Then
`Y_i/Y_{i-1}` is a quotient of `X_i/X_{i-1}`.  It therefore belongs to
`add C`.  Hence `Y` is again `C`-filtered.  Since `Filt(C)` is extension
closed by construction, it is a torsion class.  This proves that

```text
pi_Q : L_Q -> tors A,       C |-> Filt(C)              (1.1)
```

is a surjective closure map.  It is surjective because a torsion class is
itself quotient- and extension-closed.

Dually, if `D` is submodule-closed and `Y subset X` with `X` filtered by
`D`, then `Y_i=Y intersect X_i` has factors which are submodules of the
successive factors of `X`.  Thus

```text
pi_S : L_S -> torf A,       D |-> Filt(D)              (1.2)
```

is the dual surjective closure map.

These statements use quotients and submodules of arbitrary direct sums via
the additive categories `Fac S` and `Sub S`; no single-indecomposable
quotient approximation is being used.

## 2. Exact-simple lemma for a semibrick

Regard a torsion or torsion-free class as an exact category with the exact
sequences inherited from `mod A`.  Call a nonzero indecomposable `E` an
*extension atom* if it admits no exact sequence

```text
0 -> X -> E -> Y -> 0
```

with both `X` and `Y` nonzero objects of the class.

### Lemma 2.1

Every member of a semibrick `S` is an extension atom of `T(S)` and of
`F(S)`.

### Proof on the torsion side

Suppose

```text
0 -> X -> S_0 -> Y -> 0
```

has `S_0 in S` and nonzero `X,Y in T(S)`.  A filtration of `X` by objects
of `Fac S` has a first nonzero term `X_1 in Fac S`.  Some `S' in S` maps
nontrivially onto a submodule of `X_1`, so composition gives a nonzero map

```text
S' -> X_1 -> X -> S_0.
```

If `S'` is not isomorphic to `S_0`, this contradicts Hom-orthogonality of
the semibrick.  If it is isomorphic, the composite is a nonzero endomorphism
of the brick `S_0`, hence invertible; but its image lies in the proper
submodule `X`.  This is again impossible.  Therefore `S_0` is an extension
atom of `T(S)`.

### Dual proof

If `Y` is a nonzero object of `F(S)`, take the last factor of a
`Sub S`-filtration of `Y`.  That factor embeds into a finite sum of members
of `S`.  Composing

```text
S_0 -> Y -> (last factor) -> direct-sum(S)
```

produces a nonzero map from `S_0` to some `S' in S`.  Hom-orthogonality
forces `S'=S_0`, while the nonzero kernel `X` prevents the resulting
endomorphism from being invertible.  This proves the assertion for `F(S)`.

## 3. Proof of the interval-fiber theorem

Let `C in L_Q` satisfy `Filt(C)=T(S)`.  Each `S_0 in S` has a
`C`-filtration.  Lemma 2.1 forces that filtration to have one nonzero factor;
otherwise its penultimate term and last quotient would decompose `S_0` as a
nontrivial extension inside `T(S)`.  Hence `S subset C`.  Quotient closure
then gives

```text
Fac S subset C subset T(S).                            (3.1)
```

Conversely, if a quotient-closed `C` satisfies (3.1), then

```text
T(S)=Filt(Fac S) subset Filt(C) subset Filt(T(S))=T(S).
```

Thus equality holds and (0.1) follows.  The proof of (0.2) is the exact
dual: Lemma 2.1 forces `S subset D`, and submodule closure forces
`Sub S subset D`.

For completeness, the semibrick indexing can also be recovered directly in
finite representation type.  Every object of a torsion class has a
filtration by its extension atoms, by induction on module length.  Among the
finitely many indecomposable atoms, retain those which admit no proper
epimorphism from another atom.  A nonzero map between two atoms is epic:
its image and cokernel both lie in the quotient-closed class, so atomicity of
the target forces the cokernel to vanish.  Therefore the retained maximal
atoms form a semibrick; every atom is their quotient, and the torsion class
is `Filt(Fac S)`.  Lemma 2.1 and the same argument recover `S` as precisely
these quotient-maximal atoms, proving uniqueness.  Dually, a torsion-free
class is recovered from the atoms maximal under embeddings, giving
`Filt(Sub S)`.  This is the usual left/right finite semibrick correspondence,
but no tau-tilting theorem is needed in the representation-finite case.

Applying the two fiber partitions and using their common semibrick index set
gives (0.3).

## 4. The hereditary A3 obstruction in detail

For right modules over `k(1 -> 2 <- 3)`, write

```text
M=M[1,3]=(k -> k <- k).
```

The module `M` is a brick, so `{M}` is a semibrick.  Its only indecomposable
factors generated by arbitrary finite direct sums are `S_1`, `S_3`, and
`M` itself.  Indeed, `M/S_2 = S_1 direct-sum S_3`, while every map from
`M` to `S_2`, `M[1,2]`, or `M[2,3]` is zero.  Hence

```text
Fac M={S_1,S_3,M}.
```

Its indecomposable submodules are exactly

```text
Sub M={S_2,M[1,2],M[2,3],M}.
```

The first class is extension-closed.  In the second, the only relevant
nontrivial extension among its indecomposable generators is represented by

```text
0 -> S_2 -> M[1,2] direct-sum M[2,3] -> M -> 0,
```

whose middle term remains in the class.  A direct check against the six
indecomposables therefore gives `T({M})=Fac M` and `F({M})=Sub M`.  Equations
(0.1)--(0.2) make both fibers singletons and give the defect

```text
Phi_Q({M};q)-Phi_S({M};q)=q^3-q^4.                    (4.1)
```

As a finite audit, exact Hom/Ext enumeration over `GF(2)` finds all fourteen
semibricks, all fourteen torsion classes, and all fourteen torsion-free
classes.  The two semibrick maps are bijective, every one of the 28 fibers
is the interval predicted by (0.1)--(0.2), and five of the fourteen paired
rank polynomials differ.  With the deterministic module names

```text
(S_3,S_2,M[2,3],S_1,M[1,2],M),
```

the five Q-minus-S defects are

```text
{M}:                         q^3-q^4,
{S_3,M[1,2]}:               -q^5,
{M[2,3],S_1}:               -q^5,
{M[2,3],M[1,2]}:             q^5-q^3,
{S_1,S_2,S_3}:               q^4+q^5.
```

They sum to zero, as hereditary OP requires, but only by a five-state
migration.  There is no same-semibrick equality, no rank shift common to the
fibers, and no pairwise sign-reversing involution on the nonzero defects.
After (4.1), asking merely for the sum of all defects in (0.3) to vanish is
the original OP statement.

## Route verdict

Extension closure does expose a canonical and exact internal geometry: the
fibers are semibrick-bounded intervals in `L_Q` and `L_S`.  It does not expose
the needed symmetry.  The smallest branching hereditary control already
moves one indecomposable between the paired bottom ranks (`3` versus `4`),
and the full `A3` cancellation uses five semibricks.  Tau-tilting mutation or
torsion/torsion-free duality supplies the common indexing set but not the
rank-preserving interval identity.

This route should be reopened only with an independently defined operator
which mixes several semibricks and proves a local cancellation relation.
Merely postulating cancellation of the sum in (0.3) is OP-equivalent.

## Proposed ledger changes

- Record the field-independent interval-fiber theorem (0.1)--(0.2) as
  `proved/agent`: extension closure partitions `L_Q` and `L_S` into intervals
  indexed by the common semibrick set.
- Record the same-semibrick fiber identity as refuted already by hereditary
  `A3`, with the singleton-brick witness `{M[1,3]}` giving `q^3` versus
  `q^4`.
- Mark the extension-closure/semibrick route blocked as a direct OP mechanism:
  after the termwise failure, equality of the total sums (0.3) is exactly OP.

## Computational-scope audit addendum

The fourteen-semibrick enumeration and five-defect list in Section 4 came
from a session scratch probe and have no paired permanent computation
artifacts.  They are therefore only a diagnostic, not a recorded
`verified-computationally` claim.  None of the theorem or route verdict
depends on that list.  The certified obstruction is the field-independent
hand calculation for the singleton semibrick `{M[1,3]}`, which proves directly
that the two interval fibers are the singletons of weights `q^3` and `q^4`.

## Proposed ledger changes (audit scope)

- For the refutation, record only the hand-proved `q^3-q^4` singleton witness.
  Treat the five-defect list as scratch diagnostic context unless it is later
  promoted with paired artifacts.

## Computational-provenance addendum

The fourteen-semibrick enumeration and the displayed five-defect list were a
non-load-bearing scratch audit and are not proposed as a separately certified
computational result.  The interval theorem and the route obstruction rely
only on the field-independent proofs above and the explicit hand calculation
for the singleton semibrick `{M[1,3]}`, which already gives `q^3-q^4`.
