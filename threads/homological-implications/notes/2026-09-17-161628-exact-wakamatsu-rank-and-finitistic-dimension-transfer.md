# Wakamatsu, rank and finitistic dimension under exact-category enlargement

Date: 2026-09-17T16:16:28+09:00
Agent: /root
Status: proved/agent; constructing-agent checks, no independent audit or certified novelty
Scope: essentially small, idempotent-complete, Hom-finite exact R-categories, for each fixed commutative artinian R

## Formulations and the comparison problem

The owner asks what happens to homological conjectures when module
categories are enlarged to exact categories, including implications
unrelated to the TC2 equivalence class. Throughout, E has a projective
generator P. An injective cogenerator I is also assumed in structural
PIC and in all restrictions on the distinguished dimensions pd_E I
or id_E P below.
Dimensions and Ext are intrinsic. Write f(E) for the supremum of finite
projective dimensions and g(E)=f(E^op) for the supremum of finite
injective dimensions. Both are little finitistic dimensions.

A Wakamatsu object U is self-orthogonal and has a proper coresolution
of P by add(U): it decomposes into conflations with successive
cokernels in ^perp_E U. A tilting object has finite intrinsic pd,
is self-orthogonal, and has a finite such coresolution of P.
Write |X| for the number of distinct indecomposable summand types.

There are two useful PIC formulations:

- Wakamatsu-object PIC: |U|=|P| for every Wakamatsu object U of E.
- Structural PIC: |I|=|P| for the projective and injective generators.

These are different statements at a fixed E. For E=mod-A, structural
PIC is automatic, while object PIC is the usual conjecture. Their
universal equivalence uses further exact categories, not a same-E
identification. The previous comparison note used structural PIC.

The Morita embedding F=Hom_E(P,-), Gamma=End_E(P), identifies E with
a resolving subcategory of mod-Gamma and satisfies

    Ext_Gamma^i(FX,FY)=Ext_E^i(X,Y),
    pd_Gamma FX=pd_E X,  |FX|=|X|,  |Gamma|=|P|.          (1)

Consequently ordinary universal FDC, BC and SNC imply their exact
counterparts; module categories give the reverses. In particular

    f(E) <= findim(mod-Gamma).                            (2)

This ordinary-FDC/exact-FDC comparison is a mathematical result of
the enlargement, not merely an arrow involving TC2. The classical
Morita embedding is literature; an exhaustive priority check for
these conjecture formulations has not been performed.

## Exact WTC and the two versions of PIC

Ordinary WTC implies exact WTC, without an injective cogenerator
assumption. Indeed FU is an ordinary Wakamatsu module; (1) preserves
the finite-pd hypothesis. Ordinary WTC supplies a finite add(FU)-core
of Gamma. All its cokernels lie in F(E): starting at the last term,
use closure under kernels of epimorphisms. Reflection of conflations
therefore gives a finite U-core of P in E. Conversely, module
categories recover ordinary WTC. The same argument preserves any
bound pd U<=d on the inputs.

Similarly ordinary PIC implies exact Wakamatsu-object PIC by (1),
and module categories give the reverse. If I exists, it is always
a Wakamatsu object, so object PIC implies structural PIC at fixed E.

For the universal converse, for any relative Wakamatsu U consider
X_U(E), the objects admitting proper add(U)-coresolutions inside E.
It is resolving, has projectives add(P), and has injectives add(U).
Structural PIC in this category gives |U|=|P|. Thus universally

    ordinary WTC <=> exact WTC,
    ordinary PIC <=> exact object PIC <=> exact structural PIC. (3)

The equality (3) does not replace WTC's finite-pd assumption by
self-orthogonality alone, and does not prove WTC=>unrestricted PIC.

## Fixed-category FDC implies WTC

Suppose f(E)=m<infinity, and let U be Wakamatsu with finite pd.
Write its proper coresolution as

    0 -> K_j -> U_j -> K_(j+1) -> 0,
    K_0=P, U_j in add(U), K_j in ^perp_E U.

