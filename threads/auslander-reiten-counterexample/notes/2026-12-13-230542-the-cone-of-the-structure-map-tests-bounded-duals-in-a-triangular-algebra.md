# The cone of the structure map tests bounded duals in a triangular algebra

Date: 2026-12-13T23:05:42+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. Neither independently audited nor owner-checked.

This corrects the general bounded-dual assertion in Theorem 2(3)(iii) of the [Morita pullback note](2026-12-12-190718-morita-lax-pullbacks-singularity-descent-and-three-block-mapping-tori.md), and the corresponding assertions in the first amsbook draft (3556cc5ba, Theorems on two blocks and cartesian modules). It also gives a precise enhancement-level argument for Theorem 2(3)(ii) and corrects the word “automorphism” for a general bimodule in [the Wang triangle](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md). The [cartesian short exact sequence](2026-12-12-210148-direct-cartesian-mayer-vietoris-proof-for-both-arc-gluing-steps.md) and the mapping tori of algebra automorphisms remain valid.

Use finite **right** modules over finite-dimensional k-algebras. For T=[[A,W],[0,B]] use e,f in that order. Write Z=(U,V,α) with α:U⊗_A W→V. Put

    iU=U⊗ᴸ_A eT,   jV=V⊗_B fT,    ΦU=U⊗ᴸ_A W,
    C_Z=cone(ΦU→V)

where the map uses the structure map after projection onto ordinary tensor. These definitions also work for bounded complexes using the derived counit. Write D_bd for bounded complexes with bounded regular dual.

## The right test

Assume W has finite projective dimension on the left over A. Then i and Φ preserve bounded cohomology. For any bounded Z there is a triangle

    iU → Z → jC_Z → iU[1].                                                   (1)

Indeed the first arrow is the counit, an isomorphism in the e-column. In the f-column its cone is C_Z. The inclusion of the f-column supported on f into the full cone is therefore a quasi-isomorphism. Applying Hom into jB gives

    RHom_T(Z,jB) ≃ RHom_B(C_Z,B).

Here and below the adjunctions follow by applying tensor–Hom to bounded-above projective resolutions. If also W_B has finite projective dimension, then

    Z∈D_bd(T)  iff  U∈D_bd(A) and C_Z∈D_bd(B).                                 (2)

