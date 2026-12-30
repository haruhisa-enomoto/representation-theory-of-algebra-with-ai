# Canonical coresolution completion and a finite-module countertest

Date: 2026-09-09T21:39:38+09:00
Agent: /root/fresh_arc_route; lead audit and synthesis by /root; independent audit by /root/fresh_nakayama_route
Status: proved/agent; full WTC unresolved
Conventions: finite-dimensional algebras over k and finite left modules; cohomological suspension H^i(V[j])=H^(i+j)(V).

## 1. The actual inverse system

Let _A T be Wakamatsu tilting, with pd_A T=n<infinity, and put S=End_A(T)^op. Use its Hom_A(-,T)-exact coresolution

    0 -> A -> T_0 -> T_1 -> T_2 -> ...,
    T_i in add(T).

Choose the minimal version, equivalently the one dual to a minimal projective resolution of T_S. Let C_l be its finite brutal truncation, with T_i in degrees 0<=i<=l. The maps are projections

    ... -> C_(l+1) -> C_l -> ... -> C_0.

These are chain maps. The maps in the opposite direction obtained by placing identities in degrees <=l are generally not chain maps: the last outgoing differential is missing in the shorter complex. Hence the naive direct-limit argument using those inclusions is unavailable.

The inverse system is degreewise eventually constant, with surjective transition maps. Its homotopy inverse limit is the whole bounded-below coresolution complex, and hence

    holim_l C_l ~= A.                                (1)

There is no hidden nonzero derived-limit term in (1). For each fixed cohomological degree the tower is eventually stationary on the complex terms, and the usual degreewise inverse limit calculates the homotopy inverse limit. The initial map A->holim C_l is the augmentation.

Put F=T tensor_S^L - and G=RHom_A(T,-). Because T is perfect and self-orthogonal, GF=Id and F identifies D(S) with Loc(T), as in the existing derived-evaluation note. Every C_l is in thick(T), and

    P_l=G(C_l)=Hom_A(T,C_l)

is its finite complex of projective left S-modules. Termwise evaluation identifies F(P_l) with C_l. Since G is a right adjoint, it preserves homotopy inverse limits, giving

    U=G(A)=holim_l P_l.                              (2)

The resulting natural comparison

    F(holim_l P_l) -> holim_l F(P_l)

is precisely the derived evaluation counit

    T tensor_S^L RHom_A(T,A) -> A.                   (3)

For example applying G identifies the comparison with the identity of U; the adjunction Hom(FU,A)=Hom(U,GA) then identifies it with the counit. Thus commutation with this one particular canonical tower is already equivalent to the WTC conclusion for this T. It is not a weaker closure property supplied by canonicity.

## 2. The completed dual complex and its K-flatness

Applying Hom_A(-,T) to the coresolution gives a bounded-above projective resolution R of T_S, with

    R^(-i)=Hom_A(T_i,T).

The ordinary inverse limit of the P_l is

    P_infinity=Hom_(Sop)(R,S),

in degrees >=0. On add(T), the finite projective dual identifies its degree i term with Hom_A(T,T_i). Equation (2), or the source-checked Wakamatsu duality in the earlier regular-biduality note, shows

    P_infinity ~= RHom_A(T,A),
    H^q(P_infinity)=0 outside 0<=q<=n.               (4)

Nevertheless a bounded-below complex of projective modules is not automatically K-flat. Its minimality gives a sharp test here:

    P_infinity is K-flat
      iff pd(T_S)<infinity,
    and in that case pd(T_S)<=n.                    (5)

To prove the nontrivial direction, tensor on the left with the right semisimple module S/J, J=rad S. The differentials of (S/J) tensor_S P_infinity are zero because R and its dual are minimal. If P_infinity were K-flat, this ordinary tensor complex would compute (S/J) tensor_S^L U. By (4) and right t-exactness of derived tensor, the latter has no cohomology above n. Thus

    (S/J) tensor_S P_infinity^i=0 for i>n.

Nakayama's lemma forces P_infinity^i=0 for i>n, and hence the minimal projective resolution R terminates by degree n. Conversely a finite projective resolution R has bounded projective dual, which is K-flat.

The tempting ordinary tensor calculation is valid as an ordinary calculation:

    T tensor_S P_infinity = the coresolution of A.