Every K_j has finite pd, inductively by the long Ext sequences.
Hence pd_E K_j<=m. Properness and dimension shifting give

    Ext_E^1(K_(m+1),K_m)
      = Ext_E^(m+1)(K_(m+1),P)=0.

The sequence at m splits, K_m lies in add(U), and the truncated
coresolution makes U tilting. Thus

    f(E)<infinity => WTC(E)                              (4)

within the same exact category. No assertion about findim(Gamma)
is required. The splitting is the ordinary FDC-to-WTC argument in
intrinsic Ext; the known mechanisms retain their attribution.

## A sharp comparison when the injectives have finite pd

For nonzero X with finite pd_E X=t, top Ext detection gives
Ext_E^t(X,P)!=0. To see this, apply (1) and a finite minimal projective
resolution over the Artin algebra Gamma. Vanishing of its top Ext
against Gamma would split the last differential. Dually, finite
id_E X=t gives Ext_E^t(I,X)!=0. Therefore

    id_E P=r<infinity => f(E)<=r,
    pd_E I=s<infinity => g(E)<=s.                        (5)

If both r and s are finite, apply these top-detection statements to
I and P respectively: s<=r and r<=s. Since I and P attain the two
finitistic dimensions, all four numbers coincide.

Now assume s=pd_E I<infinity. Because I is a Wakamatsu object,
(4) gives the following fixed-category equivalence:

    f(E)<infinity <=> WTC(E) <=> id_E P<infinity.          (6)

For the middle-to-right implication apply WTC to I, and for the
right-to-left implication use (5). Whenever these hold,

    f(E)=g(E)=pd_E I=id_E P=s,
    |I|=|P|.                                            (7)

The rank equality follows because FI is a classical tilting module.
The usual tilting summand-count theorem applies over Artin algebras.
In particular, finite intrinsic global dimension implies structural
PIC, and both distinguished dimensions equal that global dimension.

Let W_d denote ordinary universal WTC restricted to pd<=d. Equations
(3), (6) and the categories X_T give the additional equivalences

    W_d
    <=> exact WTC restricted to pd_E U<=d
    <=> f(E)<infinity for every E with pd_E I<=d
    <=> f(E)=pd_E I for every E with pd_E I<=d.           (8)

Applying (8) for every finite d yields ordinary WTC equivalent to
exact FDC on categories with pd_E I finite. Unrestricted exact FDC
has ordinary FDC's strength. This distinguishes two natural domains
for a finitistic-dimension assertion.

## Bounded PIC and finite intrinsic injective dimension

Let P_d denote ordinary PIC restricted to Wakamatsu modules of
pd<=d. Its exact object counterpart restricted to pd_E U<=d has
the same universal strength, by (1) and module categories.
Moreover

    P_d
    <=> |P|=|I| for all E with pd_E I<=d
    <=> |P|=|I| for all E with id_E P<=d.                (9)

For the first equivalence use FI and, in reverse, E=X_T. The second
follows by applying the first to E^op, which interchanges P and I
and pd_E I with id_E P. The rank equality is symmetric.

There is a stronger objectwise formulation of the same strength:

    P_d <=> object PIC for all E with id_E P<=d,          (10)

where U is not assumed to have finite pd. Indeed, the core of P by
U splits at step d by the same dimension shift as in (4), now using
id_E P<=d instead of a pd bound on its cokernel. After applying F,
there is a finite proper FU-core of Gamma. Put Delta=End_Gamma(FU).
Applying Hom_Gamma(-,FU) gives

    pd(_Delta FU)<=d,
    |Delta|=|U|,   |_Delta FU|=|Gamma|=|P|.              (11)

Wakamatsu duality makes _Delta FU Wakamatsu. P_d on Delta^op gives
the desired equality. Conversely (10) applied to I gives the last
structural assertion in (9). Every step preserves the fixed base R.

This proves, in particular, that finite-pd ordinary PIC governs all
Wakamatsu ranks in exact categories with id_E P finite. It extends
the earlier regular-module transfer to intrinsic exact dimensions.

## A corresponding WTC transfer and a remaining boundary

The same construction proves

    W_d <=> every Wakamatsu U in every E with id_E P<=d
             is d-tilting.                              (12)

