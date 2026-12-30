Date: 2026-07-13 02:14 JST
Agent: codex
Type: proof

# Independent audit of active cross-isolation and strict completion

## Verdict

I independently reconstructed and checked the proof in
`2026-07-13-0207-codex-active-cross-isolation-and-strict-completion.md`
against the definitions and open equations in
`2026-07-12-2224-codex-periodic-d5tau-and-exact-chain-residue.md` and
`2026-07-13-0015-codex-corank4-clipped-chain-collision-handoff.md`.

The proof passes.  In the AR quiver of a representation-finite artin
algebra, every eligible odd `sigma`-chain incident with an ascent-active
`tau`-component is a loop at that component.  Consequently the initial and
terminal decorated halfedges of each such orbit give a multiplicity-
preserving scattering bijection.  In the split valuation-one coordinates,

```text
#A_0=#B_1,             #A_1=#B_0=0.                       (1)
```

Thus the active-component scalar zero-flux equation and both nonperiodic
strict-completion rows are now `proved/agent` and independently verified by
the coordinator.  The result does not prove B4 balance or corank four; the
ordered E1/q5 self-exit and replacement-assembly gates listed in the audited
note remain open.

## 1. Check of the outgoing cross-edge contradiction

Index an active wall-to-wall component by

```text
A_0=P,...,A_m=I,             tau(A_k)=A_(k-1).
```

Translation of one ascent supplies

```text
A_(k+1)->A_k,                A_k->A_(k+2)
```

through the full component.  If an eligible odd word crosses from this
component to another one, its two rails necessarily have the form

```text
(A_r,C_0,A_(r-1),C_1,...,A_0,C_r),       r>=2.
```

With `x=C_(r-2)`, the last five arrows and their rotations are exactly

```text
x->A_2, A_1->x, tau(x)->A_1,
A_0->tau(x), tau^2(x)->A_0,
```

plus the descending cross tube.  Distinctness of the two `tau`-components
gives every externality condition used in the specialized R10 argument;
`x` and `tau(x)` are nonprojective because `r>=2`.

The four initial length inequalities are all in the correct direction and
use only displayed positive middle summands.  They give the two parity bases

```text
a_0>=1+a_2,             a_1>=1+a_3
```

(the second is stronger when the cross summand is retained), and the mesh at
`A_(k+1)` propagates

```text
a_k>=1+a_(k+2).
```

I checked separately the three possible positions of the first injective on
the cross rail:

1. at `x` itself;
2. strictly before the active injective wall;
3. aligned with that wall.

In the middle case, the phrase “the next mesh gives” is justified as follows.
The codefect and the mesh at `A_(j+2)` give

```text
a_(j+1)>=1+a_j+a_(j+3).
```

The mesh at `A_(j+3)` contains `A_(j+1)` and therefore gives

```text
a_(j+2)+a_(j+3)>=a_(j+1)>=1+a_j+a_(j+3),
```

so `a_(j+2)>=1+a_j`, opposite to the propagated inequality.  The endpoint
cases use the two strict codefects exactly as stated.  Additional middle
summands and valuations only strengthen the contradictions.

Applying the same argument to the opposite algebra correctly excludes an
incoming cross edge.  Hence every edge incident with an active component is
a self-loop, which proves the decorated bijection without a uniqueness or
collision assumption.

## 2. Check of the strict coordinates

For a self-loop, reindex the active component by

```text
t_0=I,...,t_m=P,             tau(t_k)=t_(k+1).
```

If the hook starts at `y_0=t_j`, maximality and `L>=5` give
`0<=j<=m-2` and

```text
y_(2s)=t_(j+s),
y_(2s+1)=t_s,
L=2(m-j)+1.
```

The maximal decorated orbit of ascent arrows has length `M=2m-1` and

```text
gamma_(2k)=(t_k->t_(k+1)).
```

Therefore the Q mark is `gamma_(L-3)` and its diagonal terminates at
`(gamma_0,3)`, which is precisely `A_0`.  The S mark is `gamma_(2j)` and
its diagonal terminates at `(gamma_(M-1),L-1)`, precisely `B_1`.  The
calculation uses decorated occurrences, so folds and repeated bare modules
do not identify the two components.  Every clipped event has an active
endpoint, making this parametrization exhaustive and proving (1).

The hereditary A3 and D4 controls are vacuous for the active hypothesis; the
lollipop gives exactly the stated `A_0/B_1` pair.

## 3. Abstract boundary certificate

I reran

```bash
bash tools/uv-run python \
  experiments/op-invariance/active_scattering_tq_boundary.py
```

and independently checked its arrow multiplicities.  The six-vertex object
satisfies the defining translation incidence and has one incoming cross edge
at an active component.  The displayed row combination of its mesh matrix is

```text
(1,1,0,2) M = (0,0,0,0,1,1),
```

so every mesh-additive vector satisfies `ell(u_1)+ell(u_2)=0`; no strictly
positive AR length exists.  The paired JSON remains valid after rerun.  This
is a sharp boundary for the proof, not an algebra counterexample.

## 4. Dependency status

Combining active cross-isolation with the already proved periodic-satellite
theorem balances the complete chain/cyclic and chain/chain `D5tau` sectors
isolated in the 22:24 note.  It does not repair the refuted self/fold formula,
prove q5 self-exit balance, replace the refuted Lemma X''', or supply a full
B4 assembly.  Accordingly, neither the Claude corank-four assembly nor the
untrusted R10 completion note is used, and corank four remains open.

## Proposed ledger changes

None without owner instruction.  If recorded, the active cross-isolation
theorem, decorated scattering bijection, scalar zero flux, and equations (1)
may be marked `proved/agent`, with this note recording the independent check.
Keep B4 balance and corank four open.
