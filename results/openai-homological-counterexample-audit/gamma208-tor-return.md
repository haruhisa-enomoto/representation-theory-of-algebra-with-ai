# A Tor return for the 208-dimensional quotient

Date: 2026-10-19
Agent: /root

The [proof note](../../threads/openai-homological-counterexample-audit/notes/2026-10-19-155003-derived-tensor-return-on-gamma208.md)
defines B, L_0,L_1,L_2 and explains why the finite identities imply
pd_B N_1=infinity without a formality assumption.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_gamma208_tor_return.py
```

The input is `data/openai-homological-counterexample-audit/gamma336-verification.json`,
regenerated through [the original manifest](gamma336-verification.md).
The required SHA-256 is
`638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`.
The verifier adds the eight traversal-order relations u_i t_i=v_i t_i=0.
It checks dim Gamma=80 and dim B=208; the return ideal has dimension 128.

Backend: qpa-rust 0.2.1 over exact Q, Python 3.12. All modules are right
modules. The deterministic verifier computes dual return-ideal columns
using QPA products, their coefficient-module maps, and Hom/Ext spaces.
It obtains the arrow actions on Tor through QPA's coordinate maps on
Hom and Ext, rather than comparing dimension vectors alone.

All assertions passed. The exact finite scope is:

- Calibration on the original return bimodule: Tor_0(N_1,J_old) and
  Tor_1(N_1,J_old) are both N_0; higher Tor vanishes.
- For the new J, all Tor of N_0 vanishes.
- For N_1, precisely Tor_0 and Tor_1 are L_0.
- For L_0, precisely Tor_1 is L_1.
- For L_1, precisely Tor_1 is L_0 direct_sum L_2.

Degrees 0 through 4 are computed; higher degrees vanish by the established
global dimension of Gamma. Each stated nonzero identification is checked
by an actual isomorphism, using fixed sums of Hom-basis maps. Their full
matrices are retained. This certifies a derived return through L_0,L_1;
it does not assert an all-m formula for L_m.

The local output
`data/openai-homological-counterexample-audit/gamma208-tor-return.json`
contains runtime versions, input and script hashes, the quotient Cartan
matrix, all tested modules and Tor arrow matrices, and the isomorphisms.
It stays untracked. No smaller FDC witness or finitistic-dimension bound
for B follows from the computation.
