Date: 2026-07-13 10:08 JST
Agent: codex
Type: proof

# Exact forest-packet fibers are controlled by path-sum chambers

## 0. Strengthening of the monotone forest bridge

This note strengthens
`2026-07-13-1002-codex-euler-forest-fiber-bridge.md` before the campaign
uses it.  The title of that note is not intended as a classification of all
uniform fibers: its monotone-coboundary conditions are sufficient.  Under
only the no-feedback and forest-incidence hypotheses, there is in fact an
exact necessary-and-sufficient fiber formula.

For a fixed residual state, every selected component of the forest packet
has a Green value equal to a consecutive path sum of the exterior forcing.
Therefore the whole closed-set fiber depends only on the signs of finitely
many rooted path sums.  The monotone-coboundary cone is one chamber, whose
fiber is the ancestor-closed-set lattice.  Other chambers can give different
but still state-independent fibers.

This is an exact local compression of the incoming Iyama/Green state.  It is
not a global OP reduction: different residual closed sets can occupy
different chambers, and balancing those chamber populations is still an
additional problem.

## 1. Setup

Use the right-module, deleted-set, and Euler conventions of the 1002 note.
Thus `V=B disjoint_union H`, `Phi[H,B]=0`, and `H` is a rooted forest with

```text
Phi[H,H] e_v=e_v                         for a root v,
Phi[H,H] e_v=e_v-e_(p(v))                otherwise.      (1.1)
```

Fix a base-positive `E subset B`, put

```text
g_E=Phi_E^(-T)alpha_E>0,
c_v=alpha_v-sum_(x in E)Phi_(x,v)g_E(x).                (1.2)
```

For `T subset H` and `v in T`, let `r_T(v)` be the highest vertex of the
selected component containing `v`: it is characterized by

```text
r_T(v),...,v all lie in T along the parent path,
p(r_T(v)) does not lie in T (or r_T(v) is an actual root). (1.3)
```

Write `[r_T(v),v]` for this consecutive forest path.

## 2. Exact path-sum theorem

> **Theorem 2.1.**  Under `(1.1)--(1.2)`, the unique packet part of the
> principal Green solution for `D=E union T` is
>
> ```text
> g_D(v)=sum_(w in [r_T(v),v]) c_w             (v in T). (2.1)
> ```
>
> Hence
>
> ```text
> V-(E union T) is quotient-closed
> iff every path sum in (2.1) is strictly positive.      (2.2)
> ```

### Proof

No feedback makes the base solution independent of `T`.  Forest incidence
makes the packet equation

```text
g_D(v)-1_(p(v) in T)g_D(p(v))=c_v.                      (2.3)
```

At the component root `r_T(v)` this says `g_D(r_T(v))=c_(r_T(v))`.
Induction down the selected path gives `(2.1)`.  Every principal forest
block is unitriangular, so the ambient principal-cone criterion reduces
exactly to strict positivity of these coordinates, proving `(2.2)`.  Its
trace proof uses all maps from `add(V-D)`, so `(2.2)` is safe under quotients
of arbitrary direct sums.  QED.

## 3. The chamber compression

For comparable vertices `u<=v` in the ancestor order, define

```text
s_(u,v)(E)=sum_(w in [u,v]) c_w(E).                      (3.1)
```

Theorem 2.1 shows that the fiber over `E` is determined by the finite sign
signature

```text
Sigma(E)=(sign s_(u,v)(E))_(u<=v).                       (3.2)
```

In particular, the forcing space is cut by the hyperplanes

```text
s_(u,v)=0                                                (3.3)
```

into open polyhedral chambers, and the quotient-closed fiber is constant on
each chamber.  Boundary points with a zero path sum are handled by the same
strict inequality and lie in lower-dimensional sign cells.

Thus a forest packet has a finite exact transfer state: not the complete
Green vector and not merely Iyama's terminal object, but the sign chamber of
its consecutive forcing sums.  Uniformity over a family of residual states
follows whenever all of their forcing vectors lie in one sign cell.  This
criterion is necessary and sufficient for equality of the actual fibers;
equality only of their rank polynomials can of course occur accidentally
between different sign cells.

The number of path-sum coordinates is

```text
sum_(v in H)(depth(v)+1),                                 (3.4)
```

which is local to the packet.  This is potentially much smaller than
retaining every entry of the residual principal Green matrix.

## 4. The monotone chamber

Suppose the forcing has the coboundary form from the 1002 note:

```text
c_r=a_r+b_r                 at an actual root, a_r>0,
c_v=b_v-b_(p(v))            otherwise,
0<=b_v<=b_(p(v)).                                      (4.1)
```

If a selected component starts at a nonroot `u`, its first path sum is

```text
s_(u,u)=b_u-b_(p(u))<=0,                                 (4.2)
```

so it is forbidden.  Every selected component must therefore start at an
actual root.  Along such a component the sums telescope:

```text
s_(r,v)=a_r+b_v>0.                                      (4.3)
```

Consequently the admissible sets are exactly the ancestor-closed sets, and
the fiber polynomial is `J_F(t)`.  This rederives Theorem 2.1 of the 1002
note as a chamber statement.

For a chain, `(3.1)` consists of ordinary consecutive interval sums.  This
gives an exact transfer description beyond the universal `[m+1]_t` chamber:
if monotonicity fails, the extra admissible restarts and their subsequent
survival are read from the signs of those interval sums.

## 5. Iyama/toppling interpretation and OP use

Iyama's principal compression canonically determines the exterior Green
forcing `(1.2)` when a two-sided rejectable block is compressed.  Theorem
2.1 identifies exactly what must still be known to enumerate one-sided
closed-subcategory fibers: the signs of the packet path sums.  Confluence
does not make those signs residual-state-independent.

A possible aggregate attack is therefore finite and precise.  For matched
Q and S forest packets, stratify residual states by their two path-sum sign
signatures and compare the rank enumerators of corresponding chambers.  A
proof that both sides remain in their monotone chambers recovers the scalar
forest factors of the 1002 note; a more general proof may pair several
chambers.  The latter chamber balance is not proved here and could still be
OP-strength in a broad class.

Applying all statements to `(Phi^T,beta)` gives the submodule/source-handed
dual.  No pointwise Q/S bijection is asserted.

## Proposed ledger changes

None without owner instruction.  If later recorded, Theorem 2.1 is
`proved/agent`; the chamber-balance proposal remains open.
