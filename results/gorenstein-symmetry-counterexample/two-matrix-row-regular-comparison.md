# The vertex-four comparison for the two-matrix coefficient

Date: 2026-11-18T14:28:30+09:00 (expanded from 2026-11-18T13:18:01+09:00)
Agent: Codex /root
Status: verified-computationally for the five old rows and columns, terminal embeddings, rational-function pencil, mixed coefficient, specified ordinary and representable evaluations, quartic coefficients at the three stated positions, the original ideal tensor square, ordinary and first Tor for D₂ with the five old columns, the transpose and its specified Hom and Ext¹ comparisons, and the indicated tensor on the exterior ideal over ℚ.

For the [two-matrix coefficient](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-131313-two-square-zero-matrix-relations-give-a-row-of-projective-dimension-two.md), set Δ=End_{Γᵒᵖ}(J) and Y=Ext¹_{Γᵒᵖ}(J,e₄J) as a right Δ-module. The three vertex spaces at zero, one and two of M=Y⊗_Δ J have dimensions 8, 40 and 70 over ℚ. The five old arrows together induce an isomorphism M₀⊗ₖ E₁→M₁, and right multiplication by each individual arrow from M₁ to M₂ has rank 30. The dual simultaneous first-extension comparison on the two-matrix row is a 160-by-140 pencil over ℚ(λ) of rank 120. Its kernel has dimension 20. At λ=7 its rank is also 120. Appending the independent condition for z raises the generic rank to 140.

## Encoding and verification

The input is the quiver with 97 quadratic relations from the [336-dimensional verification](../openai-homological-counterexample-audit/gamma336-verification.md). Reverse both the traversal words and the quiver of that certificate to obtain right modules over the five-vertex Γ used in the present notes. In the full algebra choose the canonical basis paths containing one return arrow to obtain the five right rows R_i=e_iJ. Products, quotient relations, Hom bases, projective covers, kernels, comparison lifts and Ext¹ coordinates use qpa-rust 0.2.1.

For each i≤4 identify Y_i=Ext¹(R_i,R₄). Pull back along a basis of every Hom(R_b,R_d) with 0≤d<b≤4. A QPA lift on projective covers gives the induced map on syzygies, and composing Ext¹ representatives with that map gives the action on Y. Its transpose gives the action on DY. On each J e_j the same row maps act by evaluating them at vertex j. The old rows have scalar endomorphisms and no maps upward, so these Hom bases impose all Δ-linearity equations. QPA computes Hom_Δ(J e_j,DY) and the four sets of old arrow maps on them. They are the field duals of the stated spaces and maps on M. The earlier computation of the first three columns could omit row four because its source components there are zero.

In QPA's traversal labels E,F,H,t,s, the letter t is the old exterior z. If S,E,F,H,Z are the five transposed maps on the second edge, the first block of the pencil is diag(S,S) and the second block is [[S−H+λZ,−F],[−E,S+H+λZ]]. SymPy 1.14.0 computes its exact rank over the rational function field. These coefficient matrices already act on ordinary vector spaces obtained from the QPA computations.

## The remaining columns and the mixed coefficient

The full module M has dimension vector (8,40,70,60,20). QPA gives dim Hom(R₄,M)=14. The maps with zero-based basis indices 0,1,2,3,4,6,8,9,10,11 induce a monomorphism R₄¹⁰→M. Its matrix at four is square of rank twenty. The output contains the two nonzero component matrices of the injection.

The mixed coefficient has two generators a,b at two and relations a s, a z+b f, a e+b(z+h), b z e. QPA takes the cokernel of this projective presentation. Its dimension vector is (0,0,2,7,5), its projective dimension is two and its endomorphism dimension is one. Into R₀,…,R₄ its Hom and second-extension spaces vanish, and its first-extension dimensions are (20,60,66,32,6). Its first and second self-extension dimensions are eighteen and zero. The last extension calculations use the first syzygy and QPA Ext¹. The induced map M₂⊕M₁→M₃²⊕M₄ in the [mixed coefficient presentation](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-132419-the-terminal-tensor-tests-all-balanced-rows-supported-on-three-vertices.md) has dimensions 110 and 140 and rank 100 over ℚ.

## Ordinary and representable evaluations

The [Yoneda construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-133034-yoneda-composition-absorbs-the-second-extensions-and-detects-the-terminal-simple.md) uses two more evaluations on the same old rows. All five basis maps from R₄ to R₃ give an injective R₄⁵→R₃ with cokernel C of vector (0,0,2,2,0) and pd two. Its Hom groups into the five rows vanish. The connecting ranks are (14,40,45,24,5), equaling the first-extension dimensions. The second-extension dimensions are (54,180,229,132,29).

Over the row endomorphism algebra, D Ext¹(J,S₄) has vector (2,10,20,20,8) and scalar endomorphisms. On the same quiver of row maps, composition gives the representables Hom(R_i,J). The eight generators of D Ext¹(J,S₄) at four give a surjection from Hom(R₄,J)⁸ whose kernel has vector (38,78,60,20,0) and top (0,0,0,20,0). A basis of maps into this kernel from Hom(R₃,J) gives twenty relations. Evaluating them at three gives the verified monomorphism R₄⁸→R₃²⁰. Its cokernel has vector (0,0,40,224,184) and top (0,0,40,29,0). The data records all 800 rational coefficients of the embedding in the five-map old Hom basis.

