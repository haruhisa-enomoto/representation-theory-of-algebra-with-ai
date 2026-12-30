Date: 2026-07-13 14:38 JST
Agent: codex
Type: proof

# Two-ended visible-parabolic lemma by separate terminal washes

## 0. Outcome

Let `Q` be an arbitrary orientation of the type-`A_n` path on vertices
`1,...,n`.  Fix

```text
1 <= l < r <= n,                    r >= l+2,
H_L=[1,l],                          H_R=[r,n],
K=[l+1,r-1].
```

Assume that the two boundary arrows point from the middle into the retained
terminal components:

```text
l+1 -> l,                           r-1 -> r.              (0.1)
```

The orientation inside `K`, and the orientations inside `H_L,H_R`, are
arbitrary.  Condition `(0.1)` is exactly what is needed to delete all vertices
of `K` successively as sources while retaining `H_L union H_R`: the oriented
middle path is acyclic, and no retained endpoint sends an arrow into it.

For `w in W=S_(n+1)`, let `C_w(Q)` be the ORT quotient-closed category in the
complement convention.  Let

```text
u_L = the values 1,...,l+1 in their order of occurrence in w,
u_R = the values r,...,n+1 in their order of occurrence in w,
      with r-1 subtracted from every value.                (0.2)
```

Thus `u_L in S_(l+1)`, `u_R in S_(n-r+2)`, and
`u=(u_L,u_R)` is the left-parabolic component of `w` for

```text
W_J=S_(l+1) x S_(n-r+2),
J={s_1,...,s_l} union {s_r,...,s_n}.                       (0.3)
```

Define the two outgoing-cut packets

```text
D_L = {[i,j] subset [1,l] : j<l and j -> j+1},
D_R = {[i,j] subset [r,n] : i>r and i -> i-1},
D   = D_L union D_R,
B   = ind(H_L disjoint union H_R) minus D.                 (0.4)
```

Here `[i,j]` denotes the interval indecomposable.  The new conclusion is the
exact simultaneous visible-state identity

```text
(C_w(Q) intersect ind(H_L disjoint union H_R)) intersect B
   = C_u(H_L disjoint union H_R) intersect B.              (VPL)
```

Equivalently, the actual two-component restriction and the disconnected
left-parabolic ORT state differ only in `D_L union D_R`.

The clean proof does **not** require a new internal-source heap theorem.  It
uses the terminal full-fiber orientation wash separately for the two terminal
components, followed by the already audited one-ended source-deletion lemma.
The two washes use different reference orientations; this is legitimate and
is the reason the proof works for arbitrary orientations in the middle.

## 1. The left terminal component

Construct an auxiliary orientation `Q^(L)` as follows.

* Keep every arrow internal to `H_L` and keep the boundary arrow
  `l+1 -> l`.
* Make every remaining edge point to the left.

Thus, outside the arbitrarily oriented terminal overlap `H_L`, the auxiliary
quiver is the equioriented source arm

```text
n -> n-1 -> ... -> l+1 -> l.                              (1.1)
```

The terminal full-fiber wash theorem in
`2026-07-13-1032-codex-full-terminal-fiber-wash-and-mixed-arm-op.md`,
independently audited in
`2026-07-13-1041-codex-terminal-fiber-wash-independent-audit.md`, gives for
the **same** Weyl label `w`

```text
C_w(Q) intersect ind H_L = C_w(Q^(L)) intersect ind H_L.  (1.2)
```

There is no problem in changing the orientation of all of `H_R` in this
comparison.  The split-map proof of the wash says that an indecomposable
`N` supported on `H_L` is a summand of the common preprojective ideal `I_w`
exactly when there are split maps `N -> I_w -> N`.  Their components vanish
off `H_L`, so their morphism equations use only arrows internal to or incident
with `H_L`.  Every other edge, including every edge internal to `H_R`, may be
reversed without affecting `(1.2)`.

Reflect the one-ended AR-heap source-deletion lemma of
`2026-07-13-1630-codex-sdl-ar-heap-proof.md` across the type-`A_n` diagram.
The Coxeter-system automorphism preserves the ORT label, left-parabolic
decomposition, and length after applying the same reflection to all three.
It gives the right-attached version

