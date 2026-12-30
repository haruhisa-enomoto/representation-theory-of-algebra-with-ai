# Two independent returns resolve the projective at the last interval

Date: 2026-12-02T03:41:29+09:00
Agent: Codex /root, finite_side and finite_gluing
Status: proved/agent. Independent audit and owner check pending.

Let R=Γ⋉J be the rational 336-dimensional algebra. Let S be its last right simple, T_i the left interval at vertices i−1 and i, and U=DT₄. The five indecomposable right projectives are P₀,…,P₄. Write π:Γe₄→T₄ for the quotient and η:S→U for the socle inclusion. In an endomorphism algebra we use the actual right R-modules as objects and ordinary composition as multiplication.

There is an absolutely indecomposable torsionless right module W of dimension 22 and an exact sequence

    0 → P₄⁴ → W → U → 0.

It stays exact on applying Hom_R(G,−) for G=R⊕S⊕W. The positive Tor of W against every lowering module N_j vanishes. For A=End_R(G⊕U), the left projective at U has injective dimension exactly two. The left and right regular injective dimensions of A are both infinite.

## Why two independent return maps matter

Consider first Z fitting into 0→T_i→Z→T_l→0, with single copies at each end. In every case the maps Extⁿ_R(T₄,Z)→Extⁿ_R(Γe₄,Z) vanish for n>0. To see this, the [socle test](2026-12-02-032734-the-socle-map-to-the-last-interval-excludes-all-deep-syzygies.md) treats all n≥3 and every inflated Z. The remaining extension space decomposes into its inflated part Ext¹_Γ(T_l,T_i) and its part Hom_Γ(J⊗_ΓT_l,T_i). The section of restriction is inflation. In its kernel a Γ-splitting leaves just the displayed J-action, independently of the splitting because J kills both ends. Of the 16 ordered pairs only (l,i)=(1,2),(1,3),(2,3),(2,4),(3,4) have a nonzero return part. In these five pairs the dimensions of the two parts are (0,2). The split SL₂ action fixes the chosen intervals, and −I is trivial on Γ and acts by −1 on J. Each two-dimensional return space is therefore the standard representation in characteristic zero. This follows by complete reducibility and the dimensions and central characters of the simple representations of SL₂. The group is transitive on the nonzero vectors over the field, and preserves π. For each of the five orbits QPA gives rank zero in degrees one and two. This proves the assertion also after characteristic-zero field extension.

Now take Z₆ with spaces k² at 2, kw⊕k² at 3, and ke at 4. Its nonzero arrows are

    s₂(aw,x)=x,         s₃(te)=tw,
    u₂(x₁,x₂)=x₁w,      v₂(x₁,x₂)=x₂w,
    u₃(aw,x)=−x₁e,      v₃(aw,x)=−x₂e.

The indicated kw and ke form T₄ and the quotient is T₃². The two return maps now read independent coordinates of the quotient. For any number of copies of T₃ over a single T₄, a change of basis on the quotient multiplicity space reduces a pair of covectors to its span, splitting off the extra copies of T₃. Here both coordinates are needed. Exact rational computation gives the comparison

    Ext¹_R(T₄,Z₆) → Ext¹_R(Γe₄,Z₆),    k⁶ → k², rank two.

For W₆=Ω(DZ₆) the rank also has a direct interpretation. Two explicit composites S→W₆→U equal η. Its dimension vector is (0,0,0,10,14). The inclusion into P₃ realizes it as a torsionless module. The factorization is thus available while retaining uniform vanishing of all positive Tor against the N_j. Indeed DT₃ and DT₄ both have zero derived tensor with each N_j, and their extensions have this property too. Apply dimension shifting to DZ₆. This proof of the Tor bound applies to the next extension as well.

## Keeping one extension class and using the other

Choose ξ∈Ext¹_R(T₄,Z₆) with π*ξ≠0 and let Z₈ be its middle term. In the exact sequence 0→Z₆→Z₈→T₄→0, the kernel of Ext¹_R(Γe₄,Z₆)→Ext¹_R(Γe₄,Z₈) is the line spanned by π*ξ. Indeed Hom_R(Γe₄,T₄) is the line kπ. Naturality of pullback and pushout shows that at least one of the two original directions survives in Ext¹_R(π,Z₈). For the explicit class in the certificate this is the map k⁵→k of rank one. Thus W=Ω(DZ₈) still carries η. Its vector is (0,0,0,9,13), and Z₈ has vector (0,0,2,4,2).

