# Initial source matches for the structure of homological counterexamples

Date: 2026-10-08T09:38:47+09:00
Agent: /root

Scope: literature survey of finite-dimensional and Artin algebras, with
applications to the existing audited counterexamples. Exact theorem
statements were matched to primary sources. This is not an independent
whole-paper proof audit. No new counterexample or numerical calculation is
claimed. Bibliographic identities and local artifacts are in [SOURCES.md](../SOURCES.md).

## Dominant dimension approximations

Roberto Martínez-Villa, *Modules of dominant and codominant dimension*,
Comm. Algebra 20 (1992), 3515–3540: Theorem 14 and its corollary,
pp. 3536–3538, state that for an algebra of infinite dominant dimension,
contravariant finiteness of Dom_infinity forces self-injectivity. Theorem 14
also characterizes contravariant finiteness by a uniform integer N for which
every N-th cosyzygy has infinite dominant dimension. The same equivalence
with self-injectivity is Theorem 9(v)–(vi), p. 4531, of *Algebras of infinite
dominant dimension and torsion theories*, Comm. Algebra 22 (1994), 4519–4535.
The latter theorem statement was visually checked on PDF page 13.

For the audited nonselfinjective algebra Γ, let W be the basic sum of its
projective-injectives. Since W is injective, the properness condition in
the Wakamatsu coresolution category X_W is automatic. An add(W)-coresolution
exists exactly when the minimal injective resolution has projective terms
throughout: minimal injective resolutions are summands of injective
resolutions. Therefore X_W=Dom_infinity(Γ), and the theorem applies on the
same algebra. No field specialization is involved. In particular this
resolving PIC witness does not supply a functorially finite PIC witness.

## Wakamatsu approximation and complement consequences

Mantese–Reiten, *Wakamatsu tilting modules*, J. Algebra 278 (2004), 532–552,
uses finite left modules. Proposition 4.3, pp. 546–547, states for a
finite-pd Wakamatsu tilting T that the following are equivalent: T is
tilting; ^perp T intersect P^{<infinity} is contravariantly finite; the
projective dimensions in that class have a finite supremum. Proposition 4.4
adds that finite id_A A implies T is tilting. Thus claim 2 is the literal
contrapositive, with its finite-pd hypothesis retained.

Proposition 5.3, p. 549, assumes additionally that T has a tilting
completion. It constructs infinitely many pairwise nonisomorphic
complements by successive minimal add(T)-approximations. These complements
need not be indecomposable. Corollary 5.4, p. 550, says that a complement of
finite injective dimension would force T to be tilting. Hence every
complement in the non-tilting case has infinite injective dimension.
The key statements of Propositions 4.3 and 5.3 were visually checked.
The original paper calls an actual summand of a tilting module “partial
tilting”; this completion assumption is not inferred from finite pd and
self-orthogonality.

The audited projective-injective W over Γ satisfies these hypotheses:
Γ itself is a tilting completion, since W is projective. Consequently it
has infinitely many complements, all of infinite injective dimension.
This application uses no unproved completion theorem. Its transfer lineage
is already owned by homological-implications:82; the new catalog entry
here concerns the stronger approximation obstruction.

For the categorical realization, Enomoto, arXiv:1610.07589v3,
`arxiv-source.tex` lines 630–667 (Definition `xxxww`, Proposition `xxww`),
defines X_W by proper W-coresolutions and proves that it is resolving,
with ambient projectives and relative injectives add(W). Do not silently
replace X_W by ^perp W. In the audited projective-injective case,
^perp W is all of mod Γ, whereas X_W is Dom_infinity(Γ).

## Relative Gorenstein categories and large modules

Chen–Xi, arXiv:2208.14712v2, local title *Homological theory of
self-orthogonal modules* (arXiv landing-page title *Homological theory of
orthogonal modules*), `arxiv-source.tex`:

- Lines 188–215 define Nakayama stability, the two-sided perpendicular C
  in **all** modules, its quotient by Add(G), and compact/filtered objects.
- Lines 219–238, Theorem `Conjecture`, equate projectivity of a
  self-orthogonal Nakayama-stable generator with recovery of C from filtered
  colimits of finite objects and with several related approximation properties.
- Lines 1068–1100, Lemma `Gorenstein` and Proposition `Limits`, identify
  the relative Frobenius category with Gorenstein-projective modules over
  the endomorphism algebra, and equate virtual Gorensteinness with both
  finite-object filtered-colimit generation and finite representatives for
  compact objects of the stable category.

Negating these equivalences for a nonprojective G yields the asserted
large-module and compact-object obstructions. “Compact” here refers to
the relative stable category and does not mean finite-dimensional as an
ordinary module. A finite module of C is itself a filtered colimit of
finite objects, so an object outside that closure must be infinite.

