Date: 2026-07-11 18:29 JST
Agent: codex
Type: proof

# APR reflection beyond free sinks: the mixed-sector rank obstruction

## Outcome

APR reflection gives an exact correspondence on one torsion-free sector, but
not on the whole module category.  This distinction is harmless at a
hereditary/free sink and fatal to the hoped-for rank-preserving induction at a
general triangular sink.

Let `S` be a simple projective noninjective right `A`-module and suppose the
classical APR module

```text
T = tau^(-1)S direct-sum (sum of the other indecomposable projectives)
```

is tilting of projective dimension at most one.  Put

```text
B=End_A(T)^op,             F=Hom_A(T,-),
E=Ext^1_A(T,S).
```

Then `F` bijects `ind A - {S}` with the indecomposables in the
Brenner--Butler torsion-free class `Y_B`, while the complementary APR torsion
class is `add E`, with `E` the new simple.  An indecomposable `B`-module need
not lie in either class: a nonsplit torsion pair has *mixed* indecomposables

```text
0 -> X -> M -> Y -> 0,       0 != X in add E, 0 != Y in Y_B.       (0.1)
```

Consequently, when both algebras are representation-finite,

```text
#mixed indecomposables = |ind B|-|ind A|.                           (0.2)
```

The reflection functor transports only relative quotient rules inside `Y_B`.
Ambient quotients of an `F(X)` can land in the mixed sector, creating new Fac
Horn implications with no preimage in `mod A`.  Quotients whose kernel is the
deleted simple create a second, different phenomenon: they turn into boundary
*extensions* by `E`, reversing the Horn direction.

The smallest nonhereditary example is already decisive.  For

```text
A=k(1 -a-> 2 -b-> 3)/(ab),
S=S_3,
```

both `A` and its APR target are representation-directed triangular finite-type
algebras, but

```text
|ind A|=5,       R_Q(A)=[2]_q[3]_q^2,
|ind B|=6,       R_Q(B)=[2]_q[3]_q[4]_q.
```

More sharply, saturating the reflected residual states in ambient `Fac_B`
adds the unique mixed indecomposable for exactly three of the nine states.  The
rank defect is therefore not constant:

```text
delta=0 on 6 states,       delta=1 on 3 states.                      (0.3)
```

The expected rank-one shift `[0,1,2,3,2,1,0]` becomes
`[0,1,2,2,2,1,1]` after ambient Fac saturation.

The mandatory battery shows the same boundary sharply.  Hereditary A2, A3,
and D4 have no mixed sector and preserve the full profile under the selected
reflection.  The source-dual lollipop has four mixed indecomposables, and the
crossing algebra has one; in the crossing, 156 of 252 reflected residual states
acquire it.  The crossing profile even changes from nonpalindromic (504 closed
sets) to palindromic (600 closed sets).

Thus APR/BGP remains a valid decorated proof mechanism in the hereditary
case, but there is no rank-preserving full-module reflection induction for all
representation-directed or triangular finite-type algebras.  A repair must
carry the entire mixed sector, its ambient quotient Horn rules, and the
boundary-extension rules simultaneously.  Comparing the resulting
state-dependent Q/S defect distributions is a new theorem, not a reduction
already supplied by tilting theory.

No OP counterexample is found or claimed.

## 1. The exact reflected module correspondence

Retain the setup above.  The tilting torsion pairs are

```text
T_A={X:Ext^1_A(T,X)=0},       F_A={X:Hom_A(T,X)=0},
X_B={U:U tensor_B T=0},       Y_B={U:Tor^B_1(U,T)=0}.                (1.1)
```

Brenner--Butler gives equivalences

```text
F=Hom_A(T,-): T_A -> Y_B,
Ext^1_A(T,-): F_A -> X_B.                                           (1.2)
```

In the classical APR situation,

```text
F_A=add S,                 T_A=add(ind A - {S}).                     (1.3)
```

There is also an elementary check of the first equality.  Since `T` contains
all projectives except `S`, a module killed by `Hom(T,-)` is supported only at
the vertex of `S`.  Conversely, every map from an indecomposable summand of
`T` to the simple projective `S` is zero: a nonzero map would be epic and split,
making `S` a forbidden direct summand.  Hence the killed category is `add S`.
The standard APR exchange sequence makes

