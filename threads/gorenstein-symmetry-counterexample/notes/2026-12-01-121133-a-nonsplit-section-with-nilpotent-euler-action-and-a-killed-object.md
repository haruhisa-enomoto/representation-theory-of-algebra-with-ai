# A nonsplit section with nilpotent Euler action and a killed object

Date: 2026-12-01T12:11:33+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check.

The triangular construction allows the old algebra to act off the diagonal of its section. Such a section can make the numerical action nilpotent and kill a nonzero derived object at the first step. We construct an 842-dimensional rational example with both properties and determine why its full dual regular resolution still has infinite length.

## The exact criterion with an arbitrary section

Keep the B,C,N,R,p of [the triangular calculation](2026-12-01-113858-when-the-successive-coevaluations-terminate.md). A unital section of p has the form

    i(b) = [ b      0   ],       d(bb′)=ρ(b)d(b′)+d(b)b′,
           [ d(b)  ρ(b) ]

where ρ:B→C is a unital algebra map. Let σ=ip, A=R⋉D(R_σ) and I=ker p. The right regular dimension is infinite. Give Z=DI its left B-action through i and its right C-action by dualizing left C-multiplication. It has an exact sequence of B–C-bimodules

    0 → Res_ρ DC → Z → DN → 0.

Indeed right multiplication by i(b) sends (n,c)∈I to (nb+c d(b),cρ(b)). Write T=Res_i ν_R p* on bounded left B-complexes, where p* is inflation. Then T is conservative and

    id(_A A)<∞   ⇔   RHom_B(TᵃB,Z)=0 for some a≥0.

The proof with the dual right evaluation uses R_B=i(B)⊕I_B and the full derived faithfulness of inflation on right B-modules. Both still hold for the displayed section, so its evaluation cone is I⊗ᴸ_B DR[1] exactly as in the diagonal case. Computing T from the resolution of the old column gives the triangle

    Z⊗ᴸ_C N⊗ᴸ_B X  →  ν_B X  →  TX.

The first arrow uses Z→DN followed by evaluation. This follows on Re and Rf from the old column sequence in the triangular calculation.

Suppose the left dimension is finite. For W=TⁿX with n≥a, both W and TW are left orthogonal to Z, by testing the criterion on any X. The first term of the triangle at W belongs to thick(Z) because N⊗ᴸ_B W is perfect over C. Serre duality gives RHom_B(Z,ν_B W)=0, so the arrow to ν_B W is zero. Its source shifted by one is then a direct summand of TW. Being both in thick(Z) and left orthogonal to it, this summand vanishes. Forgetting the B-action, Z contains DC as a right C-summand, so tensoring with Z detects whether the C-complex N⊗ᴸ_B W is zero. Consequently

    N⊗ᴸ_B W=0,       TW≅ν_B W,       RHom_B(W,DN⊕Res_ρ DC)=0.

