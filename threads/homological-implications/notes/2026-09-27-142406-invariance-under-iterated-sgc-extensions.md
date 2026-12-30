# Resolution transport along SGC extensions

Date: 2026-09-27T14:24:06+09:00
Agent: /root, preserving the construction and proof of /root/homological_candidates

Status: proved/agent. No independent proof audit, lead proof recheck or
owner checking was performed. The mathematical argument below is preserved
from the constructing agent; source eligibility was checked by /root.

## Target and scope

René Marczinzik, *Dominant dimensions of algebras* (Stuttgart thesis, 2017),
DOI 10.18419/opus-9106, printed p.56 (PDF p.62), states the unnumbered
**Conjecture**:

> Let A=A0 be a nonsymmetric, gendo-symmetric algebra. Then for all i≥1:
> domdim(A0)=domdim(Ai) and Gordim(A0)=Gordim(Ai).

Definition 6.1.1, printed p.53, defines

    M_i = basic(A_i ⊕ D A_i),   A_{i+1} = End_{A_i}(M_i).

The standing convention is finite-dimensional connected nonsemisimple
algebras over a field, with finite-dimensional **right** modules. The result
below works over every field. It requires no finiteness assumption on dominant
dimension or on either selfinjective dimension. The intermediate algebras need
not be gendo-symmetric.

The thesis, printed p.10 (PDF p.16), defines Gorenstein by
`injdim(A_A)=projdim((DA)_A)<∞`, calls the common dimension `Gdim`, and
says that the Gorenstein dimension is infinite when `injdim(A_A)=∞`.
The conjecture uses the notation `Gordim`. The theorem below avoids any
possible convention issue: it preserves **each** of

    id(A_A),  id(_A A)

separately, as an element of N∪{∞}. In particular it preserves the
Gorenstein property and its dimension; it also preserves the thesis's
specified infinite value. No Gorenstein-symmetry conjecture is used.

## The theorem

Let A_0 be a finite-dimensional gendo-symmetric algebra, and form its SGC
tower as above. For every i≥0,

    domdim(A_i) = domdim(A_0),
    id((A_i)_{A_i}) = id((A_0)_{A_0}),
    id(_{A_i}A_i) = id(_{A_0}A_0).

All equalities allow infinity. This proves the displayed thesis conjecture,
and also covers the symmetric starting case omitted in its statement.

The stronger mechanism is a bijection between the nonprojective
indecomposable injectives of consecutive algebras under which the **entire
minimal projective resolution** is transported by a fully faithful functor.
Both the occurrence of each nonzero projective term and its injectivity are
preserved.

## 1. Generator-cogenerator functors

For this section A is any finite-dimensional algebra,
`M=basic(A⊕DA)`, `B=End_A(M)`, and

    F = Hom_A(M,-): mod-A → mod-B.

The right B-action is precomposition. We use

    ν_A = D Hom_A(-,A) ≅ -⊗_A DA,
    N_A = ν_A^{-1} = Hom_A(DA,-).

The analogous notation applies to B. Zero objects are permitted in all the
additive subcategories below.

### 1.1 Full faithfulness and injectivity

Because A belongs to add(M), F is fully faithful on all finite modules.
One direct way to see this is to view a B-linear map `F X→F Y` as a natural
transformation on add(M). Its component at A is an A-linear map X→Y;
naturality for all maps A→M forces its component at M to be composition
with that map. F is left exact and restricts to an equivalence

    add(M) → proj-B.

If X is injective, write X=ν_A P for a projective P. The natural finite
projective duality gives

    F X = Hom_A(M,ν_A P) ≅ D Hom_A(P,M),

which is injective over B because P belongs to add(M). Conversely, if F X
is injective, apply F to an arbitrary monomorphism U→V. Every map U→X
extends after F; full faithfulness lifts its extension to V→X. Thus

    F X is injective  ⇔  X is injective.                 (1)

In particular F sends projectives to projectives and preserves and reflects
their injectivity. Full faithfulness also preserves indecomposability,
isomorphism classes, radical morphisms between finite direct sums of
indecomposables, and right-minimal morphisms.

Define, for X∈add(M),

    J_A(X) = D Hom_A(X,M).

This covariant functor is an equivalence from add(M) to inj-B. Moreover,

    J_A(X) is projective  ⇔  X is projective.             (2)

For completeness, use the preceding injectivity statement over A^op with
the generator-cogenerator DM. The natural identifications

    D J_A(X) = Hom_A(X,M) ≅ Hom_{A^op}(DM,DX)

