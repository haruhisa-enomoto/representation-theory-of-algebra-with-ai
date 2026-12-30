Date: 2026-07-13 02:07 JST
Agent: codex
Type: proof

# Active cross-isolation: the decorated scattering bijection and both strict completion rows

## 0. Outcome

The open active-component scattering lemma from
`2026-07-13-0119-codex-active-component-scattering-gap.md` is true in AR
scope, for a simpler reason than ladder-summand inversion:

> **Active cross-isolation theorem.**  In the AR quiver of a
> representation-finite artin algebra, every eligible odd chain
> `sigma`-orbit incident with an ascent-active `tau`-component is a
> self-loop at that component.

Here eligible means the scope of the corank-four reduction: a maximal chain
word

```text
O=(y_0,...,y_L),       L odd and L>=5,
tau(y_e)=y_(e+2),      beta_e=(y_(e+1)->y_e).
```

Consequently the required decorated scattering map pairs the initial and
terminal halfedges of the **same** decorated orbit.  It is automatically
multiplicity-preserving, collision-free, and bijective.  In particular,

```text
indeg_Godd(T)=outdeg_Godd(T)                                  (0.1)
```

for every active component `T`, and the scalar zero-flux identity of
`2026-07-13-0015-codex-corank4-clipped-chain-collision-handoff.md` follows.

More is true in the valuation-one/decorated coordinates of
`2026-07-12-2224-codex-periodic-d5tau-and-exact-chain-residue.md`.  Every
nonperiodic clipped Q event is of type `A_0`, and its same ordered
`(hook orbit, satellite orbit)` S mate is of type `B_1`.  The other two rows
are empty.  Thus

```text
#A_0=#B_1,             #A_1=#B_0=0,                          (0.2)
```

with actual decorated multiplicities retained.  This proves exactly (7) of
the 22:24 note and (3) of the 00:15 handoff, not merely their scalar sum.

The proof below is self-contained.  It specializes and independently
rederives the composition-length mechanism called R10 in
`2026-07-12-2121-codex-r10-audit-period2-gap.md`; it does not use
`2026-07-13-0030-claude-R10-complete-proof.md` or the Claude corank-four
assembly.

This closes one genuine corank-four gate, but it does **not** by itself close
an independently certified corank-four proof chain.  Section 7 records the
remaining gates and keeps corank four open.

## 1. From an ascent anywhere to the complete active wall strip

Let `T` be a nonperiodic `tau`-component and index it from its projective
wall to its injective wall as

```text
A_0=P, A_1,...,A_m=I,             tau(A_k)=A_(k-1).             (1.1)
```

If `T` contains one ascent arrow `z->tau z`, translation of arrows by
`sigma^2` propagates it throughout the component.  The complete forced strip
is

```text
A_(k+1)->A_k,                     0<=k<m,
A_k->A_(k+2),                     0<=k<=m-2.                    (1.2)
```

The second family is the one-step mesh rotation of the first.  Extra arrows
and higher multiplicities are allowed; later length inequalities simply
discard their positive contributions.

An eligible odd chain cannot meet a periodic `tau`-component at an endpoint:
its odd rail starts at an injective and its even rail ends at a projective.
Thus every active component incident with `G_odd` has the wall-to-wall form
(1.1).

## 2. A cross edge leaving an active component creates the forbidden tube

Assume for contradiction that an eligible odd orbit leaves `T` for a
different `tau`-component.  Since its even rail ends at `P=A_0`, its decorated
word has the unique form

```text
O=(A_r,C_0,A_(r-1),C_1,...,A_0,C_r),
tau(C_j)=C_(j+1),                 r=(L-1)/2>=2, r<=m.           (2.1)
```

Maximality at the initial wall says that `C_0` is injective.  Put

```text
x=C_(r-2),       x_j=tau^j x=C_(r-2+j).                        (2.2)
```

The last five edges of (2.1), together with the downward part of the same
word, give

```text
x->A_2,       A_1->x,       x_1->A_1,
A_0->x_1,     x_2->A_0,
A_2->x_(-1)->A_3->x_(-2)->A_4->... .                           (2.3)
```

Here `x` and `x_1` are nonprojective, and because the two `tau`-components
are different,

```text
x notin {A_0,A_3},
x_1 notin {A_0,A_1,A_2,x}.                                    (2.4)
```

These are exactly the hypotheses needed by the length argument; no ambient
summand selection is involved.

## 3. Self-contained composition-length contradiction

Let

```text
a_k=ell(A_k),             xi_j=ell(x_j),                        (3.1)
```

where `ell` is composition length.  At a nonprojective vertex, retain only
the displayed middle summands in the almost-split mesh.  At a projective or
injective wall, retain the displayed radical or coradical summands and the
strict simple defect.  The meshes at `x_1,A_1,A_2` and the projective wall
`A_0` give

```text
xi_1+xi_2 >= a_0,
a_0 >= 1+a_1+xi_2,
a_1+a_0 >= a_2+xi_1,
a_2+a_1 >= a_0+xi_0+[a_3].                                   (3.2)
```

