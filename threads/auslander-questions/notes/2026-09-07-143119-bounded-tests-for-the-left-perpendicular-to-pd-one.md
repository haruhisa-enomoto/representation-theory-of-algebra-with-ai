# Bounded tests for the left perpendicular to projective dimension one

Date: 2026-09-07T14:31:19+09:00
Agent: codex

Status: proved/agent. The finite polynomial criterion gives an algorithmic answer to AUS-031 over effectively presented algebraically closed fields; finite fields and finite Artin rings admit a terminating enumeration. A bounded module-theoretic criterion holds over every Artin algebra. No filtration classification or publication novelty is asserted.

## Source and exact target

Maurice Auslander and Idun Reiten, *Applications of contravariantly finite subcategories*, Advances in Mathematics 86 (1991), 111–152, DOI [10.1016/0001-8708(91)90037-8](https://doi.org/10.1016/0001-8708(91)90037-8), printed p. 132, ask for a description of the finite modules X satisfying

    Ext¹_A(X,Y)=0 for every finite Y with pd_A Y≤1.

The question follows Corollary 4.3 and precedes Proposition 4.4. The former proves that this left perpendicular is contravariantly finite; the latter describes the opposite perpendicular by filtrations with quotients of injectives. The initial dossier's locator “after Proposition 4.4” was inaccurate. PDF p. 22 was visually checked against `references/derived/pages/paper_p22.png`; source text is `references/derived/text/auslander-reiten-applications-contravariantly-finite-1991.txt`, lines 2010–2050. Only Ext¹ vanishing is required here, overriding the catalog's default convention for all-positive-degree perpendiculars.

Write C for the displayed category. All modules below are finitely generated left modules.

## The bounded criterion

Let A be a nonzero algebra finite over a commutative Artin ring R. Put

    a=length_R A,   d=length_R Ext²_A(X,A).

**Theorem.** A module X belongs to C if and only if:

1. Ext¹_A(X,A)=0; and
2. for every injective A-linear map u:A^d→A^(ad), the induced map Ext²_A(X,u) is injective.

For d=0 the second condition is empty. If the first condition holds but X is outside C, a witness Y can be chosen in an exact sequence

    0 → A^d → A^(ad) → Y → 0,

with Ext¹_A(X,Y)≠0. Consequently pd_A Y≤1 and length_R Y=a(a−1)d. If the first condition fails, Y=A is already a witness. Thus failure of membership always has a witness of length at most

    max{a, a(a−1)d}.

The number d and the test map sizes are computed from A and X. They do not depend on an unknown approximation or a classification of the modules of projective dimension one.

### Compression lemma

Let F:proj A→mod R be an additive R-linear functor, and let d=length_R F(A). If F fails to preserve some monomorphism between finite projective A-modules, then it fails on a monomorphism A^d→A^(ad).

**Proof.** Suppose f:P→Q is injective and 0≠z∈ker F(f).

First choose finite projectives P' and Q' with

    P⊕P'≅A^m,   Q⊕P'⊕Q'≅A^n.

The map (f,id,0):P⊕P'→Q⊕P'⊕Q' is injective, and its F-map still has a nonzero kernel. It therefore suffices to start with an injective map v:A^m→A^n and a nonzero vector z in F(A)^m killed by F(v).

The coordinates of z generate an R-submodule of F(A). A subset of at most d coordinates generates that submodule: successively retaining a coordinate outside the span of those already retained gives a strictly increasing chain of submodules, of length at most d. Reorder those r≤d coordinates first and subtract R-linear combinations of them from all remaining coordinates. These operations are invertible scalar matrices and hence induce A-module automorphisms of A^m. After changing source coordinates, z lies in F(A^r) for a direct summand A^r⊂A^m. Restrict v to A^r. The restriction is still injective and its F-map still kills a nonzero vector. Here r≥1.

Write this restricted map as n component maps v_j:A^r→A. They lie in the R-module Hom_A(A^r,A), whose length is ra. Choose at most s≤ra of these component maps generating their R-span. Invertible scalar operations on the target eliminate all other components. The map therefore takes values in a direct summand A^s of its target. The resulting monomorphism w:A^r→A^s still has a noninjective F-map, because F preserves the split inclusion of A^s in the former target.

Now take w⊕id on A^r⊕A^(d−r). Its target is A^(s+d−r), and

    s+d−r ≤ ra+d−r ≤ ad.

Include this target as a direct summand of A^(ad). This gives the required monomorphism A^d→A^(ad), retaining the nonzero kernel vector under F. The proof only uses finite R-length and central scalar operations; R need not be a field. ∎

### Proof of the theorem

The necessity of Ext¹_A(X,A)=0 is immediate because A has projective dimension zero. Assume that condition, so Ext¹_A(X,P)=0 for every finite projective P.

For any Y of projective dimension at most one choose an exact sequence

    0 → P₁ —f→ P₀ → Y → 0

with P₀,P₁ finite projective. The long exact sequence gives a natural isomorphism

    Ext¹_A(X,Y) ≅ ker[Ext²_A(X,P₁) —Ext²(X,f)→ Ext²_A(X,P₀)].

Thus X∈C precisely when the additive R-linear functor F=Ext²_A(X,−)|proj A preserves all monomorphisms. The compression lemma reduces this to the single pair of free modules in the theorem. For a failed test u, the same isomorphism applied to coker u proves that its cokernel is a witness. Additivity of R-length gives its stated length. ∎

## A finite polynomial criterion over algebraically closed fields

Now let R=k be algebraically closed. No splitness, representation-type, global-dimension or finitistic-dimension hypothesis is imposed on A. Compute Ext¹_A(X,A), and reject membership if it is nonzero. Compute the finite right A-module E=Ext²_A(X,A), including the maps induced by the endomorphisms of the left regular module. This requires only a finite initial part of a projective resolution of X.

If d=dim_k E is zero, accept membership. Otherwise choose a k-basis u₁,...,u_N of Hom_A(A^d,A^(ad)), where N=a²d², and form the universal map

    u(t)=Σ_j t_j u_j.

Let U(t) be its underlying k-linear matrix, and let V(t) be the matrix of Ext²_A(X,u(t)). Their entries are linear polynomials. The numbers of columns are ad and d² respectively. In k[t₁,...,t_N], let

    J_U = the ideal of all (ad)×(ad) minors of U(t),
    J_V = the ideal of all d²×d² minors of V(t).

The theorem becomes the explicit criterion

    X∈C  ⇔  Ext¹_A(X,A)=0 and J_U⊆√J_V.

Indeed, a failed test is exactly a point where all maximal minors of V vanish and at least one maximal minor of U is nonzero. The Nullstellensatz says that no such point exists exactly when J_U⊆√J_V. This is a finite ideal-membership calculation: for each generating minor Δ of J_U, test whether

    1 ∈ J_V + (1−sΔ)

in the polynomial ring with one additional variable s. Gröbner-basis calculations terminate. On a negative instance, a point of the corresponding proper ideal gives an explicit u and hence a witness coker u. Statements about executable algorithms presume effective exact coefficient arithmetic and polynomial ideal operations; arbitrary inaccessible complex coefficients are not a computational input model.

Over a finite field, enumerate the finite set Hom_A(A^d,A^(ad)) and test injectivity of each map and its induced Ext²-map. The same enumeration works for an Artin ring A given by a finite operation table. Over a general infinite non-algebraically-closed field the bounded-map criterion remains valid, but no unconditional algorithm for rational-point existence is asserted. Testing geometric points there would change the question.

For a fixed finite-dimensional algebra, the witness bound is linear in dim_k X. The free bar resolution has degree-two term A⊗_k A⊗_k A⊗_k X, so

    d ≤ a³ dim_k X.

Thus max{a, a⁴(a−1)dim_k X} is a cruder bound depending only on the two vector-space dimensions. This estimate bounds witnesses of failure; it does not bound the dimensions of all indecomposables in C or in the category of modules of projective dimension at most one.

## Why the second condition is needed

Consider the five-dimensional algebra over any field with arrows a:1→2 and b:2→1 and composition-order relation ba=0. The nonzero length-two path is ab. Let P_i=Ae_i and S_i be its top. The projective composition series, from top to socle, are

    P₁: S₁,S₂;       P₂: S₂,S₁,S₂.

There are exact sequences

    0 → P₁ → P₂ → S₂ → 0,
    0 → P₁ → P₂ → P₁ → S₁ → 0.

For X=S₁, applying Hom_A(−,P₁) to the second sequence gives cochain dimensions 1,1,1, with first differential an isomorphism and second zero. Applying Hom_A(−,P₂) gives dimensions 1,2,1: the first differential has image spanned by the radical endomorphism of P₂, which is exactly the kernel of the surjective second differential. Hence

    Ext¹_A(S₁,A)=0,
    Ext²_A(S₁,P₁)≅k,   Ext²_A(S₁,P₂)=0.

The monomorphism P₁→P₂ is therefore a failed test, and its cokernel S₂ has pd S₂=1 and Ext¹_A(S₁,S₂)≅k. In particular, merely checking Ext¹_A(X,A)=0 would give a false positive, even for an algebra of global dimension two. This example is an elementary proof check; no numerical computation is used as evidence.

## Literature check and remaining scope

The local catalog and owning records were checked before discovery; no existing resolution of AUS-031 was found. The same-day forward-citation report `data/auslander-questions/citations/applications-of-contravariantly-finite-subcategories.json` correctly identifies the 1991 paper and DOI. OpenAlex completed seven pages and returned 689 records, merged to 669; Semantic Scholar failed with HTTP 429. Relevant titles were screened, not all citing papers read.

Bangming Deng, *On contravariant finiteness of subcategories of modules of projective dimension ≤i*, Proceedings of the American Mathematical Society 124 (1996), 1673–1677, DOI [10.1090/S0002-9939-96-03438-7](https://doi.org/10.1090/S0002-9939-96-03438-7), was read in full. Proposition 1.3 and Corollary 1.4 give sufficient conditions and a filtration description of the bounded-projective-dimension category itself. They do not give the criterion above for its left Ext¹-perpendicular. Prepared text: `references/derived/text/deng-contravariant-pd-bounded-1996.txt`.

Tokuji Araya, Kei-ichiro Iima and Ryo Takahashi, *On the left perpendicular category of the modules of finite projective dimension*, [arXiv:1008.3680v2](https://arxiv.org/abs/1008.3680v2), published in Communications in Algebra 40 (2012), 2693–2699. The versioned TeX was fetched; lines 207–283 define and state the main results for commutative noetherian local rings, all finite projective dimensions, and semidualizing modules. Those results do not settle the arbitrary Artin-algebra pd≤1 question. Only the introductory definitions and main theorem were checked here.

Focused searches for the left perpendicular, bounded witnesses, and algorithmic Ext tests did not locate this exact criterion. This limited audit does not certify publication priority. The compression argument and its polynomial consequence are agent proofs. They supply an algorithmic description at the stated field scopes; a filtration or quiver classification is not claimed. No conclusion about contravariant finiteness of P¹(A), or about the finitistic-dimension conjecture, follows from this membership test.

## Canonical implications

- Add Auslander Claim 9, owning the bounded criterion and its effective consequences.
- Mark AUS-031 answered in algorithmic form over algebraically closed fields and finite fields, with the all-Artin bounded criterion explicit.
- This is allocation 31 and resolution 25 at its algorithmic scope: thirteen positive and twelve negative results. It does not count the separate Murthy literature correction.
