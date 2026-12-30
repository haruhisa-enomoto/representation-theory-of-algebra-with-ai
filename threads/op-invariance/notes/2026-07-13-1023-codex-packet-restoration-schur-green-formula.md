Date: 2026-07-13 10:23 JST
Agent: codex
Type: proof

# Exact packet-restoration fibers are principal Green downdates

## 0. Outcome

The exact block-Green/Schur lemma requested by
`2026-07-13-1012-codex-iyama-packet-green-fiber-probe.md` is elementary but
useful.  Fix a quotient-closed residual base `B`, let

```text
D=ind A-B,
```

and let `S subset D` be a packet whose vertices may be restored to `B`.
Write

```text
G=Phi_D^(-1),             w=alpha_D^T G>0.               (0.1)
```

For `T subset S`, restoring `T` means replacing the deleted set `D` by
`R=D-T`.  Then the new old-projective Green row is exactly

```text
w^(T)=w_R-w_T G_TT^(-1)G_TR.                             (0.2)
```

Thus `B union T` is quotient-closed if and only if `G_TT` is nonsingular
and `(0.2)` is strictly positive.  The dual submodule formula is

```text
z^(T)=z_R-G_RT G_TT^(-1)z_T,
z=G beta_D>0.                                             (0.3)
```

These formulas include quotients/submodules of arbitrary direct sums through
the ambient principal-cone theorem.  They prove that the full packet Green
height `w_T` cannot determine the fiber: the exterior response rows `G_TR`
are also present.  They also identify the precise theorem still missing
behind the computational one-AR-shell candidate: for rejectable packets,
one would have to reconstruct the signs in `(0.2)` from the scalar Green
values and zero support on that shell.

The formula is local in the *number of restored vertices* but not in AR
distance.  No unjustified locality claim is made.

## 1. Conventions and direct-sum safety

Let `A` be basic representation-finite over an algebraically closed field,
and use finite-dimensional **right** modules.  Let

```text
Phi=1-Theta^++Tau^+,        alpha=1_(projectives),
beta=1_(injectives).                                        (1.1)
```

For a deleted set `X`, the source-tight ambient principal-cone theorem says

```text
ind A-X is quotient-closed
 iff Phi_X is nonsingular and alpha_X^T Phi_X^(-1)>0,     (1.2Q)

ind A-X is submodule-closed
 iff Phi_X is nonsingular and Phi_X^(-1)beta_X>0.         (1.2S)
```

The direct-sum point is load-bearing.  On the Q side,

```text
(mod A)/[add(ind A-X)](A,M)
 isomorphic to M/t_(add(ind A-X))(M),                     (1.3)
```

where the trace sums images of maps from all finite direct sums.  Its
nonvanishing for every `M in X` is exactly factor closure of the complement.
The S side is the joint-kernel dual.  Thus use of `(1.2Q)--(1.2S)` below does
not replace `Fac(add C)` by factors of individual indecomposables.

## 2. Principal inverse identity

Let `M` be any invertible square matrix with inverse `G`, and partition its
indices as

```text
D=R disjoint_union T.                                    (2.1)
```

Jacobi's complementary-minor identity gives

```text
M_RR is nonsingular iff G_TT is nonsingular.             (2.2)
```

When these conditions hold, the inverse of the principal block is the Schur
complement in the **inverse** matrix:

```text
M_RR^(-1)=G_RR-G_RT G_TT^(-1)G_TR.                      (2.3)
```

This follows directly by block inversion, and includes `T=empty` with the
usual vacuous convention.

## 3. Quotient packet-restoration theorem

Take `M=Phi_D`, assume `B=ind A-D` is quotient-closed, and put

```text
G=M^(-1),                   w=alpha_D^T G>0.             (3.1)
```

For `T subset S subset D`, set `R=D-T`.  By `(2.2)`, the new principal
Euler block `Phi_R` is nonsingular exactly when `G_TT` is.  From `(2.3)`,

```text
alpha_R^T Phi_R^(-1)
 =alpha_R^T(G_RR-G_RT G_TT^(-1)G_TR).                   (3.2)
```

Now split the known wall row `(3.1)`:

```text
w_R=alpha_R^T G_RR+alpha_T^T G_TR,
w_T=alpha_R^T G_RT+alpha_T^T G_TT.                      (3.3)
```

Subtracting `w_T G_TT^(-1)G_TR` from the first equality cancels the
`alpha_T` term and turns the `alpha_R` term into `(3.2)`.  Hence

