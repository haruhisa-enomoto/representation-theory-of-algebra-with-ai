Date: 2026-07-13 10:02 JST
Agent: codex
Type: proof

# Euler/source-map rejection has uniform fibers exactly on monotone forest packets

## 0. Outcome

There is a precise noncircular bridge from Iyama's Euler/source-map dynamics
to uniform quotient-closed fibers.  The appropriate local state is the
old-projective Green height on the complement of the packet.  Three extra
properties, none implied by rejectability or confluence, turn that state into
a uniform fiber:

1. the packet does not feed back into the residual Green equations;
2. its internal Euler columns are the incidence columns of a rooted forest;
3. the exterior forcing is the edge coboundary of a nonnegative height which
   weakly decreases away from the roots.

Under these hypotheses the admissible deleted subsets of the packet are
**exactly the ancestor-closed subsets of the forest**, independently of the
incoming height.  Thus the deleted-set polynomial factors by

```text
J_F(t)=sum_(T ancestor-closed in F) t^|T|.                (0.1)
```

For a chain of `m` vertices this is `[m+1]_t`.  This recovers the mechanism
of the equioriented `A_n` Euler row transfer, but the theorem also permits
several roots and genuine rooted-tree branching.  Its literal transpose is
the submodule version.

This is the strongest bridge proved here.  It is not equivalent to OP: it is
a checkable sufficient condition on one packet, and it gives an induction
whenever the residual profile is independently known.  Conversely, the
projective-injective rejection in `k[x]/(x^2)` violates the no-feedback
condition and has nonuniform fibers.  Thus even one-point two-sided
rejectability plus Iyama confluence does not supply any missing hypothesis.

The field is algebraically closed, the algebra is basic and
representation-finite, and modules are finite-dimensional **right** modules.

## 1. Direct-sum-safe Euler coordinates

Let `V=ind A`.  In the basis `V`, let

```text
Phi=1-Theta^++Tau^+,             alpha=1_(ind projective A). (1.1)
```

Columns are plus mesh/Euler columns; at a projective the boundary column is
`[P]-[rad P]`.  For `D subset V`, put `Phi_D=Phi[D,D]`.  Write

```text
Q(D) :<=> Phi_D is nonsingular and
          g_D=Phi_D^(-T) alpha_D is strictly positive.    (1.2)
```

The ambient principal-cone criterion says

```text
Q(D) iff V-D is quotient-closed.                          (1.3)
```

I independently checked the load-bearing direct-sum step in the proof of
`(1.3)`.  If `K=add(V-D)` and

```text
t_K(X)=sum_(f:K'->X, K' in K) im f,
```

then evaluation at `1 in A` gives

```text
(mod A)/[K](A,X) isomorphic to X/t_K(X).                 (1.4)
```

Maps through arbitrary objects of `add K`, not only one indecomposable,
occur in the trace.  Hence `K` is quotient-closed exactly when `(1.4)` is
nonzero for every `X notin K`: an epimorphism from a finite direct sum of
`K`-objects onto an outside indecomposable is equivalent to `t_K(X)=X`.

For a quotient-closed `K`, right rejectivity makes the finite factor
`tau`-category strict.  Its Green/Hom vector `(1.4)` therefore solves the
factor Euler equations.  Old-projective coverage excludes an internal
zero-middle translation pair, so the factor Euler matrix is the ambient
principal block `Phi_D`; this proves the forward direction of `(1.3)`.
Conversely, a positive solution of `(1.2)` excludes the same zero-middle
pair, is a positive right additive function, and hence makes the factor
strict.  Iyama's Green decomposition writes it as a nonnegative sum of
old-projective Hom rows.  Strict positivity gives old-projective coverage,
and `(1.4)` gives quotient closure.  This is the source-tight proof from
`2026-07-12-2321-codex-principal-cone-proof-correction.md` and
`2026-07-12-2322-codex-ambient-euler-principal-cone-criterion.md`, now
rechecked with the right-module and direct-sum conventions explicit.

The 1998 rejection paper uses the **minus/source** operator
`phi^-=1-theta^-+tau^-`.  Equation `(1.1)` is its plus/sink-handed partner,
because quotient closure is being tested.  Passing to `A^op` transposes the
matrix and returns to the source convention.  No unannounced handedness
identification is being made below.

## 2. The no-feedback forest-packet theorem

Partition the vertex set as

```text
V=B disjoint_union H.                                    (2.1)
```

Give `H` the structure of a rooted forest `F`.  For a nonroot vertex `v`,
write `p(v)` for its parent, and for a root `r` fix a positive number `a_r`.
Assume the following Euler conditions.

### (NF) No feedback into the base equations

