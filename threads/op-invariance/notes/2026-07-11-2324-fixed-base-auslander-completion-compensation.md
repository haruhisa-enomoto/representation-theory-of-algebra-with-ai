Date: 2026-07-11 23:24 JST
Agent: codex
Type: proof

# The defective four-vertex ring has a unique fixed-base Auslander completion, and it compensates

## Outcome

Let

```text
Delta = k(0 -a-> 1 -b-> 2, 1 -c-> 3)/(ab,ac)
```

over an algebraically closed field, and use right modules.  This is the
global-dimension-two non-Auslander witness whose right- and left-projective
coordinate-ideal profiles differ.

There are two exact obstructions to repairing it while retaining it in the
natural way.

1. Every bound algebra with the same ordinary quiver, obtained by deforming
   which of the two length-two paths vanish, has dominant dimension zero.
2. In the fixed Morita--Tachikawa class, there is no choice of completion.  If
   `Gamma` is basic with `gldim Gamma <= 2 <= domdim Gamma` and, on the chosen
   left/right side, its minimal faithful projective-injective corner is
   `Delta`, then classical Auslander correspondence forces

   ```text
   Gamma is Morita equivalent to End_Delta(G),
   G = direct-sum(ind Delta).
   ```

   The algebra `Delta` has eight indecomposables, so this completion adds
   exactly four primitive coordinates; no completion adding only one, two, or
   three coordinates exists in this fixed-base class.

The unique completion does **not** retain the coordinate defect.  Writing
`E=End_Delta(G)` (without an opposite, so that `Delta=eEe` and quotient
closure is the right-projective side), one gets

```text
R_right(E;q)=R_left(E;q)
 =[2]_q [3]_q^2 [4]_q
 =1+4q+9q^2+14q^3+16q^4+14q^5+9q^6+4q^7+q^8.
```

More sharply, restrict to the four coordinates corresponding to the
indecomposable projective `Delta`-modules.  The two profiles there are

```text
R_right^proj(E;q) = (1+q)^2,
R_left^proj(E;q)  = (1+q)^2+q^3.                         (0.1)
```

Thus the original `12 versus 10` defect is not inherited even on the old
coordinates: after imposing projectivity in the completed algebra it reverses
to `4 versus 5`.  The states involving at least one of the four new
coordinates compensate exactly:

```text
R_right^new(E;q)-R_left^new(E;q)=q^3.                   (0.2)
```

This closes the direct ``Auslanderize the defective ring'' construction in
the fixed-base sense.  It does not rule out embedding `Delta` as an arbitrary
non-Morita--Tachikawa corner of some unrelated Auslander algebra.

The repository convention `Gamma=End(G)^op` swaps the words left and right in
this note; every equality, inequality, and compensation statement is
unchanged.

## 1. The original defect by a path-basis calculation

For `C subset {0,1,2,3}`, put `J_C=Delta e_C Delta`.  Since all paths of
length two vanish, `J_C` is spanned by the selected vertex idempotents and by
an arrow exactly when at least one of its endpoints is selected.

Decompose on the right by sources.  The only potentially nonprojective piece
occurs when `1 in C` but `0 notin C`: then

```text
e_0 J_C = k a isomorphic to S_1,
```

which is not projective.  Every other source piece is a projective or a sum
of the simple projectives `S_2,S_3`.  Hence

```text
J_C right-projective  <=>  1 in C implies 0 in C.       (1.1)
```

On the left, decompose by targets.  If `1 in C` and `2 notin C`, the target-2
piece is `k b`, the nonprojective left simple at vertex 1; the target-3 piece
behaves similarly.  These are the only obstructions.  Therefore

```text
J_C left-projective  <=>  1 in C implies {2,3} subset C. (1.2)
```

Equations (1.1)--(1.2) give, independently of the earlier machine witness,

