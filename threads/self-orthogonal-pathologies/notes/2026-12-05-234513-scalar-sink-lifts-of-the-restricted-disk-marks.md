# Scalar sink lifts of the restricted disk marks

Date: 2026-12-05T23:45:13+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Let B be the complement of the two final sites in the complex disk of weight four. In the covariant diagram convention, Y_i is the restriction of its i-th ordinary mark. The [terminal resolution](2026-12-05-233221-single-sink-attachments-and-linear-tor-growth-on-the-disk.md) gives a common dimension vector v with [Y_i]=iv. It gives, for all positive indices,

    dim Hom_B(Y_i,Y_j)=ij,     dim Ext¹_B(Y_i,Y_j)=849ij,
    Extⁿ_B(Y_i,Y_j)=0 for n≥2.

Let N be any finite right B-module. Adjoining one scalar sink with incoming row N gives an ordinary triangular algebra A. A lift of Y_i is a diagram F_i=(Y_i,T_i,α_i) with a vector space T_i at the sink and a map α_i:N⊗_B Y_i→T_i. Write V=D_k N for the dual left B-module. Then gl.dim A=max(gl.dim B,1+id_B V) when N≠0. Indeed the old simple pairs compute the B extensions, the new sink simple is projective and, from an old simple S to the sink simple, Extⁿ_A is dual to Tor⁽ᴮ⁾ₙ₋₁(N,S) for n≥1. Testing all simple pairs gives the formula.

**The dimension at the sink.** For indecomposable F_i, the map α_i is surjective, since a vector-space complement to its image gives a sink summand and Y_i is nonzero. It follows that restriction embeds End_A(F_i) in End_B(Y_i). For any nonempty compatible collection of these lifts let t_i=dim T_i and r_i=dim Tor₁(N,Y_i). The derived Hom for triangular diagrams is the fiber of the difference of the two restriction maps

    RHom_B(Y_i,Y_j) ⊕ Hom_k(T_i,T_j) → RHom_k(N⊗ᴸ_B Y_i,T_j).

In degree one the map is an isomorphism if Ext¹_A(F_i,F_j)=Ext²_A(F_i,F_j)=0. Thus r_i t_j=849ij. In particular all t_j>0 and t_j/j is constant through the collection. It is a positive rational number and is an integer when the indices have greatest common divisor one.

Suppose a single indecomposable self-orthogonal F_i has t_i=ai for a positive integer a. Then [F_i]=i(v,a) and its endomorphism dimension equals its Euler square. This is a positive integer multiple of i². Since dim End_B(Y_i)=i², restriction must be an isomorphism. In degree zero the same fiber now gives an exact sequence

    0 → End_A(F_i) → End_B(Y_i) ⊕ End_k(T_i) → Hom_k(N⊗_B Y_i,T_i) → 0.

Comparing dimensions gives dim(N⊗_B Y_i)=t_i. Hence α_i is an isomorphism. Equivalently, F_i is the ordinary induced lift from B. All Tor of N on Y_i in degrees at least two also vanish. Indeed the fiber gives Extⁿ⁺¹_A(F_i,F_i)=Hom_k(Tor⁽ᴮ⁾ₙ(N,Y_i),T_i) for n≥2.

In this case r_i=849i/a. The Euler characteristic of N⊗ᴸ_B Y_i is i times the integer χ(N,v), by finite global dimension of B. Only degrees zero and one contribute, so

    χ(N,v)=a−849/a.

Thus a divides 849. Its only possible values are 1, 3, 283, and 849. This restriction applies to a single mark at any index with integral ratio t_i/i. In particular it applies to every member of a compatible family with coprime indices.

**The Yoneda map for an induced lift.** Let all the attachments under consideration be isomorphisms. Then restriction identifies all ordinary Hom spaces on the two sides. In particular it preserves indecomposability and distinct isomorphism classes. The cokernel of the degree-zero comparison vanishes because a map out of N⊗_B Y_i=T_i to T_j is already a sink map. In degree one the comparison is the map

    θ_ij : Ext¹_B(Y_i,Y_j) → Hom_k(Hom_B(Y_j,V), Ext¹_B(Y_i,V)),
    θ_ij(η)(f)=f_*η.

In fact T_j is naturally D_k Hom_B(Y_j,V), and the mixed term on a B-projective resolution P of Y_i identifies in each degree with Hom_k(Hom_B(Y_j,V),Hom_B(P,V)). In these coordinates the map is postcomposition. Thus Ext¹_A(F_i,F_j)=ker θ_ij and Ext²_A(F_i,F_j)=coker θ_ij. In degree n≥3 the same sequence gives Hom_k(Hom_B(Y_j,V),Extⁿ⁻¹_B(Y_i,V)). For id_B V≤2 the ambient algebra has global dimension at most three. Its induced lifts are mutually self-orthogonal precisely when each θ_ij is bijective and each degree-three group displayed above vanishes. A family using the dual of the first mark as row can be tested explicitly in the [evaluation calculation](2026-12-05-234513-evaluation-against-the-first-restricted-disk-mark.md).