```text
E=Ext^1_A(T,S)
```

the new simple `B`-module.  Therefore `X_B=add E`, and (1.2)--(1.3) give

```text
|ind Y_B|=|ind A|-1,       |ind X_B|=1.                              (1.4)
```

Every `B`-module has its torsion-pair sequence

```text
0 -> x(M) -> M -> y(M) -> 0,
x(M) in X_B,              y(M) in Y_B.                              (1.5)
```

If the pair is splitting, an indecomposable lies in one side or the other.  If
not, the indecomposables with both terms nonzero are precisely the mixed
objects (0.1).  In finite type, subtracting (1.4) from `|ind B|` proves (0.2).

This is the first obstruction to replacing APR by a permutation of all
indecomposables: only `Y_B` is reflected from the old category.  The new simple
does not exhaust the exceptional part unless the tilted torsion pair splits.

## 2. How quotient Horn rules transform

The simple projective `S` is a free Boolean coordinate of `L_Q(A)`, as in the
existing sink-simple lemma.  Thus it is enough to consider a residual
Q-closed set

```text
C subset ind A - {S}.                                                (2.1)
```

There are two exact types of quotient sequences.

### 2.1 Internal quotients

If

```text
0 -> K -> X -> Y -> 0                                                (2.2)
```

has all three terms in `T_A`, then applying `F` gives

```text
0 -> F(K) -> F(X) -> F(Y) -> 0.                                     (2.3)
```

The quotient implication `X => Y` remains an ordinary quotient implication
`F(X) => F(Y)` inside `Y_B`.

### 2.2 Quotients through the deleted simple

If the kernel in the residual quotient is deleted,

```text
0 -> S^r -> X -> Y -> 0,       X,Y in T_A,                           (2.4)
```

then the long exact sequence and (1.3) give

```text
0 -> F(X) -> F(Y) -> E^r -> 0.                                      (2.5)
```

Thus `X => Y` becomes the boundary-extension rule

```text
F(X) in D  =>  F(Y) in D,       when E is forced.                    (2.6)
```

It is not an ordinary Fac rule: (2.5) has `F(X)` as a submodule of `F(Y)`.
This is exactly the decorated boundary already present in the hereditary APR
memo.

### 2.3 Mixed ambient quotients

Even after (2.3) and (2.6) are imposed, an ambient epimorphism

```text
F(X) ->> M,              M mixed,                                   (2.7)
```

has no inverse image under (1.2), because `M` does not lie in `Y_B`.  Hence
`F(C) union {E}` need not be quotient-closed in `mod B`.

Define the natural ambient-saturation defect

```text
delta(C)=|cl_Q^B(F(C) union {E})|-|C|-1.                             (2.8)
```

A rank-preserving reflected-state map would need `delta(C)=0` for every
residual state (or at least one universal shift independent of `C`).  The next
section proves that even the latter fails in the smallest directed
nonhereditary case.

## 3. The radical-square-zero A3 obstruction by hand

Let

```text
A=k(1 -> 2 -> 3)/(ab),      S=S_3.
```

The indecomposables, in projective-first order, have dimension vectors

```text
P_1=(110), P_2=(011), S_3=(001), S_1=(100), S_2=(010).               (3.1)
```

The APR module and target are

```text
T=P_1 direct-sum P_2 direct-sum S_2,
B=End_A(T)^op = k(1 -> 3 -> 2).                                    (3.2)
```

The equality in (3.2) follows directly by taking the irreducible maps among
the three displayed summands.  The reflected dimension vectors are

| old object | `dim F(-)` | target label |
|---|---:|---|
| `P_1` | `(111)` | `p` |
| `P_2` | `(010)` | `b` |
| `S_3` | `(000)` | deleted |
| `S_1` | `(100)` | `c` |
| `S_2` | `(011)` | `d` |

The new simple is

```text
e=E=(001),
```

and the one remaining indecomposable is the mixed interval

```text
m=(101),                 0 -> e -> m -> c -> 0.                     (3.3)
```

