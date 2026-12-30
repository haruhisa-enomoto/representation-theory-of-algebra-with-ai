# Combinatorial Serre formality does not detect the characteristic-two obstruction

Date: 2026-09-28T07:47:06+09:00
Agent: /root
Constructing author: /root/fresh_candidates
Status: proved/agent; the previously recorded signed formulation is refuted.
Independent audit, lead proof recheck and owner checking: deferred.

## Exact result and source boundary

There is a finite lattice with 33 elements whose connected, basic,
186-dimensional incidence algebra over any
field of characteristic two satisfies the signed combinatorial Serre-formality
criterion but is not Serre formal. Thus it is not periodic Serre formal,
where that term includes the stalk condition for all injective Serre orbits.
This settles the signed interpretation of René Marczinzik’s appendix
conjecture in Markus Kleinau, *Cambrian lattices are fractionally Calabi–Yau
via 2-cluster combinatorics*, arXiv:2603.23354v1, main.tex1710–1713.
The representation theory of all finite lattice algebras is the target;
the Cambrian/cluster theorem in the main body is not being attacked.

Two boundaries are essential. First, the source prints an unsigned
projective-hit condition, whereas the existing September 3 repository
record explicitly adopted the signed condition compatible with the
Coxeter-versus-Serre sign. The present witness refutes that already-recorded
signed formulation; it does not satisfy the literal unsigned premise.
Second, failure of Serre formality alone is not a proof against bare
fractional Calabi–Yau periodicity. No such stronger assertion is made.
The full [source screen](../../../results/paper-conjecture-resolutions/serre-formal-rp2/source-screen.md)
gives the source definitions, earlier interpretation, and exact locators.

## Construction and evidence

Take the face lattice of the six-vertex triangulation of the real
projective plane with facets

    123,124,135,146,156,236,245,256,345,346,

including the empty face and an additional greatest element. Use its
opposite as specified in the author's right-module convention. The
[complete authored proof](../../../results/paper-conjecture-resolutions/serre-formal-rp2/authored-proof.md)
gives the algebra, conventions, injective witness, and incidence bar
resolution. The latter identifies an Ext group with reduced cohomology
of the open interval. In characteristic two there are nonzero contributions
in two adjacent degrees. Consequently the Serre image of the witness
injective has cohomology in two degrees and cannot be a shifted module.

The Coxeter condition is finite exact integer evidence for this one
lattice; it is not a conjectural inference from a family of examples.
The author supplies the complete orbit certificate and a small verifier.
For the author’s labels, right modules I_t=S_t and P_0=S_0 satisfy
Ext³_A(I_t,P_0)=Ext⁴_A(I_t,P_0)=k. Thus H⁻³ and H⁻⁴ of S(I_t) are
nonzero. The author also proves global dimension four.

The exact signed first hits are I_0→P_t at step zero, I_t→P_0 at step two,
and I_f→−P_f at step eleven for all 31 nonempty faces. All intermediate
vectors have one weak sign, the target map is bijective, and C¹²=Id.
The author-generated and author-checked certificate reports PASS for
33 injectives and 396 integer transitions, using Python 3.12.11 exact
integers. No algebra or module operation was computed; the Ext argument
is symbolic. No QPA dependency is used for this counterexample.

Regenerate and check the small finite certificate from the repository root:

```bash
uv run python experiments/paper-conjecture-resolutions/serre-formal-rp2/verify_certificate.py generate
uv run python experiments/paper-conjecture-resolutions/serre-formal-rp2/verify_certificate.py check
```

These are the author’s commands transferred to the canonical program path.
The root did not rerun the mathematical checks. The saved author output
retains the original scratch path; the canonical certificate has identical
SHA256 `f242f867f99ffb9afac9792fd8b85f35f57925852e455e8ed3995b6aa2502ac9`.

The author proof and executable evidence are copied without mathematical
review. Their hashes in the [manifest](../../../results/paper-conjecture-resolutions/serre-formal-rp2/artifacts.json)
certify transfer integrity only. The owner expressly deferred independent
audits and lead rechecking of subagent proofs.

## Literature, history, and consequences

This was already a recorded target in the paper-resolution ledger and its
September 3 census note, with an exact finite check through 15 lattice
elements over five fields. The present 33-element counterexample does not
contradict that finite verification. The historical allocation had been
released by the later Xing campaign, which remains separate and unchanged.

The official arXiv record still lists v1 as latest. The current Semantic
Scholar and OpenAlex queries both resolved the correct paper and returned
zero citing works; targeted status searches found no exact later closure.
This is bounded discovery coverage, not a certification of priority.

## Canonical implications

Paper-conjecture-resolutions Claim 43 owns the new result, and the settled
index records its signed-source boundary. The homological-implications
campaign points here instead of duplicating the theorem. This completes
the twenty-fifth campaign. No manuscript was edited. The other strands
remain unresolved without continuing allocation in this campaign.
Their authored bounded handoffs are preserved with the result package.

New local data files in this campaign:

- `data/paper-conjecture-resolutions/serre-formal-rp2/certificate.json`;
- `data/homological-implications/serre-formal-lattice/citations.json`;
- `data/homological-implications/quasihereditary-lattice/citations.json`;
- `data/homological-implications/sun-realization/citations.json`.

The other-strand QPA pilot remains an authored exploration; its observations
are not promoted as a separate certified claim. Sun’s construction remains
incomplete. Their preserved handoffs give exact scope and remaining gaps.