```text
Phi[H,B]=0.                                               (2.2)
```

### (FI) Forest incidence inside the packet

For the column of `v`, restricted to the packet,

```text
Phi[H,H] e_v = e_v                         if v is a root,
Phi[H,H] e_v = e_v-e_(p(v))                otherwise,  (2.3)
```

and the old-projective defect on the packet is

```text
alpha_v=a_v>0 for roots,             alpha_v=0 otherwise. (2.4)
```

In the split module-category situation of `(1.1)`, `a_r=1` and every root
is an old projective.

### (MC) Monotone coboundary forcing

For a subset `E subset B` satisfying the base positivity test

```text
Phi_E nonsingular,          g_E=Phi_E^(-T)alpha_E>0,     (2.5)
```

define the exterior forcing on `H` by

```text
c_v(E)=alpha_v-sum_(x in E) Phi_(x,v) g_E(x).            (2.6)
```

Assume that there are numbers `b_v(E)` such that

```text
c_r(E)=a_r+b_r(E)                         for roots r,
c_v(E)=b_v(E)-b_(p(v))(E)                 for nonroots v, (2.7)

0<=b_v(E)<=b_(p(v))(E)                    for nonroots v. (2.8)
```

Thus the nonroot forcing is an edge coboundary of a height decreasing away
from each root.  The height may depend arbitrarily on the base state `E`.

> **Theorem 2.1 (monotone forest fiber).**  Under `(NF)--(MC)`, for every
> base-positive `E`,
>
> ```text
> Q(E union T)
> iff T is ancestor-closed in F.                          (2.9)
> ```
>
> Consequently the fiber polynomial is the state-independent polynomial
> `J_F(t)` from `(0.1)`.  If
>
> ```text
> F_B(t)=sum_(E satisfying (2.5)) t^|E|,
> F_Q(A;t)=sum_(D:V-D quotient-closed) t^|D|,
> ```
>
> then
>
> ```text
> F_Q(A;t)=J_F(t) F_B(t).                                 (2.10)
> ```

### Proof

Order the coordinates of `D=E union T` as `(E,T)`.  By `(NF)`,

```text
Phi_D = [ Phi_E       Phi[E,T] ] .                       (2.11)
        [   0         Phi_T   ]
```

Therefore `Phi_D^T g=alpha_D` first gives the unchanged base equation

```text
Phi_E^T g_E=alpha_E,                                    (2.12)
```

and then, at a selected packet vertex `v`, gives

```text
g_v-1_(p(v) in T) g_(p(v))=c_v(E),                       (2.13)
```

where the parent term is absent at a root.  Every principal forest block is
unitriangular in parent order, so nonsingularity is automatic.

Suppose `T` is ancestor-closed.  Starting at each selected root and using
`(2.7)` along the selected tree gives

```text
g_r=a_r+b_r(E),
g_v=g_(p(v))+b_v(E)-b_(p(v))(E)=a_r+b_v(E)>0.            (2.14)
```

Thus the full principal solution is positive.

Conversely, if `T` is not ancestor-closed, there is a selected nonroot `v`
whose parent is absent.  Its equation in `(2.13)` reads

```text
g_v=b_v(E)-b_(p(v))(E)<=0,                               (2.15)
```

contradicting strict positivity.  This proves `(2.9)`.  Taking `T=empty`
shows that every base-positive state occurs in the projection, and summing
`t^(|E|+|T|)` proves `(2.10)`.  By `(1.3)`, all closure assertions include
factors of arbitrary direct sums.  QED.

For a rooted tree with root `r`, the fiber polynomial has the recursion

```text
J_F(t)=1+t product_(u child of r) J_(F_u)(t);             (2.16)
```

for a forest, multiply over its rooted components.  In particular a chain
of `m` vertices gives

```text
J_F(t)=1+t+...+t^m=[m+1]_t.                              (2.17)
```

## 3. Relation to the A_n height transfer and to Iyama rejection

For the outer interval row in the triangular AR quiver of equioriented
`A_n`, take

```text
H={X_(1,1),...,X_(1,n)},
root=X_(1,n),            p(X_(1,j))=X_(1,j+1).          (3.1)
```

The lower triangular packet is `B`.  Its equations do not use an outer-row
height, giving `(NF)`.  Put

```text
b_(X_(1,j))(E)=g_E(X_(2,j)).                             (3.2)
```

The row mesh equation is exactly `(2.7)`, while the lower-row theorem gives

```text
0<=g_E(X_(2,j))<=g_E(X_(2,j+1)),                         (3.3)
```

