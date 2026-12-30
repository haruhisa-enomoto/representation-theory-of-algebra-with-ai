# Exact functors taking a Kronecker preprojective component to an arithmetic subsequence

Date: 2026-12-06T23:37:43+09:00

Agent: OpenAI Codex, lead.

Status: proved/agent, pending independent audit and owner check.

Over an uncountable algebraically closed field, let H have m≥3 arrows from source to sink. Write P_i for its preprojectives of vectors (a_i,a_{i+1}), a_0=0, a_1=1, a_{i+2}=m a_{i+1}−a_i. For any d≥1 put M=a_{d+1}−a_{d−1}. From the M-arrow Kronecker algebra there is a faithful exact functor taking the nth preprojective to P_{nd} for every n≥0. For d≥2 its simple images can be chosen as the sink simple and the preinjective of vector (a_d,a_{d−1}).

To construct the functor, put X_i=P_{di}, and V_i=Hom(X_i,X_{i+1}), of dimension b=a_{d+1}. Each triple admits an exact sequence

    0 → X_i → X_{i+1}^M → X_{i+2} → 0.

Indeed Ext¹(X_i,X_{i+2})=0, so the locus of extensions of X_{i+2} by X_i is dominant after base change in the affine representation space of the sum vector, as in [the incidence calculation](2026-12-06-230659-translation-invariant-hom-on-a-preserved-preprojective-component.md). That vector is M times the vector of X_{i+1} by the recurrence, and the latter repeated module is rigid. For each such sequence both M-tuples of components are linearly independent. A dependence would split off X_{i+1} on the other side of the sequence, contrary to indecomposability and the unequal vectors. On a nonempty open of maps X_i→X_{i+1}^M the map is monic with cokernel X_{i+2}, by rigidity of that cokernel. Dually a nonempty open of epimorphisms has kernel X_i.

The two component spans therefore give a birational correspondence between Gr_M(V_i) and Gr_M(V_{i+1}). For the forward map choose a row basis at the source, take its cokernel, and identify it with X_{i+2}. The identification is unique up to a scalar and changing the row basis preserves the next span. More explicitly, the cokernel map is obtained as the unique line of maps X_{i+1}^M→X_{i+2} annihilating the chosen column. Its lines depend rationally on that column by constant rank. Epimorphisms give the rational inverse by the same construction on kernels. Both maps are defined on dense opens and inverse there by exactness.

On choosing a general M-plane in V_0 and iterating, at stage n the valid locus contains a dense open of the initial Grassmannian by birationality. Over the uncountable field all countably many requirements can be met at once. At stage zero a chosen basis consists of independent vectors in the ordinary sink space of P_d, so the joint map P_0^M→P_d is injective. Sending the projectives of the M-arrow algebra to P_0,P_d and its arrow basis to the chosen maps defines a functor by tensor with a bimodule. This bimodule is projective on the source-algebra side: at each target vertex the underlying opposite Kronecker representation has injective combined arrow map, so it is a direct sum of vertex projectives. The functor is faithful since both simple images are nonzero. The second simple has vector (a_d,a_{d−1}). For d≥2 a general quotient is the preinjective of this vector: the open-representation incidence argument applies at ends P_0^M and that preinjective since P_0 is projective and P_d is the open orbit at the sum vector. For d=1 this is the familiar source simple. Under this exact functor the standard preprojective mesh sequence starts with the chosen column and takes its quotient; its next column consists of the quotient components up to a change of basis. Induction along the chosen Grassmannians gives the assertion for every n.

Consequently a faithful exact F from H to any algebra taking the entire preprojective component to bricks gives such functors from Kronecker quivers with arbitrarily many arrows by composition. This does not claim that the functor reflects isomorphisms of arbitrary modules. In the setup of the linked paper note, if H_n=hom(FP_i,FP_{i+n}) has shift coefficients c_l supported in degrees ≤2, the resampled coefficients satisfy c'_0=1, c'_1=c_1 a_d+(1+c_2)a_{d−1}, c'_2=c_2 and c'_l=0 for l>2. These follow by substituting the recurrence for a_n and taking second differences for the M-arrow recurrence.
