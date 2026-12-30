# Li's regular Ext cutoff conjecture: a seven-dimensional counterexample

Date: 2026-09-11T02:02:08+09:00
Agent: /root/fresh_pool_selection
Status: refuted by a proved/agent counterexample; complete independent audits by /root, /root/last_layer_audit, and /root/dell_generator_cogenerator. Source-current and bounded forward-citation checks complete; publication novelty is not certified.

## 1. Exact source and target

Weiqing Li, *Virtually Gorenstein Artin algebras are weakly Gorenstein*, arXiv:2608.10049v2, last revised 13 August 2026.

The existing canonical source is

    references/items/arxiv/2608.10049v2/source/2026-5.tex.

Source lines 129–133 impose right-module conventions and define id_Λ(M) for a right Λ-module. Lines 375–386, Notation 1, define E_i to be the terms of a minimal injective resolution of Λ_Λ (besides using a separate E_j for representatives of indecomposable injectives). Lines 668–673 explicitly label the following statement **Conjecture 3.16**:

For an Artin algebra Λ, the following quantities are identical:

    (1) id_Λ(Λ);
    (2) inf {n∈N | Ext_Λ^(n+l)(D(Λ^op),Λ)=0 for every l≥1};
    (3) sup {pd_Λ(E_i) | i∈N}.

There is no virtually-Gorenstein assumption in this conjecture. The preceding theorem, lines 623–629, has that explicit additional assumption. There is no proper add(Λ⊕DΛ)-resolution premise. The cutoff in (2) concerns eventual vanishing, not vanishing in every positive degree.

We construct an algebra over k=C for which these three quantities are

    (∞, 2, ∞).                                      (A)

The construction actually works over any field with an element q of infinite multiplicative order. The choices k=C, q=2 and t=1 below give a single explicit example.

## 2. Quantum exterior algebra and the two-dimensional module

Let

    S=k<x,y>/(x²,y²,xy+qyx),  z=yx,

where q∈k* has infinite order. The basis of S is 1,x,y,z, with xy=−qz and zJ=Jz=0. The coefficient-of-z functional gives a nondegenerate associative bilinear form: 1 pairs with z and x pairs with y with nonzero coefficients. Thus S is Frobenius, hence selfinjective on both sides.

Fix t∈k*. Let C(t) be the LEFT S-module with basis e,f and action

    xe=t f,  ye=f,  xf=yf=0.

The projective cover S→C(t), 1↦e, has kernel with basis x−ty,z. On this basis x and y act with coefficients qt and 1. Therefore

    Ω_S C(t)=C(qt),
    Ω_S^n C(t)=C(q^n t) for every n≥0.                (B)

In particular C(t) is nonprojective and has infinite projective dimension. Alternatively, every finite projective over the four-dimensional local algebra S is free, whereas dim C(t)=2.

Here is the full self-Ext calculation. An S-map C(u)→C(v) has the form

    e↦a e+b f,  f↦a f,  a(v−u)=0.

There is an injective S-map

    j_u:C(u)→S,  e↦x−q^(-1)u y,  f↦z.

Every map from C(u) through a projective factors through j_u: a map C(u)→S^m extends over j_u because S^m is injective. A map S→C(v) with 1↦a e+b f restricts along j_u to the socle map with coefficient a(v−q^(-1)u). Since q≠1 and the parameters are nonzero, it follows that

    dim_k stableHom_S(C(u),C(v))
      =1 if v=u or v=q^(-1)u, and 0 otherwise.        (C)

Combining (B), (C), and selfinjectivity gives

    Ext_S¹(C(t),C(t))≅k,
    Ext_S^n(C(t),C(t))=0 for every n≥2.               (D)

All degrees in (D) are controlled by the infinite-order condition on q; this is not a finite computation.

## 3. The triangular algebra and its projectives and injectives

Set C=C(t) and form the seven-dimensional algebra

    B = [ S  C ]
        [ 0  k ].

Here C is the displayed left S-module and has its ordinary right k-action. A LEFT B-module is a triple (X,V,f:C⊗_k V→X). Write iX=(X,0). The projective and injective decompositions of the regular module and its dual are

    _B B = P_0 ⊕ P_*,
    _B DB = I_0 ⊕ I_*,

where

    P_0=(S,0),             P_*=(C,k,id),
    I_0=(DS,DC,ev),        I_*=(0,k).

