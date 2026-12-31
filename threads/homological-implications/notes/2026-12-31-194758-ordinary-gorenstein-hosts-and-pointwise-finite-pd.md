Date: 2026-12-31T19:47:58+09:00
Agent: Codex, constructing subagent coxeter
Status: proved/agent. No independent audit or owner check. No novelty claim.

# An ordinary Gorenstein host for exact categories with a tilting return

Fix a commutative artinian base R, standard duality D and finite right
modules. Use essentially small idempotent-complete Hom-finite R-linear
exact categories E with a projective generator P and an injective
cogenerator I. Use intrinsic dimensions and conflations. Set

    A=End_E(P),     U=Hom_E(P,I),     C=End_E(I)=End_A(U).

Suppose pd_E I and id_E P are finite. They coincide, say at d, and U is
an ordinary tilting module of pd d. Refer to the
[bounded comparison](2026-09-17-161628-exact-wakamatsu-rank-and-finitistic-dimension-transfer.md)
and the [exact Gorenstein comparison](2026-09-17-163256-exact-gorenstein-wakamatsu-is-tilt-up.md).
Here tilting is classical with finite pd of arbitrary length.

**Theorem.** If C and A are R-linearly Morita equivalent, E has an exact
fully faithful embedding into finite modules over a d-Iwanaga–Gorenstein
Artin R-algebra B, preserving all Ext, projective dimensions, injective
dimensions, projectives and injectives. Each Wakamatsu object of E
gives a Wakamatsu module over B with the same pd and the same defect
in summand count. One is tilting exactly when the other is. Thus
ordinary IGWTC through dimension d has precisely the strength of exact
IGWTC through dimension d with this Morita hypothesis.

More generally one can replace a Morita equivalence by any finite chain
of tilting modules from C back to A, each algebra being the endomorphism
algebra of the preceding tilting module. The bound then includes the
projective dimensions along the chain. This also gives a restricted
reverse from ordinary IGWTC to the tilt-up assertion of Enomoto's
Conjecture 4.11, with the hypothesis on the already-tilting module U.
We do not assume or conclude that every tilting module admits a finite
return of this kind.

## 1. Construction and exact dimensions

Use a cycle of Artin algebras A_i and classical tilting bimodules

    _{A_{i+1}} U_i _{A_i},

starting at A₀=A, U₀=U, A₁=C. Here the left action identifies the next
algebra with the right endomorphism algebra. Such a module is faithfully
balanced and tilting on both sides. For the dimension bound, a tilting
module of right pd a has a finite proper core of its regular module of
length at most a. Indeed in a longer finite core all successive cokernels
have pd at most a, by induction backwards from the end. Shifting the
second argument along the proper core splits the step at a. Applying
Hom into the tilting module to this core shows its left pd is at most a.
The double-centralizer and reverse assertions also follow by applying
this functor to a finite projective resolution in the other direction
and using evaluation on summands. Equivalently these are the standard
two-sided tilting identities used in the
[finite-cycle calculation](2026-09-17-121856-wakamatsu-cycles-and-gorenstein-symmetry.md).

For a Morita equivalence use an invertible bimodule from C to A. In
all cases append an identity edge at A just before returning to vertex
0 and pad by identities if needed to have n≥3 vertices. In particular
A_{n−1}=A and U_{n−1} is the regular A-bimodule. Put

    B=(∏_i A_i) ⊕ (⊕_i D U_i),

with the second summand square-zero, D U_i in block (i,i+1), and
indices taken modulo n. Let e_i be the block idempotents. By the
[finite-cycle calculation](2026-09-17-121856-wakamatsu-cycles-and-gorenstein-symmetry.md),
the two regular injective dimensions are the maxima of the left and
right projective dimensions of the U_i respectively. Both are finite,
hence equal. This gives the asserted bound, exactly d when using the
Morita return.

Write F=Hom_E(P,−), the usual exact Morita embedding. Its image is
resolving in mod-A, it gives all ordinary Ext on this image, and
pd_A FX=pd_E X. In particular FX belongs to the positive left
Ext-perpendicular of U for every X∈E. Put

    G X = F X ⊗_A e₀B.

As a left A-module e₀B=A⊕DU. Thus Tor_i^A(FX,e₀B)=0 for i>0 by
duality with Ext_A^i(FX,U). This makes G exact on E, and applying
induction to a projective resolution of FX gives a projective resolution
of GX. Adjunction gives, for every right B-module Z,

    Ext_B^i(GX,Z) = Ext_A^i(FX,Ze₀),       i≥0.               (1)

Since (GY)e₀=FY, this gives full faithfulness and all the Ext
identifications. Also GP=e₀B. For I the two components of GI are
U and U⊗_A DU, with the latter canonically D End_A(U)=DC. Under this
isomorphism the structure map is the evaluation pairing

    (u⊗φ)(c)=φ(cu).

These are precisely the components and action of D(B e₁), so GI is
injective. Therefore G carries resolutions and coresolutions by
projectives and injectives to such resolutions and coresolutions.
This gives upper bounds for both ordinary dimensions. The reverse
bounds follow from the Ext identifications, since with enough
projectives and injectives the corresponding intrinsic dimensions are
detected by Ext against all objects. Thus both dimensions are preserved,
including infinity.

## 2. Transport of Wakamatsu objects