```text
R_right(Delta;q)
 =(1+q)^2(1+q+q^2)
 =1+3q+4q^2+3q^3+q^4,

R_left(Delta;q)
 =(1+q)((1+q)^2+q^3)
 =1+3q+3q^2+2q^3+q^4.                                (1.3)
```

Thus `R_right-R_left=q^2+q^3`.

## 2. No same-quiver deformation has positive dominant dimension

Keep the ordinary quiver and allow an arbitrary admissible ideal.  Its only
length-two paths are `ab` and `ac`, and they have different endpoints.  If a
linear combination of them belongs to the ideal, multiplication by `e_2` and
`e_3` separates its two terms.  Consequently there are only four relation
choices:

```text
none, (ab), (ac), (ab,ac).                              (2.1)
```

The sink simples `S_2,S_3` are projective.  Their injective envelopes are

```text
I_t=D(Delta e_t),
```

whose composition factors are `S_1,S_t` if the path `0->1->t` is killed and
`S_0,S_1,S_t` if it is live.  Compare with the indecomposable projectives:

```text
P_0: S_0,S_1 and all live sink factors,
P_1: S_1,S_2,S_3,
P_2=S_2,  P_3=S_3.                                    (2.2)
```

If both length-two paths are live, neither `I_2` nor `I_3` has the factor
multiset of a projective.  If exactly one path is live, the injective on that
branch can coincide with `P_0`, but the injective on the killed branch has
factors `S_1,S_t` and is nonprojective.  If both paths are killed, both are
nonprojective.  In every case the injective envelope of the regular right
module has a nonprojective summand.  Hence

```text
domdim Delta_(relation choice)=0                       (2.3)
```

for all four deformations (2.1).

## 3. Fixed-base completion rigidity

Here ``fixed base'' means that the chosen idempotent `e` gives the minimal
faithful projective-injective module on the chosen side of `Gamma` and
`e Gamma e isomorphic to Delta`.  Equivalently, replace `Gamma` by its
opposite if necessary and use the usual right-module Morita--Tachikawa
convention.  This hypothesis is essential: an arbitrary corner is not the
inverse datum in Morita--Tachikawa correspondence.  For
`E=End_Delta(G)`, the idempotent belonging to the projective generator
`Delta` is the corresponding corner in the convention used in this note;
the right-handed convention uses the opposite/injective-generator corner.

Morita--Tachikawa correspondence writes every algebra of dominant dimension
at least two as

```text
Gamma is Morita equivalent to End_Delta(M)
```

for a generator-cogenerator `M`, with `Delta=e Gamma e` as the recovered
base.  The global-dimension-two part of classical Auslander correspondence
says that

```text
gldim End_Delta(M) <= 2  <=>  add M = mod Delta.       (3.1)
```

One quick proof uses Auslander's relative-dimension criterion: for a
generator-cogenerator `M`, `gldim End(M) <= n+1` is equivalent to every
module `X` admitting a Hom-exact `add M` resolution

```text
0 -> M_n -> ... -> M_1 -> X -> 0.
```

For `n=1` this is `0 -> M_1 -> X -> 0`, so `X` itself belongs to `add M`.
Conversely, if every module belongs to `add M`, the kernel attached to any
projective presentation of an `End(M)`-module is again representable by an
object of `add M`, giving projective dimension at most two.  This proves
(3.1).  It is the standard `gldim <= 2 <= domdim` characterization of
Auslander algebras.  Equivalently,
the finite additive category reconstructed from the projectives of `Gamma`
is abelian, and under the fixed Morita--Tachikawa base it is all of
`mod Delta`, not a proper generator-cogenerator subcategory.  Thus a basic
`M` is the basic additive generator `G`, unique up to isomorphism.  This proves
the asserted uniqueness of the fixed-base completion.

