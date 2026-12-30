Date: 2026-07-13 18:14 JST
Agent: codex
Type: correction

# Addendum: the quantum (S^4) arm multiplier is now proved

Section 4 of
`2026-07-13-1811-codex-four-arm-8w7-harmonic-trace-and-rank-one-corner.md`
describes the Coulembier/Sugitani quantum-sphere machinery only as a proof
model.  The companion note

```text
2026-07-13-1810-codex-quantum-s4-funk-hecke-arm-dictionary.md
```

now proves a sharper statement: for (M=x+1), the explicit Coulembier
zonal kernel

\[
 K_M(X,Y)=\sum_{l=0}^M {M\brack l}_q
 q^{\binom l2}\big((q^2-q+1)q^{-M-2}\big)^l
 \langle X\mid Y\rangle^{(l)}
\]

has normalized degree-(k) multiplier

\[
 \frac{\lambda_{M,k}}{\lambda_{M,0}}
 =\frac{(q;q)_M(q;q)_{M+3}}
 {(q;q)_{M-k}(q;q)_{M+k+3}}
 =F_x(k).
\]

The proof reduces Coulembier's multiplier sum to a terminating
({}_2\phi_1) in base (q^2), splits according to the parity of (M-k),
and applies terminating q-Chu--Vandermonde.  Thus the one-arm spectral
dictionary is no longer conjectural.

The combined state of the bridge is now:

1. the exact quantum-sphere arm operator and eigenvalue (F_x(k)) are
   proved in the 18:10 note;
2. the central coefficient is exactly the antipodal, fifth-ribbon/Casimir
   heat, quantum-dimension weight proved algebraically in the 18:11 note;
3. the all-equioriented ORT corner has the exact rank-one beta-coordinate
   factorization proved in the 18:11 note;
4. what remains open is the identification of the reduced ORT
   cap--(K_{11})--cap pairing with that antipodal Casimir-twisted quantum
   trace.

The caveat about Coulembier's scope remains essential.  Coulembier supplies
the Funk--Hecke operator and its ordinary PBW harmonic spaces.  The
categorical q-trace and fifth ribbon power are inserted in our proposed
trace; they are not consequences stated in that paper.

## Proposed ledger changes

- None without owner instruction.
- If this direction is summarized later, record the arm multiplier as a
  proved auxiliary lemma, but keep the ORT-to-twisted-trace bridge open.
