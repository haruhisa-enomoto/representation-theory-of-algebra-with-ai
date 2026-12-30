# Noncentral derived loop actions and terminal parity

Date: 2026-09-05T09:18:00+09:00
Agent: codex
Type: correction, explicit refutation of a proof ingredient, and repaired normal form

## The correction

Commutativity of a quotient `B` of a noncommutative algebra `A` does not
identify the two `B`-actions on `B tensor_A^L B`. They agree on ordinary
`B tensor_A B`, but can differ on higher Tor. This distinction invalidates
the derived-balancing step in the notes dated 2026-08-07 23:53:58 and
2026-08-10 09:12:00, formerly used to prove the one-loop and arbitrary-loop
zero-Euler assertions.

The example below has precisely the idempotent quotient and one-loop scope
of the first argument. It also has `B=A/(AfA+rad(A)^2)`, as in the second
argument. It is not a counterexample to the Extension Conjecture, nor to
the conditional assertion that a bounded self-Ext pattern has zero Euler
characteristic. Rather, it refutes the claimed general identity used in
both proofs. Those Euler assertions have no surviving proof in this record.
One must not use them to exclude even terminal degrees.

## A nine-dimensional witness

Work over any field `k`. Use traversal-order path multiplication. The
quiver has vertices `p,f`, a loop `x:p->p`, and arrows `a:p->f`, `b:f->p`.
Let

```text
A=kQ/(x^2,xab,abx,aba,bxa,bab).
```

Equivalently, impose `x^2=0` and kill every path of length three. A basis is

```text
p, f, x, a, b, xa, ab, bx, ba.
```

Thus `dim A=9`, `J^3=0`, and

```text
B=A/AfA=A/(AfA+J^2)=k[x]/(x^2).
```

The loop is strictly square zero, so the marked simple satisfies
`Ext_A^n(S_p,S_p)!=0` in every degree by square-zero loop propagation.
The example tests the balancing assertion, not the conjecture.

## An explicit projective prefix

All modules in this calculation are right modules. The quotient map
`pA->B` has kernel

```text
K=span{a,xa,ab}.
```

The first two projective differentials can be written

```text
P_1=(fA)^2 -> P_0=pA,             d_1(r,s)=ar+xas,
P_2=pA U direct-sum pA V direct-sum fA W -> P_1,
d_2(U)=(bx,0),   d_2(V)=(0,b),   d_2(W)=(ba,0).
```

Indeed, `ker d_1` has basis

```text
(bx,0), (ba,0), (0,b), (0,bx), (0,ba).
```

The kernel of `d_2` is the direct sum of `rad(pA)` in the `U` component,
`rad^2(pA)` in the `V` component, and `rad(fA)` in the `W` component.
Its projective cover is `(pA)^3 direct-sum (fA)^2`. After tensoring with
`B`, the only nonzero image of `d_3` in `P_2 tensor_A B` is `k Ux`.
Also `P_1 tensor_A B=0`. Therefore

```text
Tor_2^A(B,B)=k U direct-sum B V,
U x=0,       V x !=0.
```

This proves the dimension is three without a software computation.

## The two actions differ

Lift left multiplication by `x` on `B` to the displayed resolution.
In degrees zero and one take

```text
F_0=L_x:pA->pA,
F_1(r,s)=(0,r).
```

In degree two take

```text
F_2(U)=Vx,       F_2(V)=0,       F_2(W)=Va.
```

The equations `d_1 F_1=F_0 d_1` and `d_2 F_2=F_1 d_2` follow directly
from the displayed formulas. This prefix extends by the comparison theorem.
Consequently the induced left action on second Tor is

```text
x U=Vx,       x V=0,       x(Vx)=0.
```

The right action instead satisfies `U x=0`, `V x=Vx`, and `(Vx)x=0`.
In particular

```text
(x_l-x_r)V=-Vx !=0.
```

Thus `x_l-x_r` is not zero in the derived category, and cannot be
null-homotopic on a projective model of `B tensor_A^L B`.

In a bar-complex attempt to move a lift of `x` between endpoints, internal
commutators with that lift remain. Its image being central in `B` does not
make those commutators vanish in `A`. A central lift in `A` would suffice;
centrality only after quotienting does not.

## QPA verification

The verifier constructs the quotient, a minimal resolution of `B`, and a
comparison lifting of multiplication by `x`. It computes the two actions
on `Ext_A^2(B,B)`. The symmetric pairing on the dual numbers identifies
`D(B)` with `B` as bimodules, so these are dual to the two Tor actions.

QPA finds `Hom_A(P_1,B)=0` and `dim Hom_A(coker d_3,B)=3`. Therefore
there are no degree-two coboundaries. The difference of the two actions
has rank one on this three-dimensional Ext space. This was checked over
`Q`, `GF(2)`, and `GF(5)` using qpa-rust 0.1.0 through its Python bindings.
The explicit calculation above establishes the arbitrary-field statement.

```bash
uv run python experiments/extension-conjecture-proof/verify_noncentral_derived_loop_actions.py --output data/extension-conjecture-proof/noncentral-derived-loop-actions.json
```

The tracked computation manifest is
[`noncentral-derived-loop-actions.md`](../../../results/extension-conjecture-proof/noncentral-derived-loop-actions.md).

## What survives without the balancing claim

The perfect-derived-intersection equivalence and minimal bimodule ranks in
Claim 2 are independent of balancing. The Golod--Shafarevich inequality in
Claim 5 also survives. The singular Grothendieck formula in Claim 17 is

