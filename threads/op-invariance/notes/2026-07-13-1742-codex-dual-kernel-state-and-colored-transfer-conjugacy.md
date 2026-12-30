Date: 2026-07-13 17:42 JST
Agent: codex
Type: handoff

# Dual kernel states: exact colored conjugacy, not weighted transpose

## 0. Result

The correct handed comparison to

```text
2026-07-13-1736-codex-rejective-trace-state-and-side-branch-color-obstruction.md
```

closes on the same 14 states.  The right-rejective quotient-closed transfer
for adding a source on the `4` arm is carried by duality to the
left-rejective submodule-closed transfer for adding a sink on the reversed
`3` arm.  Under the color map

```text
8A (M_(2v))  ->  8D (M_(w5)),
8B (M_(3v))  ->  8C (M_(4w)),                            (0.1)
```

their matrices are entrywise identical.  Thus the relation is an exact
permutation conjugacy, with no additional `q` weight.

It is **not** a diagonally weighted-transpose relation.  After the dual color
identification, the common matrix has `4 -> 3` as a nonzero transition but
has no `3 -> 4` transition.  Diagonal weights cannot change zero support.

This is only a local method test.  It is the formal right/left duality across
the opposite algebra, not a reduction of OP for one fixed algebra.

## 1. The left-rejective kernel-state lemma

Let `S` be an additive subcategory of `mod A`.  For an indecomposable source
`T`, define

```text
k_S(T) := intersection_(X in S, f:T->X) ker(f).           (1.1)
```

The evaluation map induces a monomorphism

```text
T/k_S(T) -> direct sum of objects of S.                   (1.2)
```

When `S` is submodule closed, (1.2) puts `T/k_S(T)` in `S`, and the quotient
`T -> T/k_S(T)` is the epic left approximation/unit.  This is the dual of
Iyama's right-rejective trace counit.  In his notation the two radical
functors are interchanged by `D` (`CHAIN.tex`, lines 771--774), while
submodule-closed subcategories are exactly left rejective (`CHAIN.tex`,
lines 519--525 and 534--538).

For a finite candidate set `E`, one has the exact update

```text
k_add(S union E)(T)
 = k_S(T) intersection
   intersection_(N in E, f:T->N) ker(f).                 (1.3)
```

Moreover, `add(S union E)` is submodule closed if and only if

```text
k_add(S union E)(T)=0  implies  T belongs to S union E   (1.4)
```

for every indecomposable `T`.

For the converse in (1.4), take a submodule `Y` of a direct sum of selected
objects.  Each indecomposable summand `T` of `Y` embeds into that direct sum,
so the coordinate maps have zero common kernel.  Condition (1.4) selects
`T`, hence selects `Y`.  The forward implication follows from (1.2).  Thus a
finite tuple of kernel submodules on exposed sources is an exact
left-rejective transfer state, just as the trace tuple is an exact
right-rejective state.

Under vector-space duality and the natural perfect pairings, the two states
are annihilators:

```text
k_(D C)(T) = annihilator of t_C(DT).                      (1.5)
```

This is the categorical reason the full state operators below agree.

## 2. The literal duality check at three levels

Let `R_t` be the minimal double fork with an incoming source chain of length
`t` ending at `4`, and let `L_t` be its reversed algebra, with an outgoing
sink chain of length `t` beginning at `3`.  Use

```text
rho(2)=5, rho(5)=2, rho(v)=w, rho(w)=v,
rho(3)=4, rho(4)=3, rho(c_i)=b_i.                         (2.1)
```

For path modules, `M_p -> M_(rho(p))` is the anti-isomorphism plus
vector-space duality.  Exact enumeration at `t=0,1,2` verifies literal set
equality

```text
rho D(Q(R_t)) = S(L_t),                                  (2.2)
```

not merely equality of cardinalities.  The respective numbers of states are

```text
t=0: 3,720,          t=1: 26,640,          t=2: 216,720. (2.3)
```

Restriction from level `t+1` to `t` commutes with `rho D`, and the number of
new indecomposables selected is preserved.  Hence every weighted fiber is
carried bijectively to the corresponding left-rejective fiber.

At level zero the right colored-state multiplicities are

```text
0:72, 1:360, 2:888, 3:792, 4:384, 5:360, 6:120,
7:108, 8A:120, 8B:72, 9:252, 10:120, 11:36, 12:36.       (2.4)
```

The left multiplicities are identical after

```text
8A -> 8D,                  8B -> 8C.                     (2.5)
```

No state splits, merges, or common refinement is required.

## 3. Matrix comparison

Let `R_ij(q)` be the 14-state source/right-rejective matrix of the preceding
note, and let `L_uv(q)` be the sink/left-rejective matrix defined using the
kernel states (1.1).  Define the state bijection `rho_*` to fix
`0,...,7,9,...,12` and act by (2.5).  Then

```text
L_(rho_*(i),rho_*(j))(q) = R_(i,j)(q)                    (3.1)
```

for every pair of states.  Equivalently, after choosing the corresponding
ordered bases,

```text
L = P R P^(-1),                                           (3.2)
```

where `P` is the permutation matrix of `rho_*`.  This is exact conjugacy;
the diagonal weight is the identity.

For a weighted-transpose identity of the form

```text
L = W^(-1) P R^T P^(-1) W                               (3.3)
```

with invertible diagonal `W`, the support of `R` would have to be symmetric.
It is not.  The preceding matrix has

```text
R_(4,3)=q^5[2] != 0,                 R_(3,4)=0.          (3.4)
```

This single pair is an exact obstruction to (3.3), including variants whose
diagonal entries are monomials or nonzero rational functions of `q`.
Several other one-way pairs occur, but (3.4) is minimal.

There is no contradiction with the usual weighted transpose of a bipartite
incidence operator: transposition reverses the level direction and describes
restriction/pushdown from `t+1` to `t`.  Both `R` and `L` here lengthen the
arm, so duality preserves their direction and yields conjugacy instead.

## 4. Interpretation and scope

The right trace state and left kernel state are the correct two handed forms
of the same rejective boundary datum.  The fork color survives duality; it is
not replaced by an `eta` sign or endpoint flag.  This strengthens the
methodological conclusion of the preceding note:

```text
right/source trace color A or B
       dualizes to
left/sink kernel color D or C.                            (4.1)
```

For OP on a fixed algebra, one still has to compare right- and
left-rejective transfers *without* moving to the opposite algebra, or combine
this conjugacy with an independent reflection/skein relation.  Equation
(3.1) by itself is formal duality and should not be presented as new OP
coverage.

## Proposed ledger changes

None.  This is an exact local handedness check and a guide for the finite-state
machinery; its exploratory enumeration should be promoted before an official
computational record is requested.