```text
(C_w(Q^(L)) intersect ind H_L) triangle C_(u_L)(H_L)
   subset D_L.                                             (1.3)
```

The indexing in `(1.3)` is worth making explicit.  Deleting the right source
arm leaves the value block `[1,l+1]`; its relative value pattern is precisely
the first sequence in `(0.2)`.  Reflection changes the one-ended mutable rows
`[i,j]` at a left outgoing cut into the intervals ending at a right outgoing
cut, exactly the set `D_L` in `(0.4)`.  Combining `(1.2)` and `(1.3)` proves
the `H_L` part of `(VPL)`.

## 2. The right terminal component

Now construct a different auxiliary orientation `Q^(R)`.

* Keep every arrow internal to `H_R` and keep the boundary arrow
  `r-1 -> r`.
* Make every remaining edge point to the right.

The exterior is now the ordinary equioriented entering arm

```text
1 -> 2 -> ... -> r-1 -> r.                                (2.1)
```

The same-`w` terminal wash and the unreflected one-ended source-deletion lemma
give

```text
C_w(Q) intersect ind H_R = C_w(Q^(R)) intersect ind H_R,  (2.2)

(C_w(Q^(R)) intersect ind H_R) triangle C_(u_R)(H_R)
   subset D_R.                                             (2.3)
```

Here deleting the first `r-1` values and subtracting `r-1` leaves exactly the
second pattern in `(0.2)`.  The one-ended outgoing-cut packet is exactly
`D_R`.

The reference orientations `Q^(L)` and `Q^(R)` need not agree with each
other.  Equations `(1.2)` and `(2.2)` compare each of them separately with
the same original category `C_w(Q)`.  Hence `(1.3)` and `(2.3)` hold
simultaneously for that original category.  Their union is `(VPL)`.

## 3. Exact left-parabolic convention and grading

The value-pattern description `(0.2)` is exactly the left-parabolic
projection, not an inverse or a right-coset convention.  Left multiplication
by `s_i` swaps the values `i,i+1`.  The minimal left-coset representatives
`x in ^J W` are therefore precisely the permutations in which the values in
each block

```text
[1,l+1],                 [r,n+1]                           (3.1)
```

occur increasingly.  Relabeling the values inside each block by the inverse
of its occurrence pattern turns `w` into this unique `x`; hence

```text
w = tilde(u) x,           u in W_J, x in ^J W,
ell(w)=ell(u)+ell(x).                                      (3.2)
```

The length equality can also be read directly from inversions: `ell(u)` is
the sum of the within-block inversions, while `ell(x)` contains all remaining
inversions.  The values `l+2,...,r-1`, when present, are singleton parabolic
blocks and contribute no internal inversions.

Put

```text
N   = binom(n+1,2),
N_J = binom(l+1,2)+binom(n-r+2,2),
Delta=N-N_J.                                               (3.3)
```

Since ORT grades by the complement,

```text
|C_w(Q)|
 = N-ell(w)
 = (N_J-ell(u))+(Delta-ell(x))
 = |C_u(H_L disjoint union H_R)|+(Delta-ell(x)).           (3.4)
```

This is an identity for the size of the **full** ORT category.  It does not
assert that the literal restriction has the same size as `C_u(H)`: the
uncontrolled `D` coordinates can change.

The exact visible-state pushforward is consequently as follows.  For every
`V subset B`, define

```text
A_V(q)=sum q^|C_w(Q)|
       over w with (C_w(Q) intersect ind H) intersect B=V,

H_V(q)=sum q^|C_u(H)|
       over u in W_J with C_u(H) intersect B=V.            (3.5)
```

Then `(VPL)` and the bijection `w <-> (u,x)` give

```text
A_V(q)=K_(n;l,r)(q) H_V(q),                                (3.6)

K_(n;l,r)(q)
 = sum_(x in ^J W) q^(Delta-ell(x))
 = P_(S_(n+1))(q)/(P_(S_(l+1))(q)P_(S_(n-r+2))(q))
 = [n+1]!_q/([l+1]!_q [n-r+2]!_q).                        (3.7)
```

The second equality in `(3.7)` uses palindromicity of the finite parabolic
quotient.  Formula `(3.6)` is the precise graded/coset factor: any continuation
functional which factors through the visible state `B` acquires the same
factor.  No such conclusion is available for a functional which detects the
outgoing packets `D_L,D_R`.