The bracketed term is present when `m>=3`.  Hence

```text
xi_1>=1+a_1,
a_0>=1+a_2,
a_1>=1+xi_0+[a_3].                                            (3.3)
```

The meshes at successive `A_(k+1)` now propagate the two parity bases:

```text
a_k>=1+a_(k+2),                   0<=k<=m-2.                    (3.4)
```

Indeed, the displayed predecessors of `A_(k+1)` are `A_(k-1)` and
`A_(k+2)`; (3.4) at `k-1` immediately implies it at `k`.

Let `j=r-2`.  Then `x_(-j)=C_0` is the first injective on the cross rail and
`0<=j<=m-2`.  There are three exhaustive cases.

### Case 1: `j=0`

Injective codefect at `x` gives `xi_0>=1+a_2`.  If `m=2`, (3.3) gives
`a_1>=2+a_2`, whereas codefect at `A_2=I` gives `a_2>=1+a_1`.  If `m>=3`,
(3.3) gives

```text
a_1>=2+a_2+a_3,
```

while the mesh at `A_3` contains `A_1` and gives
`a_2+a_3>=a_1`.  Both alternatives are impossible.

### Case 2: `1<=j<=m-3`

Codefect at `x_(-j)` and the mesh at `A_(j+2)` give

```text
xi_(-j)>=1+a_(j+2),
a_(j+1)>=1+a_j+a_(j+3).                                      (3.5)
```

The cross rail stops there, so the next mesh at `A_(j+3)` gives
`a_(j+2)>=1+a_j`.  This contradicts (3.4), which gives
`a_j>=1+a_(j+2)`.

### Case 3: `j=m-2`

The two injective codefects and the terminal mesh give

```text
xi_(2-m)>=1+a_m,
a_m+a_(m-1)>=a_(m-2)+xi_(2-m),
a_m>=1+a_(m-1).                                               (3.6)
```

Together with `a_(m-2)>=1+a_m` from (3.4), the middle inequality forces
`a_(m-1)>=2+a_m`, contradicting the last one.

Thus an eligible odd edge cannot leave an active component for a distinct
component.

## 4. Incoming cross edges and the scattering bijection

Apply the preceding argument to the opposite algebra.  Arrow reversal sends
`tau` to `tau^(-1)`, preserves ascent activity on the reversed component, and
sends an incoming odd edge at `T` to an outgoing odd edge at the dual
component.  Hence an eligible odd edge cannot enter an active component from
a distinct component either.

Every eligible edge incident with active `T` is therefore a loop `T->T`.
For a decorated orbit `O`, define

```text
Sc_T(initial halfedge of O) = terminal halfedge of O.           (4.1)
```

The decorated `sigma`-orbits partition arrow occurrences, even in the
presence of folds or parallel arrows.  Thus (4.1) is injective, surjective,
and multiplicity-preserving orbit by orbit.  This proves (0.1), including all
the termination, collision, and surjectivity clauses left open in the 01:19
note.

## 5. Exact `A_0/B_1` coordinates on a folded self-loop

It remains to locate the paired events in the strict four-row table.  Index
the active component in the forward direction as

```text
t_0=I,t_1,...,t_m=P,             tau(t_k)=t_(k+1).              (5.1)
```

Since an incident hook orbit is a self-loop, `y_1=t_0` and
`y_0=t_j` for a unique `0<=j<=m-2`.  Therefore

```text
y_(2s)=t_(j+s),
y_(2s+1)=t_s,
L=2(m-j)+1.                                                    (5.2)
```

The ascent arrows of `T` form a decorated satellite chain orbit

```text
C=(t_1,t_0,t_2,t_1,...,t_m,t_(m-1)),       M=2m-1,             (5.3)
```

whose arrow coordinates satisfy

```text
gamma_(2k)=(t_k->t_(k+1)).                                    (5.4)
```

For a fixed decorated occurrence of `C`, the Q and S marked arrows are

```text
q_Q=(y_(L-2)->y_L)=gamma_(2(m-j-1))=gamma_(L-3),
q_S=(y_0->y_2)=gamma_(2j).                                    (5.5)
```

The Q diagonal in the exact rectangle is

```text
(gamma_(L-3),L),(gamma_(L-5),L-2),...,(gamma_0,3),             (5.6)
```

so it stops at the lower even satellite wall before hook occurrence `2`:
this is `A_0`.  The S diagonal is

```text
(gamma_(2j),2),(gamma_(2j+2),4),...,(gamma_(M-1),L-1),         (5.7)
```

so it stops at the upper terminal satellite wall before hook occurrence
`L`: this is `B_1`.

Mesh rotation by `sigma^2` carries each chosen decorated active-arrow
occurrence through (5.3), so (5.5)--(5.7) preserve the actual satellite
orbit and multiplicity; no bare-vertex identification is being made.
Conversely every clipped Q or S event has an active endpoint, hence is of
this self-loop form by Sections 2--4.  Therefore the pairing is exhaustive
and proves (0.2).  In particular, no `A_1` or `B_0` component occurs in
genuine AR scope.

