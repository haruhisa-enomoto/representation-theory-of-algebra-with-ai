Date: 2026-07-13 04:02 JST
Agent: codex
Type: proof

# Independent audit of the six-outsider gate and bounded-unary class

## Verdict

I independently checked
`2026-07-13-0358-codex-six-outsider-fl1-gate-and-overlap-obstruction.md`.
Its positive theorem, scope correction, and abstract obstruction are correct.

Conditional on the completed algebraically closed corank-four theorem, an
algebra with six faithful outsiders has only one untreated faithful
coefficient: FL1.  This does not prove universal ordinary corank five.  If
each side's relative faithful closure is a unary acyclic dependency system
whose weak components each have one source and one sink, then FL1 holds.
The overlap--isolate and disjoint-pairs posets prove sharply that acyclicity
and all corank-four tail coefficients do not suffice without that component
condition.

## 1. Coefficient audit

Let the common faithful core size be `m=n-6` and write the relative faithful
coefficients as `a_0,...,a_6`.  The unique core gives `a_0=1`.  Every
`a_j`, `j>=2`, occurs at absolute rank

```text
m+j=n-6+j>=n-4,
```

so the coefficientwise annihilator induction applied to corank four gives
Q/S equality there.  Only `a_1`, at rank `n-5`, remains.

At ordinary corank five, partitioning by annihilator gives

```text
c_Q^A(5)=sum_I f_Q^(A/I)(5-e_A(I)),
e_A(I)=n(A)-n(A/I).
```

For `I!=0`, at least one indecomposable projective summand of the regular
module is not annihilated by `I`; hence `ind(A/I)` is a proper subset of
`ind A` and `e_A(I)>=1`.  Proper-factor terms therefore have faithful
corank at most four.  The ambient residue is faithful level `r(A)-5`, so it
is FL1 only when `r=6`; for `r>6` it is a genuinely higher level.  This
confirms the note's correction of the proposed universal-corank-five
shortcut.

## 2. Bounded-unary proof audit

If every minimal relative implication is unary and the dependency graph is
acyclic, its transitive closure is a poset.  Relative closed sets are its
order ideals.  With the convention that a generator lies above what it
forces,

```text
a_1      = number of minimal elements = number of dependency sinks,
a_(r-1)  = number of maximal elements = number of dependency sources.
```

If every weak component has one of each, both counts equal the number of
components on that side.  Thus `a_1=a_(r-1)` separately on Q and S.  The
two faithful corank-one coefficients `a_(r-1)` agree by the already audited
coefficientwise localization of ordinary corank one.  Chaining these three
equalities proves FL1.  The argument allows bounded branching components,
not only chains, and uses full direct-sum implications.

For `r=6`, FL1 plus the corank-four tail gives the whole faithful profile.
Applying this in every factor proves the stated factor-hereditary OP class.

## 3. Obstruction audit

For the overlap geometry, separating whether the common killer `c` is
absent or present gives

```text
(1+q+q^2)^2(1+q)+q^3(1+q)^3
 =1+3q+5q^2+6q^3+6q^4+4q^5+q^6.
```

For two disjoint two-leaf forks the ideal polynomial is

```text
(1+q+2q^2+q^3)^2
 =1+2q+5q^2+6q^3+6q^4+4q^5+q^6.
```

Thus ranks `2,...,6`, the four unary edges, the two victims, and the two
coverable targets agree, while singleton counts are `3` and `2`.  Both are
height-two distributive convex geometries.  This is a proof-method
obstruction, not an algebra or OP counterexample.

I reran

```text
bash tools/uv-run python \
  experiments/op-invariance/faithful_six_outsider_gate.py
```

and recovered all four certified six-outsider profiles, the mandatory
A3/D4/lollipop/crossing controls, and the two obstruction polynomials.

## Proposed ledger changes

None without owner instruction.  If recorded, the six-outsider reduction
and bounded-unary class may be marked `proved/agent; independently verified:
codex 2026-07-13`; the overlap pair should be recorded only as an abstract
obstruction, with universal corank five left open.
