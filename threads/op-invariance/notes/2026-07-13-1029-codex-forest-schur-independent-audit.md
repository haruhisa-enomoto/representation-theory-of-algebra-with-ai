Date: 2026-07-13 10:29 JST
Agent: codex
Type: proof

# Independent audit: the forest/path-sum and Schur-restoration package passes, with two omitted justifications

## 0. Verdict

I independently audited the mathematical package in

```text
2026-07-13-1002-codex-euler-forest-fiber-bridge.md,
2026-07-13-1008-codex-forest-packet-path-sum-chambers.md,
2026-07-13-1012-codex-path-sum-chamber-minimality-correction.md,
2026-07-13-1012-codex-iyama-packet-green-fiber-probe.md,
2026-07-13-1023-codex-packet-restoration-schur-green-formula.md.
```

The forest membership theorem, its path-sum refinement, and both Schur
downdate formulas are correct in their stated module-category scope.  The
deleted/kept and Q/S conventions are consistent.  The 1002 factorization is
also over all deleted sets, not merely those whose base projection was
assumed positive.

Two justifications should accompany future use of the 1002 theorem:

1. the proof should explicitly show that every accepted full deleted set
   projects to a base-positive set;
2. the displayed monotonicity assumptions do not explicitly say that the
   height at an isolated forest root is nonnegative, but this follows in the
   stated AR-Euler setting from the projective boundary column.  For a
   theorem about arbitrary block matrices, one must instead add
   `b_r>=0` (or merely `a_r+b_r>0`) at every root.

These are proof omissions, not counterexamples to the stated theorem for an
AR Euler matrix of a module category.  The word "exactly" in the title of
the 1002 note is not a necessity claim: the 1008 note correctly replaces the
monotone cone by the exact path-sum test.

No OP theorem, one-shell locality theorem, or chamber-balance theorem follows
from this package.

## 1. Handedness and the ambient criterion

The Q criterion uses a column Green vector

```text
g_D=Phi_D^(-T) alpha_D,
Phi_D^T g_D=alpha_D.                                  (1.1)
```

Equivalently, the 1023 note writes the same vector as the row

```text
w_D=alpha_D^T Phi_D^(-1)=g_D^T.                       (1.2)
```

The S criterion is the literal column-dual

```text
z_D=Phi_D^(-1) beta_D.                                (1.3)
```

Thus the forest equations, Q Schur formula, and S Schur formula use the same
matrix convention; no unnoticed transpose occurs.

I also rechecked the direct-sum point needed from the ambient principal-cone
criterion.  If `K=add(V-D)`, evaluation at `1 in A` identifies

```text
(mod A)/[K](A,X) = X/t_K(X),                           (1.4)
```

where `t_K(X)` is the sum of the images of all maps from objects of `add K`.
If a quotient of an object of `add K` has an indecomposable summand outside
`K`, composition with the summand projection gives an epimorphism onto that
outside indecomposable.  Conversely such an epimorphism makes its trace all
of the target.  Hence nonvanishing of `(1.4)` on every outside indecomposable
is exactly closure under quotients of arbitrary finite direct sums, not the
unsafe single-indecomposable test.  The joint-kernel argument gives the S
dual.  The source-tight proof in the 2321/2322 principal-cone notes therefore
supplies precisely the closure predicate used here.

## 2. Forest block and exhaustion of all deleted sets

Write a deleted set uniquely as

```text
D=E disjoint_union T,       E subset B, T subset H.
```

Under `Phi[H,B]=0`, its principal matrix and Q equations are

```text
Phi_D = [Phi_E  Phi[E,T]],
        [  0       Phi_T ],

Phi_E^T g_E=alpha_E,
g_v-1_(p(v) in T)g_(p(v))=c_v(E).                     (2.1)
```

Every forest principal block `Phi_T` is unitriangular in parent order.  This
not only proves the recursion used in 1002; it fills the exhaustion step
which was left implicit there.  If a full set `D` is Q-accepted, block
triangularity forces `Phi_E` to be nonsingular, and the restriction of the
positive full solution is exactly

```text
g_E=Phi_E^(-T)alpha_E>0.                               (2.2)
```

Thus its projection `E` is base-positive.  Conversely, every base-positive
`E` and every packet set admitted by the forest recursion gives an accepted
full `D`.  Consequently the sum in

```text
F_Q(A;t)=J_F(t) F_B(t)                                 (2.3)
```

really ranges over every deleted set; none are silently lost.

There is one small root-positivity line missing from the written proof.  In
the algebraically closed module setting, `alpha_r=a_r>0` makes a forest root
`r` an old projective, and its plus-Euler boundary column is

```text
Phi e_r=e_r-[rad r].                                   (2.4)
```

All exterior entries in that column are nonpositive.  Since `g_E>0`,

```text
c_r=a_r-sum_(x in E)Phi_(x,r)g_E(x) >= a_r>0,
b_r=c_r-a_r>=0.                                        (2.5)
```