```text
[X]=(-1)^M chi(S,S)[fAp],
```

without setting its right side to zero. The graded determinant identity
from Claim 30 still holds, but its complementary-singularity consequence
needs `chi(S,S)=0` as an additional hypothesis.

The old Claim 39 proof of the four-cell bimodule normal form used the same
unsupported homotopy. Its conclusions, and applications of Claims 40--49
which infer a Pagoda packet from boundedness alone, are conditional on an
independent proof of that normal form. Their explicitly specified packet
calculations remain available. In the single-interval case with odd final
degree, the intrinsic-formality argument below independently recovers the
Koszul-dual packet, without using Claim 39.

The interval decomposition, its nonliftable proper projections, and the
isolated correction return in Claim 78 do not use the Euler assertion.
They remain valid with `M>=2` of either parity. The forced odd parity, the
unconditional later odd return, and the stated universal lower bound on
total self-Ext are withdrawn as established consequences. No assertion
that their conclusions are false is being made.

## The repaired single-interval algebra

Assume the single-interval alternative of Claim 78. Its surviving argument
gives, for `N=M+1>=3`,

```text
H(E)=k[u]/(u^N),       |u|=1,
B=A/AfA=k[x]/(x^2),
E=RHom_A(S_p,S_p).
```

The intrinsic-formality degree argument in the 2026-08-10 12:52:03 note
works for every `N>=3`, not only even `N`. The standard graded bimodule
resolution has generator degrees `qN` and `qN+1` in homological degrees
`2q` and `2q+1`. An obstruction cochain of bidegree `(n,2-n)` would have
output degree `q(N-2)+2`, which is at least `N` for every `n>=3`.
There is no such component in `k[u]/(u^N)`. Hence the same arity induction
proves intrinsic formality, in either parity.

Put `d=N-2=M-1`. A minimal semifree right resolution of the residue of
`H=k[u]/(u^N)` has generators `a_i` with

```text
|a_(2q)|=|a_(2q+1)|=qd,
d_P(a_(2q+1))=a_(2q)u,
d_P(a_(2q+2))=a_(2q+1)u^(N-1).
```

A degree-zero lift `X` of the degree-zero Koszul-dual class is

```text
X(a_0)=0,
X(a_(2q+1))=a_(2q),
X(a_(2q))=a_(2q-1)u^d                  (q>=1).
```

A degree-`-d` lift `T` of the periodicity class is

```text
T(a_0)=T(a_1)=0,
T(a_(i+2))=(-1)^(di) a_i.
```

They obey `d_P X=X d_P` and `d_P T=(-1)^d T d_P`.
Evaluation on `a_3`, followed by augmentation, gives

```text
epsilon T X(a_3)=1,
epsilon X T(a_3)=(-1)^d.
```

Moreover `X^2` augments to zero, whereas every power of `T` and every
corresponding mixed odd-step class augments nontrivially on the appropriate
generator. These exhaust the dual resolution. With Claim 1's continuous
Koszul-dual identification, the corrected cohomology algebra is therefore

```text
H(Q)=k<x,eta>/(x^2, eta x-(-1)^d x eta),
|x|=0,       |eta|=-d,       Q=A /^L AfA.
```

For odd `M`, `d` is even and this is the previously recorded `B[eta]`.
For even `M`, `d` is odd and `eta x=-x eta`. In characteristic zero these
are different bimodule structures. Each negative component `B eta^q`
has ordinary left action and right action twisted by
`x -> (-1)^(dq)x`. The bridge-Tor identification remains

```text
Tor_j^(fAf)(pAf,fAp)=B eta^q   if j=qd-1>=1,
Tor_j^(fAf)(pAf,fAp)=0        otherwise.
```

For `M=2`, there is additionally a nonzero `H^(-1)(Q)=B eta`, with the
sign-twisted right action. This is the kernel of the forward multiplication
`pAf tensor_(fAf) fAp -> pAp`; it must not be omitted or identified with
positive bridge Tor. In particular the earlier injective-forward-pairing
reduction does not cover this newly restored branch.

This normal form does not give a finite-dimensional realization. It
identifies a precise missing branch rather than resolving the conjecture.

## The corrected trace and endpoint signs

The localized Hattori--Stallings calculation for `K=pAfA` remains valid.
It gives `tr_p(L_x|K)=x`. There is just one marked projective, in degree
`M-1`, so its lifted diagonal coefficient satisfies

```text
w=(-1)^(M-1)x mod pAfAp.
```

Thus the base-changed resolution of `B` has cells in degrees `0,M`, and
left multiplication by `x` acts there as

```text
diag(x,(-1)^(M-1)x).
```

The inclusion `S_p->B` still has endpoint comparison `(x,1)`. The terminal
sign agrees with the Koszul-dual twist. There is no contradiction from
these endpoint data in either parity.

## Canonical implications

- Withdraw the unconditional zero-Euler restriction and its parity and
  numerical consequences from established campaign state.
- Preserve the derived-quotient reformulation, the final-tail machinery,
  explicit propagation theorems, and the interval decomposition.
- Use the signed single-interval normal form for every `M>=2`.
- The earliest restored branch is `H(E)=k[u]/(u^3)`, with a sign-twisted
  negative generator and a noninjective forward Morita pairing.
- Neither the original conjecture nor its one-loop case is resolved.
