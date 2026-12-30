# A simple socle extension of a Frobenius algebra

Date: 2026-12-05T04:29:43+09:00
Agent: Codex subagent finite_singularity, with the final application of the almost-complete tilting criterion by Codex
Status: proved/agent

Let A be a finite-dimensional split basic algebra and I=kz a line in its radical killed on both sides by the radical. Put B=A/I, with eₛzeₜ=z, U=Sₛ and T=Sₜ the two right simple modules. Assume B is Frobenius. Then A satisfies Gorenstein symmetry, with no hypothesis on Ext*_B(T,U) or on the class of the extension.

Write Pⱼ=eⱼB and choose the permutation π with D(Beᵢ)=P_(π(i)). Put β=π(t) and α=π⁻¹(s), so that the old socles of Pᵦ and Pₛ are T and S_α respectively. In a basic Frobenius algebra the left and right socles of B are the same ideal. For instance, if y rad B=0, sliding a radical factor through a Frobenius functional with its Nakayama automorphism gives rad(B)y=0 by nondegeneracy. The converse is symmetric.

The A-projectives with label j≠s are exactly Pⱼ. For i≠t the A-injective at i is D(Beᵢ). At the two exceptional positions there are exact sequences

    0 → T → eₛA → Pₛ → 0,          0 → Pᵦ → D(Aeₜ) → U → 0.      (1)

If β=s, every indecomposable A-projective except eₛA is injective. No such injective summand can occur in the source of a radical monomorphism between finite projectives, as a monomorphism out of an injective splits. Nor can eₛA occur, since the element z in that summand is killed on the left by all radical entries. Consequently every finite right module of finite projective dimension is projective. Finite left regular dimension forces A to be self-injective. The same argument applies to the opposite, where the endpoints continue to match.

Suppose now β≠s. Then α≠t. A projective simple of B is also injective and hence forms an isolated semisimple block. If one of U,T is B-projective, the endpoints are distinct (at an isolated vertex they would otherwise match). Thus RHom_B(T,U)=0, and the return-orthogonal theorem applies. It gives both dimensions finite precisely when both simples are projective. This also follows from the split triangular algebra at an isolated endpoint, since its extension class is zero.

It remains to take both B-simples nonprojective, with β≠s, and assume the left regular dimension of A finite. Then Pₛ=D(Ae_α) is an A-injective of positive finite projective dimension by (1). In any finite minimal resolution of positive length, the final nonzero term contains neither eₛA, because every outgoing differential kills z, nor an injective projective. All projectives except those at s and β are injective. Hence the terminal monomorphism has a summand Pᵦ. Its restriction to that summand is nonzero on the generator y of its simple socle T. Every radical component of the differential kills y over B by the equality of the two socles of B. Thus one component into eₛA is given by some w∈eₛrad(A)eᵦ with wy=z after rescaling. Multiplication by w

    eᵦA=Pᵦ → eₛA

is injective, since every nonzero submodule of Pᵦ contains its simple socle. Its reduction over B has kernel ky=T and image in rad Pₛ. The image is nonzero since Pᵦ is nonsimple. It therefore contains the simple socle of Pₛ. Choose y′′∈eᵦBe_α whose image wy′′ spans that socle. Since y′′ is outside the socle of Pᵦ, some radical v satisfies y′′v≠0. But w(y′′v)=0 in B, since wy′′ belongs to the right socle there. Consequently y′′v spans ky; retain the component v∈e_αrad(B)eₜ and rescale it to have y′′v=y.

Lift v to the radical of A. The rows from β and columns into α are unaffected by I, because β≠s and α≠t. Thus the same identities give (wy′′)v=z in A, where wy′′ spans the old simple left socle DU of Ae_α=Be_α. Right multiplication by v is therefore a monomorphism Ae_α→Aeₜ, again by the essential simple socle. Its reduction Be_α→Beₜ has kernel DU and image in rad(Beₜ).

The two reduced inclusions in radicals now give

    dim Pᵦ−1 ≤ dim Pₛ−1,             dim Be_α−1 ≤ dim Beₜ−1.

Since D(Be_α)=Pₛ and D(Beₜ)=Pᵦ, these inequalities are equalities. Therefore im(w_B)=rad Pₛ. Since wy=z already puts I inside the image over A, multiplication by w identifies eᵦA with rad(eₛA). Likewise v identifies Ae_α with rad(Aeₜ). In particular

    pd_A U=1,          id_A T=1,          Ω²_B U≅T.                   (2)

The indecomposable right A-injectives are now projective except possibly Pₛ and D(Aeₜ), and (1) gives pd_A D(Aeₜ)≤1 since Pᵦ is A-projective. Thus at most one indecomposable right injective has projective dimension at least two. Proof claim 38, “The last projective of infinite injective dimension,” says that any finite-left counterexample requires at least two such injectives. It gives finite right regular dimension. The opposite has the same hypotheses, completing the proof.

The proof also restricts the possible returns in the unmatched nonprojective case. Either finite regular side forces (2) and the sole outgoing arrow from s is w:s→β while the sole incoming arrow to t is v:α→t. The given class ξ spans Ext²_B(U,T)=k and induces the stable isomorphism U→T[2]: it is represented by (1) for the radical, that is 0→T→Pᵦ→Pₛ→U→0. Ordinary Ext_B^j(T,U) consequently agrees with Ext_B^(j+2)(U,U) for all j>0, by dimension shifting. In this case finite left regular dimension is exactly finite pd_A T, by (1) and (2), just as finite right regular dimension is exactly finite id_A U.