```text
alpha_R^T Phi_R^(-1)
 =w_R-w_T G_TT^(-1)G_TR.                                (3.4)
```

Combining `(3.4)` with `(1.2Q)` proves:

> **Theorem 3.1 (Q restoration).**  For every `T subset S`,
>
> ```text
> B union T is quotient-closed
> iff G_TT is nonsingular and
>     w_R-w_T G_TT^(-1)G_TR>0.                           (3.5)
> ```

In particular, the exact full fiber

```text
{T subset S:B union T is quotient-closed}                (3.6)
```

is determined by the response state

```text
(w_D,G[S,D]).                                            (3.7)
```

This is a sufficient exact state, not a claim of minimality.  Only the rows
of `G` sourced in the packet occur because `T subset S`.

## 4. Submodule dual

Assume instead that `B` is submodule-closed and put

```text
G=Phi_D^(-1),                   z=G beta_D>0.             (4.1)
```

Multiplying `(2.3)` by `beta_R` and using

```text
z_R=G_RR beta_R+G_RT beta_T,
z_T=G_TR beta_R+G_TT beta_T                              (4.2)
```

gives

```text
Phi_R^(-1)beta_R
 =z_R-G_RT G_TT^(-1)z_T.                                (4.3)
```

Therefore:

> **Theorem 4.1 (S restoration).**
>
> ```text
> B union T is submodule-closed
> iff G_TT is nonsingular and
>     z_R-G_RT G_TT^(-1)z_T>0.                           (4.4)
> ```

The exact S fiber is determined by `(z_D,G[D,S])`.  This is also obtained by
applying Theorem 3.1 to `A^op`; the displayed formula audits the transpose
and right-module conventions directly.

## 5. What this says about Iyama packet heights

The packet-only statistic tested in the 1012 computation is `w_S` on the Q
side and `z_S` on the S side.  Equations `(3.5)` and `(4.4)` show exactly
what it omits:

```text
Q: the packet-to-exterior response G[S,D],
S: the exterior-to-packet response G[D,S].               (5.1)
```

The source-cap collision in that note is therefore structurally forced,
not an anomaly.  Its two residual bases keep the same scalar value at the
projective-injective packet, while the response to the neighboring quotient
or submodule changes whether the downdated vector is positive.

For comparison, the no-feedback theorem in
`2026-07-13-1002-codex-euler-forest-fiber-bridge.md` works in the opposite
construction direction: it starts from a residual deleted pattern and adds
a packet.  Its block-triangular hypothesis kills the Schur backreaction,
while forest incidence and a monotone coboundary make the remaining forcing
path sums telescope.  Formula `(3.5)` is the unrestricted restoration-side
counterpart.

## 6. The exact one-shell residue

The 1012 computation verified, on its stated 24,364-fiber scope, that the
much smaller scalar state

```text
w restricted to N[S], extended by zero on the selected base             (6.1Q)
```

determines the full Q fiber, with the column dual for S.  Formula `(3.5)`
does **not** prove that statement: a generic matrix requires the dense
response rows in `(5.1)`.  Even for an AR Euler matrix, `Tau` gives matrix
couplings which are not literally one AR arrow, so ordinary sparse-matrix
locality is insufficient.

A proof of the one-shell principle would need a representation-theoretic
Dirichlet uniqueness statement of the following precise form:

```text
for a two-sided rejectable packet S, the signs of every downdate
w_R-w_T G_TT^(-1)G_TR are determined, for all T subset S,
by the marked packet and the zero-extended scalar wall solution on N[S]. (6.2)
```

Iyama's source-map deformation and Section 5.5 AR reconstruction are
plausible tools for `(6.2)`: the correction term in `(3.5)` is a particular
linear combination of the packet Hom hammocks, and away from the packet it
satisfies homogeneous mesh equations.  However, neither objectwise
confluence nor the published local rejectability criterion states the
required scalar boundary uniqueness.  Thus `(6.2)` remains open and the
zero-collision corpus remains computational evidence, not a theorem.

The exact theorem proved here already narrows the target: one need not
compare arbitrary closure fibers directly; one must control a family of
principal Green downdates sourced on the rejectable packet.

## Proposed ledger changes

None without owner instruction.  If later recorded, Theorems 3.1 and 4.1
are `proved/agent`; the one-shell compression `(6.2)` remains open and is
only verified in the scope of the 1012 computation note.
