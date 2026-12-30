# Filtered gauge elimination has only order-two residues

Date: 2026-08-26T09:23:44+09:00
Agent: codex
Status: proved/agent

## Purpose

Simultaneous normalization should not be proved by repeatedly naming carrier
shapes.  Once the local carriers have been classified, their global use is a
triangular elimination problem.  This note states and proves the exact
abstract theorem needed for that elimination.  Its only nonunit diagonal
block is the two-coordinate fold matrix, and its only possible residue is
therefore order two.

The theorem is independent of the exploratory normalization thread.

## 1. Filtered correction systems

Fix a field `k`.  A **filtered correction system** consists of a finite ordered
list of blocks

```text
D₁,D₂,…,Dₙ.
```

A state has one coordinate in each ordinary block and two coordinates
`(b_i,z_i)` in each fold block.  The coordinate `z_i` records the value of a
path required to remain zero.  Thus the admissible states satisfy `z_i=0` at
every fold.

An elementary move at block `i` fixes every coordinate in blocks `j<i`; it
may change coordinates in later blocks arbitrarily.  Its action on its own
block is required to have one of the following exact forms.

### Ordinary block

There is a parameter `t∈k` and a unit `u_i∈k×` such that

```text
x_i ↦ x_i+u_i t.                                      (1.1)
```

### Fold block

There are parameters `c,d∈k` and a seam indicator `s_i∈{0,1}` such that

```text
b_i ↦ b_i+d−2c,
z_i ↦ z_i+s_i d.                                      (1.2)
```

There is also, whenever `b_i≠0`, an admissible diagonal rescaling which fixes
the earlier blocks and `z_i` and sends `b_i` to `1`.  It may again change only
later blocks.

The block is **critical** when `s_i=1` and **noncritical** when `s_i=0`.
Formula (1.2) is exactly the distinction between a freely adjustable seam and
a seam whose nonzero inserted value forces its zero-preserving gauge to
vanish.

No assumption is made about the nonlinear changes in later blocks.  This is
the point of the filtration: later errors are repaired later.

## 2. Elimination theorem

### Proposition 1

Every admissible state of a filtered correction system can be transformed,
through admissible elementary moves, into a state with:

1. every ordinary coordinate equal to zero;
2. every noncritical fold coordinate equal to `(0,0)`;
3. every critical fold coordinate equal to `(0,0)` if `2≠0` in `k`; and
4. every critical fold coordinate equal to either `(0,0)` or `(1,0)` if
   `char(k)=2`.

In particular, the possible normal-form supports in characteristic two are
subsets of the critical fold blocks.  The theorem asserts existence of these
normal forms.  Intrinsic detection of the subset is a separate invariant
statement and is not hidden in the triangular argument.

#### Proof

Process the blocks in increasing order.  Moves at the current block do not
disturb any block already processed.

For an ordinary block, take `t=−u_i⁻¹x_i` in (1.1).  This kills its coordinate.

At a noncritical fold, admissibility gives `z_i=0` and `s_i=0`.  Take
`d=−b_i` and `c=0`.  Formula (1.2) gives `(b_i,z_i)=(0,0)`.

At a critical fold with `2≠0`, take `d=0` so that the seam remains zero, and
take `c=b_i/2`.  Again (1.2) gives `(0,0)`.

Finally suppose the block is critical and `char(k)=2`.  Preserving `z_i=0`
forces `d=0`, while the `c`-term in (1.2) vanishes.  Thus the additive moves
cannot change `b_i`.  If it is zero, leave it zero; if it is nonzero, use the
allowed diagonal rescaling to make it one.

Changes produced in later blocks are irrelevant at this stage and are removed
when those blocks are reached.  Finiteness of the ordered list terminates the
procedure. ∎

## 3. Why the coefficient is exactly two

The fold block comes from a square return.  If `r` is its loop parameter and
the chosen return is

```text
r²+b r³,
```

then changing `r` by `r↦r+c r²` gives

```text
(r+c r²)² = r²+2c r³ + terms of degree at least four. (3.1)
```

A change of the first or last cycle arrow by a multiple of its `r`-translate
contributes the independent parameter `d`; it changes the return coordinate
by `d` and the zero seam by `s d`.  This is (1.2), up to replacing `c` by
`−c`.  Thus the exceptional integer is the Fox multiplicity of the repeated
loop in a square.  It is not an arbitrary characteristic-dependent scalar.

## 4. Formalization interface

For later Lean work, the theorem needs no algebraic geometry and no quotient
of a gauge group.  One records:

- a finite linearly ordered block type;
- the state coordinates;
- one elementary move constructor for each block;
- proofs of the exact current-block formulas; and
- the fact that a move fixes all smaller blocks.

The normalization function is primitive recursion on the ordered list.  Its
proof is the four local calculations in Proposition 1.  All carrier geometry
is confined to construction of the block list and verification of the move
formulas.

## 5. Consequence for the campaign architecture

The carrier package no longer needs separate global theorems saying that
diamonds, bridges, and folds can be corrected in a specially chosen prose
order.  It is enough to prove:

1. every defect has a block;
2. the dependency relation between blocks is acyclic;
3. the associated diagonal move is a unit pivot, except for completed folds;
4. a completed fold has the matrix (1.2); and
5. critical-fold rescaling normalizes every nonzero residue to one.

Carrier classification remains the difficult representation-theoretic input,
but global simultaneous normalization is now a single elementary theorem.

## Canonical implications

- All higher and cross-carrier correction terms may be left unspecified once
  they strictly increase the correction filtration.
- Every ordinary or noncritical diagonal block clears over every field.
- Critical blocks clear when `2` is invertible and have only zero/nonzero
  normal forms in characteristic two.

