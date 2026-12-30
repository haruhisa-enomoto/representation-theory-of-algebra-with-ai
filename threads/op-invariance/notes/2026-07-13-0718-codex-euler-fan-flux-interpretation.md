Date: 2026-07-13 07:18 JST
Agent: codex
Type: proof

# Euler fan flux behind the normalized one-branch tensor

## 0. Outcome

I independently reconstructed the normalized tensor proved in
`2026-07-13-0711-codex-normalized-one-branch-tensor-identity.md` from the
bounded-harmonic/Iyama-toppling viewpoint.  The calculation has a useful
conceptual form:

```text
normalized accepted tensor
  = transpose-symmetric bulk - transpose-symmetric rejected fan flux.
```

Thus the Euler route really does close for one branching mesh, but not by a
pointwise toggle and not by restricting the determinant/hammock identity to
accepted cells.  What closes is the aggregate packet of wall-free rejected
states.  The reason is special to one fan: its Euler column has one negative
translation term, so all nonlinear boundary flux is supported in the
zero-, one-, and two-arm layers.

This gives a second proof of `(NT)`, confirms that only the two boundary
implications `(BC)` are required, and reproduces hereditary `A_3` exactly.
It also identifies the obstruction for the next step: interacting branching
fans generate higher mixed boundary moments.

## 1. The local Euler fan

Use the notation of the one-branch theorem:

```text
N=pred(b),                  a=tau(b),
C=N cap P cap I,            c=|C|,
U=N cap (P-I),              p=|U|,
V=N cap (I-P),              i=|V|,
W=N-(P union I),            n=|W|,
e=1_(a in P),               f=1_(b in I),
r=1+t.
```

For `gamma in C`, put

```text
w_gamma=t r^(d_gamma),       X=product_(gamma in C)(1+w_gamma),
A_m=1+t r^m.                                             (1.1)
```

Here `d_gamma` is the common number of ordinary singleton leaves rooted at
the projective-injective arm `gamma`.  Sigma strings prove that the same
decoration occurs on the reverse side.

The exceptional Euler column is

```text
phi_b=e_b-sum_(y in N)e_y+e_a.                         (1.2)
```

Its positive-part ladder has a literal flux interpretation.  If a selected
projective arm occurs, the old wall absorbs the flow immediately.  If no
projective arm occurs and `a` is a selected projective, then `k` selected
nonprojective arms leave

```text
(k-1)a                                                   (1.3)
```

after subtracting the single translation term.  At the immediate successor
on rail `y`, the matching arm is removed before `(1.3)` is formed.  This is
exactly the pair of predicates

```text
H_Q(T),                     H_Q(T-{y})                    (1.4)
```

in the local tensor reduction.  Reversal transposes `(1.2)` and interchanges
`(p,e)` with `(i,f)`.

Equation `(1.3)` explains why the failure of a bulk endpoint reflection is
small.  A fan fails before the old wall only at arm counts zero or one, and
removing one rail creates a new discrepancy only at arm count two.  No
higher arm moment is exceptional.

## 2. Bulk minus rejected flux

First take `e=f=1`.  Sum all Boolean ceiling choices in the bounded-harmonic
fan, retaining the common PI decorations `(1.1)`, and normalize by the
central Q wall factor `r^(c+p+1)`.  Splitting off the states in which a
`C`-wall is already active gives

```text
Z_(p,i,n;C)
 = L_Q/r^(c+p+1)
 = r^(-c-1) [ X A_(p+n) A_(i+n) - t G_(p,i,n) ],          (2.1)
```

where

```text
G_(p,i,n)=
    r^(n+1)
  + (p+i+n)t^2 r^n
  + (pi+n(p+i))t^4 r^(n-1)
  + binom(n,2)t^4(1+r)r^(n-2).                            (2.2)
```

Here is an inverse-free derivation of the shape of `(2.2)`.  After the bulk
product `X A_(p+n)A_(i+n)` is installed, a state is subtracted only when no
`C`-wall absorbs the fan.  By `(1.3)`--`(1.4)`, such a state has at most two
distinguished rails.  The four rows of `(2.2)` are respectively:

```text
no distinguished rail;
one rail, chosen from U union V union W;
two rails of types U-V, U-W, or V-W;
two W-rails, with the two possible boundary states retained.             (2.3)
```

All undistinguished `W` rails are free and supply the displayed powers of
`r`.  Thus the coefficients in `(2.2)` are forced by the zeroth, first, and
second binomial moments:

```text
1,
p+i+n,
pi+n(p+i),
binom(n,2).                                               (2.4)
```

