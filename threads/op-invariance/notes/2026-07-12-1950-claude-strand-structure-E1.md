Date: 2026-07-12 19:50 JST
Agent: claude
Type: computation

# The strand anatomy of σ-orbits: (E1) becomes a two-sided cluster count with boundary terms; naive version refuted

Claude corank-4 campaign, round 5 continued. Structural reduction of the
remaining identity (E1), with one exact discovery and one recorded failure.

## 1. Strand structure (exact)

Let `O` be a chain σ-orbit with arrows `β₀, …, β_{L−1}`, `β_{d+1} = σβ_d`,
and let `y_d = head(β_d)`. Then:

1. `β_d = (y_{d+1} → y_d)` — the arrow sequence is determined by the head
   sequence;
2. `y_{d+2} = τ y_d` — the head sequence consists of TWO INTERLEAVED
   τ-STRANDS (even and odd positions), the odd strand starting at the
   injective `y₁ ∈ I` (tail of the start arrow) and one strand ending at
   the projective `y_{L−1} ∈ P` (head of the terminal);
3. the meshes of `O` are the consecutive triples
   `M_d = (a, u, b) = (y_{d+2}, y_{d+1}, y_d)`, `d = 0..L−3`.

Consequently the interior satellite monomials of the (E1) reduction
(`2026-07-12-1856-...`) take the form, via `N⁺(y_e) = N⁻(y_{e+2})` (mesh):

```text
F_Q(M_d) = |P ∩ N⁻(y_{d+2}) ∖ (N⁻(y_{d+1}) ∪ N⁻(y_d))|
F_S(M_d) = |I ∩ N⁻(y_{d+2}) ∖ (N⁻(y_{d+3}) ∪ N⁻(y_{d+4}))|
```

— identical functionals on the incidence sets `E(s) = {e : s → y_e}`,
looking BACKWARD two steps (Q) versus FORWARD two steps (S). For any fixed
satellite the two conditions count gap-≤2 cluster BOTTOMS and cluster TOPS
of `E(s)`, which are equinumerous per satellite. The interior parts of
(E1) therefore differ only through (i) the satellite WALL TYPE (`s ∈ P` for
Q vs `t ∈ I` for S), (ii) the valid `d`-ranges and wall-form meshes at the
two orbit ends, (iii) the `τu ≠ u` exclusions at interior 2-cycles, and
(iv) the `q2/q3/q5` wall-form weights.

## 2. Naive per-orbit cluster identity: REFUTED

The bare statement "`Σ_{s∈P} #clusters(E(s)) = Σ_{t∈I} #clusters(E(t))`
per orbit" (dropping (i)–(iv)) is FALSE — battery counterexamples
throughout (`cluster_identity.py`; e.g. A3_line orbit `[3,4,5,1]`: 3 vs 2).
Since the FULL per-orbit balance is machine-verified
(`orbit_packet_check.py`, 0 mismatches), the boundary bookkeeping (i)–(iv)
is load-bearing and must be integrated exactly. Do not re-derive the naive
version.

## 3. Round-6 derivation plan (mechanical, given §1)

Write the verified per-orbit balance as a single sum over the head
sequence `y_0..y_{L−1}` and all satellites, with: wall forms at
`d ∈ {0, 1}` and `d ∈ {L−3, L−2}`-adjacent meshes (S- and Q-sides
respectively), interior cluster terms in between, `q3`-terms as
projective–projective arrow weights at the terminal, `q5`-terms as fed
satellites (their incidence sets analyzed the same way through `N⁺`), and
Lemma-X vacuations already proved. The target identity then reduces to a
per-satellite statement about cluster boundaries relative to the orbit
ENDS — for each satellite `s`, the difference (bottoms in Q-range) −
(tops in S-range) is a boundary term supported near the ends of `E(s)` or
of the orbit, and the Σ-over-satellites of boundary terms must equal the
explicit wall-form differences. Each step is finite bookkeeping on the
strand picture; the length function and Lemma X are available to kill the
exceptional configurations (as in (E0)'s proof).

## Proposed ledger changes

None (working note). Cite §1 (strand anatomy, exact) when used; §2 is a
blocked shortcut.