The last equality uses the exact sequence for Z. Thus the inverse Serre orbit and the zero-class subcategory obstruction in [claim 27](2026-12-01-114321-one-omitted-simple-in-a-triangular-retraction.md#a-nonzero-thick-subcategory-whose-classes-all-vanish) hold with J=thick(DN,Res_ρ DC) even when the section does not split into diagonal actions. In detail, large iterates W are left orthogonal to all ν_B⁻ʲJ, the correction term lies in J, and T is conservative. These are precisely the three properties used to prove the obstruction. In particular, on the Liu–Shen base even one old simple in this J rules out finite left dimension by the hereditary corner test.

## Realizing a list of ordinary epimorphisms

Take nonzero ordinary B-modules Hᵢ in exact sequences 0→Hᵢ→Zᵢ→Kᵢ→0, and denote the epimorphisms by qᵢ. Let C=∏ᵢ Endₖ(Hᵢ), using the underlying vector spaces, and set N=⊕ᵢ Hᵢ⊗ₖ DKᵢ. The C-action is on the first vector factor. A vector-space splitting of each sequence writes the representation on Zᵢ in upper triangular blocks with diagonal Hᵢ,Kᵢ. The upper entry dᵢ(b):Kᵢ→Hᵢ satisfies the displayed derivation identity, and the actions on Hᵢ give ρ. Together they define i. For a primitive new matrix row, the dual of that row of I is exactly Zᵢ, as is seen from right multiplication by i(b).

The right adjoint G to T is therefore

    G(X)=fib(ν_B⁻¹X → ⊕ᵢ Kᵢ⊗ₖ RHom_B(Zᵢ,X)).

The map is coevaluation followed by precomposition with qᵢ. The left regular dimension is finite precisely if a single power of G kills all Zᵢ. For an ordinary L the map at X=ν_B L has components qᵢ∘f in degree zero as f ranges over maps L→Zᵢ, with the derived Hom in all degrees obtained by Serre duality. Hence if Kⱼ=L, qⱼ has a section spanning RHom_B(L,Zⱼ)=k, and RHom_B(L,Zᵢ)=0 for every other i with Kᵢ≠0, then G(ν_B L)=0.

Conversely, some nonzero object can be killed by G only when at least one qᵢ splits onto a nonzero indecomposable direct summand of Kᵢ. Indeed a killed X is a direct sum of shifts of ν_B Kᵢ. Choose an indecomposable ordinary summand L for which G(ν_B L)=0. The displayed map then expresses the indecomposable L as a direct sum of shifts of summands of the Kᵢ. Its isomorphism has a degree-zero component from L to an isomorphic ordinary summand, necessarily given by projection of qᵢ∘f for some f:L→Zᵢ. This component splits the corresponding quotient of Zᵢ. Equivalently, one may reduce the matrices of degree-zero maps modulo the radical of the category of finite modules.

In particular a single split matrix algebra C gives two infinite regular dimensions for **every** section. If K=0 then T=ν_B. Otherwise finite left dimension would give a nonzero last object before a vanishing iterate of G on Z. With only one block the preceding argument gives an indecomposable L such that L→K⊗ₖ D RHom_B(L,Z) is invertible. Indecomposability forces K≅L and the vector complex to be one-dimensional in degree zero. Hence q itself splits. A B-linear splitting makes the section diagonal in the corresponding coordinates. Indeed changing the vector-space section by t:K→H changes d by the inner derivation b↦ρ(b)t−tb, induced by conjugation with a lower unitriangular element of R fixing p. The diagonal one-block case now follows from the exterior-product theorem.

## The rational construction

Let B be the 25-dimensional algebra of Liu and Shen, with the exceptional ordinary triple E,F,L in source order. Here L is their module G, to distinguish it from the adjoint functor. Their dimension columns are e=(3,2,1)ᵗ, f=(1,1,1)ᵗ and l=(1,2,4)ᵗ. Write S₁,S₃ for the first and last vertex simples. Use the following list of epimorphisms, with each copy giving its own new matrix block.

| Multiplicity | Epimorphism | Dimension of its kernel |
|---:|---|---:|
| 1 | L⊕E² → L, the projection | 12 |
| 3 | E → E/S₃, quotient by its entire third vertex | 1 |
| 1 | E → S₁, any nonzero linear functional at vertex one | 5 |
| 20 | F → S₁, its top | 2 |

The quiver is directed 1→2→3, so these maps define ordinary epimorphisms. The simple at vertex three is a submodule of E, and the maps to S₁ are well defined on the whole representation. The three quotients of dimension five have vector (3,2,0). Both algebras are finite-dimensional over ℚ: dim C=252, dim N=144, dim R=421 and dim A=842. The new coefficient sequences with indecomposable sources E,F and nonzero proper quotients are nonsplit. The seed row gives G(ν_B L)=0 because L is exceptional and RHom_B(L,E)=RHom_B(L,F)=0. Thus the derived termination at a nonzero object is exact.

With the old Cartan matrix B₀ from the [Euler calculation](2026-12-01-120736-the-old-summand-of-a-split-coefficient-on-the-phantom-algebra.md), the transfer on simple classes is

    T_* = (B₀ᵗ − (l+2e)lᵗ − e(10,6,0) − f(20,0,0)) B₀⁻¹
        = ((−49,47,−15),(−87,72,−19),(−125,97,−23)).

The matrix entries are rows. The square is 187(1,2,3)ᵗ(1,−2,1) and the cube vanishes. The ranks are 2,1,0. Thus every class has vanished after three iterations. The [integer matrix calculation](../../../results/gorenstein-symmetry-counterexample/endomorphism-twist-euler-tests.md) also reproduces the algebra dimensions from these four types of rows.

Nevertheless the actual left dimension is infinite. Under finite left dimension, the late summands are left orthogonal to Z,DN and Res_ρ DC. The first group of tests includes E,F,L, whose classes form a basis, so the class of each indecomposable late summand must vanish. The second and third groups include S₁ and S₃, respectively. A minimal projective complex left orthogonal to both simples uses only the middle vertex projective. Its endomorphism ring is ℚ, so such a minimal complex is a sum of shifts of that projective, with every indecomposable having nonzero class. This contradicts the conservativity of T. The failure occurs even though the whole numerical action is nilpotent and the adjoint kills an actual nonzero object.

## Canonical implications

The triangular criterion applies to arbitrary sections and demands eventual orthogonality to both ends of the extension defining Z. A nonsplit section reaches nilpotence on classes and can terminate selected inputs. For the old Liu–Shen algebra the kernels and quotients must still avoid generating any vertex simple.
