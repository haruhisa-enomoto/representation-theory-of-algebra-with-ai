# The old socle detects two lowering modules and obstructs the interval syzygies

Date: 2026-12-02T03:27:34+09:00
Agent: Codex finite_gluing and finite_side
Status: proved/agent. Independent audit and owner check pending.

Work over a field of characteristic zero, with the 336-dimensional algebra R=Γ⋉J from the rational five-vertex presentation. Write N_m for its inflated left lowering module of projective dimension 2m+4, obtained from the (m+1)-dimensional coefficient representation W_m. Write T₄ for the left module supported at 4 and 3 with s acting by the identity and all other arrows zero, U=DT₄, S=S₄ the right simple, and η:S→U its socle inclusion. A module is torsionless if it embeds into a finite projective. All occurrences of syzygy below use the appropriate ordinary module category.

Two restrictions on possible new projective rows hold.

1. Every nonzero inflated torsionless right module W has nonzero Tor_p^R(W,N_{p+j}) for every p≥0, for one j in {1,2} depending on W.
2. No third or higher syzygy of any finite right R-module carries η as a composite S→W→U. No positive syzygy of an inflated right module carries η either.

## Action on the right socle

The right socles of the five primitive projectives e_iR are concentrated at 4, with multiplicities (8,20,20,10,2). Their vertex-4 socle is Je₄ componentwise. Indeed Je₄ is killed by the radical on the right, using J²=0 and e₄ rad Γ=0, and its dimension vector is (8,20,20,10,2). These equalities are checked on the exact rational modules. In particular the simple at 0 is not torsionless.

For j=1,2 consider the left R-module R⊗_Γ N_j. The common kernel of the two action maps

    Je₄ → Hom_k((N_j)₄,J⊗_Γ N_j),    b ↦ (w ↦ b⊗w),

is zero. For a direct finite verification use Je₄⊂Re₄ and all maps Re₄→R⊗_ΓN_j. At the generator they include all vectors in the Γ summand (N_j)₄. The additional vectors in the J summand contribute zero when evaluated on Je₄. Therefore their restrictions give exactly the stated common-kernel test. At the five row indices, the ranks from N₁ alone are (2,8,12,8,2); their ranks after adjoining N₂ are (8,20,20,10,2). The latter are the full dimensions.

Let a nonzero inflated W embed in a finite projective P. Some nonzero b∈soc₄W has nonzero projection to Je₄ in one primitive summand of P. The two action tests show that W⊗_ΓN_j is nonzero for some j=1,2: its map into P⊗_ΓN_j already has nonzero image. The relative bar complex over R for two inflated modules splits by the number p of returns. Its weight p computes W⊗ᴸ_Γ QᵖN_{p+j}, shifted to homological degree p, where Q=J⊗ᴸ_Γ−. The ordinary zeroth cohomology before the shift is W⊗_ΓN_j, since H⁰(QᵖN_{p+j})=N_j by the lowering calculation and derived tensor of nonpositive complexes computes the ordinary tensor at the top. This proves the first assertion for all p, including p=0. It applies regardless of the number of vertices in the support of W. In particular a balanced two-vertex submodule of the right return ideal with invertible s cannot be orthogonal to the full lowering series, even if it admits a quotient onto U nonzero on its socle.

## A Tor test for the socle inclusion

Let π:Γe₄→T₄ be the canonical quotient. For W=ΩY⊂P, its vertex-4 socle is W₄∩PJe₄. The kernel of W⊗_RΓe₄→P⊗_RΓe₄ is therefore soc₄W / WJe₄. Its image under the map to W⊗_R T₄ is nonzero exactly when there exists a functional on W⊗_R T₄ nonzero on a socle vector tensored with its top generator. By duality these are exactly the nonzero composites S→W→DT₄. Identifying the two tensor kernels with Tor₁, and shifting dimension in the first variable, gives

    η factors through Ω_R^d X   ⇔   Tor_d^R(X,π) is nonzero,   d≥1.

The second syzygy map Ω_R²π factors through (Re₂)⁶. Its source and target have dimension vectors (18,40,40,20,4) and (107,170,110,38,6). The verifier constructs it from projective covers and verifies an explicit expression as a sum of twelve compositions using six maps out of Re₂. Dimension shifting in the second variable now gives zero on Tor_d^R(X,π) for every X and every d≥3.

For an inflated X and any degree d>0, the bar splits by return weight again. At weight zero the source Γe₄ is left Γ-projective. In every positive weight the relevant morphism factors functorially through Qπ, and Qπ=0 in the Γ-derived category. To verify this last statement, start the Γ-projective resolution of T₄ at Γe₄, with successive terms four copies of Γe₃ and ten copies of Γe₂. Applying J⊗_Γ− gives a complex J₂→J₁→J₀=Je₄. The map to J₀ is onto. The induced surjection E=J₁/im(J₂)→Je₄ has kernel K and splits. Their vectors are

    E=(10,30,40,28,8),     K=(2,10,20,18,6).

