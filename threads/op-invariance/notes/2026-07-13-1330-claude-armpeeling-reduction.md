Date: 2026-07-13 13:30 JST
Agent: claude
Type: handoff

# Arm-peeling reduction for the general-arm graded two-walk identity (analysis; not yet a proof)

Independent OP campaign, continuation of the proved one-step case
(`2026-07-13-1250`) toward the general-arm graded two-walk nerve
identity `R_Q = [e+k+1]!_q·[e+m+1]!_q/[e+1]!_q` (engine-verified for
k ≤ 2, m ≤ 3 in `graded_twowalk_nerve_check.py`).

## The direct-arm system (equioriented arm, derived this session)

Elements meeting the y-arm: pure-y intervals `[y_s..y_{s'}]`
(per top `s`: presence is a length-downset, size `λ_s ∈ {0..s}`) and
crossings `X_{s,j} = [y_s..z_j]`. Rules (peak-stem calculus, same
derivation style as the verified k = 1 model):

- availability of `X_{s,j}`: tails `t_j ≤ 2` AND `λ_s = s`;
- junction forcing of `X_{s,j}` (j ≥ 2): y-peak needs `X_{s,j'}` present
  for some `j' < j` (same level); z-peak needs `t_j = 1` OR `X_{s',j}`
  present for some SMALLER level `s' < s`;
- quotient forcing: crossings/longer y-intervals force their same-top
  shorter y-pieces (the `λ_s` bookkeeping).

**Key structural fact: cross-level citations only point downward**
(`s' < s`), so the level-k layer fibers over the (k−1)-system:

```text
f_d^{(k)}(t;q) = [k]_q · f_d^{(k−1)}(t;q)
              + q^k · Σ_{C'} q^{|C'|} · h(t, ε(C'); q),
```

`ε_j(C') = [some level < k occupies column j]`, and `h` is the k = 1
chain count with effective forcing gate `(t_j = 1) ∨ ε_j` and
availability `t_j ≤ 2`. The target telescope
`[e+k+1]!/[e+1]! = ∏_{s≤k} [e+s+2]_q` matches the recursion's shape;
closing it requires the joint (t, ε)-statistics of the (k−1)-system —
the graded analogue of the FS-L eigenvector question, now with an
explicit two-variable coupling instead of an abstract memory.

## Status and next steps

Analysis only; nothing above is claimed proved beyond the k = 1 case.
Next concrete steps: (i) compute the (t, ε)-joint transfer for k = 2
explicitly and close the `[e+4]`-factor identity (the analogue of
(†) = `[j][j+2] = [j−1][j+3] + q^{j−1}[3]`); (ii) then general k by the
same peeling induction; (iii) inverse-arm generalization is symmetric
(the m ≤ 3 verifications say the miracles exist); (iv) internal-sense
independence: currently verified-computationally only (1815 finding 4)
— either prove it or state theorems for equioriented arms.

## Proposed ledger changes

None (handoff). The proved/verified state remains as recorded in
`2026-07-13-1250` and the check script.
