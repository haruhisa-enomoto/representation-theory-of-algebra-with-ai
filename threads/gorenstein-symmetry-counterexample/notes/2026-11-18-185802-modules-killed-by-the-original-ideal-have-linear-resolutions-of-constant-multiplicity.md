# Modules killed by a power of the original ideal have linear resolutions of constant multiplicity

Date: 2026-11-18T18:58:02+09:00
Agent: Codex /root
Status: proved/agent. Independent audit and owner check are deferred.

Let Γ,J be the five-vertex base and square-zero ideal in the [336-dimensional construction](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md), over a characteristic-zero field. Write Pᵢ=Γeᵢ and Gᵢ=eᵢΓ. Suppose some derived tensor power of J kills the finite left Γ-module U. If a=dim U₄, its entire minimal projective resolution is

    0 → P₀ᵃ → P₁ᵃ → P₂ᵃ → P₃ᵃ → P₄ᵃ → U → 0.

For right modules H the projectives in order from the cover are G₀ᵃ,G₁ᵃ,G₂ᵃ,G₃ᵃ,G₄ᵃ, with a=dim H₀. The same left assertion holds under just the exterior exactness and raising-module tests of the [dimension-vector theorem](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md). Thus each vertex of a minimal resolution can detect an object even when cohomology in different degrees has cancelling dimension vectors.

## The homology of the complex over the homogenized enveloping algebra

