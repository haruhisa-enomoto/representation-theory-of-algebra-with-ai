# Smooth induction of projective bundles to operator algebras

Date: 2026-12-29T15:36:20+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Uses the [classical-interval elliptic realization](2026-12-29-145239-realizing-the-rational-slopes-of-a-classical-interval-on-one-elliptic-curve.md) and the interval-algebra formula. The argument with the product and the strict degrees was proposed by the campaign lead. Pullback along an isogeny allows arbitrary rational endpoints, including intervals of width below one.

Work over ℂ. Let B→S be a unital homomorphism of finite-dimensional algebras. For a bundle E of B-projectives of type R, write E^S=S⊗_B E and

    H(X)=Hom_B(E,X⊗O_C),      μ(X)=g[X]/r[X],

where C is a smooth projective elliptic curve, r=[R] is strictly positive and the top degree vector of E is −g. Morita equivalence is understood for nonbasic algebras. The associated S-test has the same vector bundle on X∈mod S as H on the restriction. Put Q=coker(B→S) as a B-bimodule and let

    Ad_E(Q)=Hom_B(E,Q⊗_B E)

be the associated bundle on C.

## The deformation test

If H¹(C,Ad_E(Q))=0 then induction of bundles from B to S is smooth at E. In particular it carries a general B-bundle to a general S-bundle of these ranks and degrees, in the sense that every prescribed nonempty open condition at the target can be achieved together with any finite list of nonempty open conditions at the source.

Indeed the map on endomorphism bundles has cokernel Ad_E(Q), by projectivity on each side. Therefore the map on their H¹ spaces is surjective by the cohomological dimension of the curve. These H¹ spaces are the deformation spaces of the principal bundles for the automorphism groups of R and its induced projective. For detail, one may check lifting over small extensions of local Artin bases by lifting transition functions of the B-bundle on an affine cover. The obstruction is a degree-two cocycle in the endomorphism bundle tensored by the small kernel, hence zero. The difference between the induced lift and the required S-lift, with the given identification on reduction, is a degree-one cocycle in the target endomorphism bundle. Subtract a source correction using surjectivity on H¹. A degree-zero cochain then lifts the identification. This is the smoothness criterion for these locally finitely presented bundle stacks.

Equivalently, one can use ordinary framed charts. A collection of bundles near any given one has sufficiently positive twist with generated top bundles and vanishing H¹ on them and on the whole bundle, so choosing bases and lifts of top sections gives smooth parameter charts by quotients of one fixed negative projective bundle. These are finite type locally, using the open locally projective condition and the equations expressing the module action on the quotient. In these charts one can compare the two families by the isomorphism scheme between them. It is of finite type, as is seen by writing the Hom equations on a sufficiently positive twist and restricting to invertible maps. The lifting test gives a smooth projection to the target chart near the chosen point, so the image contains an open neighborhood. The irreducibility argument for projective bundles on the curve, applied on both sides, gives the stated assertion on open conditions. When Q=0 smoothness is automatic, even if B→S has nonzero kernel.

## Arbitrary successive separations

Suppose Q has a finite B-bimodule filtration whose quotients are homomorphic images of finite sums of

    T_l ⊗ₖ D U_l.

If for each pair the least HN slope of H(T_l) exceeds the greatest HN slope of H(U_l), then the deformation test holds. In fact Ad_E takes each such tensor to H(T_l)⊗H(U_l)^*. Its first cohomology vanishes by curve duality and the slope inequality. The same is true of all the indicated quotients and extensions. More precisely the minimum slope of Ad_E(Q) is at least the minimum of the positive gaps for the displayed pairs, by tensor semistability on a complex elliptic curve, or testing by maps to semistable bundles and using their tensor slope rule.

In particular a finite sequence of elementary extensions of the minimum model as in the [strict conjugation note](2026-12-29-152307-strict-signs-for-conjugation-in-the-locally-finite-target.md) admits smooth induction whenever the individual supplier tests above hold. No common separating slope is necessary. One can impose the tests at the original algebra. If only generic endpoint presentations are available, choose for each pair a rational cut strictly between the two numerical bounds. A generic open presentation at that cut kills the appropriate Hom or Ext on T_l and U_l, so the same HN signs hold on H(T_l),H(U_l), by Riemann–Roch after tensoring with the detecting elliptic bundle. Two slightly different cuts within the strict gap ensure strict separation. Alternatively apply the argument one map at a time when the tests are known over the consecutive algebras.

## Interval operators, including nonintegral endpoints

Let a<b be rational numbers giving two classical full chambers for B at g−a r and g−b r. Let S be the algebra of operators on the interval consisting of modules with HN slopes in (a,b). Write M_t for the open tilting module of the integral class obtained by multiplying g−t r by the positive reduced denominator of t. Suppose the given E realizes the open presentations under the corresponding tests at a,b and at one rational number b' slightly larger than b in the same chamber. Here realization means that for the general stable bundle W_t of rank the denominator and degree minus the numerator,

    RΓ(E⊗W_t^*)[1] ≅ M_t.

Only a generic test at each of these three slopes is needed. These conditions are furnished in a classical interval by the elliptic realization theorem.

For these data,

    μ_min(Ad_E(Q)) ≥ b−a.                                         (1)

In particular the induction of projective bundles to S is smooth and dominant as above. One can move the endpoints within their chambers when the moved tests are available, obtaining the corresponding bounds. The statement includes arbitrarily small positive width.

Here are the details. For a B-bimodule L put on C×C

    K_L(x,y)=Hom_B(E_x,L⊗_B E_y).

