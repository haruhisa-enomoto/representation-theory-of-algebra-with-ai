# A Kronecker finite observation outside finite algebra torsion lattices

Date: 2026-10-03T02:19:58+09:00
Agent: Codex (Astra, high)
Status: verified-computationally for the fixed witness; global obstruction
is a proved/agent application of known Hasse-regularity.

Commands from repository root:

    uv run python experiments/ringel-brick-chain-filtrations/kronecker_observation_not_torsion_lattice.py
    uv run python experiments/ringel-brick-chain-filtrations/verify_kronecker_observation_not_torsion_lattice.py

Backend: source-faithful qpa-rust 0.1.0.
Right modules over k(x,y:a->b), no relations, row actions.
Tests: Sa=(1,0), Sb=(0,1), R0=(1,1) with arrow scalars (1,0),
Rinf=(1,1) with arrow scalars (0,1). No random choices or parameter scan.

Scope: sixteen Hom dimensions over each of GF(2), GF(5), QQ;
all submodules and quotients plus 26 actual-order checks per finite field;
seven Hom concepts, eight covers, 49 actual-observation order comparisons.
This is a constructing-agent certificate, not an independent proof audit.

Bits in order Sa,Sb,R0,Rinf. Expected masks: 0,1,2,5,9,13,15.
Degrees: 2,3,2,2,2,3,2 in that order. Thus the seven-element
quotient is not Hasse-regular.
The inference that it cannot be tors B for any finite-dimensional B
uses DIRRT Corollary 4.6 and Theorem 4.7, not the computation alone.

Ignored local certificate:
data/ringel-brick-chain-filtrations/kronecker_observation_not_torsion_lattice.json

SHA-256:
f1898bccd4ab71e6eb298deff04e2a8e543ecd6a9dede153bd1e1a701878f6c7

[Proof, literature boundary and interpretation](../../threads/ringel-brick-chain-filtrations/notes/2026-10-03-021958-finite-observations-need-not-be-torsion-lattices.md).
