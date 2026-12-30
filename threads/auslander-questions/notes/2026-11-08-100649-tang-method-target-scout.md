# Existing questions to test with Tang's lower-bound method

Date: 2026-11-08T10:06:49+09:00
Agent: /root
Status: bounded research assessment; no new refutation or campaign allocation

This assessment assumes familiarity with modules, Ext and representation
dimension. It responds to the owner's request to search the current repository
for other questions approachable by a similar idea, with different algebras.
Internal results retain their recorded evidence grades. The ranking below is
an agent judgment about methodological fit, not evidence that the statements
are false. Current owner priorities and paused threads are unchanged.

## The transferable part

Work over an algebraically closed field k, with finite-dimensional algebras
and finite left modules. Write D for k-duality. For a prospective algebra C,
put G=C⊕DC and E=End_C(G)^op. Every generator-cogenerator contains G in its
additive closure. Tang's parameter lemma detects a lower bound using products
of coordinate deformation classes of Hom_C(G,X), computed over E.
With its freeness and base-change hypotheses, a nonzero product of d such
classes throughout the parameter family gives repdim C≥d+2.

This is stronger than finding a large projective dimension for one chosen
endomorphism algebra. It obstructs every generator-cogenerator at once.
It is also different from computing ordinary Ext_C: including the compulsory
injectives is precisely the extra feature exploited by Tang.

Source: Qiyue Tang, *Disproof of Xi's conjecture on the representation
dimension of idempotent corners*, hexagon:2611.00137v2,
`references/items/hexagon/2611.00137v2/source/Idempotent_Corners.tex:110–143`.
The [audit](2026-11-08-095246-tang-corner-audit-and-consequences.md) records
the version-routing discrepancy, full hypotheses and accepted proof scope.
Neither a large Ext group at one isolated module nor a single nonzero product
without the parameter and base-change conditions supplies this certificate.

## 1. The Auslander algebra versus the triangular matrix algebra

[AUS-014](../status/AUS-014.md) asks whether, for representation-finite A
and an additive generator M of mod A,

    repdim End_A(M) = repdim T₂(A).

Here T₂(A) is the algebra of two-by-two triangular matrices over A.
The substantive nonsemisimple comparison remains unresolved in our records.
[AUS-013](../status/AUS-013.md) asks more generally for the representation
dimensions of these Auslander algebras.

The most concrete test family is

    R_n=k[t]/(tⁿ),   M_n=⊕_{i=1}^n R_n/(t^i),
    Γ_n=End_R_n(M_n),    n≥4.

Our [triangular-generator result](2026-09-12-094436-triangular-matrices-over-prime-power-rings-have-representation-dimension-three.md)
gives repdim T₂(R_n)=3 in this range. The upper bound is proved/agent;
representation infiniteness supplies the lower bound. Therefore a proof
repdim Γ_n≥4 for any n≥4 would refute the substantive equality and answer
a concrete part of AUS-013. It would not classify all Auslander algebras.

The exact Tang-style objective is a two-parameter Γ_n-module family whose
two coordinate deformation classes have nonzero product after applying
Hom_Γ_n(Γ_n⊕DΓ_n,−), satisfying the parameter lemma's other hypotheses.
This is a proposed certificate, not a constructed family.

The [earlier attack](2026-09-12-200350-an-exactness-obstruction-in-the-auslander-triangular-comparison.md)
already found that two natural enlarged generators fail even a bound of four
at n=4, over F₂ and its algebraic closure. That calculation gives no lower
bound on repdim Γ₄. Tang's universal detection method addresses exactly
that logical gap. Testing Γ₄ is a convenient starting point, not evidence
that Γ₄ has the desired lower bound; larger n remain available.

**Assessment:** strongest concrete first test. One side is already controlled
and the required new certificate has degree only two.

## 2. Representation dimension versus global dimension

[AUS-006](../status/AUS-006.md) asks whether every Artin algebra satisfies

    repdim C ≤ gldim C + 2.

For finite global dimension g, a Tang certificate of degree g+1 would give
repdim C≥g+3 and refute the inequality. The first possible finite-dimensional
case beyond the known hereditary bound is

    gldim C=2,    repdim C≥5.

Thus the concrete task is to design a finite-global-dimension algebra with
a three-parameter certificate in End_C(C⊕DC)^op. This is an especially good
conceptual match: ordinary Ext_C in degree three vanishes when gldim C=2,
so any successful degree-three detector must use the extra relative category.
Tang shows that this distinction can matter; he does not establish that it
can cross the global-dimension threshold.

One construction direction is to encode a large coefficient algebra by
multiplications between several directed vertex layers, while separately
bounding projective resolutions of the simples. Unlike Tang's local algebra,
this can have finite global dimension. No such encoding has yet been shown
to preserve his detector, and adding layers may raise global dimension as
quickly as the available lower bound. This is the missing construction step.

