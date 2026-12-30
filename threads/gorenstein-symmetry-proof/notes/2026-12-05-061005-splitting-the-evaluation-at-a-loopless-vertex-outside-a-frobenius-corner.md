# Splitting the evaluation at a loopless vertex outside a Frobenius corner

Date: 2026-12-05T06:10:05+09:00
Agent: Codex
Status: proved/agent

Let A be split basic over any field, let f be primitive and put e=1−f. Suppose the left regular socle is supported at e, the simple at f has no loop, and R=eAe is Frobenius. If the left regular injective dimension is finite then so is the right one. There is no bound on either dimension, on the radical length, or on the number of primitive types in R. The opposite statement uses the support of the right regular socle.

The proof gives a structural assertion independent of the finite regular dimension. If any finite right A-module has finite projective dimension at least two, A is a split square-zero extension of an algebra B by an ideal whose right action factors through the simple at f. In B all the right projectives at e are injective.

## Evaluation at the corner

Use M=eAf, N=fAe, S=fAf and write H=Hom_(right R)(N,R), a left R-module. Every nonzero left ideal contains a simple at e. Consequently no nonzero element of fA is killed by M on the left. The map N→Hom_(left R)(M,R) given by multiplication is injective, and the right action of S on M is faithful. The regular dual over a finite-dimensional Frobenius algebra is an exact duality on finite modules: it agrees with field duality up to the Nakayama twist, with the usual double-dual evaluation. Dualizing the inclusion of N therefore makes the multiplication map

    j : M → H,       j(m)(n)=mn,

surjective. Write K=ker j. There are no loops at f, so rad S=NM. Indeed the corner quotient S/NM identifies with A/AeA, whose only vertex has no arrows. Thus K is killed by (rad S) on the right as well as by N.

For a finite right projective P let

    D(P)=Hom_A(P,eA),       E(P)=Hom_(right R)(Pe,R).

The natural restriction D(P)→E(P) is a surjection. It is an isomorphism on e-projectives and is j for P=fA. Equivalently the kernel functor is Hom_A(P,L), where L is the kernel of eA→Hom_(right R)(Ae,R) given by multiplication. This L is K supported at f and is killed by rad A on the right. Consequently a radical differential of projectives induces the zero map on the kernels.

All primitive types in e occur in soc(_A A). Indeed the left R-socle of R contains every such simple by the Frobenius assumption. For z in that socle, MNz=0 since MN⊂rad R, so Nz=0 by the left faithfulness test. Also (rad R)z=0. Hence z is already in the left A-socle. It follows that the last term of any nontrivial minimal finite right projective resolution consists only of f-projectives: a radical monomorphism on an e_i-projective would kill a nonzero element of e_i A in the left regular socle.

## The last differential splits j

Choose a right module X with finite projective dimension d≥2 and its minimal projective resolution P_•. Its last term is (fA)^m for m>0. The restriction P_•e is a resolution of Xe by finite R-modules. Since R_R is injective, the cochain complex E(P_•) is exact in every positive degree. Its last differential from E(P_(d−1)) onto H^m is surjective with kernel the image from E(P_(d−2)).

The last differential D(P_(d−1))→M^m annihilates the kernel of restriction by semisimplicity of L. It factors through E(P_(d−1)). The resulting map E(P_(d−1))→M^m kills the image of E(P_(d−2)): each element there lifts to D(P_(d−2)), and two successive differentials in D(P_•) compose to zero. The factor map thus descends to H^m. Its composite with j^m is the identity, by the commuting square with the last differential in E(P_•). This gives an R-linear section of j by using one coordinate of the split map j^m.

## The split algebra

Identify a chosen section image H inside M, so M=H⊕K. In S write NH and NK for the spans of products. The action of NH on the right of M has image in H, and that of NK has image in K, since these are left R-submodules. The faithfulness of S on M gives NH∩NK=0. Both are in rad S, so S=kf⊕NH⊕NK. The subspaces

    B = [ R   H       ]       I = [ 0   K  ]
        [ N   kf+NH   ],          [ 0   NK ]

give a subalgebra and a two-sided ideal with A=B⊕I. For example (NH)N⊂N and H(NH)⊂H, while KN=0 and (NK)N=0. They give I rad A=0 and I²=0. Thus as a B-bimodule I is the exterior tensor product of its left module with the one-dimensional right simple at f.

The corresponding multiplication restriction eB→Hom_(right R)(Be,R) is now an isomorphism, since its two components are the identity of R and the identification H=Hom_(right R)(N,R). Because R is Frobenius the target is isomorphic as a right B-module to the field dual of Be. Hence all the retained right projectives are injective. This proves the structural assertion.

If n=id(_A A) is finite and n≥2, use X=DA on the right. Any asymmetry descends in the same orientation from this split exterior square-zero extension to B by the [ordinary exterior-product theorem](../CLAIMS.md#75-one-finite-regular-dimension-for-an-exterior-tensor-product-of-modules). But B has at most one indecomposable right projective of infinite injective dimension, and [the last-projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md) excludes such a failure. Dimensions zero and one satisfy symmetry over every field. This proves the implication.