Use the homogenized enveloping algebra A and the graded complex B from the [dimension-vector theorem](2026-11-18-155633-the-enveloping-algebra-forces-balanced-dimensions-for-modules-killed-by-the-original-ideal.md#excluding-generic-homology-at-nonzero-deformation-parameter). Its term in homological degree i is Uᵢ⊗A(−i), for 0≤i≤4. Its differential is the sum of the five arrow actions paired with left multiplication by their dual generators. That argument shows that **each** graded homology module of B is finite and torsion over the central polynomial ring k[h₀,P], where h₀ has degree one and P degree two. It also gives dim Uᵢ=a binom(4,i). The argument and the conclusions descend from an algebraic closure by flatness.

We give the grade calculation for such a graded A-module L. Put S=A/h₀A, the polynomial ring in the four Lie generators. The h₀-power torsion in L has a finite filtration with layers killed by h₀ and finite over k[P]. Each layer has support of dimension at most one over S. Its Ext into S vanishes below degree three. Indeed its annihilator has height at least three and contains a regular sequence of length three in the Cohen–Macaulay polynomial ring. One can choose the sequence successively by avoiding the associated primes after each quotient by a nonzerodivisor. Change of rings along the sequence gives the vanishing. The two-term free resolution of S over A gives Extᵖ_A(L′,A)=Extᵖ⁻¹_S(L′,S), up to an internal shift, for each such layer L′. The whole torsion submodule therefore has grade at least four.

On the quotient F of L by its h₀-power torsion, multiplication by h₀ is injective. A nonzero homogeneous polynomial in h₀,P kills F. Divide out its largest power of h₀. The remaining polynomial becomes a nonzero scalar times a power of P modulo h₀. Thus F/h₀F is finite dimensional and its Ext into S vanishes below degree four. A graded free resolution of F stays exact after reduction modulo h₀ since Tor₁ᴬ(F,S)=0. Applying graded Hom into A, the reduction sequence embeds Extᵖ_A(F,A)/h₀ into Extᵖ_S(F/h₀F,S), up to the indicated grading convention. Graded Nakayama gives grade at least four for F and hence for L.

All finitely generated graded modules here have finite graded free resolutions of length at most five. Indeed A is noetherian by its PBW filtration, whose associated graded is polynomial, and connected graded. Tensor a minimal resolution with k. In the change of rings through S, the derived tensor with S has homology in just degrees zero and one, and S has global dimension four. This bounds Tor with k by degree five and hence bounds the minimal resolution.

Now apply graded derived Hom into A to B. The hyper-Ext spectral sequence has entries Extᵖ_A(H_q B,A) in total degree p+q. Only columns four and five can be nonzero by the grade and resolution bounds, so every differential from the second page on vanishes. The dual free complex has length four. Thus every Ext of H_q B vanishes for q>0, which forces H_q B=0 by perfect biduality. The same spectral sequence says that the dual complex Hom_A(B,A) has cohomology only in degree four.

## Reading the minimal projectives

The word algebra before vertex truncation is the quadratic dual of A in these conventions. In degree two, contraction against the five-generator relations gives the exterior relations, s²=0 and sx+xs=d₀x for x=e,f,h,z. Its ordered exterior words, optionally followed by s, are its quadratic PBW basis. The right simple Sⱼ at j consequently has resolution with term D(Aₙ)⊗Gⱼ₊ₙ in homological degree n, for 0≤n≤4−j. It is the quadratic Koszul resolution restricted to the five vertices. Its differential sends c⊗g to the sum of cₓ⊗xg with cₓ(b)=c(bX), where X is the generator dual to x. Exactness can also be seen on each single vertex. Filter the coalgebra basis by the exponent of h₀ in its dual PBW monomial and the word basis by its number of s letters, and add the weights. The associated graded differential is the Koszul differential of the five-generator exterior algebra, with the divided-power coalgebra. The PBW commutator corrections and the d₀ corrections lower this filtration. Each fixed vertex has a finite filtration. [Priddy, *Koszul Resolutions*, Theorem 5.3](https://math.mit.edu/~hrm/palestine/priddy-koszul-resolutions.pdf)

Tensor this resolution with U and dualize over the field. Its degree-n term is D Uⱼ₊ₙ⊗Aₙ. The differential is the internal degree −j part of Hom_A(B,A), with cochain degree j+n. Indeed a right A-linear functional on B evaluated on its differential sends u to the sum of f(xu)X, exactly dual to the displayed cₓ. Consequently Torₙ(Sⱼ,U) vanishes unless n=4−j. In that degree its dimension is a. For example the alternating dimension is the coefficient of t⁴⁻ʲ in a(1+t)⁴/(1+t)⁵, namely (−1)⁴⁻ʲa, using dim Aₙ=binom(4+n,4). These are the multiplicities in a minimal projective resolution. The [reflection of the word algebra and ideal](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md#reflection-of-the-presentation) gives the right assertion.

## Detecting a complex

Let V be a bounded complex of finite right Γ-modules with V⊗ᴸJ=0. The spectral sequence Torₚ(H_q V,J) has only columns zero and one because the left columns of J have projective dimension at most one. It therefore degenerates and each H_q V is killed by J. For the left simple at vertex j, Torₚ(H_q V,Sⱼ) is concentrated in p=j by the right resolution just proved and has dimension dim(H_q V)₀ there. This second spectral sequence has a single column. It follows that V⊗ᴸSⱼ=0 at any one vertex implies V=0.

In particular suppose a bounded perfect left complex D satisfies RHom(D,J eⱼ)=0 for j<4 and has zero terminal component. Put V=RHom(D,Γ). Then V⊗ᴸJ=RHom(D,J) has homology supported only at four. The right simple G₄ is projective, so this complex is a sum of shifts of G₄. The original left lowering endpoint M₀ is killed by J and has a one-dimensional space at four. Associativity gives (V⊗ᴸJ)⊗ᴸM₀=0, forcing V⊗ᴸJ=0. One can resolve D using just P₀,…,P₃ because their support is closed under taking projective covers and syzygies. Equivalently use truncation triangles on its cohomology supported below four. Thus V is represented by projectives G₀,…,G₃ and V⊗ᴸS₄=0. Detection and perfect biduality give D=0.

## Canonical implications

For the original tensor, eventual death of an ordinary module fixes every term of its old minimal projective resolution. The first four old ideal columns together detect any bounded left complex with zero terminal component.