show that DJ_A(X) is injective over B^op exactly when DX is injective over
A^op, that is, when X is projective. Consequently J_A induces a bijection
between the nonprojective indecomposable injectives of A and those of B:
the nonprojective indecomposable summands of basic(A⊕DA) are precisely
the nonprojective indecomposable injectives of A.

### 1.2 Natural commutation with inverse Nakayama

There is a natural isomorphism of functors

    N_B F ≅ F N_A.                                      (3)

Here is a bimodule derivation, including the reason no flatness hypothesis
has been omitted. As a left B-module, M is projective: it is
`Hom_A(A,M)`, and A∈add(M). Therefore the usual evaluation isomorphism
for a finite projective left B-module gives

    DB⊗_B M ≅ D Hom_B(M,B).

The fully faithful functor `Hom_A(-,M)` on add(M) identifies

    Hom_B(M,B) ≅ Hom_A(M,A).

Both identifications respect the A- and B-actions. Thus, as B-A-bimodules,

    DB⊗_B M ≅ D Hom_A(M,A) = ν_A M ≅ M⊗_A DA.

The left B-action on ν_A M is the one induced by ν_A on endomorphisms of
M. Tensor-Hom adjunction, twice, now gives naturally in X

    Hom_B(DB,Hom_A(M,X))
      ≅ Hom_A(DB⊗_B M,X)
      ≅ Hom_A(M⊗_A DA,X)
      ≅ Hom_A(M,Hom_A(DA,X)).

These are right B-module isomorphisms, proving (3).

### 1.3 The first two projectives of a new injective

Let X be a nonprojective indecomposable summand of M and let

    P_1 --d_1→ P_0 → X → 0

be a minimal projective presentation over A. Applying Hom_A(-,M) and
then D gives an exact sequence

    D Hom_A(P_1,M) → D Hom_A(P_0,M) → J_A(X) → 0.

The natural projective duality used above identifies its first map with
`F(ν_A d_1)`. Also

    τ_A X = ker(ν_A d_1).

Since F is left exact, this yields the exact sequence

    0 → F(τ_A X) → F(ν_A P_1) → F(ν_A P_0)
      → J_A(X) → 0.                                    (4)

The middle two modules are projective over B because the ν_A P_j are
injective and belong to add(M). This is a **minimal** projective
presentation, for both terms: d_1 is radical and right minimal; the
equivalence `ν_A:proj-A→inj-A` and the fully faithful F preserve these
properties. Radicality makes the epimorphism from F(ν_A P_0) a projective
cover; right minimality makes the epimorphism from F(ν_A P_1) onto its
kernel a projective cover. Thus (4) also identifies the second syzygy
and its inclusion, not merely its abstract isomorphism class.

## 2. The fixed category at the bottom of the tower

Return to the gendo-symmetric algebra A_0, and let

    C = Dom_2(A_0) = {X : domdim(X)≥2}.

We use the following standard properties, with their relevant strength
made explicit:

1. Every projective A_0-module belongs to C.
2. C is closed under kernels of morphisms between its objects. In
   particular every second or higher syzygy belongs to C.
3. There is a **natural** isomorphism `Id_C ≅ N_0|_C`.
4. Every injective A_0-module has codominant dimension at least two.

For (1), domdim(A_0)≥2 is part of being gendo-symmetric. For (2), one
may use the Morita-Tachikawa realization
`A_0=End_R(G)` with R symmetric and G a generator. Its Hom functor
identifies mod-R with Dom_2(A_0) and preserves kernels; fullness ensures
that every morphism between objects in the image is covered. Equivalently,
use the usual description of Dom_2 by projective-injective
copresentations. Applying (2) to a map between two projectives proves
the syzygy assertion. Property (3) is precisely thesis Lemma 6.1.7,
printed p.55, whose displayed evaluation maps are natural. Finally,
A_0^op is gendo-symmetric as well, so its regular module has dominant
dimension at least two; duality gives (4).

Write

    F_i = Hom_{A_i}(M_i,-),
    H_0 = Id,   H_i = F_{i-1} ... F_0  (i≥1),
    N_i = Hom_{A_i}(DA_i,-).

Iterating (3) gives a natural isomorphism

    N_i H_i ≅ H_i N_0.

Consequently N_i is naturally the identity on the fully faithful image
H_i(C). Each H_i is fully faithful, sends projectives to projectives, and
preserves and reflects injectivity by (1).