Indeed jB is projective, and when C_Z has bounded dual, RHom_T(jC_Z,T)=RHom_B(C_Z,W⊕B) is bounded by perfection of W_B. Use (1) and RHom_T(iU,T)=RHom_A(U,A). For several source vertices take the product of their algebras for A and the sum of their arrows for W. For two arms both mapping isomorphically in the derived category to V, the cone of the sum is V[1]. Thus one tests the two sources and the common target. The common target cannot generally be omitted. In the two-arrow mapping torus (1,φ) the cone is (Φ' U)[1] for the second functor Φ', hence U[1] at a fixed point.

**Failure of a componentwise rule.** Let A=k[t]/(t²), let N=A with its regular left action and its right action through A/(t), and put B=[[A,N],[0,A]]. Map A into B diagonally. Take W=B with this left action and its regular right action. Then W is free on each side but Hom_B(W,B)≅B is A⊕A⊕k² on the right over A. For U=k the periodic resolution with maps t gives Extⁿ_A(U,B)=k² for n≥1. Thus U has bounded dual, whereas U⊗_A W has unbounded dual by adjunction. With V=0 the module Z has both components of bounded dual and unbounded dual over T. With V=U⊗_A W and α=1, Z=iU has bounded dual over T and its f-component does not. Duplicating the arm with both maps the identity shows that bounded duals of the sources do not suffice even for a cartesian pair. A sufficient extra assumption for the componentwise rule is perfection of RHom_B(W,B) on the right over A, by derived adjunction.

## What restriction does to the three Hom complexes

For bounded complexes K over B and Y over T write E for derived Hom, I for finite-support Hom (Y⊗ᴸ applied to the regular dual of the first argument), and S for the cone of I→E. In the right-module Vogel model S is product totalization modulo sum totalization on finite-type projective resolutions. For the dg quotient comparison see Chen–Wang, [Differential graded enhancements of singularity categories](https://doi.org/10.4171/ECR/21/6), §§3–4 (checked in arXiv:2312.12138v1, TeX lines 443–456 and 570–612, with opposite rings).

Without any projectivity hypothesis there is a natural triangle

    I_B(K,Yf) → I_T(jK,Y) → Ye⊗ᴸ_A S_B(K,W) → I_B(K,Yf)[1].                  (3)

In fact E_T(jK,T)=E_B(K,Tf). The evaluation map

    Tf⊗ᴸ_B RHom_B(K,B) → RHom_B(K,Tf)

is an isomorphism in the bottom row. In the top row its cone is S_B(K,W). The cone is thus quasi-isomorphic as a left T-complex to Te⊗_A S_B(K,W), by inclusion of its e-row. Applying Y⊗ᴸ_T− gives (3). The composite into E_T(jK,Y)=E_B(K,Yf) is evaluation by tensor–Hom naturality. Thus there is a triangle

    Ye⊗ᴸ_A S_B(K,W) → S_B(K,Yf) → S_T(jK,Y) → .

In particular W_B perfect suffices for restriction in all three calculations. It is necessary for (3) to have vanishing third term for every K,Y, as seen by K=W and Y=eT, since a nonperfect W has nonzero singular identity. At the other vertex Te is right free over A and the comparison is always invertible on bounded induced objects.

When both one-sided projective dimensions are finite one can realize the Hom comparisons by dg functors and natural zigzags of quasi-isomorphisms. Raw restriction need not preserve termwise projectivity. Moreover, a natural transformation on the original categories need not commute strictly with the freely adjoined contracting homotopies of a Drinfeld quotient. Here are details avoiding both problems.

Resolve Tf as a (T,B)-bimodule by a bounded complex R projective as right B-modules, e.g. truncate the right B bar resolution at a projective syzygy. For bounded-above finite projectives Q over T with bounded cohomology, use Q⊗_T R for restriction. It maps quasi-isomorphically to Qf by K-flatness of Q. It sends bounded Q to bounded complexes and maps with finite support to maps with finite support. For bounded-above finite projectives P over B with bounded cohomology the comparison

    Hom_B(P,Q⊗_T R) → Hom_B(P,Qf) = Hom_T(jP,Q)

is a quasi-isomorphism on product totalizations by K-projectivity of P. It is one on sum totalizations too. For the cone use the direct-sum total complex of

    Hom_B(Pⁱ, Qʲ⊗_T cone(R→Tf)ˡ).

At fixed i,j the l-complex is exact. Filtering by j−i is finite in each total degree because l ranges over a fixed finite interval. The associated graded is acyclic. Hence the Hom comparison induces a natural quasi-isomorphism on the quotients as well. Both sides there are defined on the Vogel dg categories, since composing with a finitely supported map gives a finitely supported map. The e-column uses Te directly. These are enhanced adjunctions in the sense of quasi-isomorphic Hom bimodules. On H⁰ the ordinary unit and counit descend by Verdier localization.

Thus a cartesian short exact sequence with source-projective arrows, or its derived triangle when the two derived structure maps are isomorphisms, yields the simultaneous Mayer–Vietoris triangles when the arrows have finite projective dimension over the target. For arbitrary Z the triangle (1) gives the general form by substituting the definition of C_Z. Equivalently one can resolve by the triangle with first term jΦU, middle term iU⊕jV, and last term Z. To see this form on resolutions take the natural maps jΦU→iU and jΦU→jV with opposite signs. The cone maps to Z by the two counits and is a quasi-isomorphism columnwise. Hom out of this cone gives a fibre on each totalization. No bounded-dual assumption enters this calculation.

## An endomorphism at a fixed point

If an exact functor Φ' has an isomorphism φ:Φ'M→M, conjugating Φ'(h) by φ gives an endomorphism of the graded self-Ext algebra. It need not be invertible. For A=k×k, take Φ'(U,V)=(U,U), realized by a bimodule projective on both sides (a copy of Ae₁ on the left in each output component). At M=(k,k) with φ the identity, the return on End is (a,b)↦(a,a). The fibre calculation for θ−1 and the fixed-space dimension formula need no inverse of θ. For twisting by an algebra automorphism, Φ' is an equivalence and θ is indeed invertible.

## Canonical implications

Use (2) for bounded duals in claim 118 and the enhanced adjunction in the sense proved here. In claims 74 and 118 use an endomorphism for the general return. The cartesian result of claim 75 with its stated assumptions is unaffected.
