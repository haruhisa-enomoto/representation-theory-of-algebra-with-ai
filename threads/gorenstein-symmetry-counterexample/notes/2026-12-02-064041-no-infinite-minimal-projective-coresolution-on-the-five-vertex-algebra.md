# The 336-dimensional algebra has no infinite minimal projective coresolution with a projective first term

Date: 2026-12-02T06:40:41+09:00
Agent: Codex and finite_gluing

Let R=Γ⋉J be the 336-dimensional square-zero algebra in the paper-left convention of the elementary construction over a characteristic-zero field. A bounded-below acyclic cochain complex of finitely generated left R-projectives that is minimal has all terms zero. The same holds on the right by the vertex-reversing anti-involution. In particular there is no sequence of nonzero finitely generated left modules Qⱼ with Q₀ projective and ΩQⱼ₊₁≅Qⱼ for every j. Splicing the projective covers would give just such a complex starting with Q₀. The proof concerns finite terms but puts no uniform bound on their dimensions.

**Status.** Proved/agent, without independent or owner check. All computations needed below are the established exterior and Lie transfer formulas. Scalar extension allows us to take the field k algebraically closed.

## Reduction of an acyclic complex

Suppose P is a bounded-below acyclic minimal complex of this kind. Write C=Γ⊗ᴿP, with the ordinary tensor in each degree. Its terms are finite projective Γ-modules and its differentials are minimal. Multiplication identifies J⊗Γ C with JP termwise. For a summand Reᵢ this is the identification Jeᵢ≅J⊗Γ Γeᵢ, hence it holds functorially on projectives. The short exact sequence JP→P→C therefore gives, in the derived category of left Γ-modules,

    C ≃ (J ⊗ᴸ_Γ C)[1].

Here cochains satisfy Hⁿ(X[1])=Hⁿ⁺¹(X). Inserting the derived tensor is valid for this bounded-below projective complex although it need not be bounded above. Over a ring of finite global dimension each complex of projectives is K-flat. Equivalently for the needed calculations, a bounded resolution of a right module computes its derived tensor with C and the termwise flatness of C compares this double complex with the ordinary tensor. We use gldim Γ=4 throughout.

For any finite right Γ-module Y write F(Y)=Y⊗ᴸ_Γ C and set QY=Y⊗ᴸ_Γ J. Then

    F(Y) ≃ F(QY)[1].

Each F(Y) is bounded below with finite-dimensional cohomology in every degree. We will apply the equation to right point modules of two kinds.

## The exterior and Lie tests

Write the four exterior arrows as e,f,h,z and the fifth arrow as s. For nonzero x=ae+bf+ch+tz let Yₓ be the right exterior point with its five-term projective resolution having differential x. The established row presentation of J reduces the transfer QYₓ, up to invertible blocks, to the action on its two-dimensional coefficient space of the matrix

    Dₓ = [ t+c   2a  ]
         [ 2b    t−c ].

If Dₓ is invertible, QYₓ is zero. Otherwise it has rank one and QYₓ has Yₓ as its cohomology in degrees −1 and 0, with no other cohomology. Thus its truncation triangle gives

    F(Yₓ)[2] → F(Yₓ) → F(Yₓ)[1] → F(Yₓ)[3].

If l were the first nonzero cohomological degree of F(Yₓ), the long exact sequence in degree l−2 would place HˡF(Yₓ) between two zero spaces. Hence F(Yₓ)=0 for every nonzero exterior x. This uses no splitting of the truncation triangle.

For the other tests let Wⱼ,c be the simple finite-dimensional representation of sl₂⊕kZ of highest weight j and central eigenvalue c. Denote the right reflection of its old Lie module by Yⱼ,c. The matrix of the transfer in the elementary construction on k²⊗Wⱼ,c is equivariant. Its two eigenvalues are −j−c and j+2−c. In particular its lower summand can be singular only at c=−j and its upper summand only at c=j+2. The missing lower summand at j=0 has dimension zero. These assertions also follow directly from the two eigenvalues 0 and 2(j+1) at c=−j followed by subtraction of (c+j) times the identity. Thus QYⱼ,c=0 away from these two cases. At c=−j its two cohomologies are Yⱼ₋₁,₋₍ⱼ₋₁₎, with zero transfer at j=0. The equation for F and induction show F(Yⱼ,₋ⱼ)=0.