The nontrivial minimal ambient Fac implications in `B` are

```text
p => m => c,               d => e,                                  (3.4)
```

with `b` free.  These are immediate from the quotients of the interval modules
of the line `1 -> 3 -> 2`; the exact all-Hom-image Horn computation gives the
same rules.

On the old residual side the only implications are

```text
P_1 => S_1,                P_2 => S_2.                              (3.5)
```

The first is internal and becomes `p => c`.  The second comes from

```text
0 -> S_3 -> P_2 -> S_2 -> 0
```

and transforms into

```text
0 -> b -> d -> e -> 0,     hence the boundary rule b => d.          (3.6)
```

Every reflected state already satisfies (3.6) and contains `e`.  Ambient Fac
saturation then adds `m` exactly when it contains `p`, by (3.4).  The two old
implications (3.5) give `3*3=9` residual states.  Exactly one of the three
states on the first pair contains `P_1`, so (after the independent second
pair) precisely three states acquire `m`.  This proves (0.3), without an
enumeration assumption.

The expected rank-one shift and the actual saturated profile are therefore

```text
q(1+q+q^2)^2             = [0,1,2,3,2,1,0],
sum_C q^(|cl_B(F(C)+e)|) = [0,1,2,2,2,1,1].                          (3.7)
```

The full profiles are

```text
R_Q(A)=R_S(A)=[2][3]^2=[1,3,5,5,3,1],
R_Q(B)=R_S(B)=[2][3][4]=[1,3,5,6,5,3,1].                            (3.8)
```

Both algebras are representation-directed, triangular, and
representation-finite.  Thus (3.7)--(3.8) refute both full-profile APR
invariance and rank preservation of the natural reflected-saturation map
inside the intended broad class.

## 4. Mandatory reflection battery

The paired exact experiment is

```text
experiments/op-invariance/apr_reflection_obstruction_probe.py,
data/op-invariance/apr_reflection_obstruction_probe.json,
results/op-invariance/apr_reflection_obstruction_probe.md.
```

The fixed command is

```text
bash tools/uv-run python experiments/op-invariance/apr_reflection_obstruction_probe.py
```

It constructs each APR module, verifies with QPA that it is tilting of
projective dimension at most one, constructs `End_A(T)^op`, knits all
indecomposables, and computes Fac by all Hom-image spans and Sub independently
by joint kernels.  All runs are over `GF(2)` with right modules.

| case | `|ind A|` | `|ind B|` | outside `Y_B` | mixed | closed `A` | closed `B` |
|---|---:|---:|---:|---:|---:|---:|
| hereditary A2 | 3 | 3 | 1 | 0 | 6 | 6 |
| hereditary A3 | 6 | 6 | 1 | 0 | 24 | 24 |
| radical-square-zero A3 | 5 | 6 | 2 | 1 | 18 | 24 |
| hereditary D4 | 12 | 12 | 1 | 0 | 192 | 192 |
| source-dual lollipop | 7 | 11 | 5 | 4 | 20 | 42 |
| crossing | 13 | 14 | 2 | 1 | 504 | 600 |

Here `outside Y_B=|ind B|-(|ind A|-1)`, and one of those objects is always the
new simple `E`; the last column of exceptional counts is therefore (0.2).

The hereditary controls have a singleton exceptional sector and unchanged
profiles, exactly as BGP reflection predicts.  Each nonhereditary selected
sink has a relation ending there:

```text
ab=0                 in radical-square-zero A3,
x a=0                in the opposite/source-dual lollipop,
b c=0                at the selected crossing sink.
```

These are the non-free-sink controls where the tilted torsion pair does not
collapse to `Y_B union {E}`.  The lollipop is the most severe: four mixed
indecomposables appear, and the target grows from seven to eleven
indecomposables.

For the crossing, order the target vertices by

```text
(P_0,P_1,P_2,P_4,tau^(-1)S_3).
```

The new simple and mixed object have the unique dimension vectors

```text
e=(00001),              m=(00101).                                   (4.1)
```

