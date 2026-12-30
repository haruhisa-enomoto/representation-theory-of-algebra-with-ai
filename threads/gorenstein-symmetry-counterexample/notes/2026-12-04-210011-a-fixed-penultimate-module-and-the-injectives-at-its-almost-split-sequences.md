# A common penultimate module and the injectives in its marked endomorphism algebra

Date: 2026-12-04T21:00:11+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent using the indicated exact rational calculations

Work over the rationals in QPA's right-module traversal convention. Let R be the 336-dimensional algebra, Pᵢ=eᵢR, Iᵢ=D(Reᵢ), and Nₘ the right lowering modules in this convention. Put pₘ=4+2m. All claims below are agent proofs, using exact rational module computations where stated. No independent verification was undertaken for the new computations.

## The common summand

Define W=coker(P₀→P₁) using multiplication by s₀. This monomorphism is the terminal differential in the minimal projective resolution of N₀, whose sequence of projectives from degree zero to degree four is P₄,P₃,P₂,P₁,P₀. It follows either from the induced Lie resolution, since N₀ has zero first transfer, or by the minimal projective and dimension checks in the script. Its cokernel has dimension vector (12,11,2,0,0), simple top at vertex 1 and projective dimension one. For every m≥0 there is an ordinary isomorphism

    Ω^(pₘ−1) Nₘ ≅ W ⊕ P₀^m.

Indeed, if V=Ω^(pₘ−1)Nₘ, its minimal projective presentation is a resolution, so Tr V=Ext¹_R(V,R)=Ext^(pₘ)_R(Nₘ,R). The top regular Ext calculation identifies the last module with the fixed indecomposable left module T=Tr W. Stable transpose duality gives V≅W modulo projectives. By Krull–Schmidt the remaining summands are projective. To determine them compute the penultimate Betti term by tensoring with the semisimple quotient S=R/rad R. Writing R=Γ⋉J and Q=−⊗ᴸ_Γ J, the internal degree j summand of Nₘ⊗ᴸ_R S is (QʲNₘ)⊗ᴸ_Γ S[j] because the relative bar differential vanishes after both augmentations. For 0≤j≤m the lowering gives QʲNₘ=⊕ₖ Nₘ₋ⱼ[k]^{binom(j,k)}, and it vanishes for j>m. This uses the splitting QNₗ=Nₗ₋₁⊕Nₗ₋₁[1] coming from Ext²_Γ(Nₗ₋₁,Nₗ₋₁)=0. The global dimension of Γ is four. All j<m therefore contribute only through degree 4+2(m−1). For j=m, degree pₘ−1 receives the term P₁ from old degree three at shift 2m and m copies of P₀ from old degree four at shift 2m−1. Thus the projective cover of V is P₁⊕P₀^m. The cover of W is P₁, as required. In particular W is a stable summand of a right h-th syzygy for every h≥0. This permits independent finite embeddings to each prescribed depth. The previous absence of a coherent infinite sequence of predecessors on R puts no bound on this stable membership.

[The all-m lowering proof](../../../threads/openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md) · [Regular top Ext](../../../threads/gorenstein-symmetry-counterexample/notes/2026-12-01-104353-point-modules-in-high-regular-ext-and-a-second-square-zero-ideal.md) · [Relative bar formula](../../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md) · [Full second predecessors and the infinite complex](../../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-064041-no-infinite-minimal-projective-coresolution-on-the-five-vertex-algebra.md)

## A marked generator preserving a second syzygy

Write 0→τW→E→W→0 for the almost split sequence ending at W. Put

    J₀₁ = I₀ ⊕ I₁,       G=R ⊕ J₀₁ ⊕ τW ⊕ E,       B=End_R(G).

For an old module X write H(X)=Hom_R(G,X), with its right B-action by composition. For every generator formed by adding further finite modules to G, subject to W not being a direct summand, H(W) is nonprojective of projective dimension one and is a second syzygy up to projective summands. In fact the right almost split map E→W factors every map from a marked indecomposable, yielding 0→H(τW)→H(E)→H(W)→0. Nonprojectivity follows from full faithfulness of H on old modules because R is a summand of G. For the initial marking W is absent by dimension vectors for R,J₀₁,τW and the defining minimality for E. A summand W in the AR middle would give an irreducible noninvertible endomorphism W→W, impossible since any such nonzero map factors through its proper image by two nonsplit maps. The actual old minimal injective copresentation is 0→W→I₀⁸→I₁³⁰. The socle of W is 8S₀ and that of its first cosyzygy is 30S₁. Left exactness of H makes H(W) the kernel of a map between H(I₀)⁸ and H(I₁)³⁰. Both are projective. The criterion at finite left dimension two would therefore certify a failure if this marked algebra had that bound.

