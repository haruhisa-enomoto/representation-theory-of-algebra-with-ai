# One direction of the weight comparison on a finite diagram of projective lines

Date: 2026-12-16T12:24:12+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [bundle interpretation of the commutator](2026-12-16-120651-two-bundle-operations-on-the-projective-line-give-the-full-commutator-comparison.md) suggests keeping the two sections and their cotangent square as independent arrows in a directed diagram. Keep the correction by V in the composite, and omit the feedback through m̂. A useful distinction appears. We have a successor on the **entire** finite category, given by multiplication by coordinates. At positive lengths it has exactly the required comparison in **one** direction. In the other direction the error measures the distance between the weights.

In this note a mark of smaller weight maps to a mark of larger weight in the good direction. Passing to the opposite category with dual marks interchanges the directions. The asymmetric construction here is a variant of the integral comparison. Statements about its extra maps in the bad direction are not statements about the original commutator.

## 1. Four vertices with two kinds of coefficients

Let k be a commutative ring. Two vertices P,Q carry complexes on the projective line and two E,H carry k-complexes. Use the derived categories of quasicoherent complexes and of k-modules, with their enhancements. The finite objects have perfect entries. Write X,Y for the homogeneous coordinates and f for the map [X:Y]↦[X²:Y²]. As before constant complexes on the line carry the same names as their values. Use these arrows, all of degree zero.

    p=(p₀,p₁)ᵗ : P → E²,              α=(M,N)ᵗ : P → E²(−1),
    t,g:E → H,                        u:f*P → H,
    q=(q₀,q₁):H² → Q,                 β=(V,−Z):H² → Q(−1).

In the common diagram use the four relations

    r  = q t p,
    s  = q t α − β t p,
    d₀ = q₀ g A + q₁ u − Y V g f*p₀,           A=f*p₀−XY f*M,
    d₁ = q₀ u + q₁ g B,                         B=f*p₁−XY f*N.            (1)

Here t on two copies is diagonal. Use a degree −1 nullhomotopy for each displayed expression. In the pinned diagram include also η with differential g−t. Equivalently for that diagram take g=t and discard η, since one can change generator to g−t, subtract its terms in the later relations by the homotopy, and remove the contractible pair.

For precision we detail the finite meaning of this notation. A block of complexes on the projective line can be represented by the two objects 𝒪(−1),𝒪, with just two sections in the forward direction and no reverse maps. The diagonal resolution by 𝒪(−1)⊠𝒪(−1)→𝒪⊠𝒪 and the cohomology of 𝒪,𝒪(±1) give generation and the two-vertex equivalence, also for the unbounded categories by taking sums. Thus the diagram has a model with **six directed vertices**. For each arrow use the perfect bimodule representing its target mapping complex, so that specifying the arrow is specifying a morphism from that bimodule applied to the source to the target. Concretely for an arrow P→E(−j), move the twist to the source and apply the left adjoint of the constant-complex functor, RΓ(−⊗𝒪(−2))[1]. For a map H→Q(−j) use the constant complex twisted by j on the input. For u use f* before the first rule. For (1) use identity, twist and f* as appropriate. All these functors have perfect kernels, by the two-vertex description and preservation of perfects. Equivalently compute their finite matrices on the two generators.

Take the tensor category on these directed arrow bimodules, adjoining the relation bimodules in degree −1 with the indicated differential into paths. Use finite projective cell replacements for the bimodules. The maps into paths are exactly the natural transformations obtained by moving the indicated compositions across the adjunctions. They can be represented by chain maps by projective replacement. Homotopic choices are equivalent by changing the relation generators by the homotopy. This describes a finite directed dg category over ℤ, and its base changes, since every path strictly increases the block and internal blocks are directed. It is smooth and proper by the relative vertex and letter resolution and the finite resolutions of the blocks. A diagram with values in arbitrary complexes means a derived module over this category. This description can also be constructed successively. A free arrow gives its space of choices in the mapping space and adding a nullhomotopy takes the homotopy fibre of evaluation at the prescribed expression. This follows from the free-module adjunction, using the two-term disk on the expression to adjoin the nullhomotopy. We use this formulation in the deletion argument.

For two diagrams the mapping complex has the block maps in column zero, the arrow variations in column one and the relation variations in column two. Each entry is itself a derived mapping complex. The first map is difference of the actions, and the second is the derivative of (1), evaluating prefixes at the target and suffixes at the source, with the usual graded signs. There is also the action of block maps on chosen relation homotopies. Indeed the relative diagonal resolution of a tensor category has the vertex terms and a term for every arrow or relation generator, shifted by one in the resolution. Exactness before the differential on relations follows by cutting a path at successive positions, and the derivative is precisely the correction for the differential. Filtering by the number of relation letters proves the claim with the differential. Equivalently this is the mapping fibre for free arrows followed by the mapping fibre for homotopies. These descriptions use derived maps in the two projective-line blocks.

## 2. Multiplication by coordinates