Chen–Xi, arXiv:2509.04990v1, `VGADM-arxiv.tex` lines 190–228, gives
another useful formulation. Theorem `DM+EXT` needs both domdim B=infinity
and Ext_B^{>0}(DB,B)=0 to deduce self-injectivity from virtual
Gorensteinness. Theorem `Main result` needs a generator-cogenerator G
and Ext_A^{>0}(G direct_sum nu_A G,G)=0. Its corollaries include
Nakayama-stable G and strongly Morita algebras. An arbitrary Nakayama
counterexample is not here claimed to be non-virtually-Gorenstein without
these extra conditions.

Beligiannis–Krause, arXiv:math/0608710v1, source lines 250–263 and
582–599, characterizes virtual Gorensteinness by either contravariant or
covariant finiteness of Thick(proj B union inj B) in mod B. Thick here
means summand closure and two-out-of-three for short exact sequences in
the module category, not the derived thick closure. The paper also gives
left-right invariance (lines 261–263). Hence the opposite used to retain
our left-module convention in B=End_A(G)^op changes none of these conclusions.

The symmetric Tachikawa witness gives G=A direct_sum M. Symmetry implies
nu_A G is isomorphic to G, and A being self-injective makes G a
generator-cogenerator. Thus all hypotheses hold. The conclusion concerns
Γ=End_A(G)^op, not A: the symmetric algebra A is itself virtually
Gorenstein. These are applications of identified literature statements;
their proofs have not been independently re-audited here.

## Derived objects and left right asymmetry

Rickard, arXiv:1804.09801v1, `injgen.tex` lines 495–554 and 568–576:
Theorems `thm:findim` and `thm:perp` give the injective-generation
implication and the exact big-FDC criterion
DA^perp intersect D^+(Mod-A)=0. The source uses right modules; applying
it to A^op gives claim 4 with left modules. Its proof explicitly builds
the obstruction from the cone of the sum-to-product map of shifted
projective resolutions, followed by the Nakayama equivalence on projectives.
The modules and complexes need not be finite; no bounded-derived finite-module
claim follows. The implication to FDC remains owned by
homological-implications:13; claim 4 records the stronger orthogonal-object
characterization.

Cummings, arXiv:2211.04394v1, `content_files/fin_dim.tex` lines 18–47,
proves for a basic algebra over an algebraically closed field that its
constructed algebra has at least the original little and big finitistic
dimensions, whereas both opposite finitistic dimensions are zero.
`content_files/IG.tex` lines 19–37 supplies preservation in the needed
direction of injective generation, and injective generation on the opposite
side. The source uses right modules. Passing to opposites gives the
left-oriented survey statement. This changes the algebra. The source's
general-field universal reduction passes to an algebraic closure, so it
is not being presented as an arbitrary-field-preserving construction.
The audited complex asymmetric example is already owned by
openai-homological-counterexample-audit:3.

## Symmetric stratification and ARC transport

Chen–Fang–Xi, arXiv:2211.08037v2, `arxiv-source.tex` lines 221–238,
Theorem `Tachikawa's second conjecture`, equates universal symmetric
Tachikawa II over a fixed field with absence of nontrivial strong
idempotent ideals in all indecomposable symmetric algebras over that field.
Strong idempotent ideals generated by idempotents are identified with
stratifying ideals in lines 281–294. The multiplication-isomorphism and Tor
criterion is given in Lemma `strong idempotent`, lines 298–319.
Thus symmetric Tachikawa failure over k entails existence of a symmetric
indecomposable B over k with a nonzero proper stratifying ideal BeB, and
an unbounded derived recollement. This need not be the original algebra A.
The theorem is source-matched; its explicit mirror-reflective construction
has not been independently audited or computed in this survey. The earlier
audit's narrower verification manifest is unchanged.

Chen–Hu–Qin–Wang, arXiv:2011.02729v1, `arxiv-source.tex` lines
269–275 and 521–550, establishes invariance of ARC under the specified
adjoint-tuple singular equivalences and recovers derived invariance.
Consequently a derived-equivalent algebra to an ARC counterexample also
fails ARC. An arbitrary equivalence of singularity categories is not enough
in the checked theorem: the adjoint tuple and preservation of bounded
projective complexes are load-bearing. The statement transfers existence
of a module witness; it does not say the unshifted derived image of a chosen
module is a module.

## Canonical implications

The new thread owns the survey, source inventory, and four structural
prerequisites in its claim catalog. The direct counterexamples and existing
transfer theorems keep their current owners. Add navigation from the thread
index, implication map ledger, and OpenAI audit ledger. No owner campaign
status or manuscript is changed, and no new field specialization is asserted.