Sections on the square with twist W_b(x)⊗W_a^*(y) are given in the derived category by

    RHom_B(M_b,L⊗_B^L M_a)[−1].                                   (2)

This follows first in the y variable by the projective-bundle sections computation and then in the x variable by tensor-Hom adjunction and Serre duality. The interval formula gives

    S⊗_B^L M_a ≅ P_a = M_a / t_b M_a,

where t_b is the strict upper HN radical at b and the natural map M_a→P_a is the quotient. Recall that the termwise passage from the upper tilting summands to their interval projectives sends B e_i to S e_i in degree zero and respects the maps on the projectives. This is the operator-algebra proof of the displayed induction formula. In particular

    Hom_B(M_b,P_a)=0,
    Ext¹_B(M_b,M_a) → Ext¹_B(M_b,P_a)  is an isomorphism.

For the latter assertion use the length-one resolution of M_b. Its extension group on a module Y is dual to Hom_B(Y,N_b), with N_b the kernel of the Nakayama differential. All maps to N_b kill t_b M_a. Higher extension groups vanish. Consequently the induced map on the complexes (2) for L=B→S is onto in degree one and an isomorphism in degree two. The cone has vanishing cohomology in positive degrees. If B→S has kernel, passing from this cone to K_Q with the same twist does not affect positive-degree vanishing, since the omitted piece is the kernel bundle shifted by one on a surface. Thus

    H¹(C²,K_Q⊗(W_b⊠W_a^*)) = H²(C²,K_Q⊗(W_b⊠W_a^*)) = 0          (3)

for general independent twists of the indicated slopes.

The ordinary left B-module Q belongs to the strict torsion class at b. In fact S as a left B-module belongs to the torsion-free class there by the operator-algebra formula. Thus Hom_B(M_b,S)=0. Applying the length-one resolution of M_b shows dim Hom_B(S,N_b)=−w_b[S], where w_b is its integral projective weight. This is exactly dim I_b, with I_b=t_a N_b the interval cogenerator, by the same formula. The map Hom_B(S,N_b)→Hom_B(B,N_b)=N_b has image containing I_b, since each element of I_b is the value at 1 of an S-linear map S→I_b. Therefore restriction is injective and Hom_B(Q,N_b)=0, proving the claim.

The generic test at b' therefore gives min slope of H(Q) at least b'. Indeed the positive-chamber quotient condition kills the degree-one group in RΓ(H(Q)⊗W_{b'}), so a lower-slope quotient of H(Q) is impossible by Riemann–Roch. It follows also that every x-fiber of K_Q with y fixed has minimum slope at least b'. Such a fiber is H(Q⊗_B R), and the module Q⊗_B R is a summand of a finite sum of copies of the left module Q.

Let π=[m]:C→C be multiplication by a sufficiently divisible integer. Choose general line bundles L_b,L_a of degrees −m²b,−m²a. By projection formula and (3),

    H¹(C²,(π×π)^*K_Q ⊗ (L_b⊠L_a^*)) = 0.                         (4)

Indeed each π_*L_t is semistable of slope −t: pulling back along π gives a sum of line bundles of the same degree. Its stable factors have precisely the ranks and degrees of W_t, and by varying L_t by π^* of degree-zero lines they can all be assumed to be general. To recall the elementary elliptic justification, an integral curve transform with first numerical row taking rank to zero at that slope sends an indecomposable stable bundle to a torsion sheaf at a single point, up to shift, hence to a skyscraper up to shift by its scalar endomorphisms. The inverse family gives all stable objects at the slope. Tensoring with degree-zero lines has nonconstant determinant and therefore sweeps that parameter curve. General independent twists thus allow the finite list of pairs of factors simultaneously in (3). The filtration sequences give (4).

Denote the bundle in (4) by G. Its x-fibers have minimum slope at least m²(b'−b)>1 for sufficiently large m, by semistability under finite étale pullback. Hence H²(C²,G(−Δ)) vanishes by Serre duality, since G^*(Δ) has no sections on any x-fiber. The diagonal sequence gives H¹(C,G|_Δ)=0. On the diagonal this bundle is

    π^*Ad_E(Q) ⊗ L_b ⊗ L_a^*.

The line twist has degree −m²(b−a). A negative-slope quotient after twisting is impossible by Riemann–Roch and the vanishing just proved. Pull back any original quotient to conclude (1).

## A consequence for two-step modules

Suppose the general B-bundle of the given ranks and degrees induces a general S-bundle. A further algebra quotient of S can also be used. Every simple S-module Y then has H(Y) a general ordinary bundle of the specified rank and degree. Likewise for a nonsplit extension of distinct simples

    0→U→X→T→0

with μ(U)<μ(T), H(X) is a general ordinary bundle. To see the latter, pass to the algebra acting on X. Its image is the full block upper triangular algebra with the two diagonal matrix blocks and the full off-diagonal block. Indeed the semisimple quotient gives both diagonal blocks, and any nonzero radical image generates the off-diagonal matrix space under multiplication by them. Projective bundles for this triangular algebra amount to extensions of the two ordinary bundles, as is seen on frames. The map forgetting the subbundle is smooth at a general such extension, because its obstruction space is H¹(H(U)^*⊗H(T))=0 by strict slope order. This is the deformation test for the parabolic subgroup of GL(X). Thus one can impose any nonempty open condition on the resulting ordinary bundle. In particular it is semistable with the usual general elliptic splitting. A B-submodule of greater slope would contradict this. This argument works with a family of successive flags having strictly increasing factor slopes whenever the image algebra is the full block triangular algebra.