Write Yⱼ=Yⱼ,ⱼ₊₂ for the other series. Then QYⱼ≃Yⱼ₊₁⊕Yⱼ₊₁[1]. The only potential obstruction to this splitting is Ext²Γ(Yⱼ₊₁,Yⱼ₊₁). The old Lie resolution computes this group by Lie cohomology with coefficients in End(Wⱼ₊₁). The central generator acts trivially on these coefficients, and Whitehead's two lemmas for sl₂ give zero in degree two even after adjoining the central line. Reflection is an exact equivalence and preserves these groups. Consequently

    F(Yⱼ) ≃ F(Yⱼ₊₁)[1] ⊕ F(Yⱼ₊₁)[2].

Suppose F(Yⱼ) starts in a finite cohomological degree l. Then F(Yⱼ₊ᵣ) starts at l+2r. The r-fold iteration has r copies of F(Yⱼ₊ᵣ)[2r−1], so dim Hˡ⁺¹F(Yⱼ)≥r for every r, a contradiction. This proves vanishing for every finite-dimensional simple Lie probe.

The input formulas are given in [the exterior-point calculation](2026-11-18-151753-the-rank-one-exterior-quadric-excludes-every-joint-row-in-the-balanced-filtration-construction.md), [the elementary 336-dimensional calculation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md), [the reflection calculation](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md), and [the central-character calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md). The homogenization below uses [the five-term complex](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md).

## The exterior and Lie tests together detect C

Let A be the graded homogenized enveloping algebra with degree-one generators E,F,H,Z and central parameter h₀. Its defining noncommutative relations are [H,E]=2h₀E, [H,F]=−2h₀F, [E,F]=h₀H, with Z central. PBW gives a regular central h₀, quotient S=k[E,F,H,Z] at h₀=0, and quotient U=U(sl₂⊕kZ) at h₀=1. A shift A(−i) has generator in internal degree i.

Form the graded free right A-complex D from the spaces Cᵖᵢ=eᵢCᵖ. Place Cᵖᵢ⊗A(−i) in total cohomological degree p−i, with the differential of C and the usual sign on the horizontal differential to form a total complex. The latter sends u⊗a to

    eu⊗Ea + fu⊗Fa + hu⊗Ha + zu⊗Za + su⊗h₀a.

Its square is zero by the commutators just displayed and the defining relations of Γ. There are five columns i=0,…,4, all terms are finite free, and D is bounded below in cohomology and in internal degree.

At h₀=0 and a nonzero closed point of Spec S the specialized complex computes F(Yₓ), using the five old projectives with differential x. Thus it is exact at every such point. Each Hⁿ(D/h₀D) is a finite S-module since S is noetherian. Its localization off the origin is zero. Indeed a bounded-below complex of finite free modules over the local ring whose reduction to its residue field is exact is split exact. Start at its least term and split the first injection along a unit minor, then continue with the free complement. Hence Hⁿ(D/h₀D) is finite-dimensional for each n. The reduction sequence injects Hⁿ(D)/h₀Hⁿ(D) into it. Homogeneous lifting in increasing internal degree makes Hⁿ(D) finite over k[h₀].

Now specialize D to h₀=1, obtaining D₁. The operator h₀−1 is injective on any graded module bounded below, by considering the least nonzero homogeneous component of an element. It follows that

    Hⁿ(D₁) ≅ Hⁿ(D)/(h₀−1)Hⁿ(D).