For reference, for any generator G, finite left regular dimension of B is equivalent to finite H-projective dimension for all old Iᵢ and all τZ with Z a nonprojective indecomposable summand of G. Indeed the B-injective at Pᵢ is H(Iᵢ). For a marked Z with minimal old presentation P¹→P⁰→Z, ordinary duality and the Nakayama adjunction give the exact sequence

    0 → H(τZ) → H(νP¹) → H(νP⁰) → D Hom_R(Z,G) → 0.

This follows by applying Hom_R(−,G) to the presentation and dualizing, using τZ=ker(νP¹→νP⁰). When all H(Iᵢ) have finite projective dimension, the other injective D Hom_R(Z,G) is perfect exactly when H(τZ) is perfect. This equivalence asserts finiteness, and gives no common numerical bound of two for a partial cogenerator.

[High syzygies at finite left dimension](../../../threads/gorenstein-symmetry-proof/notes/2026-12-04-202934-high-right-syzygies-and-the-semisimple-top-regular-row.md)

## Two specific primitive injectives have infinite projective dimension

Let D=End_R(J₀₁) and f the corresponding idempotent in B. For any old mark Y, the restriction of the projective H(Y) is H(Y)f=Hom_R(J₀₁,Y) as a right D-module. If every such restriction is projective, restriction from B to D takes perfect complexes to perfect complexes. The B-injective at Iᵢ for i=0,1 restricts to D(D eᵢ), the corresponding primitive D-injective, since D Hom_R(Iᵢ,G)f = D Hom_R(Iᵢ,J₀₁). The exact rational Hom table gives Hom_R(J₀₁,R⊕τW⊕E)=0. All projectives therefore restrict to projectives or zero.

The Nakayama equivalence on old projectives identifies D with the old corner on {0,1}. Its path-graded Cartan matrix with projectives as rows is

    [ 1+2z²       2z     ]
    [ 5z+10z³   1+12z²  ].

The first coordinate of every projective row is divisible by 1+2z². The corresponding coordinates of the two dual injective rows are respectively 1+2z⁻² and 2z⁻¹. Neither is divisible by 1+2z² in the Laurent polynomial ring. A graded module of finite ungraded projective dimension has a finite graded projective resolution by taking homogeneous minimal covers. Thus neither right D-injective is perfect. Both indicated right B-injectives have infinite projective dimension. This determines the failed regular side on this particular endomorphism marking. The old B-injectives at P₀ and P₁, on the other hand, are projective since I₀ and I₁ are marked.

[The graded Cartan formula at every old corner](../../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md)

## A nonsplit ordinary return whose restriction is projective

Let X=coker(P₁→P₂) via s₁. The resolution of N₀ identifies ΩX=W, and X embeds in P₃ by s₂. Its vector is (18,24,11,2,0) and its top is S₂. Set L=I₀/S₀ and use the nonzero extension

    0 → L → U → X → 0.

Its class is unique up to scaling since Ext¹_R(X,L)=Ext²_R(X,S₀)=Ext¹_R(W,S₀)=k, with the last equality coming from the presentation P₀→P₁. The pushout from the source-faithful Ext basis gives dim U=(20,39,41,32,13). The maps I₀→L→U and U→X→P₃ are nonzero. QPA also gives dim Hom_R(I₁,U)=2, and the dimensions of Hom_R(U,Pᵢ) in increasing order are (0,0,2,11,12). No summand of U is W: Hom_R(I₀,W)=0 since W is torsionless and Hom_R(I₀,R)=0. Thus any retraction U→W would factor through X, making W a summand of the indecomposable X, which has a different top.

Despite these nonzero incoming and outgoing Hom spaces, restricting the new projective H(U) to D gives the projective Hom_R(J₀₁,I₀). Indeed Hom_R(J₀₁,X)=0 by torsionlessness, so Hom_R(J₀₁,U) is naturally Hom_R(J₀₁,L). The quotient I₀→L induces an injection Hom_R(J₀₁,I₀)→Hom_R(J₀₁,L), since Hom_R(J₀₁,S₀)=0. The exact dimensions on each side are (3,2), hence this natural D-map is an isomorphism. Both primitive injectives at I₀,I₁ consequently remain of infinite projective dimension after marking U, while H(W) remains a nonprojective pd-one second syzygy.

More generally this argument applies to adjoining arbitrary modules U with 0→L→U→X→0, Hom_R(J₀₁,X)=0, and an exact 0→K→I→L→0 where I∈add J₀₁ and Hom_R(J₀₁,K)=Ext¹_R(J₀₁,K)=0. It says that the trace of the marked injectives in U has projective restriction. The ordinary Ext¹ class and the maps U→R can both be nonzero.

## An injective changes from infinite projective dimension to two

