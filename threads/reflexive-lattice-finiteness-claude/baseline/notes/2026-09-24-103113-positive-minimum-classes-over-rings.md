# Positive minimum theorems beyond DVR orders

Date: 2026-09-24T10:31:13+09:00
Agent: /root
Status: proved/agent, with the classical inputs identified below

## Scope and conclusions

The owner asks for positive hypotheses ensuring the reflexive minimum
theorem for Noetherian algebras and general rings, beyond dimension zero
and generically semisimple DVR algebras. Here a least representative means
least under compatible additive embeddings in the common reflexive
completion. This implies uniqueness of the minimal Morita class when the
least representative is the projective category of a ring. It is stronger
than merely having some minimal representative.

Reflexivity uses the regular algebra, with right-module convention.
For general rings use ref_fp: the module and its regular-module dual
are finitely presented, and evaluation is invertible. For two-sided
coherent rings the dual finiteness condition is automatic; for two-sided
Noetherian rings this is the usual finite reflexive category.

The main deductions are:

- The minimum theorem holds over any henselian Noetherian local base
  of dimension one when every generic algebra has dominant dimension
  at least two, equivalently an abelian reflexive category. This includes
  semisimple and self-injective generic algebras. The base may be singular
  or nonreduced; no flatness or Cohen–Macaulay hypothesis is needed.
- Over a two-sided coherent ring, if every finitely presented torsionless
  right module is reflexive, proj A itself is the least representative
  of ref_fp A. A sufficient homological condition is vanishing of
  Ext²_{Aᵒᵖ}(N,A) for every finitely presented left module N. In particular,
  left self-injective dimension at most one suffices.
- This gives a least representative for all two-sided Noetherian rings
  of self-injective dimension at most one on both sides. Semisimplicity
  of any generic algebra is unnecessary for this second mechanism.
- Every semiperfect ring has a minimal compatible representative for
  ref_fp, by a finite corner reduction argument. This does not imply
  that the minimal representative is unique or least.

These are symbolic deductions, not computations or a literature
classification. No novelty claim is made.

## One-dimensional henselian bases

**Theorem.** Let (R,m) be henselian Noetherian local of dimension one,
and let A be a nonzero module-finite R-algebra with central R-action.
Suppose ref A_p is abelian for every nonmaximal prime p of R. Equivalently,
each nonzero A_p has dominant dimension at least two; zero localizations
are allowed. For basic A let C be the primitive labels detected
by Hom or Ext¹ from right or left A-simples into the respective regular
module. Then

    (−)e_T:ref A ≃ ref(e_TAe_T)  ⇔  C⊆T.                 (1)

Consequently D=e_CA e_C is the least compatible representative among
R-linear module-finite algebra representatives in this reflexive class,
and determines its unique minimal Morita class. Every representative
is End_D(D⊕X), with X∈ref D and repetitions allowed after choosing D
basic. The corresponding dimension-zero theorem holds without a generic
semisimplicity assumption.

### Parameter proof of the corner test

Choose t∈m with radical(t)=m. Then R/(t) is Artinian and R[1/t]
is the Artinian ring supported at the finitely many minimal primes of R.
The hypothesis says exactly that ref A_t is abelian, for A_t=A[1/t].
For nonzero A_t this is equivalent to dominant dimension at least two,
by Hanihara's theorem identified below. The element t is allowed to be
a zero divisor on R and on A.

