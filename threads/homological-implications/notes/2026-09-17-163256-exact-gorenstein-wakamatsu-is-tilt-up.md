# Exact Gorenstein Wakamatsu tilting is equivalent to tilt-up

Date: 2026-09-17T16:32:56+09:00
Agent: /root
Status: proved/agent; constructing-agent checks, no independent audit or certified novelty
Scope: Artin algebras and Hom-finite exact categories over each fixed commutative artinian base R

The [subsequent proof and attribution audit](2026-09-17-170454-exact-comparison-proof-and-attribution-audit.md)
rechecks this proof and supplies a shorter literature-based argument
for one step. The shorthand tilt-up means Enomoto's Conjecture 4.11
in arXiv:2301.13498v2; it is not a name printed in that paper.

## Statements and scope

Let E be an essentially small, idempotent-complete, Hom-finite R-linear
exact category with projective generator P and injective cogenerator I.
All exact-category dimensions and Ext groups are intrinsic. Call E
intrinsically Gorenstein here when both pd_E I and id_E P are finite.
This is the specified hypothesis, not a claim that End_E(P) is an
Iwanaga--Gorenstein algebra. By the preceding dimension comparison,
the two finite dimensions are equal; denote their common value by d.

A Wakamatsu object T is self-orthogonal and admits a proper add(T)-
coresolution of P. Proper means that the successive cokernels K_j
satisfy Ext_E^{>0}(K_j,T)=0; all short exact pieces are conflations.
A tilting object additionally has finite pd and a finite such core.
Write X_U for the objects admitting proper U-coresolutions, including
the initial orthogonality, and Y_T for the dual proper-resolution class.

Exact IGWTC asserts that every Wakamatsu object in every intrinsically
Gorenstein E is tilting. Ordinary tilt-up asserts that, for ordinary
Wakamatsu modules T,U over an Artin algebra A,

    T in X_U,  U in Y_T,  and U tilting  =>  T tilting.       (1)

The universal assertions, over the same fixed base R, satisfy

    exact IGWTC  <=>  ordinary tilt-up.                       (2)

More precisely, for every integer d>=0, exact IGWTC restricted to
pd_E I=id_E P<=d is equivalent to (1) restricted to pd_A U<=d.
The restriction bounds the already-tilting module U, not the module T
whose projective dimension is unknown.

Consequently the current map becomes

    ordinary WTC => tilt-up <=> exact IGWTC => ordinary IGWTC. (3)

Neither reverse arrow connecting this middle class to WTC or ordinary
IGWTC is established. In particular this identifies the strength of an
exact-category enlargement; it does not resolve tilt-up or IGWTC.
At bounds d=0 and d=1 the middle assertions have strength C, the
existing universal TC2/ARC equivalence class. The argument for these
two bounds is given below.

## Two finite-resolution observations

First, if T is a Wakamatsu object and id_E P<=d, its proper core
of P truncates after at most d steps. Write the conflations as

    K_j -> T_j -> K_(j+1),  K_0=P,  T_j in add(T).

Properness allows dimension shifting in the second argument:

    Ext_E^1(K_(d+1),K_d)
      = Ext_E^(d+1)(K_(d+1),P)=0.

Thus K_d is a summand of T_d. This uses no finite-pd assumption on T.
It is the finite-id splitting already proved in the bounded comparison.

Second, let T be a self-orthogonal finite right A-module. If a module
V belongs to thick(T) in D^b(mod-A) and Ext_A^{>0}(T,V)=0, then V has
a finite proper add(T)-resolution. Here thick(T) is the smallest
triangulated subcategory containing T and closed under direct summands.

For completeness, self-orthogonality makes the natural functor

    K^b(add T) -> D^b(mod-A)

fully faithful. On stalk objects the assertion is exactly the
vanishing of positive Ext and of negative derived Hom; extending in
both variables through bounded complexes proves it in general.
Its image is thick: K^b(add T) is equivalent to bounded projective
complexes over the Artin endomorphism algebra of T and is idempotent
complete. Consequently V is represented by a bounded complex C of
objects in add(T).

Suppose its largest nonzero degree b is positive. Full faithfulness
and Ext_A^b(T,V)=0 give

    coker[Hom_A(T,C^(b-1)) -> Hom_A(T,C^b)]=0.

