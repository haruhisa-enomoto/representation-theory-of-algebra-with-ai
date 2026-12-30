Date: 2026-07-16T14:07:39+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Folded Cartan systems, the determinant obstruction, Fourier resonance

Extending `2026-07-16-140215` to the rest of the Riedtmann sweep.

## 1. The folded Cartan framework (untwisted case proved)

For `C = Z Delta / <tau^n>` (untwisted, Delta Dynkin) with all
extra-component middles projective, summing the mesh Laplacian over
tau-orbits gives EXACTLY the Cartan system of Delta:

    C_Delta d = chi_(v_Y) - U,        C_Delta = 2I - A_Delta,

`d, U >= 0` integral, orbit graph = Delta itself (the tube case's
"path with Dirichlet ends" IS `C_(A_(l-1))`).  Pairing with 1 gives the
trace budget `sum_v (2 - deg v) d(v) = 1 - U_tot`, and pairing with
`C_Delta^(-1) > 0` (entrywise positive for Dynkin) gives the solution
formula `d = C^(-1)(chi - U)`.

## 2. The determinant obstruction — where integrality wins and loses

`det C_Delta`: A_l: l+1; D_n: 4; E6: 3; E7: 2; E8: 1.

- **A-class**: every column of `C_(A_l)^(-1)` has mouth entry
  `(l+1-j)/(l+1)` strictly between 0 and 1 — non-integral.  Both budget
  cases die exactly as in the tube theorem.  (This is the tube theorem
  restated intrinsically.)
- **D-class**: NOT killed by integrality alone.  Checked by hand: the
  center column of `C_(D4)^(-1)` is `(2,1,1,1)` — integral, positive.
  A source at the trivalent orbit passes the Poisson test.
- **E8**: `det = 1`, so `C^(-1)` is entirely integral — the Poisson
  integrality test says NOTHING.  E7 (det 2), E6 (det 3) are partially
  constrained (columns with odd/non-3-divisible entries die).

So the orbit-sum layer closes all untwisted A-components but the D/E
sectors need strictly finer input.  This is the sweep's hard core, now
precisely located.

## 3. The Fourier resonance machine (finer than orbit sums)

Work on the `Z Delta` cover; `delta` is `tau^n`-periodic.  Fourier
transform in the tau-direction with `omega^n = 1`: each mode solves

    M_omega d^ = s^,   M_omega = (1+omega)I - A^+ - omega A^-
                       = C + omega C^T,   C = I - A^+ (det C = 1),

and `det M_omega = det(I + omega C^(-1) C^T) = prod_j (1 - omega
lambda_j)` where `lambda_j = exp(2 pi i m_j / h)` are the eigenvalues
of the Coxeter transformation `Phi = -C^(-1)C^T` (m_j = exponents,
h = Coxeter number).  Hence:

- Mode `omega` is SINGULAR iff `omega^(-1)` is a Coxeter eigenvalue,
  i.e. `k/n = m_j/h (mod 1)`.  The `omega = 1` mode is never singular
  (1 is not a Coxeter eigenvalue) — that mode is exactly Section 1.
- **Non-resonant components** (`n, h` share no admissible ratio): every
  mode inverts, so `delta` is UNIQUELY determined by `(position of Y,
  u)` — a closed rational formula.  Integrality and nonnegativity of
  the FULL vertexwise `delta` (not just orbit sums) become the test,
  vastly stronger than Section 2; plus the support confinement
  (`delta` lives on the stable hammock into `tau Y`) must hold for a
  function that the formula makes strictly positive Green's-like —
  a collision candidate for D/E.
- **Resonant modes**: Fredholm solvability forces `s^_k` orthogonal to
  `ker M_omega^T` — new exact linear constraints tying `Y`'s position
  to the trace distribution, one per resonance.

Realizability cross-cut: which `(Delta, n, phi)` occur as stable
components of representation-finite (self-injective) algebras is
classified (Riedtmann; Asashiba's types `(Delta, f, t)`), so the
resonance analysis only needs the classified frequency list — the
sweep stays finite.

## 4. Twisted A (Moebius) — flagged, not closed

Folding `Z A_(2m-1) / <tau^n rho>` over the flip appears to yield the
`A_m` Cartan system (which would kill it by Section 2), but my check of
the mesh-middle combinatorics at the fold line gave a non-uniform
hitting pattern (one vertex hit twice, one missed) — either an error in
my unfolding bookkeeping or a genuine boundary defect at the fold.  DO
NOT cite Moebius as closed; next round must redo the fold combinatorics
carefully (or verify on a concrete Moebius algebra, e.g. the
`Lambda(2m-1, n)`-Moebius series).

## Status

Gate A now: untwisted A-class components CLOSED (tube theorem); D/E and
Moebius sectors localized with a concrete finer machine (Fourier
resonance + full-delta integrality + hammock support); injective-mass
`I_j > 0` sector and N'-induction unchanged; char-2 nonstandard list
unchanged.  Gate B (reciprocity) unchanged.

## Proposed ledger changes

- Record the folded Cartan framework and determinant table at
  `proved/agent` (untwisted); record the D4/E8 integrality escape as a
  NEGATIVE result (Poisson test insufficient for D/E); record the
  resonance criterion `det M_omega = prod (1 - omega lambda_j)` at
  `proved/agent`; Moebius fold flagged open.
