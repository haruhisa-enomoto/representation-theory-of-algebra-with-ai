# Exact delooping and finitistic dimensions of a quantum-exterior endomorphism algebra

Date: 2026-09-11T01:28:21+09:00
Agent: /root/dell_generator_cogenerator
Status: proved/agent; bounded DDLC candidate exclusion, not a conjecture resolution.
Provenance: /root supplied the periodic-J approximation and proposed the lower bound from dominant dimension. This agent checked those arguments independently, supplied the exceptional-band syzygy chain, and replaced the lower-bound input by the explicit projective resolution below.

Let S=k<x,y>/(x^2,y^2,xy+qyx), z=yx, where q has infinite multiplicative order. Let C_u have basis e,f with xe=uf, ye=f. Fix t≠0, put G=S direct_sum C_t, E=End_S(G) with ordinary composition, and F=Hom_S(G,-), taking finite LEFT S-modules to RIGHT E-modules. E has dimension ten. Denote the simple tops of F(S),F(C_t) by S_S,S_C.

Here k is any field admitting the specified q. The omitted radical actions on each C_u are zero. The four Hom blocks have dimensions 4,2,2,2; End(C_t)=k[epsilon]/epsilon^2, with epsilon(e)=f. In particular E has exactly these two simple modules. For h>=1, h-dell X is the least d>=0 such that Ω_E^d X is a direct summand of Ω_E^(d+h)Y in the stable category modulo projectives, for some finite E-module Y; equivalently projective summands may be added before taking that retract. The value is infinity if there is no such d. Ordinary dell is the h=1 case and is maximized over the simple modules when applied to E.

We use minimal projective covers in Ω_E. A minimal right add(G)-approximation V→U gives a projective cover F(V)→F(U); left exactness identifies its kernel with F(ker(V→U)). This follows directly from the Yoneda identification Hom_E(F(V),F(U))=Hom_S(V,U) for V in add(G), and right minimality. Every approximation below is explicitly checked for surjectivity after Hom(G,-) and for minimality.

For every positive integer h, h-dell S_S<=1 and h-dell S_C<=2. Moreover,

    findim_left E = BigFindim_left E
      = ddell_right E = dell_right E = 2.

Thus this host cannot refute derived delooping finiteness. The upper bounds are proved first, followed by a four-dimensional module of projective dimension exactly two on the opposite side.

## The periodic radical and the exceptional band steps

First Ω_E S_S=F(J_S). The map

    S direct_sum C_t → J_S,   (s,c)↦s y+j_t(c),
    j_t(e)=x-q^(-1)t y,   j_t(f)=z,

is a minimal right add(G)-approximation. It is onto; Hom(C_t,J_S)=j_t End(C_t), while the remaining top direction is y. Its two ordinary top vectors y and x-q^(-1)t y are independent, so an endomorphism of S direct_sum C_t fixing the map has invertible diagonal top maps and is a unit. This proves right minimality. Its kernel has basis

    (x,qf), (y,0), (z,0),

and the S-actions identify this kernel with J_S. Thus Ω_E F(J_S)=F(J_S), proving the first bound.

Put δ=t(1-q^(-1))≠0. The projective-cover map S→C_t induces an epimorphism F(S)→rad F(C_t): its C_t-component has image rad End(C_t), since its composite with j_t is δ times the socle endomorphism. Hence

    Ω_E^2 S_C=F(C_(qt)).

For m<=-2, the ordinary cover S→C_(q^m t) is already a right add(G)-approximation. Indeed for u≠t, Hom(C_t,C_u) consists of the one-dimensional space of socle maps, and composition of j_t with S→C_u is the socle map with coefficient u-q^(-1)t. For u=q^m t, m<=-2, that coefficient is nonzero because q has infinite order. This supplies every map from C_t; maps from S lift because S is projective. The nonzero epimorphism from the indecomposable S is right minimal. The ordinary cover has kernel C_(qu), so

    Ω_E F(C_(q^m t))=F(C_(q^(m+1)t)).

There are two exceptional steps. The map S direct_sum C_t→C_(t/q), formed from its ordinary cover pi and the socle map sigma:e↦f, is a minimal right add(G)-approximation. It is onto, and sigma spans Hom(C_t,C_(t/q)); hence Hom(G,-) is onto. For minimality, write an endomorphism of the source in blocks and suppose it fixes (pi,sigma). The ordinary target top forces the scalar top of its S-diagonal block to be one. Every map C_t→S has zero composite with pi, so the C_t-column equation gives sigma times the C_t-diagonal block equal to sigma. The scalar top of that block is also one. Both diagonal blocks are units, and off-diagonal blocks between the two nonisomorphic indecomposables lie in the radical of their endomorphism algebra, so the full endomorphism is invertible. Its kernel has basis

    (x,-t/q e), (y,-e), (z,0), (0,f).

