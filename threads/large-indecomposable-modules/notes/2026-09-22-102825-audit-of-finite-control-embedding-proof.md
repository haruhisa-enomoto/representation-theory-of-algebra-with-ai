# Mathematical audit and consolidation of the short embedding proof

Date: 2026-09-22T10:28:25+09:00
Agent: GPT-6
Status: proved/agent; audited and consolidated by the developing agent, without independent audit or owner checking.

This audit assumes familiarity with finite-dimensional module categories.
It concerns arbitrary left modules over finite-dimensional algebras and
the complete large Kronecker embedding theorem over algebraically closed
fields. It is a new checking pass by the developing agent, not an
independent-agent audit or an owner check. The owner authorized audit and
consolidation only, with manuscript revision deferred.

## Conclusion

No mathematical error invalidating the theorem, the finite-control
criterion, or the fixed-finite-summand lemma was found. The proof retains
exactness, arbitrary direct sums and filtered colimits, all infinite
dimensions, preservation of arbitrary indecomposables, reflection for
decomposable objects, agreement with the chosen finite Bongartz functor,
and the uniformly nilpotent Hom-ideal refinement.

The consolidation makes one further dependency reduction. The selected
proof now uses the elementary band argument and the same matrix lemma
as the covering case. It therefore needs neither of the two new
one-relator group theorems. Moreover, because it extends the already-defined
finite Bongartz functor, it needs no separate arbitrary-dimensional
verification of the winding relations or all-powers condition. Those
relations hold on every finite image and hence on its filtered colimit.

The resulting [consolidated proof](2026-09-22-102825-consolidated-large-embedding-from-finite-control.md) is a complete mathematical proof from
explicit finite literature inputs. The older one-relator proof remains
valid as an alternative at proved/agent status. This consolidation does
not refute that route or claim a new embedding theorem.

## Audited records

The following three notes were checked at commit `2a497bc82`, with their
contents preserved throughout this task:

- [The short proof using one-relator covers](2026-09-20-210312-large-embedding-by-finite-control-and-one-relator-covers.md).
- [Finite control and fixed-summand cancellation](2026-09-20-210312-finite-kronecker-control-and-cancellation.md).
- [Elementary alternative and shortcut limitations](2026-09-20-210312-embedding-simplification-results-and-alternatives.md).

The mathematical assertions were compared with the actual main embedding
theorem and Hom-ideal refinement in the current manuscript, and with the
source passages listed below. Earlier proofs were consulted to reconstruct
the matrix and matching arguments rather than treating their recorded
statuses as correctness evidence.

## Finite-to-large transfer

The restricted exact source category is essential. For Kronecker modules
T=(V,W;a,b), let D mean zero joint kernel and C mean, additionally,
a(V)+b(V)=W. Both are closed under filtered colimits, and D is submodule
closed. Objects of C have cofinal finite C submodules: finite target
vectors can be accommodated by adding finitely many preimages to the
finite source space. C itself need not be submodule closed.

Finite K-modules are finitely presented in the ambient module category.
This gives the filtered-colimit completion and both lim-colim Hom
formulas. The retractions are natural because they split F_fin and
respect composition; no exactness or surjectivity assertion about inverse
limits is needed. For a global kernel map, a finite representative is
in the finite kernel because its recovered source map becomes zero after
the actual inclusion V→Y. This inclusion is monic in the Kronecker
category. Successive finite factorizations then give the same uniform
nilpotence exponent, independent of cardinality.

Exactness follows from finite middle submodules, their kernel intersections
and quotient images, all in D. Faithfulness follows by detecting zero
maps at a later finite stage using finite presentation. The dimension
comparison uses a free presentation inside D for the upper bound and
Hom_K(S_-,T) for the lower bound. The regular module and its submodules
belong to D, so this presentation is admissible. These arguments work over
every field under the stated abstract hypotheses.

The warning about non-monic target transitions is necessary and correct.
For B₀=k[s,t]/(s,t)², the inclusion
(ke₁,k;1,0)⊂(k²,k;projection₁,projection₂) lies in C but its image is
B₀/(s)→B₀/(s,t), killing t. Its source cokernel is S_+, outside D.
The existing proof did not assume these target maps were monic; the
consolidation keeps their roles explicit.

## Fixed finite summands and all isomorphism classes

The general fixed-summand assertion, not just its indecomposable special
case, checks correctly. For finite P and an intermediate module X having
no indecomposable summand in common with P, every P→X→P lies in
rad End(P). After a finite indecomposable decomposition of P, a nonzero
entry modulo the categorical radical would be an isomorphism between
isomorphic indecomposable summands and would split one off X. This
contradicts the hypothesis.

Maps between arbitrary sums of P are column finite, because P is finitely
generated. Factoring through Add(P) reduces to factoring through a sum
of P by including and retracting its direct summand. A product of ℓ+1
such maps contains ℓ middle radical matrices and therefore vanishes when
(rad End(P))^ℓ=0. The sharpness example
A=k[t]/(t^(ℓ+1)), P=A/(t^ℓ), X=A has factor-through ideal tA, whose
ℓ-th power is nonzero and (ℓ+1)-st power is zero.

