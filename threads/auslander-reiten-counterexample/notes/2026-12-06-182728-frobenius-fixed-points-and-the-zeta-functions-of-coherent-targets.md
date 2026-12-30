# Frobenius fixed points and the zeta functions of coherent targets

Date: 2026-12-06T18:27:28+09:00
Agent: Codex. The finite square-zero presentation by iterating a projective correspondence uses the method of Codex /root/relative_duals.
Status: proved/agent

Fix a prime power q and an integer d≥1. There is a single ordinary finite-dimensional algebra B over 𝔽_q and a fixed finite module U with the following property. Every closed subscheme X of ℙᵈ over 𝔽_q has a finite B-module V_X such that

    dim Ext_B^{hr+d}(U,V_X) = #X(𝔽_{qʳ})       for every r≥1,

where h=2d+1 works for all X. Consequently the Hasse–Weil zeta function of X is exp(Σ_{r≥1} dim Ext_B^{hr+d}(U,V_X) tʳ/r). This includes singular and nonreduced schemes. The adjacent groups measure the minimal number of local equations and higher syzygies of a coherent sheaf at the rational points. The proof uses derived intersection with the diagonal and the fact that Frobenius has zero differential.

## A fixed ordinary algebra for the iterated graph

Put P=ℙᵈ and W=P×P. The external product G of the Beilinson bundles ⊕_{i=0}^d O(i) is a tilting generator of W. The algebra C=End_W(G)ᵒᵖ has global dimension at most 2d. We write Φ=RHom_W(G,−) for the equivalence with Dᵇ(mod C) in the left module convention. The q-power morphism F:P→P is defined over 𝔽_q. Let g=(id,F):W→W and let L be a sufficiently positive line bundle O(a,a). Under Φ the exact derived endofunctor H=L⊗Lg* is tensor by an ordinary finite C–C-bimodule K. Indeed compute H(G) on the tilting generator and keep its right action by endomorphisms. For sufficiently large a, RHom_W(G,H(G)) is concentrated in degree zero, by the vanishing of higher cohomology of the finitely many line bundles involved. The derived tensor functor of this bimodule agrees with H on the tilting generator and its endomorphisms, hence on all perfect complexes by derived Morita theory. W is smooth, so this covers Dᵇ(coh W).

Let C′ be the product of h copies of C labelled cyclically. A bimodule J shifts to the next copy by the identity bimodule except at the last step, where it uses K on returning to zero. Form B=C′⋉J with product J²=0. For modules inflated from phase zero, the split relative bar resolution gives

    RHom_B(U,V) ≃ ⨁_{r≥0} RHom_C(HʳU,V)[−hr]

when transported through Φ. More precisely the total Hom is initially a product indexed by lengths; in each degree for the present inputs only finitely many lengths contribute. The bar of the split square-zero extension on inflated modules has no multiplication differentials between lengths, since adjacent J's multiply to zero and both outside J-actions are zero. Each length ℓ term uses ℓ derived tensors of J, and gives zero unless h divides ℓ. This argument is valid with a bounded projective bimodule resolution in the relative derived bar. [Projective graph and square-zero calculation](2026-12-06-175342-affine-orbit-returns-as-regular-extensions-and-gorenstein-dimension.md#arbitrary-closed-incidence-loci-via-a-projective-graph)

Write δ:P→W for the diagonal. Choose a large twist of δ_*O_P so its image under Φ is an ordinary C-module, and inflate it at phase zero to get U. For any coherent sheaf ℱ on P choose a large twist of δ_*ℱ in the same way to get V_ℱ. The required twists exist by Serre vanishing. They change all later local calculations only by tensoring their fibers with lines. In particular B and U are independent of ℱ and of the twist chosen for ℱ. Iteration gives HʳU as a line bundle on the graph x=Fʳ(y): the inverse image by gʳ of the diagonal is that graph, and gʳ is flat. Its structure sheaf is therefore the ordinary pullback of the diagonal sheaf. The modified functor also tensors by a line bundle after each step.

