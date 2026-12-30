Date: 2026-07-13 07:00 JST
Agent: codex
Type: handoff

# One exceptional branching mesh: exact local tensor reduction

## Outcome

Let `Gamma` be a finite acyclic exact multiplicity-free marked translation
quiver.  Assume every nonprojective mesh is a nonempty singleton except the
mesh ending at `b`, whose predecessor set is `N`, with `|N|>=2`.  Put

```text
a=tau(b),  P=old projectives,  I=old injectives.
```

I did not prove the resulting one-branch OP theorem.  I did prove that the
full positive-part ladder reduces to one explicit Boolean tensor.  This is
strictly smaller than the original ladder problem and also exhibits why a
pointwise or freely multivariate arm identity cannot prove the theorem.

For `U subset N` and a deleted set `D`, define

```text
epsilon_Q(U;D)=1  iff
   U cap P is nonempty,
   or [a belongs to D cap P and |U-P|>=2].                 (0.1)

epsilon_S(U;D)=1  iff
   U cap I is nonempty,
   or [b belongs to D cap I and |U-I|>=2].                 (0.2)
```

If `T=D cap N`, then all exceptional Q decisions are exactly

```text
b may be deleted       iff epsilon_Q(T;D)=1;

x_j=tau^{-1}(j), j in N-I, may be deleted
                       iff b in D and epsilon_Q(T-{j};D)=1. (0.3)
```

Every other deleted nonprojective vertex `x` is allowed exactly when its
unique predecessor is an old deleted projective.  The S clauses are the
literal dual:

```text
a may be deleted       iff epsilon_S(T;D)=1;

z_j=tau(j), j in N-P, may be deleted
                       iff a in D and epsilon_S(T-{j};D)=1. (0.4)
```

Consequently, after the states on `N` and all ordinary singleton-star roots
are fixed, the entire exceptional Q factor in the deleted-size polynomial is

```text
L_Q(T)=1+t epsilon_Q(T;D) (1+t)^m_Q(T),

m_Q(T)=#{j in N-I: epsilon_Q(T-{j};D)=1}.                  (0.5)
```

The S factor is

```text
L_S(T)=1+t epsilon_S(T;D) (1+t)^m_S(T),

m_S(T)=#{j in N-P: epsilon_S(T-{j};D)=1}.                  (0.6)
```

Thus the desired theorem is now precisely an aggregate identity obtained by
summing `(0.5)` and `(0.6)` against the ordinary singleton-star weights on
the sigma strands.  It is not a remaining positive-part recurrence.

## Proof of the reduction

The branch incidence is

```text
a -> j -> b                         (j in N).                (1.1)
```

If `j` is nonprojective, its mesh is not exceptional, hence is the singleton
`{a}`.  In particular, if `a` is nonprojective, its singleton mesh and exact
translation incidence imply

```text
|N-P|<=1.                                                     (1.2)
```

Start the Q ladder at a deleted `b`.  Its first layer is `T`.  A projective
term in `T` hits the wall.  Otherwise the next layer is

```text
(|T|-1)a
```

when `a` is deleted, and zero when it is not.  This reaches a wall precisely
when `a` is projective and at least two nonprojective arms were selected.
If `a` is nonprojective, `(1.2)` makes the coefficient zero.  This proves
the first clause of `(0.3)`.

Now let `j in N-I`; then `x_j=tau^{-1}(j)` exists and the singleton mesh at
`x_j` is `{b}`.  Starting at a deleted `x_j`, the ladder dies unless `b` is
deleted.  When `b` is deleted, its next layer is exactly

```text
sum_(u in T-{j}) u:                                            (1.3)
```

the `j` term cancels the factor-translation term.  Repeating the preceding
branch calculation with `T-{j}` proves the second clause of `(0.3)`.

For every other singleton start `x`, either its predecessor is absent, its
predecessor is an old projective wall, or the next layer is the exact
cancellation `tau(x)-tau(x)=0`.  Hence there are no other exceptional
decisions.  Formula `(0.5)` follows because, once `b` is selected, the
eligible `x_j` are independent Boolean choices.  Reversing the marked
translation quiver proves `(0.2)`, `(0.4)`, and `(0.6)`.

## Sharp obstruction to a pointwise/multivariate tensor identity

The local factors are not equal for a fixed arm state, even under the full
Q/S coverage condition.  Take

```text
N={c,p},  c in P cap I,  p in P-I,  a in P,  b in I.
```

For `T={p}`, `(0.5)` gives `L_Q(T)=1+t`, whereas `(0.6)` gives
`L_S(T)=1`.  For `T={c}`, the discrepancy moves in the opposite direction:

```text
L_Q({c})=1+t+t^2,       L_S({c})=1+t.
```

Therefore no identity preserving each arm state, and no identity with freely
independent arm-state weights, can hold.  Cancellation must sum different
states of a sigma strand.  The exact remaining gate is:

> prove that the sigma-induced singleton-star weights impose enough relations
> for the aggregate sums of `(0.5)` and `(0.6)` to agree.

This residual is substantially narrower than OP for the class, but it is not
yet proved here.  A scratch exhaustive check of full-coverage binary
presentations through six vertices found no profile mismatch; this is only a
diagnostic and is not recorded computational evidence.

## Proposed ledger changes

None without owner instruction.