which is `(2.8)` in the parent orientation `(3.1)`.  Theorem 2.1 therefore
gives the `n+1` upper-end prefixes and the scalar `[n+1]_t` of
`2026-07-13-0913-codex-a4-three-branch-euler-row-transfer.md`.  The proof
also explains why the numerical heights may vary (`1,2,3,...`) without
changing the fiber: only their coboundary appears, and it telescopes in
`(2.14)`.

This is the exact positive connection to Iyama's 1998 dynamics.  The packet
columns `(2.3)` are elementary Euler/source-map moves.  Principal
compression or the Green ladder supplies a canonical exterior height
`b(E)`; the monotone coboundary condition makes every legal selected
component flow to an old-projective root.  Asynchronous confluence alone
only says that an objectwise compression is canonical.  It says none of
`(NF)`, `(2.7)`, or `(2.8)`, and therefore does not make the closed-set
fibers uniform.

The theorem suggests a concrete marked-translation-quiver search which is
strictly weaker than solving OP: find packets whose internal Euler block is
a forest incidence block, then prove monotonicity of their exterior hammock
heights.  A branching packet would contribute `(2.16)`, not necessarily a
q-integer.

## 4. Minimal rejective obstruction, in the same Euler coordinates

Let

```text
A=k[x]/(x^2).
```

Its indecomposables are the simple `S` and projective-injective `P`.  The
AR sequence is

```text
0 -> S -> P -> S -> 0,
```

and `rad P=S`.  In the order `(S,P)`, the plus Euler matrix and projective
wall are

```text
Phi=[ 2 -1 ],                 alpha=(0,1)^T.             (4.1)
    [ -1 1 ]
```

Removing the projective-injective `P` is a one-point two-sided cosemisimple
rejection.  Nevertheless the quotient-closed family is

```text
empty, {S}, {S,P}.                                      (4.2)
```

Thus, treating `H={P}` as an independent singleton row, the fiber over the
base state `empty` has one point while the fiber over `{S}` has two.  This
is the direct-sum-safe minimal failure already observed categorically in
`2026-07-13-1325-codex-independent-prefix-chain-multiplier.md`.

The Euler theorem diagnoses the failure before any enumeration.  With
`B={S}` and `H={P}`,

```text
Phi[H,B]=[-1] !=0,                                      (4.3)
```

so `(NF)` fails: the rejected coordinate and the earlier simple cannot be
separated into a Boolean forest packet.  Taking the whole chain `(S,P)`
instead produces the correct three-state prefix.  Hence the missing
uniformity is not hidden in Iyama's terminal normal form; it is exactly a
cross-packet Euler coupling.

The monotonicity assumption is independently sharp at the local linear
level.  On a two-vertex rooted chain, if `b_child>b_root`, then the forcing
of a selected child whose root is absent is positive rather than
nonpositive, so `{child}` becomes an additional admissible state.  This is
only a sharpness example for the Euler lemma, not an AR-realizable
counterexample to OP.

## 5. Dual theorem and a noncircular OP peel

Apply Theorem 2.1 to

```text
(Phi^T,beta),                beta=1_(ind injective A).   (5.1)
```

This gives the literal submodule version: the dual no-feedback block, dual
forest incidence, and a monotone old-injective height produce the same
ancestor-closed fiber polynomial.  This is the correct right-module
translation of the source-handed statement; equivalently apply the quotient
theorem to `A^op`.

Suppose a Q packet and an S packet (their coordinate sets may differ) give

```text
F_Q(A;t)=J_Q(t) F_Q^res(t),
F_S(A;t)=J_S(t) F_S^res(t).                              (5.2)
```

If `J_Q=J_S` and the residual deleted-set profiles are equal by an
independent theorem for a smaller algebra/category, then `(5.2)` proves OP
for `A`.  No equality for `A` is used in the hypotheses, so this is a genuine
induction step rather than an equivalent-strength reformulation.

For kept-size profiles, if the packet has `m` vertices then the factor is

```text
q^m J_F(q^(-1)),                                         (5.3)
```

because `R_Q(A;q)=q^|V| F_Q(A;q^(-1))`.  In the chain case `(2.17)` is
palindromic, so the familiar kept-size multiplier is again `[m+1]_q`.

The remaining global problem is now precise.  Iyama's marked translation-
quiver rejection criterion can locate candidate packets and reconstruct the
residual AR quiver, but a successful OP induction must additionally prove
the no-feedback and monotone-coboundary conditions on matched Q/S packets,
and must identify their residual profiles.  The 1998 theory supplies none
of those three enumerative assertions automatically.

## Proposed ledger changes

None without owner instruction.  If later recorded, Theorem 2.1 and its dual
are `proved/agent`; the `k[x]/(x^2)` calculation is a minimal obstruction to
deriving uniform fibers from one-point rejectability/confluence alone.
