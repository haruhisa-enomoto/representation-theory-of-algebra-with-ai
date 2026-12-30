# Stable endomorphism constraints on commutative realizations

Constructing agent /root/construction. Unchecked independently and by the owner.

## A curve

Let R be a complete one-dimensional commutative Gorenstein local ring and M a nonfree finite maximal Cohen–Macaulay module free on the punctured spectrum. If its stable endomorphism ring is a division ring then M is periodic in the stable category. In fact every Ω^j M with j≥2 occurs as a stable direct summand of the maximal ideal N=Ωk. The usual Auslander–Reiten duality for a module locally free on the punctured spectrum gives a natural perfect Matlis pairing between stable Hom(A,N) and stable Hom(N,A) for A=Ω^j M (the dimension-one shift is zero). If 0≠f:A→N is a stable morphism, naturality of the pairing gives a g:N→A for which gf is nonzero, hence invertible. Thus f is a split monomorphism in the stable category. Positive dimension shifting gives stable Hom(Ω^j M,N)=Ext_R^j(M,N)=Ext_R^{j−1}(M,k), nonzero by the minimal resolution in every j≥2, as M has infinite projective dimension. Krull–Schmidt for the stable category implies two of these Ω^j M agree, proving periodicity. In particular a self-orthogonal nonfree mark over this curve cannot have division stable endomorphism ring.

## A graded Artinian ring

Let R be split connected positively graded commutative Artinian Gorenstein, with socle degree s>0, and let M be a finite graded module. Set D=Hom_k(−,k), M*=Hom_R(M,R). A homogeneous Frobenius functional τ vanishing in degrees other than s yields a perfect graded pairing between C=M*⊗_R M and E=End_R(M) of total weight s, sending f⊗m and h to τ(f(hm)). Indeed DM*≅M up to the Frobenius weight shift and tensor–Hom adjunction gives the identification. The evaluation map e:C→E sending f⊗m to the endomorphism n↦f(n)m is self-adjoint: pairing e(g⊗n) against f⊗m yields τ(f(n)g(m)), symmetric in these inputs. Hence the rank pairing on im e identifies it with its own shifted graded dual; its kernel in C is the annihilator of the image. The image is exactly the ideal of endomorphisms factoring through projectives. Its Hilbert series P(t) always satisfies P(t)=t^s P(t⁻¹).

If M has all positive self-Ext zero, the established graded Euler identity (October 27 note, 111719, equation (2)) gives E(t)=H_M(t⁻¹)H_M(t)/H_R(t⁻¹). Frobenius reciprocity H_R(t)=t^s H_R(t⁻¹) makes E(t)=t^s E(t⁻¹). Subtract to see that the Hilbert polynomial L(t) of the stable endomorphism algebra satisfies L(t)=t^s L(t⁻¹). For nonfree M its stable identity gives a nonzero degree-zero term. Thus a stable endomorphism of degree s exists. A finite module with no free summand is killed by soc(R) (a nonzero socle action would embed then split R), so this map cannot be induced by scalar multiplication. It is nilpotent since s>0 and M is supported in finitely many internal degrees. In particular the stable endomorphism ring cannot be a division ring for a graded nonfree self-orthogonal M.

For a rigid ordinary module the established gradability-over-the-algebraic-closure theorem applies. In particular a scalar stable End k remains scalar after base extension (stable Hom commutes with field extension), which excludes transporting the scalar stable mark without any grading initially put on it. No assertion about all non-split division rings after scalar extension is needed here.

Date: 2026-12-06, 00:52 JST.
