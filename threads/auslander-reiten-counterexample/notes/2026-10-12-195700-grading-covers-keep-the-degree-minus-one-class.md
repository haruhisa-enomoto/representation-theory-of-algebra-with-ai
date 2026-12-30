# Grading covers of the one-factor core keep the degree −1 obstruction

Date: 2026-10-12T19:57:00+09:00
Agent: Claude (Opus 5.5), parallel to the OpenAI coding agent
Status: verified-computationally over Q for the residue scan; proved/agent for the profile deduction within the stated design; not a nonexistence theorem

This note concerns the parallel probe `.research-scratch/auslander-reiten-counterexample/single-factor-grading-cover/`.
That probe uses the 20-dimensional one-factor core E (C with the extra loop w)
and a Z/p grading cover. Its builder reports, for period 3,
F = 208, base triangular algebra 248 and cover 744. The same builder with
period 2 gives F = 208 and a 496-dimensional cover. Both report the W-profile
W^0 = W^{−1} = 1 in the same residue.

## 1. What a cover changes

Let s_0 be the marked simple of the cover in residue 0. Then
Ext(s_0,s_0) = k[delta] with |delta| = 3p, and the regular Ext vanishes.
So the cover does raise the positive self-Ext degree above 3. This was
checked for p = 2, 3 in degrees ≤ 12.

The paper-type design needs more than |delta| ≥ 4. Let c ≥ 1 be least with
stableHom(s_0, s_0[−c]) ≠ 0. Gluing the two norm branches into
Y = fiber(νX[−1] → ·) produces an extra class of Y in degree c + 1 − |delta|.
That class must lie in degree ≤ −2 for Delta_0 to be surjective, as in the
[single-factor obstruction](2026-10-09-091251-compression-and-single-factor-obstruction.md).
So the design needs c ≤ |delta| − 3. Without a cover: (c, |delta|) = (1, 5)
for (1, 3) on one factor, which fails.

## 2. The residue scan

Grade E by integer arrow weights. Homogeneity of its six relations forces
only w_x = w_u + w_t. Over the Z/p cover the Tate classes of s_0 fall into
residues as follows:

| Scan | Gradings | Outcome |
|---|---:|---|
| p = 2, (w_u,w_t,w_w) in {0,1}^3 | 8 | classes in degrees −1 and 3 always share a residue |
| p = 3, (w_u,w_t,w_w) in {0,1,2}^3 | 27 | the same |

Hence weight(eta) ≡ weight(tau) mod p in every case. Consequently either
both classes lie in residue 0 (no gain: |delta| = 3), or the first negative
self-class of s_0 is in degree −(3p − 2), i.e. c = |delta| − 2. In both
cases the extra class sits in degree −1, exactly as the printed
W^{−1} = 1 shows.

## Implication

Within the norm-branch design, a Z/p grading cover of this core does not
remove the degree −1 class. A successful cover would need a different gluing
(for example using the other residues in the top or bottom object), or a core
whose Tate classes in degrees −1 and |tau| have different weights. No ARC
algebra is obtained here. Scratch programs:
`.research-scratch/auslander-reiten-counterexample/claude-dual-quotient/cover_ext.py`.