Fix e. As in the
[finite central-base proof](2026-09-23-225720-module-finite-dvr-algebras-and-minima.md#the-centralizer-criterion-in-the-finite-central-base-setting),
the two canonical centralizer maps are isomorphisms exactly when

    Hom_A(Y,A)=Ext¹_A(Y,A)=0 for every finite Y with Ye=0,

and the analogous left vanishings hold. These two maps being isomorphisms
is equivalent to the natural reflexive corner equivalence. All Hom and
Ext groups used below are finite R-modules.

Assume the omitted right simples have the two vanishings. Induction on
composition length gives the same vanishings for every finite R-length
module killed by e. For any finite Y with Ye=0, set

    T={y∈Y : tⁿy=0 for some n},       L=Y/T.

The submodule T is annihilated by a power of t and has finite R-length.
Multiplication by t is injective on L, and L/tL has finite R-length.
From

    0 → L --t→ L → L/tL → 0

and the two vanishings for L/tL, multiplication by t is surjective on
Hom_A(L,A) and injective on Ext¹_A(L,A). Nakayama gives Hom_A(L,A)=0,
and hence Hom_{A_t}(L_t,A_t)=0. If A_t is nonzero, its minimal injective
resolution begins with projective injectives I⁰,I¹. They are finitely
generated because A_t is an Artin algebra. Consequently

    Hom_{A_t}(L_t,I⁰)=Hom_{A_t}(L_t,I¹)=0,

so Ext¹_{A_t}(L_t,A_t)=0. This is also immediate if A_t=0.
Localization of Ext therefore gives

    Ext¹_A(L,A)[1/t] = Ext¹_{A_t}(L_t,A_t)=0.

Thus Ext¹_A(L,A) is both t-power torsion and t-torsionfree, so is zero.
The sequence 0→T→Y→L→0 now gives
the desired two vanishings for Y. The opposite argument proves (1).

In the special case that A_t is semisimple, one can also check generic
fullness directly. If a nonzero A_t-simple V were killed by e, choose
a finite A-stable R-submodule L⊂V spanning V
after inverting t. The preceding parameter argument gives Hom_A(L,A)=0,
whereas localization gives Hom_{A_t}(V,A_t)≠0, a contradiction. Thus
the closed simple tests force e_t to be full in that special case. For
the general hypothesis that ref A_t is abelian, e_t need only induce a reflexive
equivalence; Morita equivalence of the generic corner is not asserted.

If R has dimension zero, every finite A-module has finite length, so
the same centralizer test follows directly by induction on length.

### Henselianity and the least representative

Finite algebras over a henselian Noetherian local ring are semiperfect.
Here is a reduction to the standard commutative henselian property.
For a finite algebra B, mB⊂J(B) and B/J(B) is finite-dimensional over
R/m. For an idempotent in B/J(B), lift it to b∈B and consider the
commutative finite R-algebra R[b]. It is a finite product of local rings.
Its image in B/J(B) is generated by an idempotent, and the idempotent
lifts by selecting the corresponding local factors of R[b]. Hence
idempotents lift modulo J(B), as required. This also applies to the
finite endomorphism rings of all finite modules in use.

Every finite reflexive enlargement stays module-finite over R. If
M∈ref A and A∈add M, localization gives

    End_A(M)[1/t] ≅ End_{A_t}(M_t),

where M_t∈ref A_t and A_t∈add M_t. The finite central-base enlargement
theorem yields a reflexive equivalence with A_t, so the generic reflexive
category remains abelian. For any other representative, use a common
finite enlargement. Its two natural corner equivalences localize, since
their two centralizer isomorphisms localize. Thus that representative's
generic reflexive category is abelian as well. All realizing rings and
all common finite enlargements therefore stay inside the theorem's class.
Passing subsets in each such enlargement form the Boolean interval (1).
The least passing corner lies inside the two given representative corners.
Comparing terminal corners inside a common enlargement therefore makes
the least representative independent of the starting ring, just as in
the earlier DVR proof. Krull–Schmidt then gives the displayed normal form.

If multiplication by t is injective on A, the familiar regular-element
formula further gives, for each simple S,

    Hom_A(S,A)=0,       Ext¹_A(S,A)≅Hom_{A/tA}(S,A/tA),

and likewise on the left. Thus C is the union of the right and left
socle labels of A/tA. This includes the old R-free DVR formulation,
and R-free algebras over one-dimensional Cohen–Macaulay bases.

For example, the theorem applies to generically semisimple finite
algebras over k[[u,v]]/(uv), including torsion in the algebra. The base
need not be a domain or regular.

Even over a DVR, the generic dominant-dimension hypothesis improves the
previous semisimplicity result: self-injective generic algebras are allowed.
For a finite-dimensional algebra B of dominant dimension at least two,
k[[t]]⊗_k B is another example, whether or not B is self-injective.
The hereditary nonsemisimple generic counterexamples in claim 89 do not
satisfy this generic hypothesis, so they remain consistent with the theorem.

## Submodule closure forces a least representative

**Theorem.** Let A be two-sided coherent and suppose every finitely
presented torsionless right A-module is reflexive. Then proj A is the
least compatible representative in the entire categorical ref_fp
equivalence class. In particular, if B is any ring and

    F:ref_fp B ≃ ref_fp A,       M=F(B),

then A∈add M and B≅End_A(M).

**Proof.** Put E=ref_fp A. The hypothesis says E is the subcategory of
finitely presented torsionless modules. It is closed under finitely
presented submodules. In particular, images of maps between its objects
belong to E, since mod_fp A is abelian for right coherent A.

Every categorical cokernel q:X→Y in E is an ordinary module surjection.
Indeed factor q as X→I→Y through its ordinary image I∈E. The first
map annihilates the morphism whose cokernel is q, so the cokernel property
gives a map Y→I. Composing with I→Y gives the identity after precomposing
with the categorical epimorphism q, and hence gives the identity on Y.
The inclusion I→Y is therefore an isomorphism.

Now a finite B-presentation of F⁻¹(A) gives, inside ref_fp B, a
categorical cokernel diagram B^b→B^a→F⁻¹(A). Transport it to E:

    M^b → M^a → A.

The last map is an ordinary surjection, so splits because A is projective.
Thus A∈add M, and all A-projectives lie in the image of proj B. Full
faithfulness identifies B with End_A(M). The same proof for a categorical
representative uses its finite representable presentation of the object
corresponding to A, and gives proj A inside that representative. ∎

This argument uses the existence of a given presentation, not existence
of arbitrary finite reflexive enlargements over a general ring. Therefore
it does not presume that all endomorphism rings End_A(A⊕X) are coherent
or that they all give equivalences. In the finite central Noetherian-base
setting, the previously proved enlargement theorem does give that converse.

### A homological sufficient condition

For a finitely presented M, the Auslander–Bridger evaluation sequence is

    0 → Ext¹_{Aᵒᵖ}(Tr M,A) → M → M**
      → Ext²_{Aᵒᵖ}(Tr M,A) → 0.                         (2)

It is obtained by dualizing a presentation by finite projectives twice;
the calculation is valid over coherent rings as well as Noetherian ones.
If M is torsionless the first Ext group is zero. Hence the condition

    Ext²_{Aᵒᵖ}(N,A)=0 for every finitely presented left A-module N

makes every such M reflexive, and the theorem applies. In particular
inj.dim(_A A)≤1 suffices. A customary symmetric subclass consists of
the two-sided Noetherian rings with both self-injective dimensions at
most one. This is a bound on self-injective dimension, not the different
Auslander condition sometimes called "1-Gorenstein".

Examples include one-dimensional commutative Gorenstein local rings,
even when the generic algebra is not semisimple, and quasi-Frobenius
rings. For a concrete example, k[[t]][ε]/(ε²) is a one-dimensional
Gorenstein hypersurface with generic algebra k((t))[ε]/(ε²).
It itself is the least representative, although that generic algebra
is nonsemisimple. No restriction on the dimension of a separately chosen
central base enters the submodule-closure theorem.

If also ref_fp A=proj A, the realizing M is a projective generator;
every B is therefore Morita equivalent to A. In particular this applies
to two-sided semihereditary rings, since every finitely generated
submodule of a finite projective is projective. This includes two-sided
Noetherian hereditary rings and commutative Prüfer domains.

## Two other sufficient mechanisms

For any local ring A with ref_fp A=proj A, every reflexively equivalent
ring B is Morita equivalent to A: its regular object corresponds to a
finite projective A-module M, which is free, so B≅End_A(M) is a matrix
ring. For a finite product of such local rings the same argument applies
componentwise; no component can be absent from M, since then Hom_A(M,X)
would vanish for a nonzero projective X, contradicting the equivalence.
In particular, a two-sided Noetherian local ring of right global dimension
at most two satisfies this criterion: reflexive modules are second
syzygies and hence projective.

For an Azumaya algebra over a complete regular local base of arbitrary
dimension, claim 92 gives Morita rigidity among R-free representatives.
The restriction to R-free representatives is essential in dimension at
least three. It is a different hypothesis from either theorem above.

## Minimal existence for semiperfect rings

Let A be any semiperfect ring. The category proj A has finitely many
indecomposable isomorphism classes. Among its full additive summand-closed
subcategories C whose natural restriction preserves ref_fp, choose an
inclusion-minimal one; the full projective category is a candidate, and
there are only finitely many subsets of its indecomposable classes.
It is generated by a finite projective P and hence equivalent to
proj End_A(P). No proper compatible representative can lie inside it,
because such a subcategory would be another passing subset. Thus it is
minimal in the common completion. Neither Noetherianity nor a central
base is needed for this existence argument.

Uniqueness and leastness do not follow: the earlier local Noetherian
examples already show failure. For rings without semiperfectness, the
finite-subset argument cannot simply be applied to proj A.

## Literature checks and attribution

- The commutative henselian input used above is Stacks Project,
  [tag 03QH](https://stacks.math.columbia.edu/tag/03QH), equivalence (3).
  The noncommutative semiperfect consequence was derived explicitly above.
- The Auslander–Bridger sequence (2) is stated in Norihiro Hanihara,
  *Reflexive modules and Auslander-type conditions*,
  [arXiv:2412.19625v2](https://arxiv.org/abs/2412.19625v2), local source
  `references/items/arxiv/2412.19625v2/source/reflexive.tex`, lines 342–357.
  Version 2, revised 19 September 2026, was fetched and checked. Its
  Noetherian statement is the literature input; the coherent extension
  follows by the same finite-projective calculation. The minimum theorems
  in this note are not attributed to that paper's Morita theorem.
- The same source, lines 671–679, states for a two-sided Noetherian ring
  B that ref B is abelian if and only if dom.dim B≥2. Lines 719–720
  specify the left-right symmetry. This is the checked literature input
  making the generic condition invariant under reflexive equivalence.

## Canonical implications

Strengthen claim 88 from complete DVRs to henselian Noetherian local
bases of dimension one with abelian generic reflexive categories.
The dimension-zero argument remains the finite-length mechanism underlying
the earlier minimum theorem. Retain claim 88's finite central-base scope and its
regular-parameter socle refinement. Add the independent submodule-closure
minimum theorem as claim 93. Broaden claim 7's sufficient local-ring
criterion and claim 90's minimal-existence conclusion to the general
ring scopes proved here, without changing their other assertions.
