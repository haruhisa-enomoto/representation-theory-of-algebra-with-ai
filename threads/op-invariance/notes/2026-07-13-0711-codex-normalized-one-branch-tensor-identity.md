Date: 2026-07-13 07:11 JST
Agent: codex
Type: proof

# The normalized one-branch tensor identity and the one-branch acyclic OP theorem

## 0. Outcome

The normalized tensor identity `(NT)` left open in
`2026-07-13-0655-codex-one-branching-mesh-packet-handoff.md` is true.  In
fact, its full-coverage hypotheses can be weakened: only the two boundary
implications

```text
N-P nonempty  => tau(b) in P,
N-I nonempty  => b in I                                      (BC)
```

are needed.  The proof is an aggregate calculation.  It does not identify
individual arm states; the pointwise arm-state equality refuted in
`2026-07-13-0700-codex-one-branch-local-tensor-reduction.md` remains false.

Combining the identity with the factor-ladder reduction gives the following
class theorem.

> **Theorem 1B-TQ.**  Let `Gamma` be a finite acyclic exact marked
> multiplicity-free translation quiver.  Suppose every nonprojective mesh is
> nonempty, exactly one mesh may have more than one predecessor, and the full
> vertex set is covered by the old projective wall and by the old injective
> wall.  Then the factor-ladder profile of `Gamma` is invariant under
> reversal.

Consequently, over an algebraically closed field:

> **Corollary 1B-AR.**  Let `A` be a basic representation-finite
> finite-dimensional algebra whose AR quiver is acyclic and multiplicity-free.
> If at most one almost-split sequence has decomposable middle term, then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

Thus an acyclic multiplicity-free AR counterexample to OP must have at least
two branching almost-split meshes.  Hereditary `A_3`, in either orientation,
is included.  Hereditary `D_4` is the first standard control outside the new
theorem because it has several branching meshes.

## 1. The complete central weight system

Write the exceptional mesh and its translation as

```text
N=pred(b),                 a=tau(b),             |N|>=2.
```

Acyclicity excludes coincidences among a branch rail which would create a
loop or directed cycle.  Split the arms into the four old-wall types

```text
C=N cap P cap I,                 c=|C|,
U=N cap (P-I),                   p=|U|,
V=N cap (I-P),                   i=|V|,
W=N-(P union I),                 n=|W|,             (1.1)
```

and put

```text
e=1_(a in P),             f=1_(b in I),             r=1+t.
```

For `y in N-I=U union W`, let `x_y=tau^{-1}(y)`.  Exact translation
incidence and uniqueness of the branching mesh give

```text
pred(x_y)={b}.                                           (1.2)
```

For `gamma in C`, let `d_gamma` be the number of ordinary singleton leaves
rooted at `gamma`, excluding the exceptional rail through `b`, and set

```text
w_gamma=t r^(d_gamma),             X=product_(gamma in C)(1+w_gamma).
                                                               (1.3)
```

The same `d_gamma` occurs on the reverse side.  Indeed, because `gamma` is
projective-injective, every ordinary sigma string which leaves `gamma`
returns to the same wall root after two arrows.  Selecting `gamma` contributes
one factor `t`, and all its ordinary leaves are independent, which proves the
weight `w_gamma` in `(1.3)`.

There are no omitted central leaves.  Since `a=tau(b)`, the successors of
`a` are exactly the predecessors `N` of `b`; hence its Q singleton leaves are
the arms in `V union W`.  If `u in U`, then `u=tau(x_u)` and the successors of
`u` are the predecessors of `x_u`; by `(1.2)` the only one is the exceptional
vertex `b`.  The reversed statements show that the S singleton leaves of `b`
are indexed by `U union W` and that a root in `V` has no extra leaf.  Thus the
central Q wall roots are exactly

```text
{a if e=1} union C union U,                              (1.4)
```

and the central S wall roots are

```text
{b if f=1} union C union V.                              (1.5)
```

We now write the Q tensor without suppressing any state.  Let `s` be the
indicator that the root `a` is selected; it is available only when `e=1`.
Choose an arm set `T subset N`.  If an arm in `V union W` is selected, then
its singleton mesh forces `s=1`.  Give a selected `C`-arm `gamma` weight
`w_gamma`, every other selected arm weight `t`, and `a` weight `t^s`.  Define

```text
H_Q(T,s) = 1  iff
  T cap (C union U) is nonempty,
  or [e=s=1 and |T cap (V union W)|>=2],                  (1.6)

m_Q(T,s)=#{y in U union W : H_Q(T-{y},s)=1}.              (1.7)
```

