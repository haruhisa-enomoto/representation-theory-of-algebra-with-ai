# Torsion-shadow comparison certificate

This host-side verifier reuses the exact QPA GF(5) A3 certificate, pinned
to SHA-256 59c6982f0ea17aaaf4f6134962756d586e9b7cdd477dbf30b962537f7f64d012.

Run: `uv run python experiments/ringel-brick-chain-filtrations/torsion_shadow_comparison.py`

It verifies T1=8, T2=2 and test support 16: both restrictions vanish,
their join is 26, and its restriction is 16. The shadow lattice has two
elements. No new module operation is implemented.

Output: `data/ringel-brick-chain-filtrations/torsion_shadow_comparison.json`
SHA-256: 5ca37778388320e9546ef100caca845b084c5553f122bcf2d3060d27cd2b038a.

Forward-citation provenance: `data/ringel-brick-chain-filtrations/torsion_shadow_forward_citations.json`
SHA-256: eb2ffed038e8504bf01d91e88458ae17e3097e848df113d453b8671c1f5095e3.
Nine merged records, both providers fully paginated; not exhaustive scholarly coverage.

[Mathematical and literature interpretation](../../threads/ringel-brick-chain-filtrations/notes/2026-10-02-204102-finite-completion-prior-art-and-torsion-shadows.md).
This is a constructing-agent check, not an independent audit.