For P=F_fin(S_-), a split copy of P in a target colimit factors through
a finite stage because P is finitely presented. Composing with its
retraction makes it a split copy at that stage even if the stage map is
not injective. Finite Krull–Schmidt and finite isomorphism reflection
exclude it. The two inverse-block equations then make the C-to-C block
invertible; the Schur complement cancels it. Positive finite dimension
of P recovers every finite or infinite simple multiplicity. Zero C parts
also satisfy the argument. No infinite decomposition theorem or locality
of the large endomorphism rings is being assumed.

## Finite transport and the band

The common matrix lemma was checked with an arbitrary diagonal algebra.
Diagonal extraction preserves the endomorphism equations. Every nonempty
product of the sparse off-diagonal components keeps a zero column, so
injective coordinate evaluation forces its whole diagonal to vanish.
A nonzero product of m factors would have a repeated index in one fibre
and hence a nonzero diagonal in a consecutive subproduct. This proves
the fibre bound m, without a dimension bound on individual blocks.

For the covering, retaining one translation degree preserves the
morphism equations. Torsion-freeness and freeness on objects prohibit a
nonidentity translation from preserving the finite support. The required
zero column follows. For the band, local injectivity makes both coordinate
projections of each matching component injective. A full off-diagonal
component would extend to a rotation or reflection. Arrow direction
excludes a fixed-point-free reflection; primitivity excludes a nonidentity
rotation, including the missing-edge label recovered by multiset equality.
The two-vertex source–sink cycle has isolated off-diagonal pairs and is
handled separately. Zero arrow maps impose no extra hypothesis: one-term
zero equations remain within their individual matching components.

The Hom-ideal conclusion requires the calculation on finite direct sums,
not just on individual indecomposables. The finite full functor with
disjoint simple supports makes every nonzero C_fin image have the same
support S and injective evaluations; this remains true after any finite
direct sum. Taking object corners then proves compatible Hom retractions
and a bound independent of both the dimensions and the number of objects.

The earlier permutation-cover counterexample also checks: for the triangle
with band abc⁻¹, the stated permutation completions have voltage (1 2),
so its lift repeats the band twice. Pushdown of (k,k;1,1) has arrow maps
I₂,I₂ and a swap matrix. In characteristic different from two its two
eigenlines split it. This only excludes that unchanged finite-cover
construction as a full embedding, not every possible finite-cover route.

## Literature scope

Bongartz's versioned source `arxiv:1611.02017v5` was rechecked at Theorems
1, 3, 6 and 7 and Lemma 4: finite exact functors, the specific socle
formula, disjoint finite simple images, the free covering and convex
subcategory, the primitive cycle, and the selected finite winding.
The finite duality preserves disjoint supports and reverses the two Ext
arguments; no infinite module is dualized. The algebraically closed
arbitrary-characteristic scope is retained. Exact locators are in the
consolidated proof's source table.

The structural source checks in frozen v2 were also compared with
`arxiv:0904.4609v2`, Theorem 2 and its field convention, and
`arxiv:1301.4088v2`, the covering definitions and results labelled
`Galois`, `ssc`, `crit`, and `line`. Their classification-level content
remains literature input. The shorter selected proof cites the specified
finite construction instead of repeating these reductions.

For the optional one-relator route, the exact cyclically reduced form
of Weinbaum's theorem is present in Linton's `arxiv:2407.09272v1`, source
line 226. Version v2's isolated theorem statement omits that qualification;
the proof note already retains it. Putman's *One-relator groups*,
Corollary 4.2, p. 7, gives the required torsion-free consequence, as in
the archived derivative and prior image check. Proper prefixes of the
primitive word remain distinct, and the monomial voltage construction
does give the stated cover. Its source can be disconnected because the
argument only needs the orbit and lifting properties. No defect in this
alternative was found, but its two additional group-theory inputs are
unnecessary for the selected consolidation.

## Remaining simplification and canonical consequences

The earlier 3,000-word proof was not a lower bound on proof length or
dependency cost. Consolidation removes duplicated transport and optional
source machinery while keeping the two substantive improvements: finite
Hom control and elementary fixed-summand cancellation. The general
fixed-summand lemma and its sharpness remain in their reusable note; only
the indecomposable case needed for the theorem is repeated in the proof.

The remaining main opportunities are an elementary shorter band lemma,
a genuinely more general automatic extension theorem, or a reduction of
the finite structural input. None has been established here. The existing
counterexamples do not exclude those possibilities. No additional
concrete deletion survives this checking pass without either omitting a
needed argument or merely replacing it by a new external theorem.

The consolidated proof becomes the current proof note. Claims 1 and 13–14
retain their exact statements and proved/agent status; independent audit
and owner checking remain separate. No new catalog claim is needed.
The older notes retain their filenames and mathematical content. The
manuscript remains unchanged, and its revision remains deferred under the
owner's instruction. No QPA computation or new data output is part of
this audit.