The already local positive-part calculation can also be checked directly:
`b` is selectable exactly when `(1.6)` holds; after selecting `b`, the
vertices `x_y` are independent and exactly the `m_Q(T,s)` eligible ones are
selectable.  Consequently the complete central Q polynomial is

```text
L_Q = sum_(s,T allowed)
        t^s product_(gamma in T cap C) w_gamma
            t^|T-C|
        [1+t H_Q(T,s) r^(m_Q(T,s))].                     (1.8)
```

The S tensor is literally `(1.8)` with

```text
(p,i,e,U,V,a,P)  interchanged with  (i,p,f,V,U,b,I).      (1.9)
```

This reconstructs, in particular, the singleton stars on the sigma strands;
there are no freely independent arm weights beyond `(1.3)`.

## 2. Sigma strings reduce the global theorem to normalization

For an arrow copy `u->v` with nonprojective target, set

```text
sigma(u->v)=(tau(v)->u).                                  (2.1)
```

Exact incidence makes sigma a partial bijection on arrow copies, and
acyclicity makes every relevant orbit a finite string.  The strings meeting
the exceptional mesh are precisely the rails indexed by `N`.  Their wall
endpoints and all their selectable vertices occur in `(1.8)` and its reverse:

```text
arm in C:  the rail begins and ends at the same C-root;
arm in U:  it begins at the central S root b and ends at the Q root u;
arm in V:  it begins at the S root v and ends at the central Q root a;
arm in W:  it begins at b and ends at a.                    (2.2)
```

The terminal arrows, when present, create no extra selectable endpoint.

Every sigma string disjoint from these rails has the old singleton-star
behavior.  A projective-injective root outside `C` has the same arbitrary
positive degree on both sides.  A projective noninjective root outside `a`
has degree at most one: its unique tau-preimage has a singleton mesh.  The
dual statement holds outside `b`, and following sigma strings pairs all
positive degree-one roots.  Hence the positive ordinary root factors

```text
A_d(t)=1+t r^d
```

outside the central tensor have the same multiset on the two sides.

Let `M(t)` be their common product and let `h` be the number of its root
factors.  Since tau is a partial bijection,

```text
|P|=|I|.                                                   (2.3)
```

All remaining outside roots have degree zero and contribute `A_0=r`.
Therefore the two complete deleted-size polynomials have the form

```text
F_Q(t)=M(t) r^(|P|-(e+c+p)-h) L_Q,
F_S(t)=M(t) r^(|I|-(f+c+i)-h) L_S.                         (2.4)
```

It follows from `(2.3)` that `F_Q=F_S` is equivalent to

```text
L_Q / r^(e+c+p) = L_S / r^(f+c+i).                         (NT)
```

This also explains the normalization intrinsically: it restores exactly the
degree-zero wall roots removed when the exceptional rails were put into the
central tensor.

Finally, full-set coverage implies the only boundary restrictions used
below.  If `V union W` is nonempty, a selected such arm has singleton
predecessor `a`; its full Q ladder can reach an old wall only if `a in P`.
Dually,

```text
e=0 => i=n=0,                 f=0 => p=n=0.                (2.5)
```

These are `(BC)`.  The stronger full-coverage restrictions on `H_Q(N)` and
`H_S(N)` are not needed for the identity.

## 3. Closed form for the aggregate tensor

The dependence on all PI decorations is only through `X`.  Define

```text
K_(p,i,n,e)=r^p (1+e t r^(i+n))(1+t r^(p+n)).              (3.1)
```

Then the exact sum `(1.8)` has the affine form

```text
L_Q = X K_(p,i,n,e) + t R_(p,i,n,e).                       (3.2)
```

Here, when `e=0`,

```text
R_(p,i,n,0)=-r^(p+n-1)(r+p t^2),                           (3.3)
```

while, when `e=1`,

```text
R_(p,i,n,1)=-r^p G_(p,i,n),                                (3.4)

G_(p,i,n)=
   r^(n+1)
 + (p+i+n)t^2 r^n
 + (pi+n(p+i))t^4 r^(n-1)
 + binom(n,2)t^4(1+r)r^(n-2).                              (3.5)
```

The harmless negative powers in `(3.5)` are read in `Z[t,r^(-1)]`; their
coefficients vanish whenever necessary, and `(3.4)` is a polynomial.  The
load-bearing feature is visible without expansion:

```text
G_(p,i,n)=G_(i,p,n).                                       (3.6)
```