The classical input was checked against Maurice Auslander,
*Representation Dimension of Artin Algebras*, Queen Mary College Mathematics
Notes (1971).  The local extraction
`references/derived/text/auslander-representation-dimension-artin-algebras.txt`,
lines 3802--3829, gives the dominant-dimension-two reconstruction as an
endomorphism algebra of a generator-cogenerator; lines 3894--3907 show that
adding global dimension at most two identifies the recovered module category
with the projectives of `Gamma`, which is the fixed-base additive-generator
conclusion used above.  Opposites in that source agree with the handedness
caveat in the Outcome.

For completeness, the indecomposables of `Delta` can be read directly from
its radical-square-zero separated diagram.  Besides the four simples, there
are exactly

```text
P_0: top S_0, soc S_1,
M_2: top S_1, soc S_2,
M_3: top S_1, soc S_3,
P_1: top S_1, soc S_2 direct-sum S_3.                  (3.2)
```

Indeed the two nontrivial separated components are of types `A_2` and `A_3`:
the `A_2` component contributes `P_0`, and the `A_3` fork contributes
`M_2,M_3,P_1`; the remaining mixed roots do not exist.  Hence

```text
|ind Delta|=8.                                         (3.3)
```

The four indecomposable projectives already give the corner `Delta`; (3.3)
shows that its basic Auslander completion necessarily adds the four
nonprojective coordinates `S_0,S_1,M_2,M_3`.

## 4. Why corner projectivity is not preserved

Let `C` contain only the four projective modules
`P_0,P_1,P_2=S_2,P_3=S_3`.  Under the trace-ideal dictionary for
`E=End_Delta(G)`,

```text
E e_C E right-projective <=> add C is quotient-closed in mod Delta,
E e_C E left-projective  <=> add C is submodule-closed in mod Delta. (4.1)
```

This is stronger than projectivity of the corner ideal
`Delta e_C Delta`, which tests the corresponding rejective condition only
inside the projective category.

On the quotient side, selecting `P_0` forces its nonprojective quotient
`S_0`, and selecting `P_1` forces its nonprojective quotient `S_1`.
Therefore a quotient-closed class supported only on projectives is an
arbitrary subset of `{P_2,P_3}`.  Its profile is `(1+q)^2`.

On the submodule side, selecting `P_0` forces the nonprojective submodule
`S_1`.  Selecting `P_1` forces both `P_2` and `P_3`.  Conversely

```text
add(P_1 direct-sum P_2 direct-sum P_3)
```

is submodule-closed, including under submodules of arbitrary direct sums.
Indeed a submodule of `P_1^m+P_2^r+P_3^s` is described by a subspace `U` at
vertex 1 and subspaces at vertices 2 and 3 containing the two copies of `U`.
Choosing complements decomposes it as a sum of copies of `P_1,P_2,P_3`.
Thus the projective-only submodule-closed states are the four subsets of
`{P_2,P_3}` and the additional state `{P_1,P_2,P_3}`.  This proves (0.1)
without a single-module closure shortcut.

For example, the corner state `{0}` satisfies (1.1), so
`Delta e_0 Delta` is right-projective.  Its completed ideal is not:
`P_0 -> S_0` exposes a quotient which was invisible inside `proj Delta`.
This is the concrete point where defect preservation fails.

## 5. Exact compensation in the unique completion

The full closure systems can also be counted by hand, so the compensation
does not rely on a generic census.  Order the eight indecomposables as in
(3.2), together with the simples.  The complete nontrivial quotient-forcing
rules are

```text
P_0 -> S_0,
P_1 -> M_2, M_3, S_1,
M_2 -> S_1,
M_3 -> S_1.                                           (5.1)
```

No direct sum of proper sources generates `P_0,P_1,M_2`, or `M_3`: a map
which is nonzero on the top must respect every outgoing branch.  Thus (5.1)
is complete.  The component `{P_0,S_0}` contributes `[3]_q`, the simples
`S_2,S_3` are free, and the component `{S_1,M_2,M_3,P_1}` contributes

```text
P_4(q)=1+q+2q^2+q^3+q^4.                              (5.2)
```

Hence

```text
R_right(E;q)=[3]_q (1+q)^2 P_4(q).                    (5.3)
```