For the folded lollipop, `m=4,j=1,L=M=7`.  Formulas (5.6)--(5.7) recover
exactly

```text
A_0={(gamma_0,3),(gamma_2,5),(gamma_4,7)},
B_1={(gamma_2,2),(gamma_4,4),(gamma_6,6)}.
```

They are distinct decorated DR components, as the 00:15 handoff emphasized;
the proof pairs them through their common self-loop coordinates rather than
claiming they are one component.

## 6. Controls, faithful restriction, and the abstract boundary

The three mandatory fixed controls behave exactly as the theorem predicts.

- Hereditary A3 has no active component and no eligible odd edge.
- Hereditary D4 has three eligible length-five odd edges, but no active
  component; the statement is vacuous there.
- `lollipop_dual` has the active component
  `{1,2,4,5,6}` and its unique eligible edge is the self-loop word
  `[4,2,6,4,5,6,1,5]`, giving one incoming and one outgoing halfedge.

Iyama's faithful/no-rejectable-seed reduction does not alter the theorem: it
is an ambient AR statement and applies before restricting the deleted
four-sets.  The sole nonvacuous fixed lollipop event is itself nonfaithful on
both sides.  Its Q deleted set `(0,1,3,6)` contains the old injective `3`, so
the quotient-closed complement misses an injective; its S deleted set
`(1,2,3,5)` contains the old projective `1`, so the submodule-closed
complement misses a projective.  Hence each complement is nonfaithful and,
by (5.3) of
`2026-07-13-0148-codex-iyama-minimal-rejectable-local-recursion.md`, each
deleted set contains a nonempty two-sided rejectable subpacket.  Thus the
faithful fixed-control residue is vacuous, although the proof above also
covers any faithful event in general.

Positive AR length is load-bearing.  Componentwise scattering is false for
abstract translation quivers even after imposing the defining translation
incidence axiom.  The minimal six-vertex certificate has

```text
T=(t_0,t_1,t_2),       U=(u_0,u_1,u_2),
tau(t_0)=t_1, tau(t_1)=t_2,
tau(u_0)=u_1, tau(u_1)=u_2,

sigma words:
(t_1,t_0,t_2,t_1),
(u_0,t_0,u_1,t_1,u_2,t_2).
```

The second word is an eligible edge `U->T`, while `T` is active, so its
active degrees are `1` and `0`.  The object is not AR-realizable: a fixed
linear combination of its four mesh equations gives

```text
ell(u_1)+ell(u_2)=0.
```

The defining translation axiom, the minimality lower bound, and the exact
mesh calculation are permanently reverified by

```text
experiments/op-invariance/active_scattering_tq_boundary.py
data/op-invariance/active_scattering_tq_boundary.json
results/op-invariance/active_scattering_tq_boundary.md.
```

This valid translation-quiver boundary is separate from the corrected
synthetic witnesses in
`2026-07-13-0153-codex-synthetic-translation-quiver-axiom-correction.md`,
which failed the translation axiom itself.

## 7. Exact corank-four dependency audit

What is now proved is precisely:

1. the componentwise decorated scattering bijection requested in the 01:19
   note;
2. scalar active zero flux (6) of the 00:15 handoff;
3. the strict nonperiodic completion equations
   `#A_0=#B_1` and `#A_1=#B_0` from (7) of the 22:24 note, preserving the
   ordered hook/satellite orbit labels;
4. together with the already proved periodic-satellite theorem PD, balance
   of the complete `D5tau` chain/cyclic and chain/chain sectors isolated in
   that note.

These statements do **not** yet imply a certified corank-four theorem from
the accepted Codex dependency chain.  In particular:

- the 22:24 status separately leaves the full ordered E1 identity and the
  q5 self-exit balance open;
- the old self/fold packet formula was refuted on a genuine AR quiver, so it
  cannot be restored merely by (0.2);
- Lemma X''' and its local proof of the descent/B4 formula were refuted by
  `2026-07-12-2135-codex-x3-spiral-feeder-counterexample.md`; no complete
  independently audited replacement assembly currently derives all of B4;
- the cyclic hook-law route still carries its recorded R1--R10/R11
  dependency package, and this note does not reaudit that whole package.

Thus the exact clipped active-component gate is closed, but B4 balance and
corank four remain open pending a new complete assembly which explicitly
incorporates the surviving periodic-feeder and self-exit sectors.  No claim
from `2026-07-12-2345-claude-corank4-assembly.md` is used here.

## Proposed ledger changes

None without owner instruction.  If the owner records this progress, add the
active cross-isolation theorem and decorated scattering bijection as
`proved/agent`; mark the strict completion rows
`#A_0=#B_1`, `#A_1=#B_0` and the scalar active zero-flux residue as proved;
record the six-vertex abstract translation-quiver witness as the sharp
non-AR boundary.  Keep B4 balance and corank four `open` for the independent
gates listed in Section 7.