First append S=S₄ to G. Its old maps from J₀₁ have dimensions (8,20), so this addition genuinely violates the projective-restriction condition above. Its old maps to all the other marks vanish. In B₁=End_R(G⊕S) the right injective at S is the one-dimensional simple. This primitive has infinite projective dimension. In fact restrict to End_R(J₀₁⊕S), which takes all the other projectives to zero, since all the other old marks have socle supported at 0 and Hom_R(J₀₁,R⊕τW⊕E)=0. In this triangular corner the projective at S has kernel M=Hom_R(J₀₁,S) over D in its map onto the simple. The corner projectives at I₀,I₁ are inflated D-projectives. Therefore pd M is its ordinary D-projective dimension. At vertex I₀ its dimension is 8, whereas the first coordinates of the two ordinary D-projectives are 3 and 15. The integral Cartan lattice excludes finite projective dimension of M.

Now also append T'=τS and the middle V of the almost split sequence 0→T'→V→S→0. These marks make the right injective at S a simple of projective dimension exactly two. Indeed the socles of T' and V comprise five copies of S₃, so Hom_R(S,T'⊕V)=0. Applying the marked Hom functor to that sequence gives the projective resolution

    0 → H(T') → H(V) → H(S) → simple at S → 0.

The radical of the represented projective H(S) consists of the maps factoring through the right almost split map. Both differentials are radical by minimality of the almost split sequence, proving the exact dimension. The initial marking G still supplies the nonprojective pd-one second syzygy H(W). The dimension of B is 882, that of B₁ is 916 and that of B₂=End_R(G⊕S⊕T'⊕V) is 3,345. These refer to the endomorphism rings of the indicated full sums with their stated multiplicities.

Two specific injectives fail after this repair. Put C=End_R(S⊕T'⊕V). These old modules are supported at 2,3,4, having respective vectors (0,0,0,0,1), (0,0,10,63,72), (0,0,10,63,73). The socles of every other marked module are supported at 0 and 1. Thus their projectives restrict to zero over C, and the injectives at S,T',V restrict to the corresponding C-injectives. The same statement holds if U is marked as well: the socle of L=I₀/S₀ is supported at 1 by the arrows into vertex 0, and X is torsionless, so the socle of its extension by L is supported at 0 and 1.

For the Cartan test at C one needs the indecomposability of V. Its injective envelope is I₃⁵ and its first cosyzygy is the brick I₄/S₄. The identification also follows from the injective resolution 0→T'→I₃⁵→I₄→0 obtained by dualizing the old projective presentation of S since Hom_R(S,R)=0. The preimage of soc I₄=S under this epimorphism gives the nonzero class in Ext¹_R(S,T')=k, as Hom_R(S,I₃)=0, so that preimage is V. The exact rational backend gives dim End_R(I₄/S₄)=1; every map in a basis of the 60-dimensional Hom_R(I₃,V) kills soc I₃. Hence V has no injective summand as any such summand in its injective envelope would be I₃. Since the first cosyzygy of a finite direct sum is the sum of its first cosyzygies and the sole indecomposable summands of zero first cosyzygy are injective, V is indecomposable. The three C-labels are distinct, and T' is indecomposable by the AR correspondence.

In this order the ordinary C-projective rows, formed from the exact QPA Hom spaces, are

    (1, 48, 49),    (0, 243, 242),    (0, 291, 291).

Here coordinates are the actual dimensions after applying each idempotent. The C-injective rows at T' and V are (48,243,291) and (49,242,291). Subtracting 48 times the first projective row from the former leaves (0,−2061,−2061); subtracting 49 times it from the latter leaves (0,−2110,−2110). A linear combination of the last two projectives with equal final coordinates must be an integer multiple of (0,291,291). Neither 2061 nor 2110 is divisible by 291. Both primitive right injectives at T',V have infinite projective dimension, each over C and over B₂. This argument uses ordinary modules and an ungraded integral lattice; it applies also in the presence of the mixed nonzero extension U.

All modules and maps in the computation are rational. The two infinite rows and the row of projective dimension two keep these dimensions under extension to any characteristic-zero field. The projective resolutions and matrix calculations extend by flatness, and the graded or integral obstructions persist. None of the three algebras has finite left regular injective dimension.

## Exact computation

The [verification program](../../../experiments/gorenstein-symmetry-counterexample/verify_marked_penultimate.py) reads the certified 336-dimensional rational presentation and produces the JSON certificate. It constructs both almost split sequences, the ordinary bridge and all twelve Hom rows in the full marking. It also checks the first cosyzygies, the restriction on the 60 maps out of I₃, both Cartan calculations and the ring dimensions. The second almost split extension is the pushout of the unique nonzero Ext basis class. The verifier checks the finite module calculations over the rationals. The proof in the first section supplies the formula for every lowering index.

The parent input is `data/openai-homological-counterexample-audit/gamma336-verification.json` with SHA-256 `638a48207502a1297d45cb1846ab15d126f84893edd356be5d0392627f5b518b`. The input quiver paths use traversal order and the modules are right modules. The computation uses `qpa-rust` 0.2.1 after the successful `uv run python tools/research_preflight.py --profile qpa`. A second record gives the [finite computation and input conventions](../../../results/gorenstein-symmetry-counterexample/marked-penultimate.md).