## 4. The two `A_3` zigzags

The smallest in-scope case is the source zigzag

```text
1 <- 2 -> 3,                 l=1, r=3.                    (4.1)
```

Both retained components are one point, so `D_L=D_R=empty`.  A sink-first
ORT root word is

```text
[1,1], [3,3], [1,3], [2,3], [1,2], [2,2].                (4.2)
```

Thus the two retained simple roots occur in the first two, disjoint
comparators.  For every `w in S_4`, `S_1` is kept exactly when value `1`
occurs before value `2`, and `S_3` is kept exactly when value `3` occurs
before value `4`.  These are exactly the two block states `C_(u_L)(A_1)` and
`C_(u_R)(A_1)`.  This proves `(VPL)` directly in the cheapest case.  Its
coset factor is

```text
[4]!_q/[2]!_q^2 = 1+q+2q^2+q^3+q^4.                      (4.3)
```

The opposite sink zigzag is a necessary adversarial control:

```text
1 -> 2 <- 3.                                               (4.4)
```

It is outside the source-deletable hypothesis.  Here a sink-first root word
is

```text
[2,2], [1,2], [2,3], [1,3], [3,3], [1,1].                (4.5)
```

For `w=1243`, the ORT missing set is only `{[2,3]}`, so the actual
restriction keeps both `S_1,S_3`.  But the right value-block pattern is
`43`, i.e. `21` after normalization, whose `A_1` ORT category is empty.
Since `D_L=D_R=empty`, `(VPL)` fails.  Therefore the boundary-source
condition `(0.1)` is load-bearing and cannot be replaced by an arbitrary
two-ended deletion claim.

## 5. What Iyama's rejective-chain paper does and does not supply

I checked Osamu Iyama, *Rejective subcategories of artin algebras and
orders*, from the local arXiv TeX

```text
references/items/arxiv/math-0311281v1/source/CHAIN.tex.
```

The exact conceptual support is:

* lines 519--538 define right rejective subcategories and prove, for artin
  algebras/orders, that they are exactly the subcategories closed under
  factor modules; the right approximation is the full trace
  `sum im(Y -> X)`, so quotients of arbitrary direct sums are built in;
* lines 704--744 prove composition/refinement facts for rejective chains;
* lines 771--826 define the radical-trace cancellation functor and show that
  successive cancellations of a factor-closed finite subcategory form a
  complete total right rejective chain; the preprojective partition is listed
  as a standard example.

This is genuinely aligned with the present mechanism: quotient-closed
categories are right rejective (after translating Iyama's left-module
convention to the repository's right-module convention), and source peeling
should be organized as composable trace/rejection steps rather than as
single-module quotient tests.

However, the paper contains no ORT/Weyl labeling, no root-labelled sorting
restriction, no outgoing-cut packet `D`, and no graded Poincare quotient
formula `(3.7)`.  Thus Iyama is conceptual support for the rejective-chain
architecture, **not** a published source for `(VPL)` or the q-factor.  The
proof of those statements is the terminal preprojective-ideal wash plus the
audited AR-heap SDL and the elementary parabolic inversion split above.

## 6. Scope and use

The theorem is over an algebraically closed field, matching the ORT and
terminal-wash scope.  It handles arbitrary internal orientations on all
three pieces `H_L,K,H_R`, subject only to the two boundary arrows `(0.1)`.

It is an interface theorem, not OP by itself.  To obtain a new OP peeling
step, one must still prove that the rest of the algebra sees both outgoing
packets `D_L,D_R` only through a continuation functional which factors
through `B`.  If that independent invisibility statement holds, `(3.6)`
supplies the exact two-ended parabolic multiplier.  Without it, `(VPL)`
does not control the mutable rows and must not be advertised as a full fiber
factorization.

## Proposed ledger changes

None without owner instruction.  If later recorded, classify `(VPL)` and
the visible-state factor `(3.6)` as `proved/agent`; cite the terminal-wash
proof/audit, the 16:30/16:32/16:35 SDL proof chain, and this note.  Cite
Iyama only for rejective-chain conceptual provenance, not as literature proof
of the graded lemma.