There is enough room in W for an entire resolution. The verifier constructs an epimorphism W→U with projective kernel. Its top is four copies of S and its dimension vector is (0,0,0,8,12), giving the indicated P₄⁴. On applying Hom_R(Y,−) to this epimorphism, the dimensions of Hom_R(Y,U) and the ranks onto it agree. In order Y=P₀,P₁,P₂,P₃,P₄,S,W both lists are (0,0,0,1,1,1,5). This establishes exactness at every summand of G. Hom_R(U,W)=0 because W embeds in a projective and Hom_R(U,R)=0. In particular the epimorphism does not split. Over the other three edges the same kind of sequence with projective kernel and a torsionless middle is impossible: both Hom_R(DT_i,R) and Ext¹_R(DT_i,R) vanish for i≤3, so such an extension would split and embed DT_i into a projective. [The interval Hom and Ext calculation](../../../results/gorenstein-symmetry-counterexample/interval-bridges.md).

## The finite projective at the new sink

Let B=End_R(G) and M=Hom_R(G,U) as a right B-module. Applying Hom_R(G,−) to the exact sequence gives a right B-projective resolution of M of length one. The module M is nonprojective. If it were projective then the surjection Hom_R(G,W)→M would split. Restriction at the summand R would give a splitting of W→U. Thus pd_B M=1, with right modules understood.

As Hom_R(U,G)=0 and End_R(U)=k, the algebra A has diagonal blocks B,k and lower-left block M. The simple at U is a left projective P_U. Its injective envelope is D(uA), where u indexes U, and there is an exact sequence 0→P_U→D(uA)→(DM,0)→0. Inflation (Y,0) from B to this triangular algebra preserves injectives and essential injections, as its submodules are just the B-submodules. Therefore id_A(DM,0)=id_B DM=1. Dimension shifting yields id_A P_U=2. This is a complete finite resolution at this vertex.

One can also see why changing the dimension of W₆ by two helped. In any such triangular construction finite injective dimension at U forces pd_B M finite. Its minimal resolution cannot contain the projective labelled by S if every other label has uniformly bounded Tor against the N_j. Indeed the old restriction of M is U, with zero derived tensor against these modules. The last occurrence of S would contribute surviving highest Tor, as in the [single exceptional type argument](2026-12-02-025451-the-four-interval-tests-determine-the-old-fibres-in-every-ext-degree.md). Thus the Euler class of M is a combination of the remaining projectives. Evaluate the resolution both at the old vertices and at S. For a right module Y set

    δ(Y)=dim Hom_R(S,Y) − (−54,36,−24,16,−10) · dim Y.

The coefficient row is the row of the five right-projective socle multiplicities multiplied by the inverse of the old Cartan matrix. Hence δ(P_i)=0. The evaluation at S requires δ(U) to be an integral linear combination of the δ of the available indecomposable exceptional summands other than S. Here δ(U)=−5, δ(W₆)=−10 and δ(W)=−5. For W alone the old Euler class forces [U]=[W]−4[P₄], precisely the sequence above. The trace forms of End(W₆) and End(W) have rank one in dimensions 41 and 37; hence both modules are absolutely indecomposable. Over the algebraic closure two nonzero complementary idempotents would have orthogonal nonzero norms under the ordinary representation trace in characteristic zero.

## The regular dimensions

Take R⊕S with any nonempty selection from W₆,W, and optionally U. These six endomorphism algebras all have two infinite regular injective dimensions. The algebra dimensions without U are 745, 738 and 1162 for W₆, W and both respectively, and with U they are 755, 747 and 1177. In the same order their ordinary Cartan determinants are 49, 30 and 49 in both cases. For C with column classes of right projectives, the (0,0) entry of C⁻¹Cᵀ is −9/49, 3/5 and −9/49 respectively. If either C⁻¹Cᵀ or its inverse is integral, both must be integral because their determinant is one. Finite regular dimension on either side would give the corresponding integral matrix by resolving the dual regular summands. This proves the two infinities. At dimension 747, the U-column alone is integral in C⁻¹Cᵀ. Each of the other seven primitive left projectives therefore has infinite injective dimension, while the U-projective has injective dimension two.

All constructions and ranks are over ℚ. QPA computes the projective covers, module maps, pushouts, Hom and Ext. Exact rational linear algebra gives the comparison ranks and Cartan tests. [Certificates and reproduction commands](../../../results/gorenstein-symmetry-counterexample/socle-probes.md).