We also have the essential exactness assertion:

    H_i preserves every short exact sequence whose three terms lie in C.
                                                               (5)

Prove it by induction on i. The assertion is tautological for H_0.
Suppose a short exact sequence in C has remained exact under H_i.
The natural isomorphism `N_i H_i≅H_i` on C says that applying N_i to
this image sequence gives an isomorphic exact sequence. Hence

    Hom_{A_i}(A_i⊕DA_i,-) ≅ Id⊕N_i

preserves it. Since M_i∈add(A_i⊕DA_i), F_i is a direct summand of a
finite direct sum of this functor. A direct summand of an exact sequence
of modules is exact. Thus F_i preserves this particular sequence,
proving (5) for H_{i+1}.

If Q is projective-injective over A_0, then H_iQ is
projective-injective over A_i and belongs to H_i(C). In addition,

    ν_i H_iQ ≅ H_iQ                                      (6)

**naturally for maps between such objects**. Indeed N_i is naturally
the identity there, and the counit `ν_i N_i I→I` is an isomorphism for
every injective I: ν_i and N_i restrict to mutually inverse
equivalences between projectives and injectives. Apply ν_i to the
natural isomorphism `I→N_i I`, and then apply this counit. The
naturality in (6) will identify a differential, rather than just the
two modules on either side of it.

## 3. Transport of the complete resolution

Fix a nonprojective indecomposable injective I_0 of A_0, and define
recursively

    I_{i+1} = J_{A_i}(I_i) = D Hom_{A_i}(I_i,M_i).

By (2), each I_i is nonprojective indecomposable injective, and this
construction exhausts those injectives at each level without repetitions.

Choose a minimal projective resolution

    ... → P_2 --d_2→ P_1 --d_1→ P_0 → I_0 → 0.

All P_j are in C. The first two terms P_0 and P_1 are
projective-injective by property (4). Every Ω^j I_0 for j≥2 belongs
to C. We prove by induction that the minimal projective resolution of
I_i has exactly the terms

    ... → H_iP_2 → H_iP_1 → H_iP_0 → I_i → 0,             (7)

with differentials H_i d_j for j≥1, under compatible isomorphisms.
Its second and higher syzygies, including their maps in the resolution,
are H_i(Ω^j I_0).

This is true at i=0. Suppose it holds at level i. By (6), ν_i acts as
the identity naturally on H_iP_1 and H_iP_0. In particular

    ν_i(H_i d_1) ≅ H_i d_1.

Therefore

    τ_i I_i = ker(ν_i(H_i d_1))
            ≅ ker(H_i d_1)
            ≅ H_i(Ω^2 I_0),

with the corresponding kernel inclusions. Apply (4) at level i, with
X=I_i. It produces a minimal projective presentation of I_{i+1} whose
terms and differential are

    H_{i+1}P_1 --H_{i+1}d_1→ H_{i+1}P_0,

and whose second syzygy is H_{i+1}(Ω^2 I_0), compatibly with its
inclusion into H_{i+1}P_1.

For each j≥2 the short exact sequence

    0 → Ω^{j+1}I_0 → P_j → Ω^j I_0 → 0

has all terms in C. By (5), applying H_{i+1} leaves it exact. These
sequences attach to the preceding presentation to give (7) at level
i+1, with exactly the indicated differentials. All the differentials
remain radical because H_{i+1} is fully faithful on the relevant
projectives. An exact projective resolution with radical differentials
over a finite-dimensional algebra is minimal. This completes the
induction, including finite resolutions by taking subsequent terms zero.

Notice the specific role of naturality: it identifies ν_i(H_i d_1)
with H_i d_1 at **every** step. Objectwise invariance of inverse
Nakayama alone would not establish this transport.

## 4. Dimensions, infinity, and the opposite algebra

Since H_i is fully faithful, H_iP_j is zero exactly when P_j is zero.
Since it preserves and reflects injectivity, H_iP_j is injective exactly
when P_j is injective. Formula (7) therefore gives, for each of the
matched nonprojective indecomposable injectives,

    pd_{A_i}(I_i) = pd_{A_0}(I_0),
    codomdim_{A_i}(I_i) = codomdim_{A_0}(I_0).             (8)

These assertions include infinity. An infinite minimal resolution stays
infinite because every one of its nonzero terms remains nonzero. An
arbitrarily long, or infinite, initial string of injective projective
terms stays exactly that long, and the first noninjective term, if one
exists, stays noninjective. Projective-injective injectives have projective
dimension zero and codominant dimension infinity, so they do not affect
the maximum and minimum in the following equalities:

    pd_{A_i}(DA_i) = pd_{A_0}(DA_0),
    codomdim_{A_i}(DA_i) = codomdim_{A_0}(DA_0).           (9)

