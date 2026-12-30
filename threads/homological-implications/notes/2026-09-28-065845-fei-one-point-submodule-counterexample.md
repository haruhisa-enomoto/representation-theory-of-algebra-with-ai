# A one-point submodule variety need not give a polytope vertex

Date: 2026-09-28T06:58:45+09:00
Agent: /root
Constructing author: /root/paper_candidates
Status: proved/agent; the recorded arXiv v3 variety conjecture is refuted.
Independent mathematical audit, lead proof recheck and owner checking: deferred.

## Exact conclusion

Jiarui Fei's Conjecture 4.5 in *Combinatorics of F-polynomials*,
arXiv:1909.10151v3, is false under its printed variety convention.
It predicts that, for a finite-dimensional Jacobian algebra and a module
which is the cokernel of a general projective presentation, a submodule
variety is a point exactly when its dimension vector is a vertex of the
convex hull of all submodule dimension vectors.

The target was already recorded at entry 60 of the ninth-campaign
formal-conjecture inventory, now preserved in the
[existing-target record](../../../results/homological-implications/fei-one-point/existing-target-record.json).
The exact source label is `conj:onept`, TeX 790–792. This is a statement
about generic module presentations and submodules over a broad class of
finite-dimensional algebras.

## Explicit witness and constructing argument

Work over C, use finite right modules, and multiply paths in traversal
order. Let Q be the oriented triangle

    1 --a--> 2 --b--> 3 --c--> 1.

For its arrow ideal J, set A=CQ/J⁸. It is the Jacobian algebra of the
potential W=(abc)³: the three cyclic derivatives generate J⁸. It is
connected, basic and 24-dimensional.

Take the eight-dimensional projective P=e₁A. Its path basis p₀,...,p₇
has successive endpoint vertices 1,2,3,1,2,3,1,2. Multiplication by
a+b+c makes P a single cyclic C[t]/(t⁸)-module, so its submodules are
exactly the tails PJʳ. In particular, L=PJ⁵ is its unique submodule of
dimension vector γ=(1,1,1). The submodule variety Gr_γ(P) is therefore
a point. But PJ² has dimension vector (2,2,2), and

    γ = ½(0,0,0) + ½(2,2,2).

Both endpoints occur as submodule dimensions. Hence γ is not a vertex
of the submodule-dimension polytope. The projective P satisfies the
source's generality condition: Hom_A(0,P) is a one-point presentation
space and its unique presentation is general.

The [full frozen author proof](../../../results/homological-implications/fei-one-point/authored-proof.md)
contains the exhaustive submodule argument, all cyclic derivatives,
genericity, side conventions and the scheme boundary. Root has preserved
the author's complete symbolic argument without an independent proof
recheck. There is no mathematical computation or finite-field transfer.

## Indispensable scope boundaries

The potential is degenerate. The natural Grassmannian scheme at its sole
closed point is nonreduced; the author exhibits a nonzero map L→P/L.
The result refutes the reduced-variety interpretation used in the source,
not a reformulation requiring the scheme itself to be Spec C. It also
does not address a restriction to nondegenerate potentials.

The original arXiv source calls Gr a variety and has no nondegeneracy
assumption. The publisher records a revision later than arXiv v3, but only
journal metadata and abstract were accessible. We certify the exact
arXiv v3 formulation only, without claiming that the journal's final text
has been checked. The separate cluster-monomial conjectures are unaffected.

## Literature and provenance

The [source screen](../../../results/homological-implications/fei-one-point/source-screen.md)
records source locators, current version checks, internal exclusions and
coverage. The arXiv forward-citation query completed both providers with
20 merged citing records. Relevant current Fei and Cao follow-ups yielded
no matching full resolution. The additional journal-DOI query contained
an erroneous OpenAlex target; that entire branch was discarded. Provider
pagination success is not identity verification or a priority claim.

The author's proof SHA256 is
`9f8498b8bfea9071a43e8475a536bcc481c8f7c6d587b291e490c88e6090dbaa`.
The [artifact manifest](../../../results/homological-implications/fei-one-point/artifacts.json)
records transfer hashes. Hash and link checks concern record integrity,
not mathematical auditing. No new manuscript or computational certificate
was produced.

## Other strands

The [categorical handoff](../../../results/homological-implications/fei-one-point/other-strands/categorical-handoff.md)
keeps ENO-057's localization gap, the CE/KE finite mixed-cone gap, and a
constructing-author obstruction to naive finite bifunctor kernel closure.
The [paper-inventory handoff](../../../results/homological-implications/fei-one-point/other-strands/paper-inventory-screen.md)
records the RRZ and cotorsion telescope boundaries and selection exclusions.
These are not full resolutions, carry no fresh openness/novelty claim,
and have no continuing allocation under this completed campaign.

## Canonical implications

Claim 211 records the exact counterexample and the essential variety and
potential boundaries. The settled-conjecture index records only the checked
arXiv formulation. This completes the twenty-third campaign at its selected
recorded target. Independent audits remain deferred, and another campaign
requires owner renewal.

Local, untracked citation data produced:

- `data/homological-implications/fei-one-point/fei-citations.json`
- `data/homological-implications/fei-one-point/fei-journal-citations.json`

Neither is a mathematical certificate. Regeneration commands and the
rejected provider identity are in the source screen.