Replacing its left side by derived tensor is exactly what requires justification. The Hom_A(-,T)-exactness supplies the projective resolution R and balanced duality; it does not provide the K-flatness in (5). This is different from a missing derived-limit term: the inverse limits in (1)–(2) themselves are already computed correctly.

## 3. An explicit derived-product discriminator

For any finite A–S bimodule T, the following are equivalent:

* T tensor_S^L - preserves countable products in unbounded derived categories;
* the right S-module T has finite projective dimension.

Finite right projective dimension is sufficient by a finite resolution by finitely generated projectives; one may check the comparison after forgetting the A-action, a conservative functor.

For necessity, put V=S/J as a left S-module and take V[-j], j>=0. These are concentrated in distinct degrees, so their product equals their coproduct in D(S). The derived tensor functor always preserves coproducts. The degree-zero cohomology of the product comparison is therefore

    direct_sum_(j>=0) Tor_j^S(T,V)
       -> product_(j>=0) Tor_j^S(T,V),               (6)

with the usual finite-support inclusion. If pd(T_S) is infinite, every term of its minimal projective resolution is nonzero, so Tor_j^S(T,S/J) is nonzero for every j. Then (6) is not onto.

Notice that ordinary tensor by the finite module T does preserve products of modules, since T is finitely presented. The obstruction in (6) is the absence of a uniform derived Tor bound on an unbounded family of shifts. Thus finite-dimensionality does not repair this derived-product step.

For a Wakamatsu T with finite left projective dimension, replacing (3) by product preservation would impose opposite finite projective dimension and therefore the classical tilting conclusion, by the already source-matched two-sided criterion. No claim of full resolution follows from (5) or (6).

## 4. A canonical coresolution of a finite module outside Loc(T)

The importance of the initial regular object can be tested concretely without a new host search. Reuse HI96's symmetric algebra B of dimension 30 and its actual inflated module X of dimension three, over any field containing q of infinite multiplicative order. One may take k=C, q=2. The recorded calculation gives

    End_B(X)=stable End_B(X)=k,
    Ext_B^1(X,X)=k,
    Ext_B^i(X,X)=0 for i>=2.                         (7)

No TC2 counterexample is asserted. Choose a minimal injective envelope X->I and put N=coker(X->I)=Omega_B^(-1)X. Symmetry makes I projective. Dimension shifting gives

    Ext_B^i(X,N)=0 for all i>0,
    Ext_B^1(N,X)=k,
    Ext_B^2(N,X)=k,
    Ext_B^i(N,X)=0 for i>=3.                         (8)

For the first reverse group use Ext_B^1(N,X)=stable Hom_B(X,X); maps from X into projectives extend across X->I because projectives are injective, so the relevant quotient is exactly stable Hom. The later equalities follow by ordinary dimension shifting.

Set

    G=B direct_sum X,
    Gamma=End_B(G)^op,
    e=the idempotent corresponding to B,
    T=Gamma e=Hom_B(G,B),
    M=Hom_B(G,N).

Then e Gamma e=B and eM=N, with the indicated left-module conventions. The functor H=Hom_B(G,-) is fully faithful because G contains B: restriction to the B summand identifies a natural transformation with a B-map, and maps B->G detect its value on every element of G.

The Gamma-module T is projective, injective and faithful. Projectivity is explicit. Symmetry identifies Hom_B(G,B) with DG=D(e Gamma), proving injectivity. Faithfulness follows because B is an injective cogenerator: any nonzero endomorphism of G is detected by postcomposition with a map G->B. In particular T is compact and self-orthogonal in every positive degree. It is also ordinarily faithfully balanced: End_Gamma(T)^op=B and End_(Bop)(T)=Gamma.

Take the minimal B-injective coresolution

    0 -> N -> I_0 -> I_1 -> ...,

whose terms belong to add(B). Equation (8), followed by dimension shifting along this coresolution, makes Hom_B(G,-) exact on every displayed short sequence. Hence

    0 -> M -> H(I_0) -> H(I_1) -> ...               (9)

is an infinite add(T)-coresolution. It is Hom_Gamma(-,T)-exact because T is injective. These maps are the minimal left add(T)-approximations: full faithfulness reduces this to the injective-envelope maps over B, and all maps to B extend along those envelopes. Thus neither minimality nor the required Hom-exactness is being omitted.