Using y to identify its top and radical, its x-action is the matrix

    [0 -q; t^2/q 2t],

whose difference from t times the identity is nonzero, has rank one, and squares to zero, in every characteristic. Thus the kernel is C_2(t). For this rank-two band, let v_1,v_2 be its top basis, w_1,w_2 its socle basis, xv_1=t w_1, xv_2=w_1+t w_2, and yv_i=w_i. All actions on the socle are zero. The map S direct_sum C_t→C_2(t) given by 1↦v_2 and e↦v_1 is a minimal right approximation. It is onto, and Hom(C_t,C_2(t)) consists of a one-dimensional top-map part, supplied by e↦v_1, together with the two arbitrary socle maps. The socle maps w_1 and w_1+δw_2 come from the C_t and S summands; δ≠0 makes them independent. Thus Hom(C_t,-) is onto. The ordinary top map from the source is an isomorphism onto the target's two-dimensional top, so an endomorphism fixing the map is a unit; this proves right minimality. Its kernel has basis

    (x-ty,-f), (z,0),

and is C_(qt). Consequently, for every N>=1,

    Ω_E^(N+1) F(C_(q^(-N)t))=F(C_(qt)).

To match the stable-retract indices explicitly, take N=h+1. Then Ω_E^2 S_C=F(C_(qt))=Ω_E^(h+2)F(C_(q^(-h-1)t)), an actual isomorphism exhibiting h-dell S_C<=2. Likewise the periodicity Ω_E F(J_S)=F(J_S) gives Ω_E S_S=Ω_E^(h+1)F(J_S), exhibiting h-dell S_S<=1. These are actual syzygy identities and therefore suffice for the weaker stable-retract definition.

## A four-dimensional module of projective dimension two

To prove the matching lower bound, now use H=Hom_S(-,G), with values in LEFT E-modules by postcomposition. The actual S-projective presentation of G is

    S --d--> S^2 --p--> G → 0,
    d(s)=(0,s(x-ty)),   p(u,v)=(u,pi_t(v)).

Its exactness follows because ker pi_t=span(x-ty,z)=S(x-ty). Applying H gives an exact sequence

    0 → E → G^2 → G → K_2 → 0                       (1)

of left E-modules, with every term before K_2 projective. Here H(S)=G by evaluation, and the map G^2→G has image K_1=(x-ty)G. This image has dimension two: x-ty annihilates C_t, while left multiplication by x-ty on the S summand has image span(x-ty,z). Thus dim K_2=4.

The two indecomposable left E-projectives H(S) and H(C_t) have dimensions six and four, respectively. Consequently the nonzero two-dimensional K_1 is not projective. The exact sequence 0→E→G^2→K_1→0 from (1) cannot split, so Ext_E^1(K_1,E)≠0. Dimension shifting in 0→K_1→G→K_2→0 gives Ext_E^2(K_2,E)≠0, while (1) gives pd_E K_2<=2. Therefore pd_E K_2=2.

Finally the standard comparison findim_left E<=BigFindim_left E<=ddell_right E<=dell_right E, together with the proved upper bound and this finite module K_2, forces all four values to be two. The derived-delooping comparison is Guo--Igusa, arXiv:2311.00661v2, local `references/items/arxiv/2311.00661v2/source/GIrevise3.tex`, Theorem 1 statement at lines 143–148, with the repository's right-module convention giving the indicated opposite side.

No computation, data file, or canonical edit was used. This finite endomorphism host satisfies ordinary delooping finiteness; neither universal DDLC nor any other open conjecture is resolved by its exclusion.

## Audit and canonical implications

The full upper bound has an independent proof audit by /root/last_layer_audit,
including every relative approximation, minimality, both exceptional kernels,
and the exact syzygy indices. The same agent's subsequent independent delta
audit checked the explicit lower-bound resolution, its nonsplit extension,
the left-right comparison, and all four exact values. Root checked the
complete combined argument. The lower-bound proof
uses ordinary projective modules and a nonsplit extension, so it does not
require an additional dominant-dimension theorem.

The h-delooping level is nondecreasing in h: a stable retract of an
(d+h)-th syzygy is also a retract of a (d+1)-st syzygy. Since the other
simple has ordinary delooping at most one and dell E=2, the C-labelled
simple has ordinary delooping two, and hence h-dell exactly two for every h.

This excludes this entire parameter family from DDLC counterexample searches.
It is a class theorem, not a resolution of universal DDLC or of the current
full-resolution goal. Publication novelty and owner verification are not
asserted. No numerical computation supports or is needed for this proof.