The positive boundary must also be checked: Xi, *On the Representation
Dimension of Finite Dimensional Algebras* (2000), Theorem 5.1, proves the
inequality when Fac(DC) has finite type and Hom_C(X,Y)=0 for X in Fac(DC)
and indecomposable Y outside it. The local derivative is
`references/derived/text/xi-representation-dimension-2000.txt:478–527`.
Those extra assumptions are not a general solution.

**Assessment:** best major conjectural target, but substantially less ready
than the first test. Tang's Frobenius host and nonsemisimple commutative local
corner both have infinite global dimension and are not themselves candidates.

## 3. The three-versus-four triangular case

[AUS-011](../status/AUS-011.md) asks which values repdim T₂(A) can take
relative to repdim A. For a representation-infinite hereditary algebra H
over an algebraically closed field, the checked bounds are

    repdim H=3,    3≤repdim T₂(H)≤4.

Yin–Zhang, *Representation dimensions of triangular matrix algebras*,
[arXiv:1107.3865v1](https://arxiv.org/abs/1107.3865v1), Theorem 3.2,
`source/arxiv-source.tex:635–696`, supplies the latter bounds.

Try H equal to an r-arrow Kronecker path algebra, initially r≥3, and seek
a two-parameter certificate over End(T₂(H)⊕DT₂(H))^op. Its existence would
force repdim T₂(H)=4. Arrow representations make the projective, injective
and parameter-family data more explicit than in a general algebra.
No nonzero product has been constructed in this search.

**Assessment:** useful smaller test of the method. Obtaining value four
would establish a strict increase in this subclass, not refute or completely
answer the open-ended AUS-011 classification question. No claim that all
triangular algebras preserve representation dimension is being attributed
to Auslander.

## Other threads: why the fit is weaker

- **Relative projective/injective finiteness (AUS-036).** A counterexample
  requires an infinite rigid functorially finite family. Tang's displayed
  deformation families have nonzero self-extensions. A nonzero product of
  their Hom-image classes requires nonsplit original coordinate extensions:
  an additive Hom functor preserves a splitting. Thus those families cannot
  serve directly as the required rigid family. Our existing symmetric
  Loewy-length-four reduction already reaches a small ambient class without
  solving the approximation problem; high repdim alone adds no solution.
- **Finite-pd Boundedness.** The current
  [ledger](../../boundedness-counterexample/LEDGER.md) already has an oversized
  finite-pd family with Ext¹ through Ext⁴ zero, but surviving Ext⁵. Tang's
  nonvanishing method could help prove an obstruction; it does not cancel
  the positive Ext groups required to obtain a counterexample.
- **Gorenstein symmetry and Cartan determinant.** The
  [GSC map](../../gorenstein-symmetry-counterexample/LEDGER.md) requires
  exactly one finite regular injective dimension; the
  [Cartan target](../../cartan-determinant-counterexample/LEDGER.md) requires
  finite global dimension and determinant −1. Frobenius packaging supplies
  neither separation. Coefficient/host engineering is a reusable design
  principle, but no new construction satisfying those obligations emerged.
- **Brick and semibrick conjectures.** A non-simple module over a commutative
  finite-dimensional local algebra cannot be a brick: its central radical
  acts by nilpotent endomorphisms and must act by zero if the endomorphism
  ring is a division ring; the module then becomes a vector space over the
  residue field and is a brick only in dimension one over that field.
  Tang's local corner therefore hides its complexity from brick counts.
  A useful adaptation must change this feature, not merely enlarge its
  coefficient algebra. The existing brick questions are not refuted.

## Search coverage and handoff

The review used the thread index, the Auslander question/status catalogs,
the FD Atlas inventory, the paper-conjecture umbrella, relevant prior attacks,
and selected current boundaries in the homological, brick and extriangulated
threads. It is a mechanism-based shortlist, not an exhaustive rereading of
every proof in the repository.

Local catalog lookup preceded targeted public searches. The November 8
forward-citation request for the Auslander title reproduced the known identity
problem: Semantic Scholar resolved Oppermann's 2010 same-title article,
whereas OpenAlex resolved an Auslander record dated 1995. Both paginated,
but this is not a certified citation audit of the 1971 source. The merged
376 leads were screened by title for relevant representation-dimension work.
No exact settlement of the shortlisted questions was identified.

The separate Yin–Zhang request resolved both providers correctly, returning
four and three citations respectively, with four merged records. These concern
triangular categories and projectivity/injectivity; none identified a settlement
of the proposed three-versus-four test. Hexagon's direct topic search returned
only Tang's work. Provider and keyword coverage do not certify universal
current openness. Raw discovery responses remain disposable scratch; no new
source theorem, mathematical status, or publication-priority claim is asserted.

The recommended next bounded attack is the degree-two certificate for Γ_n.
The high-value alternative is a finite-global-dimension construction with a
degree-three certificate. Neither recommendation changes the owner's existing
positive AUS-036 allocation or starts a full-resolution campaign.