Since C^b belongs to add(T), this implies that C^(b-1)->C^b is a
split epimorphism. Remove the resulting contractible summand.
Repeated removal produces a representative supported in nonpositive
degrees. Its cohomology is V in degree zero and zero elsewhere, so
augmentation gives a finite exact add(T)-resolution of V. Starting
at its leftmost term and using self-orthogonality shows that every
successive kernel is in T^perp, as required for properness.

We also use the familiar bound: if V in Y_T has pd_A V<=d, its
proper T-resolution truncates after at most d steps. For conflations
0->L_(j+1)->T_j->L_j->0 with L_0=V and L_j in T^perp, shift in
the first argument to obtain

    Ext_A^1(L_d,L_(d+1))
      = Ext_A^(d+1)(V,L_(d+1))=0.

This splits the step at d. The same proof works with intrinsic Ext
in an exact category. Enomoto's tilt-up discussion already uses this
ordinary truncation argument.

## Tilt-up implies exact IGWTC

Assume ordinary tilt-up. Let E be intrinsically Gorenstein of bound d,
and let T be a Wakamatsu object of E. Use the Morita embedding

    F=Hom_E(P,-): E -> mod-Gamma,  Gamma=End_E(P),

with composition as multiplication and right Gamma-modules.
Its image is resolving, it reflects conflations, and

    Ext_Gamma^i(FX,FY)=Ext_E^i(X,Y),
    pd_Gamma FX=pd_E X.                                    (4)

Set V=FT and W=FI. Both are ordinary Wakamatsu modules. Since I
has finite pd and P a finite injective coresolution, W is a classical
tilting Gamma-module with pd_Gamma W<=d. An injective coresolution of
T in E shows that V belongs to X_W.

It remains to establish W in Y_V; membership does not follow merely
from Ext^{>0}(V,W)=0. The first observation gives a finite T-core
of P, so Gamma belongs to thick(V). Since pd_Gamma W is finite,

    W in thick(Gamma) subset thick(V).

Moreover Ext_Gamma^{>0}(V,W)=0 by (4) and injectivity of I in E.
The second observation supplies a finite proper V-resolution of W.
Thus W is in Y_V, and ordinary tilt-up applies to the pair (V,W).
It makes V tilting.

Equation (4) now gives pd_E T finite. Its finite proper core of P
was already obtained, so T is tilting in E. In fact pd_E T<=d by
top-Ext detection and id_E P<=d, and the core has length at most d.

The finite V-resolution of W can itself be realized in E: beginning
at W=FI, use closure of F(E) under kernels of epimorphisms to recover
every kernel, and then reflect conflations. Thus every Wakamatsu T
in such E has a finite proper T-resolution of I as well as a finite
proper T-core of P, even before assuming tilt-up. Its resolution
length can be bounded by d using the last truncation observation.

This proof establishes the fixed-category implication

    tilt-up(End_E(P)) => IGWTC(E),

without asserting that End_E(P) is Gorenstein. It also preserves the
bound d on the already-tilting module W.

## Exact IGWTC implies tilt-up

Assume exact IGWTC. Take an ordinary tilt-up input (T,U) over A and
put d=pd_A U. Consider

    E=X_U(mod-A)

with the inherited exact structure. The standard Wakamatsu category
theorem says that E is resolving, has projective generator P=A and
injective cogenerator I=U, and is thick inside ^perp U. Ext groups
and projective dimensions agree with those in mod-A.

In particular pd_E I=d. Since U is tilting, its finite proper core
of A lies in X_U and is an injective coresolution there. Therefore
id_E P is finite, so E is intrinsically Gorenstein. The intrinsic
dimension comparison gives id_E P=d as well.

Although T belongs to E by the tilt-up hypothesis, we must still
verify that its Wakamatsu coresolution can be taken in E. This is
the essential check in the reverse construction.

Since U belongs to Y_T and pd_A U=d, the truncation observation gives
a finite proper T-resolution of U. For any K in ^perp T, dimension
shifting along that finite resolution gives

    Ext_A^{>0}(K,U)=0.                                    (5)

Choose an ordinary proper T-core of A, with successive K_j in
^perp T. Equation (5) puts every K_j in ^perp U. Begin with
K_0=A in X_U. In each short exact sequence

    0 -> K_j -> T_j -> K_(j+1) -> 0,

