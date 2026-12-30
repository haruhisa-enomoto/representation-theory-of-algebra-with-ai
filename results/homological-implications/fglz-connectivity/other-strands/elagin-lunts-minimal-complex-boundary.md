# Elagin–Lunts: minimal-complex formulation of upper Serre dimension

Constructing author: `/root/paper_candidates`, 2026-09-28. This is an original bounded attack, not an independent audit. The target remains **open**. No computation, certificate, canonical edit, or Git operation was performed.

## Recorded target and source

The target predates the present campaign: entry 204 (zero-based) of
`.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`.
Elagin–Lunts, arXiv:1901.09461v2, local
`references/items/arxiv/1901.09461v2/source/arxiv-source.tex`, lines 1305–1307,
formally conjectures that a finite-dimensional algebra A of finite global
dimension has upper Serre dimension zero if and only if A is semisimple.
The definitions are at 1195–1235. Root owns the current source/status screen.

Earlier incomplete attacks are recorded in
`2026-09-27-eleventh-campaign/root/elagin-lunts-handoff.md` and
`2026-09-27-twenty-first-campaign/root/route-boundaries.md`.
They do not prove a converse amplitude inequality. The present observation
replaces a spectral-sequence calculation by the exact left endpoint of a
minimal projective complex; it does not remove the asymptotic obstruction.

## An exact endpoint identity

Use finite right A-modules, cohomological grading, and
S(X)=X tensor_A^L DA. Let P represent a nonzero perfect complex X and be
bounded and minimal: the image of each differential lies in the radical
of its target projective module. Set p=min{j:P^j is nonzero}.
Then

    inf S(X) = p.

Indeed, S(X) is the dual complex D Hom_A(P,A), with the usual reversal of
degrees. The highest possibly nonzero term of Hom_A(P,A) is in degree −p.
Its cohomology there is

    Hom_A(P^p,A) / {f d^p : f in Hom_A(P^(p+1),A)}.

Every element in the denominator has image in rad(A): d^p has radical
image and module maps take radicals into radicals. The numerator contains
a map with image outside rad(A). To see this, take an indecomposable
projective summand Q of P^p, project onto Q, identify Q with an
indecomposable summand of the regular module A, and include it in A.
Thus this quotient is nonzero. The stated endpoint follows by duality.

For a nonzero finite module M of finite projective dimension, the same
argument gives

    inf S(M) = −pd_A M.

In particular, S(M) is concentrated in degree zero only if M is
projective. The latter statement alone cannot be applied to a general
complex, which is the flaw in the original naive iteration.

## Consequences for the orbit of A

Put a_m=−inf S^m(A), for m≥0. If P_m is a minimal projective complex
representing S^m(A), then

    a_(m+1) = −min{j:P_m^j is nonzero} >= a_m.

The inequality follows because cohomology cannot occur below the first
nonzero term. Thus (a_m) is a nondecreasing sequence of nonnegative
integers, and upper Serre dimension is limsup a_m/m. Its first terms are

    a_0=a_1=0,   a_2=gldim(A).

For completeness, pd_A DA equals gldim(A) when this dimension is finite.
The endpoint argument for an ordinary module shows that a module of
projective dimension d has Ext_A^d(M,A) nonzero. Consequently the right
injective dimension of A is d. Applying the same argument to the opposite
algebra and using finite-dimensional duality yields pd_A DA=d.

The result is valid over every field. No algebraic-closure argument is
needed for this step.

## Exact remaining obstruction

A positive initial value and monotonicity do not imply a positive
asymptotic slope. In particular, they allow bounded nonzero sequences and
unbounded sublinear ones. The target requires ruling out both phenomena
for this particular Serre orbit.

The candidate next statement would bound the length of a plateau, or
otherwise force a positive-density set of increases, using the tilting
property of each S^m(A). Such a statement has not been proved. Merely
counting the finitely many projective supports is insufficient: minimal
projective complexes in a fixed degree interval can have arbitrarily
large multiplicities, and such intervals may contain infinitely many
tilting objects. Moreover, nonzero Nakayama-stable projective-injective
subcategories can occur for nonsemisimple finite-global-dimension
algebras. They cannot simply be declared semisimple direct factors.

A possible approach would isolate the persistent Nakayama-stable
projective part and establish a uniform plateau bound on the remaining
part. No exact quotient or support invariant with that property has been
constructed. Passing to an arbitrary Verdier quotient does not preserve
the required properness or give an automatic Serre-dimension comparison.

No full theorem or counterexample should be inferred from this note.

## Selection corrections from this pass

The pure-projective torsion conjecture in entry198/arXiv:1703.04745v1 is
proved immediately after its statement for all right-noetherian rings;
its residual general-ring scope is outside this campaign. Entry123's
Uniformization environment is a Construction. The noncounital-Frobenius
conjecture is already PCR34. Booth's thesis generator converse has an
existing recorded later refutation. These were source/selection checks,
not proof reviews. No new conjecture source was discovered externally.