Nevertheless

    M does not belong to Loc_Gamma(T).              (10)

Indeed F=Gamma e tensor_B^L - has fully faithful image Loc(T), with right adjoint e(-). If M lay in this image, its counit F(eM)->M would be an isomorphism. But as a right B-module T=DG, and finite duality gives

    D Tor_i^B(T,N)=Ext_B^i(N,G).

By (8), Tor_1 and Tor_2 are both one-dimensional and nonzero. Thus F(N) has negative cohomology, whereas M is a module. The counit is not an isomorphism, proving (10).

This fixture can be given small exact dimensions. In the HI96 host, X has simple socle at vertex 2 and its injective envelope B e_2 has dimension 11. Thus dim N=8. Symmetry gives dim Hom_B(X,I)=dim Hom_B(I,X)=1. The first space is spanned by the injective-envelope map, and a composite X->I->X is zero since a nonzero one would split the nonprojective brick X from a projective. Applying Hom_B(X,-) to 0->X->I->N->0 gives dim Hom_B(X,N)=1. Consequently

    dim Gamma=30+3+3+1=37,
    dim T=33,
    dim M=8+1=9.

The two negative Tor groups are the simple Gamma-module at the extra X vertex: their e-part vanishes and their X part is one-dimensional.

The missing condition is explicit: (9) starts at M, not at the regular Gamma-module. No finite projective dimension of M is asserted. Also T on the right B side is not self-orthogonal, since D T=G and Ext_B^1(G,G) contains Ext_B^1(X,X)=k. That additional Wakamatsu consequence therefore fails as well; the example is not being labeled a Wakamatsu tilting module. It shows precisely why a closure argument based only on the given coresolution, its canonicity, compact self-orthogonality of T, and Hom(-,T)-exactness is insufficient.

## 5. The regular projective-injective case is already classical

If a faithful projective-injective T instead admits such a coresolution beginning at Gamma itself, then the minimal injective resolution of Gamma stays in add(T), and Gamma has infinite dominant dimension. Conversely an infinite-dominant-dimension algebra has a faithful projective-injective module containing all the terms of its minimal injective resolution; injectivity makes Hom(-,T)-exactness automatic. Hence this regular-initial-object subcase contains precisely the classical Nakayama obstruction. Taking pd_Gamma T=0 does not bypass it.

For the forward assertion, the first monomorphism Gamma->T_0 forces its injective envelope to be a summand of T_0. Removing split injective complements and iterating yields the minimal injective resolution with all terms projective. For the converse, take the finite sum of the indecomposable projective-injective modules; the regular module embeds in a sum of them, so that sum is faithful and its additive closure contains every term.

The explicit example in Section 4 therefore keeps the completion phenomenon but deliberately stops short of the missing regular-initial-object premise. It supplies no WTC or Nakayama counterexample.

## 6. Sources, outcome and remaining step

HI83, HI87, HI88 and the note `threads/homological-implications/notes/2026-09-09-175548-derived-evaluation-and-regular-biduality.md` were read first. The existing source match to Nicolas–Saorin, arXiv:1403.4726v1, gives the opposite-side finite-pd criterion; the present calculation does not use an unrecorded stronger theorem. The symmetric B,X input is exactly HI96 and its explicit orbit calculation, not new literature or a new conjecture allocation. A local catalog check for stable-homology language found no needed additional source, and no source was fetched.

The completed new work is the canonical tower calculation, the minimal-dual K-flatness test, the explicit direct-sum/product defect, and the faithful projective-injective finite-module countertest. A closing proof must use the regular initial object to eliminate this canonical completion defect, rather than assuming that a localizing subcategory is inverse-limit closed. None of the retained Wakamatsu assumptions was shown to do that here. Full WTC remains open. No algebra-engine computation or data files were produced.

## Canonical implications

HI103 records the product and K-flatness criteria and the finite-module
countertest. The [earlier derived-evaluation proof](2026-09-09-175548-derived-evaluation-and-regular-biduality.md)
contains the exact Nicolás–Saorín source match used above. The
[symmetric host and its all-degree Ext proof](2026-09-09-200507-finite-serre-hom-support-and-a-nonadmissible-orbit-category.md)
are HI96. The lead and /root/fresh_nakayama_route independently checked
this completion argument and its countertest. No regular-module
counterexample or full Wakamatsu resolution is obtained.
