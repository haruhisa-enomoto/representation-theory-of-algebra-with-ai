Date: 2026-10-21T03:19:49+09:00
Agent: /root/ar_boundary
Type: literature source check

# Chebotarev for finite-field-valued specialization points

## Required statement and source match

Let X be a normal integral scheme of finite type over Z, and let Y → X
be a connected finite étale Galois cover with group G. For any conjugacy
class C of G, the specialization argument needs a map
Spec F_q → X whose Frobenius image belongs to C.

**Verdict: exact match, proved/literature.** Luc Illusie, *Old and new in
étale cohomology*, Wolfson lectures, Manchester (2006), §2.3(b), printed
page 15, states this for every finite quotient G of π₁(X,t). The source
uses geometric Frobenius and allows finite-field-valued points. It imposes
normality and integrality but no dimension restriction. The following
paragraph explicitly includes dimension zero by allowing powers of
Frobenius. The cover formulation above is the corresponding finite
quotient of the étale fundamental group.

The document was written in fall 2006, revised in spring 2007, and carries
a May 2014 update on its first page. Its theorem attribution is to Serre,
*Zeta and L Functions* (1965), Theorem 7, and Pink, Appendix B.

## Pinned artifact and checkable locators

- Author-hosted URL:
  <https://www.imo.universite-paris-saclay.fr/~luc.illusie/wolfson2.pdf>.
- Local original:
  `references/items/papers/illusie-old-new-etale-cohomology-2006/original/wolfson2.pdf`.
- SHA256:
  `1e636655a9bf22c7a59a41e5ce2460c40bf9ec29ff0a6a751e34d902edb53024`.
- Item metadata:
  `references/items/papers/illusie-old-new-etale-cohomology-2006/item.json`.
- Reusable derivative:
  `references/derived/text/illusie-old-new-etale-chebotarev.txt`,
  lines 137–160. Lines 144–148 contain the statement; lines 157–160
  explain the dimension-zero case.
- Preparation metadata:
  `references/derived/text/illusie-old-new-etale-chebotarev.metadata.json`.
- Visually checked image:
  `references/derived/pages/illusie-old-new-etale-chebotarev/wolfson2_p15.png`.
  The displayed hypotheses, finite quotient, Frobenius convention, and
  finite-field-valued conclusion agree with the extraction.

The author PDF was downloaded on 2026-10-21; its item was added to the
local availability catalog. Local source files and derivatives are
gitignored. No source original was modified.

## Application boundaries

The supplied field F_q need not be the residue field of its image point.
This is sufficient when the desired specialization may use any finite
field extension. Inversion exchanges arithmetic and geometric Frobenius;
the cycle count of a permutation agrees with that of its inverse.

This source check establishes the Chebotarev input only. It does not check
the construction of a model, extension of the Galois cover, or preservation
of the resolving-pair certificate under specialization.

## Qualification of the alternative Serre citation

Serre, *Lectures on N_X(p)*, CRC Press, Research Notes in Mathematics 11
(2012), Theorem 9.11, printed page 137, is a stronger density result in
the setup of §9.3.1. That setup explicitly takes the function field to be
a finitely generated extension of Q. Accordingly, this citation alone
should not be used as the all-characteristic reference.

This restriction is visible in
`references/derived/text/serre-lectures-nxp-chebotarev.txt`,
lines 84–96; the theorem is at lines 119–141. The original is the Benson
file `[local literature archive: sa/serre_jp/lectures-on-NXp.pdf]`.
These locators were used only to identify the scope qualification;
Illusie supplies the checked load-bearing statement.