If there are no nonprojective injectives at the bottom, (2) implies that
there are none at any level; the same equalities hold, with projective
dimension zero and codominant dimension infinity. Thus no nonselfinjectivity
assumption was hidden in passing to (9).

By finite duality, (9) says

    id(_{A_i}A_i) = id(_{A_0}A_0),
    domdim(A_i^op) = domdim(A_0^op).

Now apply the entire argument to A_0^op, which is again gendo-symmetric.
Its SGC tower is isomorphic, stage by stage (up to the harmless choice
of a basic module), to the opposite of the displayed tower. Indeed,

    End_{A_i^op}(DM_i) ≅ End_{A_i}(M_i)^op,

and DM_i is a basic representative of
`add(A_i^op⊕D(A_i^op))`. Consequently the opposite-algebra application
gives

    id((A_i)_{A_i}) = id((A_0)_{A_0}),
    domdim(A_i) = domdim(A_0).

This proves the theorem on both sides and at all finite or infinite
values. In particular A_i is Iwanaga-Gorenstein if and only if A_0 is,
and their Gorenstein dimensions agree whenever finite; the specified
infinite convention is preserved as well.

## Source eligibility: iterated SGC extensions

The target is the formally labelled, unnumbered conjecture on printed p.56
(PDF p.62) of René Marczinzik, *Dominant dimensions of algebras*, Stuttgart
thesis (2017), DOI https://doi.org/10.18419/opus-9106. It says that every
successive basic generator–cogenerator extension of a nonsymmetric
gendo-symmetric algebra preserves dominant and Gorenstein dimension.
The printed conjecture has no finite-dominant-dimension hypothesis,
although the preceding one-step Theorem 6.1.8 does.

The original is preserved at
`references/items/papers/marczinzik-2017-dominant-dimensions/original/thesis.pdf`,
SHA-256 `1490e90ae9cab45ba24bcdab01356ba45132a0ffbb6b08580ede3aa2fbf94203`.
Repository-prepared derivatives are
`references/derived/text/marczinzik-2017-dominant-dimensions.txt`
(PDF pp.59–63; conjecture lines 150–154),
`references/derived/text/marczinzik-2017-dominant-dimensions-conventions.txt`
(PDF pp.1–17), and their metadata. The original conjecture page was
visually checked by the constructing agent. Printed pp.8–10 set the
finite-dimensional right-module and dimension conventions.

The DOI forward-citation query, saved as
`data/homological-implications/sgc-extension-invariance/citations.json`,
resolved the thesis correctly in both Semantic Scholar and OpenAlex;
both returned zero citations with complete pagination. Coverage is sparse.
A focused supplementary search checked the following primary sources:

- Chan–Iyama–Marczinzik, arXiv:2210.06180v3, `arxiv-source.tex:1476–1511`
  and `1607–1617`: the iterative theorem assumes the stronger dominant
  Auslander–Gorenstein condition. The published article, Selecta
  Mathematica 32, article 43 (2026), DOI 10.1007/s00029-026-01126-0,
  retains that restriction in its accessible abstract; the paywalled
  published full text was not checked.
- Chan–Iyama–Marczinzik, arXiv:1707.03996v1: its SGC formulas use a
  comparison with replicated algebras under extra hypotheses, rather
  than the thesis's general gendo-symmetric assertion.
- Cruz–Marczinzik, arXiv:2404.02274v1: the one-step dominant-dimension
  identity and hereditary-seed SGC examples do not settle all iterates
  of an arbitrary gendo-symmetric seed.

No matching prior general theorem was located. This is source screening,
not a publication-priority guarantee. The thesis's exact conjecture,
its later restricted results, and the constructing-agent theorem are
separate evidence statements.

The constructing agent also prepared
`references/derived/text/marczinzik-2017-dominant-dimensions-prelim.txt`
(PDF pp.15–18) with its metadata to read the exact dimension convention.
No computational claim is used in the proof.

## Canonical implications

Claim 194 records the full SGC-extension invariance theorem, including
infinite dominant dimension and both infinite one-sided selfinjective
dimensions. It resolves the thesis conjecture at constructing-agent level.
The ledger, map, campaign record and settled index change with this note.
The proof makes no general Gorenstein-symmetry or Nakayama-conjecture claim.
