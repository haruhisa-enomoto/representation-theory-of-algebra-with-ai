Date: 2026-07-29T22:50:59+09:00
Agent: Codex
Type: handoff
Campaign: universal OP resolution

# Universal OP campaign pause checkpoint

## Scope

The owner paused the universal OP campaign on 2026-07-29 to redirect effort
elsewhere.  This note records the reliable endpoint and a minimal restart map.
It does not close the conjecture: universal graded OP remains open.

The accepted completion standard remains a proof for every basic
representation-finite algebra in any one owner-acceptable field regime.  The
last selected regime was algebraically closed fields.  Uniformity over all
fields is not required.

## Strongest established boundary

The representation-directed case is proved/agent over an algebraically closed
field, with the common profile given by a reverse-rank Bruhat-interval
polynomial (claim 14).  Claims 1--7 give the other presently catalogued
universal class theorems and coefficient ranges.

The last active direct route did not reduce OP to a finite case computation.
For a realizable Auslander--Reiten quiver it produced:

1. canonical quotient and submodule wall atoms;
2. exact Horn bases whose violations are precisely the active atoms; and
3. Boolean projectors `g_Q` and `g_S` such that

   ```text
   R_Q(A;q)=Tr_q(g_Q),          R_S(A;q)=Tr_q(g_S).
   ```

Thus the exact remaining direct problem is a global Hamming-rank-preserving
signed cancellation for `g_Q-g_S`.  Atomwise matching, a proper termwise
packet recursion, and a homogeneous flat or Gröbner transport are already
excluded.  The relevant records are:

- `2026-07-29-205414-wall-core-atomization-and-direct-ar-interface.md`;
- `2026-07-29-212235-active-atom-obstructions-and-boundary-horn-basis.md`;
- `2026-07-29-215210-boolean-projectors-and-flat-elimination-obstruction.md`.

No construction of the required global signed current was found.

## Gate-A fallback and its exact residue

For bricks `X,Y` with

```text
Hom_A(Y,X)=0,            c=dim_k Hom_A(X,Y),
```

the two-brick Gate-A map is the coevaluation

```text
gamma:X -> Y^c,
```

not the trace evaluation `X^c->Y`.  The open implication is

```text
[X,M] >= c[Y,M] for every M   =>   gamma is epic.       (G1)
```

Writing

```text
L=ker gamma,       Z=im gamma,       C=coker gamma,
```

the last proved reduction is

```text
dim End_A(C)
 <= dim Ext_A^1(C,C)+dim Hom_A(L,C).                    (1)
```

under G1.  Hence a nonzero cokernel must carry a self-extension or receive a
map from `L`; in particular the monic rigid-cokernel sector is closed.

One further exact functor decomposition is useful for restarting.  Put

```text
T=coker(Hom_A(Y,-)^c -> Hom_A(X,-)),

F_0=coker(Hom_A(Y,-)^c -> Hom_A(Z,-)),
F_1=coker(Hom_A(X,-)   -> Hom_A(L,-)).
```

Restriction from `X` to `L` gives a natural exact sequence

```text
0 -> F_0 -> T -> Hom_A(L,-) -> F_1 -> 0.                (2)
```

Indeed, the images of `Hom_A(Y,-)^c` lie in `Hom_A(Z,-)`, and the two
short exact sequences

```text
0 -> Z -> Y^c -> C -> 0,
0 -> L -> X   -> Z -> 0
```

identify the kernel and cokernel of the induced restriction map.  Moreover,
`F_0(M)` embeds in `Ext_A^1(C,M)`, while `F_1(M)` is a quotient of
`Hom_A(L,M)` that embeds in `Ext_A^1(Z,M)`.  At `M=C`, the kernel term in
(2) supplies the self-extension contribution in (1), and the image in
`Hom_A(L,C)` supplies the leakage contribution.  At injectives both defect
functors vanish, which recovers the composition-factor inequality
`[L]>=[C]` forced by G1.

Sequence (2) suggests the coherent-functor/Auslander-algebra category as the
cleanest next lens for Gate A.  No theorem presently rules out both defect
terms, so this remains a route, not a proof.

The correction and the proved defect bound are:

- `2026-07-29-221805-two-brick-coevaluation-correction.md`;
- `2026-07-29-223922-two-brick-defect-dichotomy.md`.

## Other parked routes

Problems A, B, and C are an exact reduction of the stronger abstract
translation-quiver statement TQ-OP (claim 25), not a necessary formulation
of original OP.  Claims 26--28 solve substantial sectors, but no general
strategy for all three is known.

The covering route remains owner-parked for the independent reasons already
recorded: its present form uses odd-characteristic covering machinery and
imports the representation-directed Coxeter proof.  Claims 15--21 remain
valid in their stated scopes but are not the restart default.

## Restart decision

If the owner later resumes the campaign, the shortest honest choices are:

1. return to the realizable-AR Boolean projector identity and construct a
   global Hamming-rank-preserving signed current;
2. attack the two-brick coevaluation implication through the defect sequence
   (2), seeking a representation-finite reason that kills both error terms;
3. explicitly resume the stronger TQ-OP route and solve the remaining
   Problems A, B, and C.

None of these is presently known to be sufficient without a new idea.

## Canonical implications

- Mark the universal OP campaign and the `op-invariance` thread parked by
  owner direction.
- Preserve claims 1--28 unchanged; the pause changes activity, not evidence.
- On any future restart, treat the direct signed-current problem as the last
  selected route and (2) as the clean Gate-A fallback frontier.