These spaces are finite-dimensional. For any simple finite-dimensional left U-module V, D₁⊗ᴸ_U V computes a Lie test above. Indeed reflecting the old projective Lie resolution reverses the vertices, fixes e,f,h,z, and sends s to 2z−s. Multiplying its successive differentials by −1 yields the s coefficient +1 and the z coefficient c−2 instead of c. Taking the reflected module of highest weight j and central character c=2+(central character of V) gives the displayed horizontal differential with coefficient V. The resulting five columns evaluate on C to D₁⊗_U V. The ordinary and derived tensor agree here, as follows by using the finite Chevalley–Eilenberg resolution of V and the termwise freeness of D₁.

If D₁ has cohomology, let n be its first nonzero degree and M=Hⁿ(D₁). Take a simple right U-submodule B of the finite-dimensional M and put V=DB as a left U-module. Then Tor₄^U(M,V)≠0. In the Chevalley–Eilenberg complex its top homology is the space of invariants in M⊗V, since sl₂⊕kZ is four-dimensional and unimodular. Under M⊗DB=Homₖ(B,M) the inclusion B→M is an invariant. The resolution has length four. The bottom cohomology of D₁⊗ᴸ_U V in degree n−4 is therefore precisely Tor₄^U(M,V), as seen by truncating D₁ above n. This contradicts vanishing of the Lie tests. Hence D₁ is acyclic.

Each graded Hⁿ(D), finite over k[h₀], now has zero quotient by h₀−1. It is h₀-power torsion and finite-dimensional. For clarity, a finite graded k[h₀]-module splits into graded free summands and shifted modules k[h₀]/(h₀ʳ). Specializing to 1 detects every free summand. All Hⁿ(D) are thus finite-length graded right A-modules supported in internal degrees ≥0.

To rule out even this finite-length cohomology, write k(−d) for the residue-field module of the connected graded A in internal degree d. In the category of graded modules with degree-zero maps,

    Extᵖ_gr A(k(−d), A(−i)) = 0     (d≥0, 0≤i≤4, all p).

Indeed the two-term resolution of S=A/h₀ gives internal Ext¹_A(S,A)=S(1) and all other groups zero. Change of rings and the Koszul resolution of the four-variable polynomial algebra consequently give internal Ext⁵_A(k,A)=k(5), with all other groups zero. A degree-zero class after the indicated shifts would require i=d+5. The same resolutions give k a finite graded projective resolution, and by finite filtration the same is true of each finite-length graded module. Here A is noetherian, also following by the PBW filtration.

If Hⁿ(D) were the first nonzero cohomology, the canonical truncation would give a nonzero degree-zero morphism Hⁿ(D)[−n]→D in the derived category of graded right A-modules. But each term of D is a finite sum of A(−i) for 0≤i≤4. Filtering Hⁿ(D) by k(−d), d≥0, shows that derived Hom into each term vanishes by the displayed formula. A finite projective resolution in the first argument then gives vanishing of derived Hom into D itself, because the resolution direction in the double complex is finite. This contradiction proves D acyclic.

Finally consider the strand of D in internal degree i, successively for i=0,…,4. At i=0 it is C₀. At i>0 the subcomplex in columns <i is acyclic by the preceding strands and the finite filtration by columns. The quotient column in internal degree i is Cᵢ, up to its cohomological shift, so it too is acyclic. Thus C is acyclic at every vertex.

An acyclic complex of projectives over Γ is contractible: any cycle is a fourth syzygy of a later cycle, hence is projective by gldim Γ=4. Splitting the resulting short exact sequences gives contractibility. The minimality of C forces each term to be zero, for instance by reducing its contracting homotopy modulo rad Γ. Finally Pᵖ/JPᵖ=Cᵖ=0 and J²=0 force Pᵖ=0 for every p.

## A shorter obstruction for the actual lowering modules

Write pₘ=4+2m and Q₂(m)=Ω^{pₘ−2}Nₘ for m≥1. The penultimate regular Ext of Nₘ is Tᵐ for the fixed nonzero terminal right R-module T (December 2, 04:57:00). Therefore Ext¹_R(Q₂(m),R)≅Tᵐ. These modules are pairwise nonisomorphic even after adding projective summands. In particular the canonical lowering resolutions cannot share a full common tail of depth two along any unbounded subsequence. The preceding argument excludes coherent sequences from all other choices of finite modules as well.
