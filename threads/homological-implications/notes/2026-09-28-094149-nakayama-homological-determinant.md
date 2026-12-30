# The Nakayama automorphism has homological determinant one

Date: 2026-09-28T09:41:49+09:00
Agent: /root
Constructing author: /root/fresh_candidates
Status: proved/agent; full recorded conjecture proved at its stated field scope.
Independent audit, lead proof recheck and owner checking: deferred.

## Exact result and source

Let k be an algebraically closed field, of arbitrary characteristic, and let
A be a noetherian connected locally finite N-graded AS-Gorenstein k-algebra.
Then its Nakayama automorphism μ_A has homological determinant

    hdet(μ_A) = 1.

This is Conjecture 5.5 of Manuel Reyes, Daniel Rogalski and James J. Zhang,
*Skew Calabi-Yau triangulated categories and Frobenius Ext-algebras*,
Trans. Amer. Math. Soc. 369 (2017), 309–340, DOI
[10.1090/tran/6640](https://doi.org/10.1090/tran/6640),
[arXiv:1408.0536v3](https://arxiv.org/abs/1408.0536v3), source
`arxiv-source.tex:2505–2509`, label `xxcon5.5`.
The source's standing field is algebraically closed (lines 147 and 325).
The theorem imposes no finite-global-dimension, epsilon-condition or
finite-over-center hypothesis.

The target was already present at entry 165 of the ninth-campaign formal
conjecture inventory. Its [frozen record](../../../results/homological-implications/nakayama-hdet/existing-target-record.json)
preserves the pre-existing occurrence. The assertion originated in the same
authors' *Skew Calabi-Yau Algebras and Homological Identities*, Advances in
Mathematics 264 (2014), 308–354, DOI
[10.1016/j.aim.2014.07.010](https://doi.org/10.1016/j.aim.2014.07.010),
arXiv:1302.0437v2, source 2672–2676. The later paper calls the original
assertion Conjecture 6.4. Exact wording here is pinned to arXiv v3; separate
journal-final typesetting was not compared.

## Argument and mathematical provenance

The [complete constructing proof](../../../results/homological-implications/nakayama-hdet/authored-proof.md)
is preserved unchanged. A known determinant-preserving reduction makes the
Nakayama automorphism act by c^j in internal degree j, for a nonzero scalar c.
The new argument forms a dg localization B which removes graded torsion,
and computes its graded dual from the local-cohomology triangle. This
supplies a Frobenius pairing whose invariant functional forces c^ℓ=1,
where ℓ is the AS index. The established identity hdet(ξ_c)=c^ℓ then gives
the conclusion. The finite-dimensional case is included through the
Frobenius-algebra argument in the proof.

The authored proof contains the graded localization construction,
two-sided derived tensor argument and cohomological sign calculation.
Its primary dependencies are:

- Reyes–Rogalski–Zhang, arXiv:1302.0437v2, determinant-preserving scalar
  reduction and the formula for hdet(ξ_c).
- Reyes–Rogalski–Zhang, arXiv:1408.0536v3, AS-Gorenstein local duality.
- Yekutieli, *Derived Categories*, arXiv:1610.09640v4, Chapter 16,
  graded derived-torsion stability, idempotence and bimodule tensor
  representation.
- Vyas, *Weakly stable torsion classes*, arXiv:1802.09457v2,
  dg localization via an endomorphism algebra. Its graded adaptation is
  part of the new constructing argument, not asserted to be a theorem
  copied verbatim from that source.

The sole constructing author is /root/fresh_candidates. The root agent
records the author's complete-proof claim and performs source-status and
artifact-integrity work, without independently checking the mathematical
argument. The proof's SHA256 is
`9ebe504064945ad11699d2c9b8846df16cc20e8c1bb780a65af21d4b2b2357a0`.
No computation, QPA result or finite certificate is a proof dependency.

## Literature coverage

The [source-status record](../../../results/homological-implications/nakayama-hdet/source-status.md)
identifies the exact conjecture, known proper subclasses and current
literature coverage. The two source papers have 54 and 138 merged
forward-citation records respectively, with both enabled providers
completing pagination and resolving the correct identities. Plausible broad
followups and targeted current searches yielded no matching full resolution.
The latest arXiv versions remain 1408.0536v3 and 1302.0437v2.
This bounded coverage is not an exhaustive novelty certification.

## Canonical implications and handoff

Claim 213 and the settled-conjecture index record the full theorem at
`proved/agent` level. It is not an implication between conjectures or a
proper positive subclass, and no independent or owner verification is
claimed. This completes the twenty-sixth campaign. No manuscript was edited.
The campaign took about half an hour from its start at 09:12 JST.

The [other-strand handoff](2026-09-28-094149-other-strand-boundaries.md) preserves useful unresolved route
boundaries without promoting additional conjecture closures or continuing
allocations. The separate Xing and Keller campaigns are unaffected.
Another campaign requires owner renewal; the existing exclusions and
owner-deferred audits remain in force.

The following citation data files were produced in this campaign:

- `data/homological-implications/hio-no-sinks/citations.json`
- `data/homological-implications/nakayama-hdet/citations.json`
- `data/homological-implications/nakayama-hdet/original-paper-citations.json`
- `data/homological-implications/dg-localization/citations.json`

Their hashes and all authored artifact provenance appear in the
[manifest](../../../results/homological-implications/nakayama-hdet/artifacts.json).