Here d-tilting means pd_E U<=d and a proper U-core of P of length
at most d. Under W_d, (11) makes _Delta FU tilting. Dualizing its
finite core of Delta with Hom_Delta(-,FU) gives finite pd_Gamma FU.
Dimension reflection and (5) bound pd_E U by d, and the finite core
was already constructed. For the reverse, take an ordinary Wakamatsu
T of pd_A T<=d and let E=X_T(mod-A)^op. Its projective generator
is T and its injective cogenerator is A; id_E T=pd_A T<=d.
The object A is E-injective and hence Wakamatsu. Assertion (12)
makes it tilting, so pd_E A=id_(X_T) A is finite. Thus T has a
finite proper coresolution of A and is an ordinary tilting module.

For comparison, define exact IGWTC using both pd_E I and id_E P
finite, and asking that all Wakamatsu objects be tilting. We obtain

    ordinary WTC => exact IGWTC => ordinary IGWTC.        (13)

The first arrow follows from (12), the second from module categories.
No converse between exact and ordinary IGWTC is established here:
the Morita algebra End_E(P) need not be Iwanaga--Gorenstein even
when E is intrinsically Frobenius. For example, proj-A with the
split exact structure is Frobenius for every Artin algebra A, while
its projective generator has endomorphism algebra A.

## Other fixed-category implications and the finiteness boundary

The elementary rank arguments survive intrinsically:

    BC(E) => ARC(E),
    object PIC(E) => ARC(E), GNC(E), structural PIC(E),
    BC(E) and object PIC(E) => MSOC(E),
    BC(E) and BC(E^op) => structural PIC(E).              (14)

For ARC use the Wakamatsu object P direct_sum X. For GNC use a
coresolution of P by a summand Q of I: both Q and I are Wakamatsu,
so equal ranks and add(Q) subset add(I) force equality. For MSOC
compare the rank of U with its self-orthogonal enlargement. The last
line combines |I|<=|P| with the opposite inequality. Universal BC
therefore implies both exact PIC formulations, but BC(E) alone has
not been shown here to imply object PIC(E).

The finite-generator condition cannot simply be dropped from exact
FDC. Over any field k, let B_n be the radical-square-zero algebra
of the quiver 0->1->...->n, and let E be the category of finite-support
tuples of finite right B_n-modules, for n>=1. This is a Hom-finite
idempotent-complete abelian category with enough projectives and
injectives. Using paths composed in traversal order, the projective
e_j B_n has radical S_(j+1) for j<n, while S_n is projective. The
minimal resolution of S_0 therefore has length n; applying Hom(-,S_n)
also gives Ext^n(S_0,S_n)=k. Thus f(E)=infinity. Each individual B_n
has finite global dimension n. E has no projective generator or
injective cogenerator object, since every object has finite component
support. This is a symbolic counterexample to the unrestricted
enlargement, not a counterexample to ordinary FDC.

## Literature boundary and canonical implications

The local catalog was checked before focused public searches. Enomoto,
*Classifying exact categories via Wakamatsu tilting*,
[arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3),
source/arxiv-source.tex lines 287--313, 419--448 and 638--670,
supplies the Morita embedding, resolving image and relative X_U
construction. These are literature results. Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting
modules*, [arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2),
lines 858--888 already uses finite intrinsic findim in the proof of
the finite-type symmetry lemma; lines 936--963 give the exact GSC/WTC
equivalence, and 1021--1033 give the subcategory version of structural
PIC. Mantese--Reiten, *Wakamatsu tilting modules*, J. Algebra 278
(2004), Proposition 4.4, is the ordinary finite-findim splitting
antecedent. The sharpened formulas and bounded comparison package
are proved here but are not certified as absent from the literature.

Extend the exact-category comparison with exact object WTC/PIC and
record (6)--(12) as one compact additional claim. Keep the symbolic
no-generator example and route boundary in this evidence note.
Update the map to distinguish fixed-category implications, universal
enlargement equivalences and hypotheses on P/I. Record the owner's
broader comparison direction, not a priority for the C equivalence
class. No manuscript, computation or data/ file is produced.
