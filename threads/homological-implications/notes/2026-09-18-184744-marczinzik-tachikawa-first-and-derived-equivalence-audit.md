# Audit of Marczinzik's first-Tachikawa implication and derived-equivalence theorem

Date: 2026-09-18T18:47:44+09:00
Agent: /root
Type: literature and proof audit

## Verdict and scope

The supplied September 18 draft passes this audit. Its Theorem 4.1 proves
TC1_all,R => ARC_all,R for every fixed commutative artinian ring R. The
endomorphism Ext comparison, three-fold extension, Nakayama rotation and
projectivity reflection all work as written. No mathematical correction to
the draft is required by this audit. Theorem 5.1 and Corollary 5.2 also pass,
with their explicitly narrower scope of finite-dimensional algebras over
each fixed field, and with the cited Chen--Xi results checked below.

The sourced assertions have status `proved/literature`, referring to this
identified preprint, not to a claim of journal publication or owner checking.
This is one agent's proof audit of the supplied source. It is not an
independent multi-agent audit, formal verification, or priority certification.
The conjectures themselves remain open: these are universal implications
and equivalences, not proofs of TC1 or ARC.

The account assumes familiarity with finite modules over artin algebras,
Ext, projective/injective resolutions and classical tilting modules. All
modules in the audit are **right modules**, as in the supplied paper.
Endomorphism multiplication is ab=a composed with b. Thus Hom(V,-) takes
values in right End(V)-modules by precomposition. The thread's left-module
universal statements follow by applying the construction to opposite
algebras over the same base. No same-algebra TC1(A)=>ARC(A) is inferred.

## Source identity and preservation

- Author: René Marczinzik.
- Title: *The Nakayama conjecture, Tachikawa's first conjecture and derived
  equivalences*.
- Exact version: ten-page PDF with printed date September 18, 2026; filename
  `Derived_invariance_Nakayama_conjecture_and_first_Tachikawa_implies_Auslander_Reiten-1.pdf`.
- Canonical local item:
  `references/items/papers/marczinzik-2026-nakayama-tachikawa-first-derived-equivalences/`.
  The untouched copy is `original/paper.pdf`; `item.json` records identity,
  provenance and checksum. The Downloads original was retained.
- SHA-256: `12b9f6a04457056230e86ab0fdf2aaa6d1886d762b92520515819b919fc5409a`.
- Reusable extraction:
  `references/derived/text/marczinzik-2026-nakayama-tachikawa-first-derived-equivalences.txt`
  and its `.metadata.json`, produced by `tools/prepare_reference.py`.
- No public identifier or TeX source was established for this exact draft.
  A focused public title/author search returned no exact match; that is not
  evidence that the draft is unavailable elsewhere.

Pages 3--6 and 8--9 were rendered through `tools/render_pdf_pages.py` and
visually checked, especially the bimodule sides, cyclic indices, zero corner,
quantifiers, and infinite-dominant-dimension application. Rendered files are
under `references/derived/pages/Derived_invariance_Nakayama_conjecture_and_first_Tachikawa_impli_p*.png`.
The initial Downloads-based extraction is also retained under the shorter
slug `marczinzik-2026-derived-invariance-nakayama-tachikawa-i`; the canonical
item-based derivative above is the citation target.