The complete submodule-forcing rules are

```text
P_0 -> S_1,
P_1 -> S_2,S_3,
M_2 -> S_2,
M_3 -> S_3,
{M_2,M_3} -> P_1.                                    (5.4)
```

The last rule is genuinely a direct-sum rule: `P_1` embeds diagonally into
`M_2 direct-sum M_3`, while it embeds into neither summand.  Conversely the
branch equations rule out every further joint embedding, so (5.4) is
complete.  The chain `{P_0,S_1}` contributes `[3]_q`, `S_0` is free, and the
remaining five-variable component contributes

```text
H_5(q)=1+2q+3q^2+3q^3+2q^4+q^5=[3]_q[4]_q.           (5.5)
```

The elementary local identity

```text
(1+q)P_4(q)=[3]_q[4]_q                               (5.6)
```

now gives

```text
R_right(E;q)
 =[3]_q(1+q)^2P_4(q)
 =[2]_q[3]_q^2[4]_q
 =[3]_q(1+q)H_5(q)
 =R_left(E;q).                                        (5.7)
```

This is the same Boolean-factor migration shape seen in the chiral-mesh
controls, here derived inside the canonical completion of the defective ring.
Subtracting the projective-only profiles (0.1) from the common polynomial
(5.7) proves (0.2).  At `q=1`, the right/left counts using at least one new
coordinate are `68` and `67`; their one-state excess exactly cancels the
`4` versus `5` old-coordinate deficit.

## 6. Route verdict

The dominant-dimension hypothesis does not perturb the four-vertex defect
slightly.  In its natural fixed-base realization it forces four new objects,
changes which old coordinate ideals are projective, reverses the restricted
defect, and then cancels it by the local identity (5.6).

Therefore a counterexample cannot be obtained by:

1. changing only the two quadratic relations on the same quiver; or
2. choosing a smaller or different `gldim <= 2 <= domdim` completion with
   `Delta` as its Morita--Tachikawa base.

A continuation must instead make `Delta` an arbitrary nonminimal corner of a
different Auslander algebra, where fixed-base uniqueness no longer applies,
and then prove that the full coordinate-ideal defect survives the additional
states.  No such construction is supplied here, and no OP or weak-OP
counterexample is claimed.

## Adversarial audit

1. **Handedness:** the note deliberately uses `E=End_Delta(G)`, not the
   repository's usual opposite.  The corner is literally `Delta`, and Q is
   the right-projective side.  Passing to `E^op` swaps labels only.
2. **Direct sums:** the only nonunary rule is displayed explicitly in (5.4),
   and Section 4 proves closure of the projective-only S-state under arbitrary
   direct sums.
3. **Dominant-dimension scope:** uniqueness is asserted only when `Delta` is
   the minimal faithful projective-injective, hence Morita--Tachikawa, corner.
   Arbitrary corner embeddings remain open.
4. **No census:** the eight indecomposables, both forcing systems, both old
   coordinate restrictions, and the compensation polynomial are derived by
   hand.  A scratch QPA/Horn probe independently returned the same profile
   and the same `4/5` restricted counts, but it is not evidence needed by the
   proof.
5. **Campaign scope:** this is a construction obstruction for one natural
   completion class, not a theorem for all representation-finite algebras.

## Proposed ledger changes

- Record as a blocked direct-counterexample route: the four-vertex defective
  ring has no positive-dominant-dimension deformation on the same quiver, and
  its fixed Morita--Tachikawa `gldim <= 2` completion is uniquely its
  eight-coordinate Auslander algebra.
- Record the exact compensation package as `proved/agent`: original
  right/left profiles `12/10`; completed old-coordinate profiles `4/5`; full
  profiles `[2]_q[3]_q^2[4]_q` with total `72/72`; new-coordinate difference
  exactly `q^3`.
- Keep arbitrary non-Morita--Tachikawa corner embeddings open.  Do not change
  the status of OP or weak OP.