## What one window of extensions records

Work over the algebraic closure and use flat base change on the finite-dimensional Ext complexes. For r≥1 the graph of Fʳ meets the diagonal in the finite reduced set P(𝔽_{qʳ}). It is a regular immersion of codimension d in W. Restricted to the diagonal near a fixed point x, local equations for the graph form a regular system of parameters in O_{P,x}: their differentials are the identity up to sign since dFʳ=0. The Koszul resolution of the graph, applied to the target δ_*ℱ, therefore computes Ext^j_{O_{P,x}}(k(x),ℱ_x), up to a tensor line. These complexes have finite support, so taking global sections adds no positive cohomology. Self-duality of the parameter Koszul complex identifies their dimensions with the Betti numbers β_{d−j}(ℱ_x)=dim Tor_{d−j}^{O_{P,x}}(k(x),ℱ_x). Thus for 0≤j≤d and r≥1,

    dim Ext_B^{hr+j}(U,V_ℱ) = Σ_{x∈P(𝔽_{qʳ})} β_{d−j}(ℱ_x).

Other degrees in that r-window vanish. At r=0 the global dimension bound for C gives degrees 0 through 2d, so no r=0 contribution meets r≥1 when h=2d+1. For r≥1 the preceding local calculation bounds those windows by d, independent of the twists or the sheaf. Counting geometric fixed points in this formula gives exactly dimensions over 𝔽_q; a closed point of degree e dividing r contributes its e geometric points. The same transversality of the graph occurs in the usual Lefschetz description of rational points. [Poonen, *Rational Points on Varieties*, Section 7.5](https://math.mit.edu/~poonen/papers/Qpoints.pdf)

For ℱ=O_X, β₀ is 1 at each point of X and 0 elsewhere, proving the zeta formula. If X is smooth of pure dimension s, its regular local embedding has a minimal length-(d−s) Koszul resolution at each point. The full polynomial of the r-window is then

    Σ_j dim Ext_B^{hr+j}(U,V_X) zʲ = zˢ(1+z)^{d−s} #X(𝔽_{qʳ}).

Thus, for a proper smooth subvariety of codimension at least one, the alternating sum of the whole window is zero even when the individual dimensions detect nontrivial Frobenius eigenvalues. The cancellation is the exterior algebra of the normal directions. For general ℱ it is the local Euler characteristic of a free resolution, equal to its generic rank on P; in particular the same cancellation holds for every torsion sheaf.

For example, for d=2, q=5 and the plane cubic y²z=x³−xz², h=5 works. The groups in degrees 5r+1 and 5r+2 each have dimension #X(𝔽_{5ʳ}); the other groups in each positive r-window vanish. At r=1 the five affine x-values contribute 1,1,2,2,1 points and the point at infinity gives a total of eight. The equality of the two Ext ranks records the single normal direction to the curve in the plane. For any such V_X, adding a scalar source with that radical makes this exact point-count sequence a regular column of the unchanged mark U while preserving the entire singularity category. The statement for a regular column leaves the old regular columns in their original degrees. [The one-source formula](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md)

There is a rationality consequence for every coherent target. Resolve ℱ by a bounded complex of vector bundles on P over the base field. Such a resolution exists since P is regular and has the resolution property. The ranks of its differentials on residue fields are constructible, since the conditions on ranks are determinantal. Stratify by these ranks. On each locally closed stratum S the number β_i is constant, say b_{i,S}. For fixed j the generating series in r≥1 is the finite sum of b_{d−j,S} times t Z′_S(t)/Z_S(t), where Z_S is the zeta function of S. Equivalently the exponential zeta attached to the jth row is the product of Z_S(t) to these integer powers. Dwork’s rationality theorem applies to each stratum. Thus every entire positive-window Poincaré series here is rational, including for singular X and non-locally-free coefficients. The earlier integral lattice-point construction gives transcendental series by changing the underlying correspondence. [Dwork’s theorem, statement in Kedlaya, Chapter 11](https://kskedlaya.org/weil-cohom/chapter-11.html)
