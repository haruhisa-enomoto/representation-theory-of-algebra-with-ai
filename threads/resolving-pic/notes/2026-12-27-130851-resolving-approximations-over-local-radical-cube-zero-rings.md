# No intermediate resolving approximation in the local Frobenius radical-cube case

Date: 2026-12-27T13:08:51+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check. This is a restricted obstruction
to one counterexample strategy. It uses neither linearity over a field
nor Hom-finiteness over a central subring.

Let A be a two-sided artinian local self-injective ring with radical J,
J³=0, and simple socle Z=J² on both sides. Set D=A/J, V=J/J² and
r=dim_D V on the left. Assume the multiplication V⊗_D V→Z is perfect
on both sides. In particular V≅Hom_D(V,Z) as left D-spaces, where the
latter carries the action via the right action on the argument. Here
and below Hom_D means left-linear maps. A finite-length left A-module
is called projective-free if it has no nonzero projective summand.

**Claim.** A summand-closed contravariantly finite resolving subcategory
C of finite-length left A-modules is either the projectives or the
whole module category. In both cases the projective and injective
counts agree. Thus even twisted or nonsplit coefficient systems with
these layer hypotheses cannot give the desired resolving example.

Write S=D for the unique simple. Suppose C is intermediate. No
syzygy of a member of C contains S as a summand, since S generates
the module category by extensions. Every projective-free module is
annihilated by J², since a map from A nonzero on its simple socle
would embed A as a summand. If such a module also has no simple
summand its radical is its socle. Indeed a simple submodule outside
the radical would split by projection from the top.

Choose a right minimal C-approximation F→S with kernel G. It is
surjective since A is in C. Then Ext¹(C,G)=0. To recall the proof,
push any extension of C' by G along G→F. Its middle term belongs to
C, and has a map to S extending F→S. Factor through F→S and use
minimality to get a retraction onto F. The original class thus comes
from a map C'→S, which already lifts to F. Dimension shifting gives
Extⁿ(C,G)=0 for n≥1. No simple can be a summand of G, since
Ext¹(X,S)≠0 for every nonprojective X by a minimal presentation.
There is a nonprojective summand of F, since a nonzero top map from
a nonprojective indecomposable of C to S cannot factor through a
projective. This summand maps onto S by minimality, so F has no
projective summand by the lifting property and minimality. Neither
does G.

Write U=top F, W=rad F, u=dim_D U, w=dim_D W. Thus w>0. Since
G contains W and has no simple summand, rad G=W, and its top U'
is the hyperplane in U defined by F→S. Write
g:V⊗U'→W for multiplication. All tensor products of layers are
over D.

For X_n=ΩⁿF write T_n=top X_n and W_n=rad X_n. These syzygies
are projective-free, since a projective summand in the kernel of a
projective cover would split in the cover. Write
b_n:V⊗T_n→W_n for multiplication. The projective covers give

    0 → T_{n+1} → V⊗T_n → W_n → 0,    W_{n+1} = Z⊗T_n.      (1)

Indeed X_{n+1} contains the socle of the cover of X_n, and this
socle is exactly rad X_{n+1}. These formulas are functorial for
endomorphisms of F. To see this, take successive lifts to covers.
The maps on top are determined by the preceding kernel formula,
and those on radicals by the socle formula. Thus the displayed
spaces have compatible left R=End_A(F) actions commuting with D,
independent of lifts.

For n≥1 the following map of right R-modules is an isomorphism.

    Hom_D(T_n,U') ⊕ Hom_D(W_n,W) → Hom_D(V⊗T_n,W),
           (h,k) ↦ g(1⊗h) − k b_n.                         (2)

For injectivity, a compatible pair of maps on layers lifts to a
module map X_n→G. Indeed the extension class of a module of Loewy
length two with top T and radical L is its multiplication
V⊗T→L under Ext¹_A(T,L)=Hom_D(V⊗T,L), as follows immediately
from the projective cover of T. Compatibility is equality of the
pushout and pullback classes. Every map X_n→G factors through a
projective by Extⁿ(F,G)=0, using self-injectivity. Such maps are
zero on both layers, since the map to a projective has image in
its radical and the target is annihilated by J².

For surjectivity restrict the desired map to T_{n+1} using (1).
This gives a map X_{n+1}→W→G which extends to the projective cover
of X_n by Ext¹(X_n,G)=0. On T_{n+1} it is therefore g(1⊗h)
for the top map h of that extension. The difference on V⊗T_n
factors through b_n. This proves (2).

Set H_n=Hom_D(T_n,D) with right R action by precomposition.
By approximation H_0=Hom_A(F,S) is cyclic. Applying Hom_D(−,D)
to (1) shows inductively that every H_n is finitely generated.
In fact Hom_D(V⊗T_n,D)≅H_n^r by adjunction and perfectness
(identify D with Z as left spaces), and Hom_D(Z⊗T_n,D)≅H_n
because Z has rank one on both sides. Thus for n≥1,

    0 → H_{n−1} → H_n^r → H_{n+1} → 0.                      (3)

Crucially (3) splits as right R-modules. Its w-fold sum is exactly
the inclusion of the second summand in (2), up to sign, after a
choice of coordinates on W. Splitting a nonempty direct sum of
copies splits each copy.

Take h_n to be the composition length of H_n modulo its module
radical. These are finite positive integers, since R is semiprimary
by finite length and the X_n are nonzero. Equations (2) and (3)
give

    (rw−u+1)h_n = w h_{n−1},      h_{n+1} = r h_n − h_{n−1}.

The common ratio h_n/h_{n−1} is a positive rational root of the
monic integral polynomial z²−rz+1. Hence it is 1, r=2 and u−w=1.

For completeness consider the remaining case r=2. Every indecomposable
summand Y of F has dim top Y ≥ dim rad Y, since (1) for its syzygies
makes the successive top dimensions an arithmetic progression of
positive integers with this difference. Thus exactly one summand X
has difference 1, with multiplicity one. All others have difference 0.

Syzygy and cosyzygy are inverse on projective-free indecomposables.
Indeed on a projective-free module the projective cover kernel
contains the socle of the projective and hence is essential, so
the cover also computes that kernel's injective envelope. Conversely
a projective-free module in its injective envelope lies in the
radical, since any component surjecting to a projective summand
would give a splitting. The cokernel has no projective summand by
essentiality. The constructions preserve direct sums. On morphisms
they are inverse modulo maps through projectives by lifting along
covers and extending along envelopes.

If Y is nonsimple projective-free indecomposable with top and
radical dimensions (a,b), its cosyzygy has top and radical dimensions
(b,2b−a), by taking the injective envelope A^b and passing to the
quotient. Consequently X=Ω^d S with d=dim rad X≥1, whereas all
cosyzygies of the difference-zero summands remain nonsimple.
Any map from X to one of those summands is zero on top. To see this,
apply d cosyzygies and obtain a map from S to a nonsimple
indecomposable, zero on top. Applying syzygy preserves vanishing on
top by the kernel description as in (1), also for a simple source.
Maps factoring through projectives have zero top as before.

Finally Hom_A(X,S) has length d+1 as a right module over the stable
endomorphism division ring End_A(S)≅End_A(X)/(projective maps).
Indeed apply the layer argument of (1) to Ω^j S starting at S.
The first top is D and the next is V. The corresponding duals have
lengths 1 and 2 over End_A(S), by perfectness. Subsequent lengths
satisfy (3) with r=2 by exactness. This gives d+1. Yet every map
X→S factors through F→S, and only the single summand X in F can
contribute on top. This would give a cyclic module over that division
ring, impossible. This proves the claim.