This is also obtained by expanding the exact predicates `(1.4)` according
to zero, one, at least two selected `U`-arms and then applying the binomial
theorem.  No positivity inverse or realizability input occurs in this local
sum.

Both pieces of `(2.1)` are visibly invariant under

```text
(p,e) <-> (i,f):

A_(p+n)A_(i+n) is symmetric,
G_(p,i,n)=G_(i,p,n).                                      (2.5)
```

The reverse tensor therefore satisfies

```text
L_Q/r^(c+p+1)=L_S/r^(c+i+1).                              (2.6)
```

This is the desired normalized identity when both central boundary vertices
are old walls.

The remaining boundary flags require no new calculation.  Full-set coverage
gives only

```text
e=0 => i=n=0,                    f=0 => p=n=0.             (BC)
```

If `e=0`, then `i=n=0`; formally adjoining `a` as a free degree-zero wall
bit multiplies `L_Q` by `r`, and the normalizing denominator by the same
`r`.  It cannot change `(1.3)`, since there is no nonprojective arm on which
the second clause can fire.  Thus one may set `e=1` without changing the
normalized tensor.  The same ghost-wall argument sets `f=1`.  Equation
`(2.6)` proves `(NT)` under `(BC)`.  In particular, the stronger exceptional
child-coverage conditions used in the earlier handoff are unnecessary.

## 3. What this says in the bounded-harmonic box

For a quotient-closed complement, write `g=h-delta`.  The bounded-harmonic
theorem says that `g` is the unique positive factor deficit with

```text
Phi_D^T g_D=alpha_D.                                      (3.1)
```

At a singleton mesh the topological solve transmits one unit of ladder flux
and then cancels its translate.  At the exceptional fan, column `(1.2)` is
the only place where several transmissions are added before the translate
is subtracted.  Hence `(1.3)` is the support shadow of the one nontrivial
Euler solve in `(3.1)`.

The first term of `(2.1)` is what an endpoint-by-endpoint Euler reflection
would count if every fan state reached an old wall.  The second term is the
complete rejected-state correction.  Its symmetry is the missing packet
cancellation which the global hammock-projection hierarchy could not see
after restricting termwise to accepted cells.

So this is genuinely an Eulerian mechanism, but the last operation is
nonlinear Booleanization:

```text
linear Euler bulk  ->  subtract the wall-free support packet G.          (3.2)
```

It does not revive the refuted pointwise rail reflection.  Different arm
states contribute to the two copies of `G`; only their aggregate zeroth,
first, and second moments agree.

## 4. Compulsory hereditary A3 control

For hereditary `A_3` with orientation `1->2<-3`, use the established AR
labels.  The unique branching mesh is

```text
b=4,             a=tau(4)=1,             N={0,2}.
```

Here

```text
c=i=n=0,          p=2,          e=f=1,          X=1.          (4.1)
```

Formula `(2.2)` gives

```text
G_(2,0,0)=r+2t^2.
```

The unnormalized central tensors are

```text
L_Q=r^2(t^2+1)(t^2+t+1),
L_S=    (t^2+1)(t^2+t+1).                                  (4.2)
```

They are deliberately not pointwise or unnormalized equal.  Their normalized
values are

```text
L_Q/r^3=L_S/r=(t^2+1)(t^2+t+1)/r.                          (4.3)
```

The two outside degree-zero injective roots on the S side supply the missing
factor `r^2`.  Thus both complete deleted-set polynomials are

```text
r^2(t^2+1)(t^2+t+1)
 =1+3t+5t^2+6t^3+5t^4+3t^5+t^6,                           (4.4)
```

which is the audited `24`-state bounded-harmonic profile.  This control also
shows why a fixed tau-component rotation fails while the normalized fan flux
succeeds.

## 5. Scope and next obstruction

Combining `(NT)` with the already proved sigma-string normalization yields
the one-branch acyclic multiplicity-free TQ theorem and its algebraic
corollary exactly as stated in
`2026-07-13-0711-codex-normalized-one-branch-tensor-identity.md`.  I do not
repeat that assembly here.

The mechanism predicts the next difficulty precisely.  With two branching
fans, a rail can carry the rejected packet of one fan into the active packet
of another.  The correction is no longer forced to stop at the second
binomial moment; mixed moments of two fan divergences appear.  A viable
extension should therefore compose the normalized two-channel tensors

```text
bulk channel X A_(p+n)A_(i+n),          rejected channel tG_(p,i,n),
```

and prove reversal invariance of their contraction.  Treating either channel
pointwise would contradict the existing A3 obstruction.

## Proposed ledger changes

None.  This is an independent Euler/toppling interpretation and proof of the
already established normalized tensor identity; no ledger edit is authorized.