Set Q=⊕_{j≠0} e_j B. For all X∈E,

    Ext_B^{>0}(GX,Q)=0.                                     (2)

Indeed (e_j B)e₀ vanishes except for the predecessor among these
indices. For j=n−1 it is DA by the inserted identity edge, injective
over A. Apply (1). Of course Q is projective.

Let T be Wakamatsu in E, so that T is self-orthogonal and P has a
proper add(T)-coresolution. Properness requires vanishing of all
positive Ext from the successive cokernels into T. Then

    T′=GT⊕Q

is self-orthogonal by (1) and (2). The image under G of the coresolution,
with the trivial core of Q added, is a proper add(T′)-coresolution of
the regular module B by the same two formulas. In fact the core of P
can already be taken finite of length at most d: for the step
K_j→T_j→K_{j+1} with K₀=P, properness gives

    Ext_E¹(K_{d+1},K_d) = Ext_E^{d+1}(K_{d+1},P) = 0.

Consequently T and T′ are tilting exactly when their common pd is
finite. Here the zero category can be omitted. In the nonzero case
a Wakamatsu object is nonzero.

The indecomposable types of GT correspond to those of T by full
faithfulness and split idempotents. None is a summand type of Q.
Indeed every simple
quotient of GX lies in block 0 by degree zero of (1), whereas the
indecomposable projectives in Q have simple tops in the other blocks.
Thus

    |T′|−|B| = |T|−|P|.

The same argument proves transport of BC failures for arbitrary
self-orthogonal objects. An ARC witness in E gives one over B by
(1), (2) and preservation of pd. No opposite-side transfer is required.

## 3. Restricted equivalences

For a fixed bound a, apply the theorem to exact categories of common
intrinsic dimension ≤a with a return chain of right projective dimensions
≤a, including the Morita-return case. Any failure of exact IGWTC there
gives a failure of ordinary IGWTC at that bound. Conversely mod-A for
an ordinary Iwanaga–Gorenstein A is one of the categories with Morita
return, since End_A(A) and End_A(DA) are naturally isomorphic with the
right-module convention. This proves equivalence on both indicated exact
restrictions. Dropping the bound on all finite dimensions gives the
unbounded versions.

For the ordinary tilt-up hypothesis on T,U, the earlier
[comparison](2026-09-17-163256-exact-gorenstein-wakamatsu-is-tilt-up.md)
places T in E=X_U with P=A and I=U, keeping T Wakamatsu and preserving
its projective dimension. Thus the return hypothesis on U alone suffices
for the transfer. Conversely ordinary IGWTC occurs by U=DA on an
Iwanaga–Gorenstein A. The return and dimension statements hold without
an independent assumption that End_E(P) be Iwanaga–Gorenstein.

## 4. Objectwise finite pd and the strength of exact finitistic dimension

Here is a separate comparison requiring no return hypothesis. In this
section suppose only that E has P and I and **every single object of E
has finite projective dimension**. The bounds may depend on the object.
Fix a≥0. Over the same Artin base the following are equivalent.

* Ordinary WTC restricted to modules of pd≤a.
* Finite global dimension for every such E with pd_E I≤a.
* Object WTC for every such E with pd_E I≤a.

Likewise ordinary PIC restricted to Wakamatsu modules of pd≤a is
equivalent to structural PIC for all such E with pd_E I≤a. For object
PIC on this same class one must keep the pd≤a restriction on the
Wakamatsu objects for the following argument. With that restriction
it is equivalent as well.

Indeed the forward WTC transfer applies to I by the
[bounded comparison](2026-09-17-161628-exact-wakamatsu-rank-and-finitistic-dimension-transfer.md).
Its conclusion gives finite intrinsic findim, here equal to global
dimension, and hence object WTC. The forward PIC transfers follow by
the Morita embedding, including the case T=I.

For the converses start from an ordinary right Wakamatsu module U of
pd≤a over A. Take

    E = X_U(mod-A) ∩ {objects of finite ordinary projective dimension}.

This intersection is resolving and summand closed. Projective
resolutions compute intrinsic Ext and pd as usual. The first embedding
of any X∈E into add U in a proper U-core has its cokernel in X_U and
also of finite pd, by the long Ext sequence from X and that term in
add U. Thus E still has the required finite P=A and I=U, and every
object has finite pd. A finite intrinsic global dimension or object
WTC now makes I tilting, which gives an ordinary tilting core of A.
Either proposed counting assertion gives |U|=|A|. This proves the
equivalences.

With finite pd in place of a bound all these comparisons hold without
any numerical cutoff. In particular exact FDC on categories with P,I
and pointwise finite pd has ordinary WTC strength. If I is omitted
from the hypotheses, exact FDC on categories with P and pointwise finite
pd instead has ordinary FDC strength: take the resolving category of all
finite-pd modules over each A for the reverse, and apply the Morita
embedding for the forward implication.

## Canonical implications

The reverse from ordinary IGWTC to exact IGWTC is constructive under
the displayed tilting-return hypothesis, in particular when the two
endomorphism rings are Morita equivalent. For the unrestricted exact
comparison the method requires a return that is not supplied by the
hypotheses. The pointwise finite-pd comparison retains the finite P
and distinguishes the cases with and without I. None of these results
uses a vacuous implication from an already refuted universal antecedent.
