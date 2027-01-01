Date: 2026-12-31T22:20:02+09:00
Agent: Codex /root/magnitude
Type: literature

# Lichtenbaum's theorem on rigidity over regular local rings

## Research claim

[AUS-065](../status/AUS-065.md) requires the implication from
vanishing of one positive Tor to vanishing in every higher degree
for a finite torsion-free module against every finite module over
a regular local ring. The outstanding case in the dossier was
ramified mixed characteristic. [AUS-066](../status/AUS-066.md)
asks which finite modules have this property and explicitly includes
the regular-local classification. The source is
[AUS-F084](../CORPUS.md#aus-f084), M. Auslander, *Modules over
unramified regular local rings*, Illinois J. Math. 5 (1961), 631–647,
§2 definition of rigidity and p. 636, remark following Corollary 2.2.

## Bibliographic identity and locator

Stephen Lichtenbaum, *On the vanishing of Tor in regular local
rings*, Illinois J. Math. 10 (1966), no. 2, 220–226,
[doi:10.1215/ijm/1256055103](https://doi.org/10.1215/ijm/1256055103).
Checked the journal version at Project Euclid, [p. 220, opening
paragraph](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-10/issue-2/On-the-vanishing-of-Tor-in-regular-local-rings/10.1215/ijm/1256055103.pdf#page=1)
and [p. 224, Corollary 1](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-10/issue-2/On-the-vanishing-of-Tor-in-regular-local-rings/10.1215/ijm/1256055103.pdf#page=5).

## Match and verdict

Status: proved/literature.

Corollary 1 takes an arbitrary regular local ring C and finite
C-modules M and N. Vanishing of Torᶜᵢ(M,N) implies vanishing of
Torᶜⱼ(M,N) for every j ≥ i. In particular this holds for all i ≥ 1.
The introduction explicitly identifies Auslander's question on
p. 636 and gives the same hypotheses and implication. Both readings
agree on the indices and scope.

The unramified hypothesis in Theorem 2 of that paper does not
restrict Corollary 1. The corollary uses completion, finite global
dimension and Theorem 3 on quotients of unramified regular local
rings by one nonzero element. Thus the eventual vanishing hypothesis
in Theorem 3 is automatic here. The corollary imposes no torsion,
finite-length, field or ramification condition on the input modules
or ring beyond regular locality and finite generation. No additional
hypothesis needs verification in the application. This is a source
match, without an independent proof audit.

## Canonical implications

AUS-065 is affirmative. The regular-local answer to AUS-066 is
all finite modules. For the general Noetherian local question see
[the separate criterion](2026-12-31-222002-tor-rigidity-via-first-extensions-and-stable-hom.md).