For example the reflected object of dimension `(10101)` has `m` as an
ambient quotient.  The artifact recomputes every `Hom_A(T,-)` dimension
vector and matches the twelve residual old indecomposables to twelve unique
target dimension vectors; (4.1) are exactly the two unmatched target objects.

There are 252 quotient-closed residual crossing states.  Ambient Fac
saturation has the exact defect distribution

```text
delta=0 on 96 states,       delta=1 on 156 states.                   (4.2)
```

The map remains injective on this finite family, so the failure is purely
graded: its expected and actual rank profiles are

```text
expected:
[0,1,4,10,20,31,40,43,39,30,19,10,4,1,0],

saturated:
[0,1,4,9,16,24,31,36,37,34,27,18,10,4,1].                          (4.3)
```

The full crossing profile changes from

```text
[1,5,14,30,51,71,83,82,69,49,29,14,5,1]
```

to the palindromic APR-target profile

```text
[1,5,14,29,49,70,86,92,86,70,49,29,14,5,1].                        (4.4)
```

Thus the obstruction is not peculiar to a palindromic A3 control.

## 5. Route verdict

APR reflection supplies two exact structures, not a whole-category
rank-preserving bijection:

1. relative quotient closure on the reflected torsion-free sector `Y_B`;
2. boundary-extension rules (2.6) produced by deleted simple kernels.

Beyond a free/splitting sink, a third structure is unavoidable:

3. ambient quotient rules from `Y_B` into the mixed torsion-pair sector.

The third structure already inserts one rank in a state-dependent way for the
directed radical-square-zero A3, and does so on 156 of 252 crossing states.  It
can insert several objects at a source-dual lollipop reflection.  Therefore an
induction which says “reflect all nonexceptional modules and compensate by the
new simple” is false, even within representation-directed triangular finite
type.

This does not refute a future *decorated exact-category* induction.  Such an
induction must carry every mixed indecomposable, all implications (2.7), and
the boundary rules (2.6), then prove that the resulting Q and S defect
distributions agree at each step.  No such comparison follows from
Brenner--Butler equivalence, and the nonconstant distributions (3.7), (4.3)
show that it cannot be replaced by a universal rank shift.  In the absence of
an independent identity for those decorated defects, the broad
representation-directed/triangular reflection route is blocked.

The hereditary APR/BGP decorated route remains valid in its already proved
scope; no hereditary claim is weakened.

## Adversarial audit

- Fac in the artifact uses spans of images of all maps from selected
  indecomposables, hence quotients of arbitrary finite direct sums.  The Sub
  profiles are computed independently by joint kernels.
- The reflected module map in the A3 and crossing defect calculations is
  recomputed from the full `Hom_A(T,-)` dimension-vector table.  In both cases
  the target vectors are unique, so no unverified same-dimension identification
  is made.
- The lollipop is reflected on the opposite algebra, explicitly giving the
  dual/source reflection requested in the right-module convention.
- The computational scope is exactly six fixed `GF(2)` controls, not a census
  or an arbitrary-field theorem.
- Equality `R_Q=R_S` holds in every row.  The result refutes an APR proof
  mechanism, not OP.
- No claim that the remaining decorated-defect identity is “almost OP” is
  made; it is an independent missing theorem and the route is classified as
  blocked.

## Proposed ledger changes

1. Record the APR mixed-sector formula (0.2) and the three reflected rule types
   (internal quotient, boundary extension, and ambient mixed quotient) as
   `proved/agent` under the classical APR hypotheses.
2. Record radical-square-zero A3 as a `proved/agent` obstruction to a
   rank-preserving APR induction for representation-directed triangular
   algebras: its target has one extra indecomposable, and the nine residual
   states have rank-defect distribution `6+3t` as in (0.3).
3. Record the fixed A2/A3/D4/lollipop/crossing battery as
   `verified-computationally` over `GF(2)`, including the exact mixed counts and
   crossing defect distribution (4.2)--(4.4).
4. Mark whole-module APR/profile invariance and universal single-exception
   compensation as refuted beyond free sinks.  Keep decorated hereditary BGP
   reflection open/valid in its existing scope; any broader continuation must
   independently control the mixed-sector defect distribution.