Define F on all diagrams by

    P↦P(−1),       Q↦Q(1),        E,H,t,g,η unchanged,
    p↦(X p₀,Y p₁)ᵗ,            α↦(X M,Y N)ᵗ,
    q↦(Y q₀,X q₁),             β↦(Y V,−X Z),          u↦XY u.

These operations take the four expressions (1), respectively, to their products by

    XY,           XY,           X²Y,           XY².                        (2)

Use these same multipliers on the nullhomotopies. The identities are natural in complexes and use f*X=X², f*Y=Y². Thus F is exact and is represented by a perfect kernel, since it preserves perfect diagrams and the source is smooth. In the finite models this prescription uses the homotopies of the composition identities if the chosen chain representatives differ. In particular (2) is a map of the defining diagrams of mapping spaces.

Let Lₙ have the graph p=(Xⁿ,Yⁿ)ᵗ, q=(−Yⁿ,Xⁿ) on P=𝒪(−n), Q=𝒪(n), with E=H=k, t=g=1, u=XⁿYⁿ, zero covector and zero homotopies. Then F Lₙ=Lₙ₊₁. At n=0 this includes the constant graph (1,1).

## 3. The mapping table

The following table gives cohomology of the mapping complexes with source Lₓ and target Lᵧ. Each column lists ranks in degrees 0,1,2, with no other cohomology. All groups are free over k.

    weights                common                  pinned
    x=y                   (1,1,0)                 (1,0,0)
    x<y                   (0,0,0)                 (0,0,1)
    x>y, h=x−y            (0,h,h)                 (0,h,h+1).

At equality the identity is detected on either of the two scalar vertices. In the common diagram the variation of g−t detects degree one. For x<y the η slot in the pinned complex detects degree two by inclusion.

Here are details. First eliminate t against the difference of root bases. The complex of variations of the basic sequence P→E²→Q with relation qp=0, leaving the common root basis fixed, is RHom(Pₓ,Qᵧ) in column one. Indeed the maps on P and Q, the variations of p and q, and the relation slot give the three columns. The relation takes the difference of the two ways to map into RHom(Pₓ,Qᵧ) by q and p, up to choice of signs. Each of those maps separately, after taking the cone on the corresponding end variation, is an equivalence by the exact sequence of the other graph. What remains is their common copy. The covector terms and s give RHom(Qₓ,Pᵧ(−1))[1] in column one by the two presentations of [the cotangent square](2026-12-16-120651-two-bundle-operations-on-the-projective-line-give-the-full-commutator-comparison.md#1-one-object-and-one-extension). In the last two relations the u slot together with their outputs reduces to maps from f*Pₓ into the cokernel of (q₁,q₀)ᵗ at y, namely 𝒪(2y), using the two consecutive powers Xʸ,−Yʸ. Thus the simplified columns are the root gauge, the polynomial and covector variations with δg in the common case, and the polynomial comparison with bound 2(x+y).

In affine coordinates write A₁ for the basic polynomial variation of degree ≤x+y. Use M,N,V,Z as in [the four cuts](2026-12-16-120651-two-bundle-operations-on-the-projective-line-give-the-full-commutator-comparison.md#4-the-four-arrays-are-the-four-sides-of-one-extension), with x+y free coefficients. Up to sign the last differential is

    A₁(z²)−(zˣ+zʸ) A₁(z)
      + z(z^(2y) M(z²)−N(z²)) − z^(y+1)V(z)
      + (z^(2x)−z^(2y))δg.                                               (3)

Indeed in the first relation of the cascade the intermediate output u is changed by z V. Passage through the second graph multiplies this by zʸ. Equivalently multiply the variation of d₀ by zʸ and add that of d₁. In the q and p terms use δq p=−q δp on the source and target graphs. This gives (3), with the cotangent term through M in the **composite** absent.

At positive lengths the top and bottom two coefficients give four unit pivots, on the two outer coefficients of A₁ and the extreme coefficients of N,M respectively. The term z^(y+1)V has degree range y+1 through 2y, disjoint from the four extremes. The remaining variables are precisely the inserted ones by the cuts, and the reduced output is multiplied by z². Thus one can subtract one simultaneously, compatibly with F. At x=y=0 the polynomial map is multiplication by −1. When x=0<y, V gives all rows y+1 through 2y and no other covector term occurs. In degrees 1,…,y the remaining map A₁(z²)−(1+zʸ)A₁(z) has unit pivots on the nonconstant coefficients. The root gauge supplies the kernel and the constant row is filled by δg. When y=0<x, M=N and the covector differential is **zero**. The polynomial columns indexed by 0≤j<x have distinct largest powers x+j with unit coefficients. The final column duplicates the first and the gauge accounts for this. Row 2x detects the extra δg column. All statements follow by split calculations over ℤ. The inclusion of η follows by the triangle removing that slot, with the extra δg variable retained.

The table alone does not give an ambient return for the successor. In particular it does not imply that F has an adjoint which undoes its action at Lₙ.