The introduction explicitly credits Enomoto's two-fold induction argument;
Lemma 2.1 attributes its induction lemma to that paper, and Corollary 4.3
uses Enomoto's universal equivalences. Reference [Eno26] is
[arXiv:2609.19172v1](https://arxiv.org/abs/2609.19172v1), whose versioned source
and PDF were filed for comparison. Its `source/main.tex`, lines 435--455,
470--533 and 538--557, matches those attributions. In particular its
Corollary 3.4 includes GPC over artin R-algebras, not only over fields.
Nothing in this audit changes the live manuscript.

## The endomorphism Ext comparison

Proposition 2.3 (pp. 3--4) is valid for any artin R-algebra S and
self-orthogonal V=S direct_sum W; S need not be self-injective. Write
B=End_S(V), H=Hom_S(V,-), and let e select S in V. Evaluation gives

    _B V_S = _B Be_S,
    _S eB_B = _S Hom_S(V,S)_B.

Given an injective resolution I^bullet of V, self-orthogonality makes
0->B->H(I^0)->H(I^1)->... exact. Moreover
H(DS)=DV=D(Be) is injective as a right B-module, since Be is projective
on the left. Hence H(I^bullet) really is an injective resolution of B;
no unjustified exactness of H on arbitrary short exact sequences is used.

Tensor--Hom adjunction and the idempotent identifications give, naturally,

    DB tensor_B V = (DB)e = D(eB) = D Hom_S(V,S) = nu_S V,
    Hom_B(DB,H(I^bullet)) = Hom_S(nu_S V,I^bullet).

Taking cohomology establishes Ext_B^n(DB,B)=Ext_S^n(nu_S V,V) for every
n>=0. The order of the two Ext arguments is essential and is correct.
If V is a cogenerator, every I^j lies in add(V), so H(I^j) is also
projective. Removing split summands to obtain the minimal injective
resolution therefore gives domdim B=infinity.

Lemma 2.4 (p. 4) also passes. When B is self-injective, the monomorphism
B->H(I(V)) splits. Full faithfulness on add(V), with I(V) in add(V)
by cogeneration, lifts the retraction and makes V a direct summand of its
injective envelope. Thus V is injective; if S is self-injective, it is
projective. This avoids assuming any general reflection of injectivity by H.

## The third corner and Theorem 4.1

Set D=Hom_R(-,E), with E the injective envelope of R/rad R. The algebra
Gamma=T_3(A) has diagonal A-corners 1,2,3 and copies of DA in corners
(1,2),(2,3),(3,1), all products of two DA terms being zero. This is an
associative square-zero extension of A^3; it is not ordinary matrix
multiplication with unrestricted off-diagonal products.

For rho shifting e_i to e_(i+1), the functional
ell((a_i,phi_i))=sum_i phi_i(1) satisfies

    ell(xy)=ell(y rho(x)).

The pairing x |-> (y |-> ell(yx)) is nondegenerate: independently varying
the A coordinates detects every phi_i and varying DA detects every a_i.
Duality preserves finite R-length, so it is an isomorphism. With the
standard dual bimodule action, this gives D Gamma = _1 Gamma_rho.
Consequently Gamma is self-injective and nu_Gamma Z=Z_rho.

Let F_i M=M tensor_A e_i Gamma. Its three components are

    (F_i M)e_i=M,
    (F_i M)e_(i+1)=M tensor_A DA,
    (F_i M)e_(i-1)=0.

The map t |-> rho(t) from e_(i-1)Gamma to (e_i Gamma)_rho respects both
actions, using the labelled copy of A at each corner. Thus
nu_Gamma(F_i M)=F_(i-1)M, with the **backward** index shift for right
modules. Lemma 3.3's orientation is correct.

Now suppose Ext_A^{>0}(M,A)=0. For a finite-projective resolution P of M,
D(P tensor_A DA)=Hom_A(P,A), so all positive Tor_A(M,DA) vanish.
Since e_i Gamma=A direct_sum DA as a left A-module, F_i(P) is a
projective resolution. Adjunction gives

    Ext_Gamma^n(F_i M,Z)=Ext_A^n(M,Ze_i),       n>=0.

For a full ARC input, also Ext_A^{>0}(M,M)=0. Put X=F_1 M. Then

    Ext_Gamma^{>0}(X,X)=0,
    Ext_Gamma^n(nu_Gamma X,X)
      =Ext_Gamma^n(F_3 M,X)=Ext_A^n(M,Xe_3)=0, n>=0.

The extra third corner is exactly what removes the mixed Ext obstruction.
For two corners, the previous corner coincides with the DA component,
which generally leaves Ext_A^n(M,M tensor_A DA). The two-fold mixed-Tor
obstruction in claim 128 remains a correct statement about that construction;
it is no longer an obstruction to the universal TC1=>ARC implication.

Let V=Gamma direct_sum X and B_M=End_Gamma(V). Since Gamma and D Gamma
are projective-injective, the displayed vanishings imply both
Ext_Gamma^{>0}(V,V)=0 and Ext_Gamma^{>0}(nu V,V)=0. Proposition 2.3 yields

    domdim B_M=infinity,
    Ext_B_M^{>0}(D B_M,B_M)=0.

TC1(B_M) forces B_M self-injective, and Lemma 2.4 makes X projective.
Idempotent induction reflects projectivity: a surjection A^m->M induces
a split surjection F_1(A^m)->F_1 M, and full faithfulness lifts its
section. Therefore M is projective.

All objects remain finite over R: Gamma and V are finite, and B_M is
an R-submodule of End_R(V). This proves exactly TC1_all,R=>ARC_all,R.
It neither requires nor proves TC1(A)=>ARC(A) for a fixed A. Also,
Theorem 4.1 itself does not use Enomoto's TC2=>ARC theorem as a premise;
the induction method is shared, while that theorem enters the larger
equivalence package. There is no circular use of the conjecture under proof.

## Universal consequences and the classical source boundary

Corollary 4.2's ARC=>NC proof applies ARC to a self-orthogonal
generator-cogenerator in the Morita--Tachikawa presentation; projectivity
of that module makes its base self-injective, and Morita equivalence then
makes the endomorphism algebra self-injective. Its NC=>TC1 proof uses
S direct_sum DS and Lemma 2.4. Both arguments pass.

The necessary artin-algebra form of Morita--Tachikawa and the
infinite-dominant-dimension part of Müller's formula are explicitly
recalled in Chen--Xi, *Homological theory of self-orthogonal modules*,
arXiv:2208.14712v2, `source/arxiv-source.tex`, lines 1743--1763. Its finite
numerical sentence at line 1762 omits a first-nonzero-Ext qualification;
the all-degree equivalence on line 1763, which is what is used here, is
correct. The draft's own formula 1+inf{i>=1:Ext^i(V,V) !=0} has the
correct first-nonzero convention. No finite numerical misstatement from
that dependency is imported.

Corollary 4.3 and Enomoto Corollary 3.4 therefore give, over fixed R,

    TC1_all <=> TC2_all <=> ARC_all <=> GNC_all <=> AGC_all <=> NC_all
            <=> GPC_all.

Existing implications add INC and the agent-proved MSOC equivalences
at their previously recorded scopes and evidence grades. This audit
does not upgrade those separate agent proofs to literature results.

There is also an immediate **proved/agent** consequence for the existing
Gorenstein bimodule node over every fixed field k. Cruz--Marczinzik,
arXiv:2508.18398v1, `source/Bimodules_and_dominant_dimension.tex`, lines
1111--1155, proves that A is Gorenstein-projective as a bimodule iff
domdim A=infinity and Ext_A^{>0}(DA,A)=0. Theorem 4.1 supplies exactly
both conditions on B_M. Hence GBC_all,k makes B_M self-injective and
the same reflection argument gives ARC_all,k. Conversely ARC_all,k
implies TC1_all,k and then GBC_all,k. Thus GBC_all,k also joins the class.
This is an audit corollary, not an assertion attributed to the supplied
draft. The fixed-algebra disjunction GBC(A)<=>[NC(A) or TC1(A)] is
unchanged; the universal converse uses B_M, not distribution of a
universal quantifier over a disjunction.

## Section 5: tilting and derived equivalences

The scope here is finite-dimensional algebras over a fixed, arbitrary
field K. The source does not claim the derived-equivalence statements
over an arbitrary commutative artinian base.

Chen--Xi, [arXiv:1503.02385v2](https://arxiv.org/abs/1503.02385v2),
*Dominant dimensions, derived equivalences and tilting modules*, provides
the required inputs. In `source/arxiv-source.tex`:

| Input | Checked locator and applicability |
|---|---|
| Nakayama-stable projective-injective generator | Lemma `stp`, lines 711--735; the basic generator is fixed by nu. |
| Morita characterization | Lemma `Morita`, lines 1015--1021; domdim>=2 and PI=nu-stably-projective characterize Morita algebras. |
| Tilting module on the other side | Lines 1037--1051 and 1246; the other module is tilting of the same finite pd, with the opposite double-centralizer algebra. |
| Dominant-dimension inequality | Corollary `compare-Morita`, lines 1240--1247; domdim A<=domdim End(T)+pd T for Morita A. The proof handles infinity, as does its prerequisite at lines 1153--1160. |
| First canonical tilt of a non-Morita algebra | Proposition `invariant`(1), lines 1462--1486: add(E_0)!=add(nu E_0) implies domdim End(T_i)<=i. Part (1) has no finiteness assumption on domdim A; part (3) explicitly imposes it. Its proof uses only the relevant finite prefix. |
| Chen--Xi conjecture | Section 5.2(1), lines 1816--1820: finiteness, equivalently infiniteness, of dominant dimension is invariant under derived equivalence. |

Xi--Zhang, [arXiv:2310.04012v3](https://arxiv.org/abs/2310.04012v3),
*Self-injective algebras under derived equivalences*, Corollary 5.3,
`source/arxiv-source.tex`, lines 445--450, states derived invariance of
self-injectivity over an **arbitrary** field. Its proof passes to an
algebraic closure and descends injectivity. No algebraically closed
hypothesis is silently added to the draft.

For domdim A=infinity, put I=I^0(A), C=coker(A->I), U=I direct_sum C.
The exact sequence 0->A->I->C->0 has I projective-injective and gives
pd C<=1. Dimension shifting gives Ext^1(C,C)=Ext^2(C,A)=0, while all
other positive Ext summands vanish by projectivity, injectivity or pd C<=1.
It is an add(U)-coresolution of A, so U is tilting. If C=0, A is already
self-injective; the pd-zero case is Morita equivalence.

Every projective-injective is in add(I): embed it as a summand of A^m,
then in I^m, and split by injectivity. The cited Morita criterion therefore
identifies A Morita with add(I)=add(nu I). If A is not Morita, the first
canonical tilt has endomorphism algebra of dominant dimension at most one.
The latter satisfies NC vacuously. Invariance of the implication NC under
tilting then forces A self-injective, contradicting non-Morita. Thus it
implies that every infinite-dominant-dimension algebra is Morita.

Morita--Tachikawa uniqueness is used correctly: Hom_S(V,DS) generates the
projective-injectives and its endomorphism ring is S, up to Morita
equivalence on changing additive generators. Hence the assertion just
obtained is equivalent to universal TC1, by using V=S direct_sum DS for
one direction and a general self-orthogonal generator-cogenerator for the
other. All relevant generators are finite.

For the converse tilting direction, the cited inequality preserves
infinite dominant dimension from A to End_A(U). Applying it to the
opposite-side tilting module proves the reverse, using the symmetry of
dominant dimension. Derived invariance of self-injectivity then identifies
NC(A) with NC(End_A(U)). The reversal of endomorphism composition and
left/right conventions in Chen--Xi is absorbed by the opposite algebras;
there is no unproved same-sided double-centralizer step.

Finally universal NC makes infinite dominant dimension equivalent to
self-injectivity. Xi--Zhang then gives the Chen--Xi conjecture. Conversely,
the Chen--Xi conjecture excludes the non-Morita canonical tilt above, so
it implies universal TC1 and therefore universal NC by Theorem 4.1.
This proves Corollary 5.2. Invariance of the truth of NC(A) and invariance
of finiteness of domdim(A) are distinct formulations; their **universal
strength** is what this argument identifies.

## Canonical implications

- Add the three-fold witness transfer as claim 181 and the field-scope
  derived/tilting equivalences as claim 182, both `proved/literature` for
  this exact supplied draft.
- Strengthen claim 27's universal class by TC1, and record the public
  Enomoto preprint for its classical equivalences, including artin-base GPC.
  The additional stable-Hom and finite-range refinements retain agent status.
- Add the field-scope GBC universal equivalence to claim 12 with the
  separate `proved/agent` provenance established above.
- Remove TC1 versus the universal ARC class from current open boundaries;
  distinguish the surviving two-fold mixed-Tor formula from a universal
  obstruction. Link the new implication from the exact-category comparison.
- Update the ledger, map, thread-directory summary and reciprocal Atlas
  relation view. Keep the separate Tachikawa-I proof campaign and manuscript
  ownership unchanged. No proof campaign, manuscript revision, or new
  research thread is started by this audit.
