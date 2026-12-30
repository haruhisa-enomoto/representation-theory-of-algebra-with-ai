# Stable multiplicities for the ADR base with added sinks

Date: 2026-12-01T22:15:28+09:00
Agent: /root/finite_gluing
Status: proved/agent. Independent audit and owner check are pending.

The 33-dimensional algebra S and the ADR construction are given in [the corner construction](2026-12-01-213826-an-ungraded-unimodular-frobenius-corner-and-its-remaining-evaluation.md).

S is the 33-dimensional split symmetric algebra over ℚ from the 21:38 note, E=End_S(M), and f is the sum of the full ADR vertices, so fEf=S. All modules over E and B in formulas for F are right modules. Paths use the earlier convention. Let B have diagonal E,Δ and upper right bimodule N (thus arrows go to the new Δ-block). Assume Δ finite-dimensional and of finite global dimension. The triangular B has finite global dimension. Put A=[[B,D(fB)],[V,S]] with products between the bridges zero and V left S-projective. Write F=−⊗ᴸ_B D(fB) and Z=F(V).

If the old first remaining layer K is right S-perfect, every primitive row induces an isomorphism in the stable category of S,

    F(I_b) ≅ (e_b DV)⊗_S Z.

Therefore in the **split** Grothendieck group of this stable category the rows lie in the rational span of the two classes of f_i Z: the modules e_b DV are actual projectives. We impose only additivity on direct sums and isomorphisms, with no triangle relations. The stable category is Krull–Schmidt, and its indecomposable objects are precisely the nonprojective indecomposable modules. Shifts permute these. This observation gives two exclusions.

## An arbitrary sink block supported only at the full vertices

Assume first that N is supported on the full vertices on the E side. Every radical map P_i→P_j between indecomposable full projectives kills the simple essential socle of P_i: otherwise it would be a monomorphism and split because P_i is injective. It therefore factors through P_i/soc, itself a proper ADR summand. Consequently E/E(1−f)E is semisimple and N decomposes as Σ L_i^left⊗_k W_i, with arbitrary finite right Δ-modules W_i and L_i^left the simple at the corresponding full vertex. Assume N nonzero.

For an old right B-injective Y=I_b the new component is zero, and transfer has a triangle

    (Y⊗ᴸ_E N)⊗ᴸ_Δ D(fN) → Yf=M_b → F(I_b) → .

Here symmetry identifies D(fE) with Ef and hence the old transfer with exact restriction to f. The triangle follows by resolving the old module by induction from E, whose new component Y⊗ᴸ_E N is cancelled by the displayed term after transfer. For any b the first term is a direct sum of shifts T_j[h], h≥0: substitute the exterior descriptions of N and D(fN), take the ordinary vector complexes between W_i and DW_j over Δ, and split vector complexes. A map T_j[h]→M_b is zero for h>0.

In degree zero the evaluation hits only multiples of the socle action at i. Indeed the pairing of L_i^left with its f-dual gives the socle generator z_i in e_i E f=P_i, as in the earlier single-sink formula. At a b indexing a simple T_a all these actions vanish. Hence its stable row contains that simple, with all other summands positive shifts of simples. At a full i with W_i≠0, old Y=I_i=P_i^E is projective and Y⊗_E N=W_i. On the unshifted T_i summands the map to P_i is evaluation W_i⊗_Δ DW_i→k times the socle inclusion. The evaluation is nonzero, as its dual is the identity in End_Δ(W_i). All factors with j≠i map to zero at this vertex. Splitting the kernel of the vector map gives a nonzero stable row with only positive simple shifts: the quotient of the injection is P_i/soc≅T_i[1], and the remaining summands have positive shift as well.

Neither T_a is isomorphic to any positive shift of a simple. Indeed S retracts algebraically onto the radical-square-zero two-vertex algebra H with three selected forward arrows and four selected reverse arrows indexed by disjoint pairs in the dual bases. Kill all diagonal radicals and complementary arrows for the quotient, and include the selected orthogonal subspaces for the section. The resulting exact module functors compose to the identity; consequently Ext_H^n injects into Ext_S^n on the simples. For every j and n>0, for one of the two starting simples T_a there are at least three H-paths of length n ending at j, so dim Ext_S^n(T_a,T_j)≥3. In the stable category this is Hom(T_a,T_j[n]), whereas Hom between unshifted simples has dimension at most one. The same conclusion holds for the earlier 12-dimensional S, using one forward and two reverse orthogonal arrows for n≥2 and the three actual arrows for n=1.

After quotienting the split group by the span of *all* positive simple shifts, the two simple rows give independent generators. The nonzero full row is in the discarded span and therefore adds a third independent generator before this quotient. This contradicts the two-dimensional bound. In particular attaching any number of independent sinks to p and q, one shared sink, an arbitrary Δ-block at those two vertices, or the original single sink, always leaves K nonperfect. The other side remains infinite: since fN is a nonzero semisimple left S-module, D(fB) is nonprojective on the right over S.

