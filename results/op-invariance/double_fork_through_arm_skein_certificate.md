# Double-fork through-arm skein certificate

Date: 2026-07-13

## Conventions and command

Finite-dimensional right modules are used. Quotient closure means
`Fac(add C)`, including quotients of arbitrary finite direct sums, and the
grading is `q^{|C|}`. The ORT/string calculation has algebraically closed
field scope; the independent Horn control is over `GF(2)`.

```bash
bash tools/uv-run python \
  experiments/op-invariance/double_fork_through_arm_skein_certificate.py
```

The verifier recomputes its report and compares it with
`data/op-invariance/double_fork_through_arm_skein_certificate.json`.

## Exact controls

- The minimal `K_{2,2}` packet has `19` indecomposables and `3,720`
  quotient-closed subcategories. Its valued-nerve prediction is `3,750`,
  with exact defect `-q^8[2]_q[3]_q[5]_q`.
- All `324` normalized entries of the minimal square transpose correctly
  under total reversal.
- On the literal opposite, the `3,720` minimal compatible unions split into
  `3,348` systems omitting the exceptional terminal carrier and `372`
  containing it.  Retaining a marker `u` on the four terminal-chain modules
  gives the exact factorizations

  ```text
  A_0(u)=[2][3](1+qu)(1+q+q^2u)(1+q^2+q^3u)
         ([5]^2+q^4[6]u),
  B_0(u)=q^6u[2](1+qu)(1+q+q^2u)([5]^2+q^4[6]u).
  ```

  The certificate stores every coefficient by `u`-degree and expands both
  factorizations exactly.
- The open identities `[3]!J_X=T_3` and `[4]!J_Y=T_4` hold on every minimal
  exposed row state.
- For the checked through-arm caps, all `24` normalized terminal-`A_3`
  fibers agree after each exposed row is fixed, and the literal `Y` slice is
  the empty terminal fiber.
- Exact Q and literal-Qop ORT profiles match the formula for every tail word
  of lengths `0,1,2`, and for the equioriented length-`3` word. The closed
  counts by length are `3,720`, `26,640`, `216,720`, and `1,975,680`.
- An independent `GF(2)` trace-Horn/joint-kernel calculation for the
  non-self-opposite length-`1` algebra gives `25` indecomposables and
  `26,640` subcategories, with `Q=S=Qop` coefficientwise.
- The reflected affine-carrier dynamics

  ```text
  phi(u)=1+qu,
  A_s(u)=phi(u)(A_{s-1}(phi(u))+B_{s-1}(phi(u))),
  B_s(u)=q^2u B_{s-1}(phi(u))
  ```

  is expanded exactly through tail length `4`.  At every checked length it
  agrees coefficientwise with its closed solution and with the displayed
  profile formula.

The finite profiles satisfy

```text
q R_Q(A_r;q)=[6]_q[r+6]!_q-[5]_q[r+5]!_q
```

and its positive rearrangement

```text
R_Q(A_r;q)=[r+5]!_q([5]_q[r+6]_q+q^4[r+1]_q).
```

The certificate's finite sweeps are bounded evidence.  The all-length direct
proof is the triangular restriction argument in
`2026-07-13-1614-codex-incoming-through-arm-triangular-transfer.md`; the
all-length literal-opposite proof is the two-moment carrier argument in
`2026-07-13-1626-codex-reflected-terminal-carrier-dynamical-system.md`, with
its targetwise trace corrections/addendum at timestamps `16:31` and `16:32`.
Neither theorem is an interpolation from the finite runs.
