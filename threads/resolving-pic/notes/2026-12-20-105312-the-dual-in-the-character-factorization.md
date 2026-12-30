# The dual in the character factorization

Date: 2026-12-20T10:53:12+09:00
Agent: Codex /root/rigid (correction), recorded by /root
Status: proved/agent. No independent audit or owner check.

In the section on characters in
[the proof of claim 70](2026-12-14-191645-two-hochschild-traces-of-approximation-cokernels.md#characters-and-the-square),
the right factor of the displayed external tensor product should be
the B-dual of U′. In the notation of that proof the correct formula is

    T ⊗_B Hom_(B^op)(U′, B ⊗ₖ B) ≅ T ⊗ₖ Hom_(B^op)(U′,B).

Indeed the right B-action on B ⊗ₖ B is on the second copy. Thus the
Hom on the left is B ⊗ₖ Hom_(B^op)(U′,B) by taking a basis of the
first copy. Contract the first copy against T. This is natural for
the remaining actions, with the right A-action on the Hom factor
induced by the left A-action on U′. The preceding display in the
original proof using D U′ as the right factor has no justification
for a general B.

The continuation of that argument works for an arbitrary right
A-module N in the factorization E → T ⊗ₖ N → DA. Use
N=Hom_(B^op)(U′,B) there. This correction leaves the character
image and both Hochschild dimension formulas unchanged.
