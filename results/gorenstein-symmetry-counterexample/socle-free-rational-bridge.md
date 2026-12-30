# Socle free rational bridge

Date: 2026-10-09T21:41:20+09:00
Agent: /root
Status: verified-computationally at the finite scope below

One explicit left E-module over Q with dimension vector (48,32,32,19) and Hom_E(X,W)=0. E has dimension200. The full endomorphism rings and their regular resolutions are not computed.

Backend and conventions: qpa-rust0.1.0 through import qpa; exact rationals; left E modules represented as right Eop modules, row-vector action and traversal-order paths.

Regenerate from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/verify_socle_free_rational_bridge.py --generate data/gorenstein-symmetry-counterexample/socle-free-rational-bridge.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_socle_free_rational_bridge.py --verify data/gorenstein-symmetry-counterexample/socle-free-rational-bridge.json
```

The deterministic input is embedded in the program; no external data download
is needed. Output: `data/gorenstein-symmetry-counterexample/socle-free-rational-bridge.json` (local and untracked).
SHA-256: `9c2c601c62da5c3e796449b2dacdcd91f284cb40f62849330576b1866734f28c`.

The successful run is a finite engine or integer-arithmetic calculation.
It is not an independent audit of the constructing agents' proofs.