This includes an isolated root, where the edge inequalities alone would be
vacuous.  Formula `(2.5)` justifies the root case of
`g_v=a_r+b_v>0`.  If the lemma is exported from AR Euler matrices to generic
block matrices, `(2.5)` is unavailable and root positivity must be imposed.

With this understood, the converse is exact: a selected component beginning
at a nonroot has first coordinate

```text
b_v-b_(p(v))<=0,
```

whereas an ancestor-closed component telescopes to `a_r+b_v>0`.  Hence the
fiber is precisely the ancestor-closed-set lattice.

## 3. Exact path sums and the minimality correction

For a fixed base-positive `E`, recurrence `(2.1)` gives, without any
monotonicity assumption,

```text
g_D(v)=sum_(w in [r_T(v),v]) c_w(E).                   (3.1)
```

The principal packet block is already nonsingular, so positivity of all
coordinates in `(3.1)` is necessary and sufficient.  The complete sign
vector of consecutive path sums is therefore an exact determining state for
the fiber.

The 1012 correction is also correct.  On the chain `(r,a,b)`, each of

```text
(-1,2,-1/2),       (-3,2,-1/2)
```

admits exactly `empty,{a},{a,b}`.  Their `r` coordinate is already negative,
so the differing sign of the later `r`-to-`a` sum cannot affect a legal
selected component.  Thus the full sign state determines the fiber but is
not minimal.

## 4. Schur restoration, with the sides written out

Let `M=Phi_D`, `G=M^(-1)`, and `D=R disjoint_union T`.  Jacobi's principal
minor identity and block inversion give

```text
Phi_R nonsingular iff G_TT nonsingular,
Phi_R^(-1)=G_RR-G_RT G_TT^(-1)G_TR.                   (4.1)
```

On the Q side, put `w=alpha_D^T G`.  Since

```text
w_R=alpha_R^T G_RR+alpha_T^T G_TR,
w_T=alpha_R^T G_RT+alpha_T^T G_TT,
```

direct cancellation yields

```text
w_R-w_T G_TT^(-1)G_TR=alpha_R^T Phi_R^(-1).           (4.2)
```

On the S side, `z=G beta_D` similarly gives

```text
z_R-G_RT G_TT^(-1)z_T=Phi_R^(-1)beta_R.               (4.3)
```

Here `B=V-D` is kept and restoring `T` replaces the deleted set by
`R=D-T`, so the new kept category is exactly `B union T`.  Equations
`(4.1)--(4.3)` therefore prove the two restoration criteria for every
`T subset S`; the conventions are not reversed.  For `T=empty` and `R=empty`
the usual vacuous conventions give the correct endpoint cases.

The response states claimed in 1023 are sufficient: Q uses `w_D` and the
rows `G[S,D]`, while S uses `z_D` and the columns `G[D,S]`.  Packet heights
alone omit the exterior response.  The Schur formula does not imply that an
ordinary first AR shell suffices; the 1023 note correctly leaves that as the
open Dirichlet-uniqueness statement `(6.2)`.

## 5. The projective-injective obstruction and the computation

For `A=k[x]/(x^2)` in the order `(S,P)`, direct calculation gives

```text
Phi = [ 2 -1 ],       alpha=(0,1)^T,
      [-1  1 ]
```

and the kept quotient-closed sets are

```text
empty, {S}, {S,P}.                                     (5.1)
```

For the kept-base projection along the singleton packet `{P}`, the fiber
sizes are therefore `1` over `empty` and `2` over `{S}`, exactly as stated
in 1002.  In deleted coordinates the same failure appears with the sizes
reversed: over deleted base `E=empty`, both `T=empty,{P}` are accepted,
whereas over `E={S}` only `T={P}` is accepted.  There is no convention
contradiction.  The obstruction is exactly

```text
Phi[{P},{S}]=[-1] !=0,                                 (5.2)
```

so the accepted full deleted set `{S,P}` can project to the non-positive
base set `{S}`.  This illustrates why the exhaustion argument in Section 2
requires no feedback.

Finally I reran the 1012 packet computation independently with

```bash
bash tools/uv-run python \
  experiments/op-invariance/iyama_packet_green_fiber_probe.py \
  --all-fixed \
  --out-json /tmp/forest-schur-audit-packet-all.json \
  --out-md /tmp/forest-schur-audit-packet-all.md
```

Both temporary outputs were byte-for-byte identical to the recorded JSON
and Markdown artifacts.  This reproduces the stated `318` packet/side
systems, `24,364` exact fibers, packet-height collisions in `256` systems,
and zero one-shell collisions in the fixed scope.  Inspection of the script
also confirms that its Fac family comes from the full Hom-image Horn system
and its Sub family from the joint-kernel dual.  This remains finite
verification only.

## Proposed ledger changes

None without owner instruction.  If the package is later recorded, the
forest/path-sum and Schur-restoration theorems pass independent audit by
codex on 2026-07-13, subject to retaining the two explicit justifications in
Sections 2 and the strict finite scope of the one-shell computation.