The evaluation map C⊗DC→DS sends c⊗φ to the functional s↦φ(sc). These descriptions follow directly from B e_i and D(e_i B). Put j=I_*=(0,k); it is both a simple module and an injective module.

There are exact sequences of LEFT B-modules

    0→iC→P_*→j→0,                                    (E)
    0→i(DS)→I_0→j²→0.                                (F)

In (F), the map iDS→I_0 is inclusion of the old component, and the quotient has old component zero and new component DC, of dimension two. Since S is selfinjective, DS is S-projective and hence iDS is B-projective.

The exact functor i sends S-projectives to B-projectives. The elementary identification Hom_B(iX,(Y,V,f))=Hom_S(X,Y) therefore extends, by applying i to a projective S-resolution, to

    Ext_B^n(iX,(Y,V,f))≅Ext_S^n(X,Y) for all n≥0.     (G)

## 4. All-degree regular Ext calculation

Apply Hom_B(−,B) to (E). For n≥2, projectivity of P_* and (G) give

    Ext_B^n(j,B)
      ≅ Ext_B^(n−1)(iC,B)
      ≅ Ext_S^(n−1)(C,S⊕C)
      ≅ Ext_S^(n−1)(C,C).                             (H)

The last equality uses selfinjectivity of S and n−1>0. Thus

    Ext_B²(j,B)≅k,
    Ext_B^n(j,B)=0 for all n≥3.                       (I)

Because iDS is projective, the long exact sequence from (F) gives, for n≥2,

    Ext_B^n(I_0,B)≅Ext_B^n(j²,B).                     (J)

Both adjacent Ext groups involving iDS vanish here; the restriction n≥2 is intentional. Consequently

    Ext_B^n(DB,B)≅Ext_S^(n−1)(C,C)^⊕3  for n≥2,

and therefore

    Ext_B²(DB,B)≅k³,
    Ext_B^n(DB,B)=0 for every n≥3.                    (K)

This establishes cutoff exactly 2, independently of the value in degree one. It is compatible with Tachikawa's first conjecture, whose premise requires vanishing in ALL positive degrees.

## 5. Both regular selfinjective dimensions are infinite

First, (E) is the beginning of the minimal projective resolution of j. Continuing the projective resolution of C via i gives nonzero syzygies

    Ω_B^(n+1)j = iC(q^n t),  n≥0.

Thus pd_left-B(j)=∞. Since j is a direct summand of _B DB,

    pd_left-B(DB)=∞,
    id_right-B(B)=∞.                                 (L)

For the other side, consider the exact restriction functor from right B-modules to right S-modules,

    N↦N e_0.

It preserves projectives: e_0B e_0=S, while e_*B e_0=0. The right B-module D(P_*) is a direct summand of the right module DB, and its restriction is

    D(P_*) e_0 ≅ D(e_0P_*) ≅ DC.

If pd_right-B(DB) were finite, restriction of a finite projective resolution would give pd_right-S(DC)<∞. Over a selfinjective Artin algebra every finite module of finite projective dimension is projective, so DC would be projective. Duality would make C injective and hence projective over S, a contradiction. Therefore

    pd_right-B(DB)=∞,
    id_left-B(B)=∞.                                  (M)

The elementary selfinjective fact used here can be seen by splitting the final monomorphism in a finite projective resolution, since its projective source is injective, and shortening until the module is projective.

## 6. Matching the source and its third invariant

Take

    Λ=B^op.

Right Λ-modules are exactly left B-modules. Under this identification, Λ_Λ is _B B and D(Λ^op) is _B DB. Thus (M), (K) give source quantities (1)=∞ and (2)=2.

Let 0→_B B→E^0→E^1→E^2→⋯ be the minimal injective resolution. For a simple module U, minimality makes every differential in Hom_B(U,E^•) zero: the kernel of the differential out of E^n is essential and hence contains its socle. Therefore

    Hom_B(j,E^2)≅Ext_B²(j,B)≅k.

The injective envelope of j is j itself, so j is a direct summand of E^2. Its projective dimension is infinite by (L), giving

    sup_i pd_B(E^i)=∞.                               (N)

This proves all three values in (A). The source's convention for whether N contains zero has no effect: degree two occurs in every case.

## 7. Scope and relation to the existing host

This is the SAME seven-dimensional B already used in HI claim 145 and in

    threads/homological-implications/notes/
    2026-09-11-005703-ordinary-relative-resolutions-do-not-suffice.md.

