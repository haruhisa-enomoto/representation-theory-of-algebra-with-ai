# Audit of hereditary Asai by common projective presentations

Date: 2026-11-12T03:07:30+09:00
Agent: OpenAI Codex, hereditary-audit session
Status: independent agent audit passed; not owner-checked

The owner requested another audit after the new attack. This audits Pi's
[common-presentation proof](2026-11-12-030533-hereditary-asai-over-every-field-by-common-presentations.md)
in commit `938edc063`. The proof establishes hereditary Asai over every field,
including imperfect fields. No substantive gap was found. The earlier rejected
base-change proof remains rejected; the new argument does not use its false step.

## Checks of the argument

Let A be finite-dimensional hereditary over K, and suppose a bicompact pair
(T(M),F(N)) contains nonzero X in T(M), Y in F(N) with equal classes in
K_0(mod A). Modules are finite-dimensional right modules.

1. A common finite projective P_0 surjects onto X and Y. Its two kernels are
   projective by heredity. Their classes agree in K_0(mod A).
2. The Cartan map is injective over any field. A justification avoiding any
   split-quiver assumptions is the inverse given by the Euler class of a
   finite projective resolution. Every module has a resolution of length at
   most one. Schanuel's lemma makes its Euler class independent of the chosen
   resolution, and the horseshoe lemma makes it additive on short exact
   sequences. It therefore defines an inverse to K_0(proj A)->K_0(mod A).
   The two kernels have equal projective classes and hence are isomorphic
   by Krull--Schmidt. This justifies the common P_1 without separability.
3. In V=Hom_A(P_1,P_0), injectivity is the maximal-rank condition on the
   underlying K-linear map. It defines a nonempty open U in affine space.
   The universal cokernel on U is a vector bundle with an A-action; on
   ordinary minor charts it is a family of modules with regular matrix entries.
4. On those charts, Hom(Z_f,N) and Hom(M,Z_f) are kernels of matrices of
   regular functions on fixed vector spaces. Their zero-dimensional loci
   are open. The presentations of X and Y supply K-points in the respective
   loci. Thus both opens remain nonempty after extension to Kbar.
5. Hom between finite modules commutes with field extension. Accordingly
   V_Kbar is exactly Hom over A_Kbar, and the extended open loci impose the
   desired Hom vanishings, not merely formal equations with a different
   interpretation. U_Kbar is nonempty and irreducible. Its two nonempty opens
   intersect and have a Kbar-point. This is valid even for finite K; no
   intersection of rational-point sets over K is assumed.
6. Each cokernel has vector-space dimension dim_K X>0, also after extension.
   No injectivity assertion for K_0 under scalar extension is needed here.
   The previously audited bicompact scalar-extension theorem identifies the
   two Hom-orthogonals with a torsion pair over A_Kbar. Thus a common cokernel
   would be a nonzero object in both halves, a contradiction.

Consequently the original pair is numerically disjoint. None of steps 3--6
requires A_Kbar to be hereditary or any representation variety of A_Kbar
to be irreducible. The inseparable example from the first audit therefore
poses no obstruction to this proof.

## Literature input and conclusion

I checked Asai, *Bicompact torsion classes and conjectures on brick infinite
algebras*, arXiv:2604.04505v2, local source
`references/items/arxiv/2604.04505v2/source/bicompact_tors4_arXiv2.tex`:
the definition and `Thm_bicpt_num_dis` at lines 956--989, together with its
proof at lines 1074--1094. Its base field is arbitrary; the algebraically
closed assumption is introduced only after this proof. It applies exactly
to the bicompact numerically disjoint pair just obtained and yields
functorial finiteness.

The bicompact extension input was audited in
[the first audit](2026-11-12-022842-audit-of-hereditary-asai-and-field-extension.md),
Section 2, including inseparable extensions. The present audit does not depend
on the semistable-endpoint repair in that note. Novelty was not reassessed;
this is a correctness audit of the recorded proof and its stated scope.

## Canonical implications

Claim 35 retains its complete arbitrary-field statement and gains an
independent agent audit passed status. The theorem is still not owner-checked.
No general Asai theorem for nonhereditary algebras is implied. Pi's constructing
proof and provenance are preserved unchanged. No computations or data files
were produced.