For completeness, here is a derivation of `(3.2)`--`(3.5)`.  First suppose
some `C`-arm is selected.  Then `H_Q(T,s)=1` and every deletion in `(1.7)`
also has `H_Q=1`.  Its total branch contribution, before the outer factor
`t` for selecting `b`, is

```text
(X-1) r^(2p+n)(1+e t r^(i+n)).                             (3.7)
```

The contribution of the `1` in the bracket of `(1.8)` is

```text
X r^p(1+e t r^(i+n)).                                      (3.8)
```

It remains to sum the branch contribution `B_0` when no `C`-arm is selected.
Let `k,v,w` be the numbers of selected arms in `U,V,W`, respectively, and
put `ell=v+w`.  When `a` is absent, necessarily `v=w=0`; the surviving cases
are

```text
k=1:       m_Q=p+n-1,
k>=2:      m_Q=p+n.
```

Their sum is

```text
B^(0)=p t r^(p+n-1)+(r^p-1-p t)r^(p+n).                    (3.9)
```

When `a` is present, which requires `e=1`, there are two rows:

```text
k>=1:  m_Q=p+n except when k=1 and ell<=1, then p+n-1;
k=0:   H_Q=1 iff ell>=2; for ell=2 the value is
       p+n-w, and otherwise it is p+n.                      (3.10)
```

Thus the sum after removing the root weight `t` is

```text
B^(1)=
 r^(p+n)(r^(p+i+n)-1-(i+n)t)
 -p t^2(1+(i+n)t)r^(p+n-1)
 -i n t^3 r^(p+n-1)
 +binom(n,2)t^2(r^(p+n-2)-r^(p+n)).                        (3.11)
```

The last two corrections are exactly the states `(v,w)=(1,1)` and `(0,2)`.
Equations `(3.7)`--`(3.11)` give

```text
L_Q=
 X r^p(1+e t r^(i+n))
 +t[(X-1)r^(2p+n)(1+e t r^(i+n))+B^(0)+e t B^(1)].         (3.12)
```

Collecting the coefficient of `X` gives `(3.1)`.  For `e=0`, the remaining
term is `(3.3)`.  For `e=1`, use

```text
1-r^2=-t(1+r)
```

in the last correction of `(3.11)`; the remaining term becomes
`-r^p G_(p,i,n)`, proving `(3.4)`--`(3.5)`.

## 4. Proof of the normalized identity

By `(1.9)`, the S formula is obtained by

```text
(p,i,e) -> (i,p,f),                     X -> X.             (4.1)
```

Because `(3.2)` is affine in the common symbol `X`, compare its two
coefficients.

If `e=f=1`, then

```text
K_(p,i,n,1)/r^(1+p)
 =r^(-1)(1+t r^(i+n))(1+t r^(p+n))
 =K_(i,p,n,1)/r^(1+i),                                  (4.2)
```

and `(3.4)`--`(3.6)` give

```text
R_(p,i,n,1)/r^(1+p)
 =-r^(-1)G_(p,i,n)
 =R_(i,p,n,1)/r^(1+i).                                  (4.3)
```

Now suppose `e=0`.  By `(2.5)`, `i=n=0`.  If `f=1`, then

```text
K_(p,0,0,0)/r^p       =1+t r^p
                      =K_(0,p,0,1)/r,

R_(p,0,0,0)/r^p       =-(r+p t^2)/r
                      =R_(0,p,0,1)/r.                    (4.4)
```

If also `f=0`, then `(2.5)` forces `p=0`, so equality is immediate.  The case
`e=1,f=0` is the reverse of `(4.4)`.  Multiplication by the common factor
`r^(-c)` proves `(NT)` in every case.

Equations `(2.4)` and `(NT)` now prove Theorem 1B-TQ.  In an actual AR
quiver, the full deleted set represents the empty quotient-closed and empty
submodule-closed subcategories, so the full-coverage hypothesis holds.  Over
an algebraically closed field, a multiplicity-free almost-split middle gives
exactly the unvalued exact incidence used here, and the factor-ladder theorem
identifies the two ladder profiles with `R_Q` and `R_S`.  This proves
Corollary 1B-AR.

No computation enters the proof.  As a diagnostic only, the closed forms
above were expanded against the literal Boolean tensor for all
`p,i,n<=4`; every full-coverage-compatible boundary state agreed.

## Proposed ledger changes

None without owner instruction.  The normalized tensor identity and the
one-branch acyclic multiplicity-free TQ/AR theorem are `proved/agent`; the
general OP conjecture remains open.