That note proves the quantum exterior formulas and studies proper versus ordinary relative resolutions. The present result uses a DIFFERENT exact conjecture, identified in a source already belonging to the union/HI literature branch. No proper-relative-resolution premise appears in Li's conjecture. The source's virtually-Gorenstein theorem has no bearing on the counterexample, since its scope is explicitly narrower.

One can also see that B is not left weakly Gorenstein: iC(qt) is semi-Gorenstein-projective by (D), but its finite ordinary add(B⊕DB)-coresolution forces it to be projective if it were Gorenstein-projective, contradicting its nonprojectivity. This side observation is not needed anywhere in the counterexample proof.

## 8. Bounded source-current, internal and forward checks

The source was already catalogued locally; discovery began with the local reference lookup, and the canonical source identity is also present as LI26 in `threads/fd-atlas-problem-resolution/SOURCES.md:78`.

Checks on 11 September 2026:

- The unversioned primary page https://arxiv.org/abs/2608.10049 still points to v2, revised 13 August 2026. Its comment is “Some typos are fixed.” No later version or journal correction is shown.
- Exact local source statement, assumptions and notation were read at lines 129–133, 375–386, 623–629 and 664–673.
- Global thread claim/ledger/source and HI-scratch searches for the arXiv identifier, Conjecture 3.16, and regular-Ext-cutoff descriptions found no pre-existing settled or allocated instance of this exact target. The prior seven-dimensional host is acknowledged above.
- The repository helper command

      uv run python tools/reference_citations.py arxiv:2608.10049v2 --json

  completed for BOTH Semantic Scholar and OpenAlex. Both reported zero citing records. The complete JSON is retained as `data/homological-implications/li-regular-ext-forward-citations.json`. OpenAlex has an extraneous ResearchGate-style DOI attached to its record; primary arXiv identity, title, author, version and source text control the match, not that DOI.
- Current web searches for the exact title with “correction”, the arXiv identifier with “conjecture counterexample”, and “Weiqing Li” with “3.16” found no primary correction or refutation. AlphaXiv's generated summary alters the third invariant and is not used as mathematical evidence.

These checks support present target eligibility. They do not certify that no unpublished result or unindexed publication exists. The all-degree proof is symbolic. The bounded Rust QPA verification is recorded below.

Provenance: the triangular host and prior all-degree C(t) formulas are shared existing work recorded in claim 145. The exact Li target selection, the regular Ext cutoff transport (E)–(K), its mismatch with injective dimension, and the E² witness for the third invariant were derived here by /root/fresh_pool_selection. Root and two further agents independently audited the complete proof and the exact source scope; all returned PASS.


## 9. Independent verification and further consequences

The [independent audits](2026-09-11-020208-regular-ext-counterexample-independent-audits.md) check every positive Ext degree,
both regular module sides, and the exact unrestricted source statement.
A direct alternative proof of infinite left injective dimension uses
X_m=C(q^(1-m)t): for every m>=1,

    Ext_B^m(iX_m,B) contains Ext_S^m(X_m,C(t))=k.

Thus concrete two-dimensional test modules detect the infinite regular
injective dimension in every positive degree even though the single test
module DB sees no Ext above degree two.

The [general construction and nine-dimensional family](2026-09-11-020208-fixed-dimensional-algebras-with-arbitrary-regular-ext-cutoffs.md)
give the exact triple (infinity,m+2,infinity) for every m>=0 over C.
The connecting modules vary with m; no fixed-algebra unboundedness is claimed.

Rust QPA via Python, package qpa-rust 0.1.0, checks the concrete q=2,t=1
presentation over Q. Right modules over Lambda=B^op have traversal-order
relations x*x, y*y, y*x+2*x*y, c*x-c*y, where c goes from the new vertex
to the old vertex. The computed regular Ext dimensions in degrees 1--6
are (6,3,0,0,0,0), with the degree-two injective contributions (2,1).
The field-C and infinite-degree conclusions come from the symbolic proof.
See [the computation record](../../../results/homological-implications/eventual-regular-ext-counterexample.md)
for the exact command, saved certificate, and successful verification.

## Canonical implications

Li's Conjecture 3.16 is refuted at its full stated Artin-algebra scope by a
finite-dimensional complex algebra. Record the result as HI148 and exclude
the exact conjecture from future open-target allocation. This resolves the
renewed freely pivoting goal after FAC. The broadened pool has two campaign
resolutions, FAC and this numerical conjecture; the earlier classical count
remains one, Periodicity. Tachikawa I, Gorenstein symmetry, and the other
classical conjectures retain their prior status.
