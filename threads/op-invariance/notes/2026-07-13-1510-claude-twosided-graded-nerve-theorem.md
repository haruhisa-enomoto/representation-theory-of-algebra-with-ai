Date: 2026-07-13 15:10 JST
Agent: claude
Type: proof

# Theorem: the two-sided graded nerve identity — R_Q = [e+k+1]!q·[e+m+1]!q/[e+1]!q for all arm lengths; the eigenstructure lemma is interface-universal

Independent OP campaign. Completes the arm program of
`2026-07-13-1250` (k = m = 1) and `2026-07-13-1430` (general k, m = 1):
now both arms arbitrary. Engine verifications (k ≤ 2, m ≤ 3, six
algebras, n ≤ 25) recorded in `graded_twowalk_nerve_check.py` are all
instances.

## Statement

For `k, m, e ≥ 1` let `A_{k,e,m}` be the string algebra whose quiver is
`y_k → … → y_1 → z_1 ← z_2 ← … ← z_e` with exit
`z_1 → w_1 → … → w_m` and the dead turn `(y_1→z_1→w_1) = 0`
(maximal walks `W_1` = arm+overlap, `W_2` = overlap+arm; all-L overlap;
both arms equioriented).

> **THEOREM.** `R_Q(A_{k,e,m}; q) = [e+k+1]!_q·[e+m+1]!_q/[e+1]!_q`.
> Since `A_{k,e,m}^op ≅ A_{m,e,k}` and the formula is (k ↔ m)-symmetric,
> the whole family satisfies graded OP.

## Proof (three steps on top of the general-k theorem)

**1. The inverse fiber is geometric with base `[m+1]_q`.** On the
equioriented `W_2`-line, every element meeting the w-arm has a UNIQUE
peak (the left end), so no junction forcing exists on the inverse side;
quotient summands of an inverse-crossing `[z_j..w_s]` are its prefixes —
all ℓ-intervals `[i, j]` (`i ≤ j`, whence the availability gate
`t_j = 1`) and the smaller same-column crossings (whence per-column
downsets `σ_j ∈ {0..m}`); pure-w intervals form per-left-end length
downsets, uncoupled. Hence

```text
f_i^{(m)}(t; q) = [m+1]!_q · ∏_{j : t_j = 1} [m+1]_q ,
```

recovering `(1+q)·(1+q)^c` at m = 1.

**2. β-universality of the eigenstructure lemma.** Run the general-k
transfer with the F-column weight `φ_j = q^j·β` (β = the inverse base;
previously β = 1+q). The A-part telescope alone forces the eigen-ratio
`x_j = q(1 + x_{j−1}) = q[j]_q`, and then the F-part is DIAGONAL in the
eigenbasis for every β:

```text
u_j x^n + a_j Σ_{r≤n} q^r(1+x)^r x^{n−r} + φ_j q^n (1+x)^n
  = [j−1]x^n + ([j]y^n − [j−1]x^n) + q^j β y^n = ([j]_q + q^j β)·y^n .
```

So `v_j[S] = P̃'_j · (q[j]_q)^{|S|}` with
`P̃'_j = ∏_{i ≤ j} ([i]_q + q^i β)`.

**3. Telescopes.** With `β = [m+1]_q`:
`[j] + q^j[m+1] = [j+m+1]_q`, so `P̃'_e = [e+m+1]!_q/[m+1]!_q`; the
λ-assembly is unchanged (`[s] + q^s(1+q[e]) = [e+s+1]_q`), giving

```text
R_Q = [m+1]!_q · P̃'_e · ∏_{s=1}^{k}[e+s+1]_q
    = [e+m+1]!_q · [e+k+1]!_q / [e+1]!_q .  ∎
```

## Remarks

1. The lemma's β-universality is the precise sense in which the
   interface decouples: ANY geometric inverse side composes with the
   direct-arm eigenstructure. This is the proved general form of the
   "universal multiplicative right eigenvector" observed empirically in
   `2026-07-11-1815`.
2. Scope: equioriented arms and all-L overlaps. Remaining for row 24:
   mixed internal senses (sense-independence still only
   verified-computationally), mixed-sense overlaps (junction rules on
   the interface; generator-poset model), multi-walk Möbius assembly,
   crossing corrections.
3. Within the hammock program: `W_1, W_2` carry the two thin hammock
   chains through the divergence; the β-diagonal F-part is the first
   proved instance of nerve-coupling factorization at an interface.

## Adversarial checklist pass

Rules on the inverse side derived by the same calculus and consistent
with the m = 1 verified model; engine instances (k ≤ 2, m ≤ 3) all
match ✓; sides: op maps the family to itself with (k, m) swapped and
the formula is symmetric ✓; scope exact ✓; no unproved residue used ✓.

## Proposed ledger changes

If recorded: add row "Graded two-walk nerve THEOREM (proved/agent):
R_Q = [e+k+1]!q[e+m+1]!q/[e+1]!q for all equioriented-arm all-L-overlap
two-walk gluings; graded OP for the family; mechanism = the β-universal
eigenstructure lemma", citing notes 1250/1430/this and the check script.
