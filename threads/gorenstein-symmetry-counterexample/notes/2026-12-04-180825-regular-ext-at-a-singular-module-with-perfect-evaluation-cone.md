# Regular Ext at a module with a perfect evaluation cone

Date: 2026-12-04T18:08:25+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let B be a basic finite-dimensional algebra over any field k. All B-modules below are right modules unless stated otherwise. Write D for field duality, T=DB and Q_B for the quotient by perfect complexes. Suppose N has infinite projective dimension and the evaluation maps

    μ_I : Hom_B(N,I) ⊗ₖ N → I

have perfect cones for all finite injectives I. Equivalently it suffices to test I=T with its natural evaluation. On taking k-duals this is the [injective-perfect action cone](2026-12-02-004557-the-action-on-a-module-at-a-triangular-sink.md) for the left module DN.

**Theorem.** RHom_B(T,N) is bounded, finite-dimensional and nonzero. Equivalently, on the left, an ordinary module of infinite injective dimension with injective-perfect action cone has at least one nonzero regular Ext group, counting Hom as degree zero, and only finitely many such degrees. In the algebra constructed below the old primitive injectives have explicit classes in the singularity category.

The [evaluation lemma](../../gorenstein-symmetry-proof/notes/2026-12-04-174839-removing-nodes-from-a-one-sided-gorenstein-algebra.md#evaluation-after-restriction-to-b) gives RHom_B(N,B)=0 and RHom_B(N,N)=k in degree zero, with the ordinary scalar action. Indeed, evaluation is split monic in the quotient on every module by embedding it in an injective. Testing on B and N gives these assertions by the successive cokernels in an injective coresolution. In particular the natural contraction N⊗ᴸ_B DN→k is an isomorphism by duality. The triangle of μ_T, together with perfection of its cone and the self-Ext calculation, shows that RHom_B(T,N) is bounded-finite.

Form the finite-dimensional ordinary algebra A with diagonal corners B and Γ=k[ε]/(ε²). Write e,f respectively for their units. Put eAf=DN, fAe=N. The radical of Γ annihilates both modules. Set (eAf)(fAe)=0; in the other direction use evaluation nλ=λ(n)ε. Associativity follows because the returning product annihilates both cross modules, and evaluation is B-balanced. The new vertex satisfies (rad A)f(rad A)=0. For the left B-action on DN and the right action on N this construction uses no separability hypothesis.

Let S be the simple right module at f, identified with the quotient algebra k=A/AeA. Multiplication Ae⊗ᴸ_B eA→AeA is an isomorphism of bimodule complexes. On three corners it is an ordinary canonical isomorphism. On the f,f corner it is exactly the contraction just proved, with image kε. Consequently the cone of Ae⊗ᴸ_B eA→A is k. Tensoring with a right A-complex X gives the triangle

    Xe⊗ᴸ_B eA → X → (X⊗ᴸ_A k) restricted to A → .

The last term is a complex of copies of S. For an individual object we use the split decompositions of complexes over k. The right module S has infinite projective dimension: its first syzygy is N⊗_B eA, via the product into fA, and N⊗ᴸ_B eA has no higher Tor by the contraction. Inducing a minimal projective resolution of N at e thus gives the remaining terms of a minimal resolution of S. The induced matrices have entries in rad B, and the first map into fA has entries in fAe, so no cancellation is possible.

The new right injective D(Af) is isomorphic to fA. The functional extracting the coefficient of ε gives a nondegenerate pairing between fA and Af by multiplication, both on Γ and between N and DN. For each primitive e_j≤e put I=D(Be_j), X=D(Ae_j), and m=dim Hom_B(N,I). Its f-component Xf=D(Ne_j) identifies with Hom_B(N,I). Let φ:(fA)^m→X correspond to a basis. Then φe is precisely μ_I. Put C=cone φ, so Ce is perfect. The first term of the displayed triangle for C is perfect over A. Thus in the right singularity category Q_A X≅Q_A C≅Q_A(C⊗ᴸ_A k).

For clarity one can identify the last complex including its shift. The f-component of the triangle for X reads

    I⊗ᴸ_B DN → Xf → X⊗ᴸ_A k → (I⊗ᴸ_B DN)[1].

Naturality for φ identifies the second arrow with φ⊗ᴸ_A k under the basis (fA)^m⊗ᴸ_A k≅Xf: the quotient Γ^m→k^m and the map Γ^m→Xf given by φ are the same under that basis. Hence C⊗ᴸ_A k≅(I⊗ᴸ_B DN)[1]. We obtain the explicit formula

    Q_A D(Ae_j) ≅ D RHom_B(I,N)[1] ⊗ₖ Q_A S.

If RHom_B(T,N) vanished, this formula would make every old right A-injective perfect, and the new one is already projective. Thus id(_A A)<∞. Removing the new node would then make fAe=N perfect over B by [node descent](../../gorenstein-symmetry-proof/CLAIMS.md#42-removing-nodes-preserves-asymmetry), a contradiction. This proves nonvanishing.

There is a further boundedness consequence for iteration. For Γ_B=RHom_B(DB,−), all Γ_B^j N are bounded-finite for j≥1. To see this, the triangle for μ_T shows that Γ_B Y is bounded-finite whenever Y and RHom_B(N,Y) are bounded-finite. Moreover RHom_B(N,Γ_B Y)=0 for every Y by the tensor–Hom adjunction, since N⊗ᴸ_B DB=D RHom_B(N,B)=0. Induction gives the assertion. The nonvanishing proved above is for the first iterate.