## Comparisons for the quartic coefficients

The [quartic-coefficient comparison](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-133307-the-quartic-row-covers-every-old-extension-and-the-matrix-derivation-forces-a-self-extension.md) uses the relation a s together with a(zv+d₀v/2) for v=e,f,h. For the generator at two, QPA gives vector (0,0,1,4,3), projective dimension two and scalar endomorphisms. For a generator at one, take the pushout defining the extension of its quotient by R₄² corresponding to a basis of Ext¹(C,R₄). The resulting row has vector (0,1,4,7,4), projective dimension three and scalar endomorphisms. Each row has two independent maps to R₀ and two to R₁. QPA lifts these maps on projective covers and computes the coordinates of every ordinary pullback in Ext¹. Over ℚ the image ranks into R₀,…,R₄ and the row itself are (18,52,58,30,6,9) and (20,60,70,38,8,13) respectively. The first five in each tuple equal the target dimensions, while the self-extension dimensions are ten and fourteen. All higher groups into these targets vanish. The generator quotient starting at zero has Ext¹(C₀,J)=0 and third-extension dimension 38 into R₄.

## The next old-column tensor

For the [fourth signed tensor](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-134224-a-nonsplit-proper-product-with-sincere-image-fails-at-the-fourth-comparison.md), let D₁=B⊗J and D₂=D₁⊗J, using the eight-dimensional quartic row B. Their vectors are (0,2,10,14,6) and (4,24,48,40,12). The verifier tensors the presentation of B by J using left multiplication on the old canonical paths, then computes the dual column spaces Hom(D₁,D(J e_j)) and their induced maps. This gives the ordinary right module D₂. QPA Hom and Ext¹ from D₂ to the five dual columns give, by field duality, dimensions (20,86,130,86,22) for ordinary tensor and (4,22,34,22,6) for first Tor. These are the original column targets over ℚ.

## The original ideal tensor square

For the [induced-row quotient criterion](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-135612-positive-tor-forces-an-orbit-of-induced-row-quotients-for-arbitrary-first-products.md), the verifier also uses QPA Hom and Ext¹ from each original row to each dual original column. All twenty-five first Tor spaces vanish over ℚ. The ordinary tensor dimensions, in original row order, are (4,20,40,36,12), (8,44,100,100,36), (4,28,84,100,40), (0,4,28,44,20) and (0,0,4,8,4). The matrix equals J_cG⁻¹J_c using the five projectives obtained from the algebra. Since the left columns have projective dimension at most one, J⊗^L J is ordinary.

Reflection of the five Hom spaces from R₄ gives the vector (1,5,10,11,5) for Hom(J e₀,J e_l) in increasing original vertex order. The verifier checks all five dimensions over ℚ. In particular its fourth entry exceeds dim e₀Γe₃=10 in the [original regular comparison](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-141739-eleven-original-column-maps-exclude-all-first-products-on-the-nonsplit-row.md).

## The transpose of the original column

For the [6424-dimensional construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-142830-the-auslander-transpose-supplies-an-invisible-nonsplit-first-product.md), the verifier forms the transpose L of the presentation of I=J e₀. Its relations are the columns of the transpose differential, with the e,f,h,s blocks in that order. QPA checks that G₁²→G₀⁸ is injective, that its cokernel has vector (8,38,70,60,20) and scalar endomorphisms. At zero the three maps R₀→L together span the first six coordinates. Hom(Z₀,L)=0 for the row with relation efhs. All five dual original columns D(J e_l) have zero Hom and Ext¹ into L.

The quotient of L onto D W uses the seventh coordinate at zero. Here W has two spaces of dimension one with z=id as its sole nonzero arrow. Put V=D L and U₀′=V/W. The computation gives Hom(V,W)=Ext¹(V,W)=Ext¹(W,V)=0, dim Hom(V,U₀′)=1 and Ext¹(W,U₀′)=0. For the exterior ideal X on e,f at central character one, the dual D X is given on the bottom generator by the relations s−z and ef. Its vector is (1,4,5,2,0), and Hom(V,X)=Ext¹(V,X)=Ext¹(W,X)=0. The five spaces Hom(R_i,D X), with their precomposition maps, form D(J⊗X) of vector (2,10,18,14,4). The Hom space from R₀ into this last right module has dimension one.

## Reproduction

From the repository root run

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/gorenstein-symmetry-counterexample/verify_two_matrix_row_regular_comparison.py
```

A checkout missing the ignored input can regenerate it with the command in the [source verification](../openai-homological-counterexample-audit/gamma336-verification.md). The default output is two-matrix-row-regular-comparison.json. It contains all four sets of five rational matrices, the terminal embedding, both comparison ranks, the coefficient invariants, the source and verifier hashes, and the software versions. The recorded run used Python 3.12.11 and deterministic exact inputs. The [two-matrix bound](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-131826-a-twenty-dimensional-original-extension-defect-and-the-two-differential-bound.md) and [Euler characteristic test](../../threads/gorenstein-symmetry-counterexample/notes/2026-11-18-132419-the-terminal-tensor-tests-all-balanced-rows-supported-on-three-vertices.md) use vertex four of the original regular comparison.