The exact rational Hom(Je₄,E) has dimension ten and contains a map whose composite to Je₄ is an isomorphism. Because J has right Γ-projective dimension one, QT₄=K[1]. The map from Q(Γe₄)=Je₄, induced by the quotient π and represented in degree zero by the identity on Je₄, corresponds precisely to the extension class of the split short exact sequence just computed. Thus Qπ=0. This proves the second assertion for all d>0 when X is inflated.

## Consequence at an ordinary endomorphism algebra

Take right modules G=R⊕S⊕U⊕Z, A=End_R(G), and let e and f index R and S. Assume Z is torsionless, and S and U do not occur among its direct summands. Let S_f denote the left simple at the summand S. Then Ext¹_A(S_f,Ae) is U if η does not factor through add Z, and is zero if it does.

Indeed the left projective at f represents Hom_R(S,−) on add G. Its radical functor L is zero at S and agrees with all maps from S at every other indecomposable summand. The first Ext consists of transformations L→G modulo those from the representable functor. The latter are scalar multiples of evaluation at the generator of S. At the old summand R, the domain is Hom_R(S,R)=Je₄ as a left module. The five dimensions of Hom_R(Je₄,Re_i) are (0,0,0,0,1). Hence a transformation can be normalized to vanish on R by subtracting evaluation. It then vanishes at each torsionless summand by naturality along an embedding into Rⁿ. At U its source is kη. There is no map U→R or U→S and therefore none U→Z; End(U)=k. A normalized transformation may now take any value in U on η if all composites S→Z→U vanish, and must take zero if some such composite is nonzero. The alternatives follow as statements about right R-modules.

The [four interval tests](2026-12-02-025451-the-four-interval-tests-determine-the-old-fibres-in-every-ext-degree.md) requires Ext¹_A(S_f,Ae) to have vector h(1,4,6,4,1) for finite left regular dimension if all the other new rows have uniformly bounded Tor against N_j. Consequently the U alternative excludes finite left dimension. Adding objects V with Ve₄=0 preserves this exclusion: L(V)=0 and all maps U→V kill the socle of U, so Ext¹ still contains S and is supported at 3 and 4. This includes the three other unshifted intervals.

In particular the [ordinary syzygy complexes representing the dual returning points DBₓ after restriction](2026-12-02-030408-finite-syzygy-complexes-that-distinguish-every-returning-point.md) cannot yield a finite-left endomorphism algebra using U, any finite selection of positive interval syzygies (of any depths), R and S as summands. Each such syzygy emits no nonzero socle composite by the inflated-source test and has zero positive Tor against the lowering series by dimension shifting. The same trace obstruction applies to any collection of third or higher syzygies satisfying the Tor bound. The argument leaves genuinely uninflated precursors at syzygy depths one and two outside this universal exclusion.

## Extensions of reflected lowering modules

There is a further restriction even on noninflated right modules. Let H_j be the right reflection of N_j under the vertex-reversing anti-involution. Then H_j⊗ᴸ_R T₄=0 for every j. After field duality and reflection the test becomes RHom_R(N_j,T₁), since the reflected dual of T₄ has its invertible s arrow at vertices 0 and 1. Over Γ the Lie projective resolution leaves just two copies of the same coefficient space on applying Hom(−,T₁). The differential is an isomorphism by the s coefficient. In return weight a, the source is built from shifts of N_{j−a}, or is zero for a>j. The same exactness therefore holds over R. [The reflection and lowering families](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md) and [the interval calculation](2026-12-02-025451-the-four-interval-tests-determine-the-old-fibres-in-every-ext-degree.md).

Tensoring with T₄ therefore annihilates the thick subcategory generated by the H_j. For any ordinary X in it, the target of Tor_d^R(X,π) vanishes for every d. This excludes all ordinary extensions of H_b by H_a, even with nonzero J-action, and every finite iterated extension. Such extensions have finite projective dimension, so they had satisfied the uniform Tor bound from the outset.

The remaining possibility in this full endomorphism construction, with torsionless additional summands and only S exceptional, requires a first or second syzygy of a genuinely noninflated module that carries η and has uniformly bounded Tor against the lowerings. The two-probe calculation also forces that syzygy itself to have nonzero J-action.

## Computation

QPA over ℚ computes the two ranks on the socles, the Hom spaces, the projective factorization of Ω²π and the splitting for the derived return. The statements about arbitrarily high degrees follow by the bar decomposition and dimension shifting. [Exact certificate, conventions and reproduction commands](../../../results/gorenstein-symmetry-counterexample/socle-probes.md).