## Arbitrary columns at up to three independent scalar sinks

Now let Δ=kᵐ, and denote its old left E-module columns by N_a, allowing arbitrary actions at every ADR vertex. Put T'_a=D(fN_a). The correction on an old injective is the sum of (I_b⊗ᴸ_E N_a)⊗_k T'_a. Terms of the vector complexes split and only the unshifted terms can map nontrivially in the derived category to the ordinary module M_b. On those terms the map factors through a projective S-module, even though the old action on N_a is unrestricted.

To see this, a pure vector in I_b⊗_E N_a is represented by y⊗n with y∈D Hom_S(M_b,M_d) and n∈e_d N_a. The induced S-linear map T'_a→M_b is the composite of a map T'_a→M_d induced by n and the Frobenius contraction c_y:M_d→M_b. Indeed the dual regular incidence paired with γ∈e_f E e_d=Hom_S(M_d,S) sends λ∈D(fN_a) to the functional γ↦λ(γ n). By symmetry this is an element m∈M_d. Its image in M_b pairs with h∈Hom_S(M_b,S) as y(m h), where m h maps x to m·h(x).

Extend y from the space of S-linear maps to all k-linear maps M_b→M_d and write it as a sum of x⊗β, x∈M_b, β∈DM_d, with pairing g↦β(g(x)). Let β̃:M_d→S correspond to β under the symmetrizing trace. Then c_y(m)=Σ x·β̃(m), by applying the trace pairing with every h. Each term factors through S. Choose a vector-space basis of I_b⊗_E N_a and representatives to conclude the entire unshifted evaluation factors through a finite sum of S-projectives. Thus in the stable category

    F(I_b) ≅ M_b ⊕ ⨁_{a,h≥0} (T'_a[h+1])^{dim Tor_h^E(I_b,N_a)}.

Let the formal variable t act by suspension on the split group and tensor over ℤ[t,t⁻¹] with ℚ(t). Every infinite shift orbit of stable indecomposables gives one basis vector; finite orbits disappear. The formula above implies that, modulo the span of the m vectors [T'_a], the part coming from the old rows contains all the old [M_b]. We count these orbits.

Each full ADR projective P_i has simple top and simple socle. Loewy lengths are three and seven, respectively, so the proper truncations P_i/P_iJʰ give eight distinct indecomposable nonprojectives with simple tops. In a minimal right projective resolution let β_n be the total multiplicity of projective summands in degree n. For n≥1 consider the span of the seven cross-arrow basis vectors in each such summand of P_n. A minimal differential has entries in rad S, and any radical element times a cross arrow is zero or lies in the diagonal socle. Its image on these vectors thus has dimension at most β_{n−1}. As the cross arrows are independent modulo rad² P_n and ker d_n is contained in rad P_n, their kernel classes survive in top(ker d_n). It follows that

    β_{n+1} ≥ 7β_n − β_{n−1}.

For every proper truncation β₀=1 and β₁≥1. Hence β₂≥6 and the sequence strictly increases from there. No second or later syzygy can again have simple top. Minimal syzygies have no projective summands because S is selfinjective. The first syzygy is P_iJʰ. For h=1 it has at least seven top generators. For h≥2 it is supported on i alone (all cross arrows are in the first radical layer). Since every nonsimple truncation has both vertices, the only possible coincidence occurs when this syzygy is simple, exactly at h=LL(P_i)−1. There Ω(P_i/soc)=T_i. Thus the eight truncations occupy exactly six distinct nonperiodic shift orbits. We choose the two simples and the four proper long-vertex intermediate truncations as representatives; P_i/soc is their positive shift T_i[1].

The projected old rows have rank at least 6−m, whereas every row would lie in the span of two vectors if K were perfect. This excludes all choices of one, two, or three independent sink columns. The exclusion applies even to columns touching every proper truncation and to coefficients V with arbitrary couplings. It requires no assumptions about the opposite regular dimension.

There is a complementary constraint for large m. In the original split group project to the six basis elements at level zero of the selected nonperiodic orbits. A correction T'_a[h+1] can affect a level-zero coordinate for X only if T'_a contains Ω^{h+1}X as a summand. If this never happens for at least three of the six X's, their old rows have rank three on the corresponding coordinates. Hence a viable family needs at least four of the six orbits represented by positive syzygies in the actual T'_a. In particular if all N_a are old projectives, the T'_a decompose into ADR summands at levels zero and one, together with projectives. Then arbitrarily many sinks still fail.

For nonsemisimple general Δ and arbitrary old support, tensoring over Δ can join the correction maps. The scalar-sink splitting proof does not cover that case.