the first two terms lie in X_U and all three lie in ^perp U.
Thickness of X_U inside ^perp U therefore puts K_(j+1) in X_U.
Induction places the entire coresolution in E. Ext agreement proves
that it remains proper and that T is self-orthogonal in E.

Thus T is a Wakamatsu object of the intrinsically Gorenstein E.
Exact IGWTC makes it tilting there. Inclusion in mod-A carries its
finite core to a finite T-core of A and preserves its finite pd.
Hence T is an ordinary tilting module. This proves tilt-up, and the
construction has preserved the bound pd_E I=id_E P=d.

For each fixed A the proof also identifies tilt-up(A) with IGWTC
on every X_U(mod-A) for classical tilting modules U. The forward
implication uses the preceding proof, whose Morita algebra here is A.

## The degree-zero and degree-one restrictions

The low-degree implication can be checked directly over the fixed
base R. Under C, exact ARC holds by claim 178. Suppose id_E P<=1
and T is self-orthogonal. Take a conflation K->P_0->T with P_0
projective. For i>=1,

    Ext_E^i(K,P)=Ext_E^(i+1)(T,P)=0,
    Ext_E^i(K,K)=Ext_E^(i+1)(T,K)=0.

For the last vanishing use the exact segment with outer terms
Ext_E^i(T,T)=0 and Ext_E^(i+1)(T,P_0)=0. Thus K is an ARC input
and is projective. This gives pd_E T<=1. If T is Wakamatsu, the
first observation supplies a core of length at most one, so T is
tilting. When id_E P=0, top-Ext detection also gives pd_E T=0,
and its core truncates at zero. This argument needs no independent
finite-pd assumption on I.

Conversely either bound on exact IGWTC includes mod-A for every
self-injective A. Given a self-orthogonal M over such A,
A direct_sum M is Wakamatsu. Exact IGWTC gives finite pd of M,
and self-injectivity then makes M projective. This is ordinary TC2.
Thus both bounds on exact IGWTC, and hence both corresponding bounds
on the already-tilting input in tilt-up, have strength C.

No collapse of the bounds d>=2 follows. Nor does the equivalence
exact IGWTC=tilt-up prove a reverse from ordinary IGWTC: the latter
tests module categories of Gorenstein algebras, whereas the reverse
construction requires the exact categories X_U for general A.

## Literature boundary

The local catalog was checked for Wakamatsu and exact-category
sources, followed by focused public searches. The mechanisms used are
Enomoto, *Classifying exact categories via Wakamatsu tilting*,
[arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3),
source/arxiv-source.tex lines 287--313 and 419--448 (Morita embedding),
638--670 (Wakamatsu categories and thickness in the perpendicular);
and Enomoto, *Maximal self-orthogonal modules and a new generalization
of tilting modules*,
[arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2),
source/arxiv-source.tex lines 813--847 (proper-resolution truncation),
930--989 (tilt-up, exact GSC/WTC and the ordinary IGWTC implication).
The standard mechanisms and pre-existing arrows retain their attribution.
The exact IGWTC/tilt-up equivalence is proved in this note; publication
novelty is not certified by the focused search.

A forward-citation lookup for arXiv:2301.13498v2 on 2026-09-17 was
incomplete: Semantic Scholar returned HTTP 429; OpenAlex completed
and returned Marczinzik, *On self-orthogonal modules in Iwanaga--Gorenstein
rings*, DOI 10.5802/art.4. Its locally prepared published text,
references/derived/text/marczinzik-self-orthogonal-ig-2024.txt,
PDF page 4 / printed page 68, Theorem 1.1, concerns periodic
nonprojective Cohen--Macaulay modules over Gorenstein rings. It does
not state the exact-category equivalence here. The provider failure
prevents treating this discovery check as complete.

## Canonical implications

Record the equivalence, its bound-preserving form and the low-degree
consequences as claim 180. Remove the weaker IGWTC comparison paragraph
from claim 179, whose intrinsic FDC/WTC/PIC results remain unchanged.
Update the exact-category table, the universal map, the ledger and the
Atlas relation pointer. The preceding proof note remains a historical
record of the weaker comparison available there. No manuscript edits,
computation certificates or data/ outputs are produced.
