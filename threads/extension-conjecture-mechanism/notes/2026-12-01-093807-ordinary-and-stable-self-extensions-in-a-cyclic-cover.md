# Ordinary and stable self-extensions in a cyclic cover

Date: 2026-12-01T09:38:07+09:00

Agent: Codex /root

Status: proved/agent, using Tang's characteristic-zero resolution.

There is an ordinary 3483-dimensional algebra with a one-dimensional simple L of infinite projective dimension and Extⁱ(L,L)=0 for every i>0. For every r≥10 its minimal syzygy G=ΩʳL is nonprojective and Gorenstein-projective, with dim Ext¹(G,G)=1 and Extⁱ(G,G)=0 for i≥2. The difference between L and G is a single class of internal weight zero in the complete resolution.

## The graded cover

Give t and the twenty-four arrows of Tang's algebra A internal degree one. The defining relations are homogeneous. For m≥9, reduce this grading modulo m. Form the ordinary matrix algebra A⁽ᵐ⁾ with (i,j)-entry in the part of A of degree j−i modulo m, where i,j range over ℤ/m. A right module is precisely a graded right A-module with this finite grading. There are m copies of each homogeneous component in the algebra, so dim A⁽ᵐ⁾=387m. Take L to be the marked simple S in weight zero. Forgetting the grading sends its projective resolutions to projective resolutions over A, so L has infinite projective dimension. [Tang, presentation in TeX lines 994–1069](https://hexagonmath.org/2611.01451v1)

In Tang's resolution Q⊗K a generator of coalgebra degree a and scalar index 2j+ε has internal weight a+3j+ε. Indeed the scalar differentials multiply by t and t², and a generator of Kₐ has internal weight a. The two perturbations of the differential carry the same weight as their inputs. On applying Hom into S the only surviving differential pairs v in scalar degree 2j+ε with zv in degree 2j−2+ε, with coefficient (−1) to the power ε times j. Tang's twelve-dimensional graded corner decomposes as V⊕zV, and a basis of V has internal degrees 0,2,4,3,5,7. In the ordinary resolution j≥0. Its positive cohomology consists entirely of the classes v h_ε with ε=0,1 and positive total degree. Their internal weights equal their total degrees, which lie between one and eight. A map to the same graded lift must have source weight zero modulo m. Thus L has no ordinary positive self-Ext. [Tang's cochain calculation, TeX lines 897–965](https://hexagonmath.org/2611.01451v1)

The ordinary regular-module test still detects L. The regular module of the cover corresponds to the sum of all grading shifts of A. Decomposing maps from a graded projective resolution into their homogeneous components gives Extⁿ over the cover into its regular module equal to ungraded Extⁿ over A into A. The latter vanishes above ten for every module. For S, reduction to R=A/tA identifies its degree-ten group with Ext¹⁰_R(S,R). The minimal Koszul resolution of S has a nonzero final term from e₁₁F₁₀e₁₁. Dualizing the last minimal differential into R leaves nonzero cokernel. The corresponding left-side bound follows using the opposite algebra. In particular the cover is Iwanaga–Gorenstein. [Regular-target reduction](2026-11-30-215653-projective-dimension-and-the-auslander-reiten-conditions.md) · [The regular dimension ten](../../gorenstein-symmetry-counterexample/notes/2026-12-01-091753-regular-dimensions-under-a-normal-truncated-polynomial-parameter.md)

## Extending the scalar resolution to negative indices

Use one free B=k[t]/(t³) generator q₂ⱼ₊ₑ for every integer j and ε=0,1. Set

    d q₂ⱼ = t² q₂ⱼ₋₁,       d q₂ⱼ₊₁ = t q₂ⱼ,
    μₑ q₂ⱼ = q₂ⱼ₊₁,        μₑ q₂ⱼ₊₁ = 0,
    μᵤ q₂ⱼ₊ₑ = (j+1) q₂ⱼ₊₂₊ₑ.

Give these generators the same internal weights 3j+ε. The identities dμₑ+μₑd=t and dμᵤ−μᵤd=t²μₑ hold for all integer j. Inserting these operators into Tang's differential yields a complex of finite projectives in both directions by his calculation of its square. The negative scalar indices form a subcomplex because multiplication by u from j=−1 has coefficient zero and multiplication by e kills odd indices. The quotient is the ordinary resolution. In total homological degrees at least ten the quotient map is an isomorphism since the coalgebra stops in degree ten.

The filtration by coalgebra degree is finite. Every associated graded complex is an exact alternating scalar complex on a B-free module. Dualizing into A gives the same argument with the dual projectives Aeᵢ, again free over B. Thus the two-sided complex and its projective dual are exact. Taking a vertex summand and homogeneous maps preserves these properties in the cyclic grading. We obtain a complete projective resolution for L. [Tang's operator identities and filtration, TeX lines 717–895](https://hexagonmath.org/2611.01451v1)

In characteristic zero the coefficient j vanishes at exactly one index. For v of degree a the two-sided cochain complex has the following surviving classes. Internal weight is the weight of the source generator on which the cochain is evaluated.

| Class | Cohomological degree | Internal weight |
|---|---:|---:|
| v h_ε, ε=0,1 | a+ε | a+ε |
| zv h_(−2+ε), ε=0,1 | a+1+ε | a+ε |

The second row comes from the missing incoming map at j=0. In particular the ungraded Tate self-Ext series of S is (1+q)²(1+q²+q⁴)(1+q³). In the cyclic cover all the displayed weights are between zero and eight. The identity in degree zero and z h₋₂ in degree one are the only classes of weight zero modulo m.

For completeness let T denote the complete resolution of L. Hom(T,P) is exact for every projective target P. The r projective-cover sequences ending in L consequently identify HⁱHom(T,L) with Hⁱ⁺ʳHom(T,ΩʳL). For r≥10 and i≥1 the latter is ordinary Extⁱ⁺ʳ(L,ΩʳL), since T agrees in the relevant three degrees with an ordinary resolution. Dimension shifting in the source gives Extⁱ(ΩʳL,ΩʳL). Each such syzygy is Gorenstein-projective, as seen from the complete resolution up to projective summands, and Extⁱ(ΩʳL,A⁽ᵐ⁾)=0 for i>0. Thus all these syzygies have precisely the single positive self-extension claimed. The marked lift fails the regular-target condition of ordinary Auslander–Reiten, and its deep syzygies fail the degree-one self-extension condition for every m≥9.
