# The normalized flag complex and projective-total matchings

Date: 2026-12-29T13:36:42+09:00
Agent: Codex /root/sections (path model), /root (chain complex), /root/dg (matchings). The split-flag approach goes back to Codex /root/rank and /root/construct on December 20.
Status: proved/agent. No independent audit or owner check.

Let A be split basic selfinjective finite dimensional over a field k, with no semisimple summand. Use left modules. Write C for the stable category, and take projective-free representatives of its objects. Write S_i for the simples and I_i for their injective hulls. A flag of length l is a chain of submodules 0=X_0⊆...⊆X_l. It is reduced if each increment X_i/X_{i−1} is projective-free. A split projective flag is an indecomposable projective entering at a single step and then staying constant, or any sum of these flags. A projective summand of an increment splits off as a split projective flag by projectivity and injectivity. Krull–Schmidt gives uniqueness of the reduced part.

## Paths

The functor sending reduced flags to all diagrams 0=W_0→...→W_l in C is full, essentially surjective and reflects isomorphisms, with kernel in the radical. For essential surjectivity, add an injective summand to the target of any map to make it monic, proceed inductively and then take the reduced part. To lift a diagram map, start on the left. At each step the discrepancy of the square factors through a projective which, by injectivity, lets us extend this correction across the next inclusion. The endomorphism kernel contains no nonzero idempotent on a reduced flag. A summand mapping to zero would have projective terms, whence all its inclusions split and it is split projective. The local radical criterion in finite-dimensional endomorphism rings now applies. This proves the assertions. Thus isomorphism classes, direct sums and residue division rings are preserved. An inclusion in a reduced flag is strict precisely when its arrow is not an isomorphism in C, by the cone triangle with the projective-free increment as cone.

## The normalized chain complex

Work with the simplicial split Grothendieck groups of flags. In degree r≥1 take the split group on strict or nonstrict flags 0=F₀⊆F₁⊆⋯⊆F_r=Y of ordinary modules, modulo split projective flags. Here a removed indecomposable projective enters at one position and remains thereafter. This is the split group of diagrams X₁→⋯→X_r in the stable category, by the full/dense and isoclass comparison for diagrams. Faces d_i for 1≤i≤r delete F_i, including d_r which drops the total. The extra face d₀ passes to F₂/F₁⊆⋯⊆F_r/F₁. All faces preserve split-projective sums and the alternating sum squares to zero. Repetitions give degeneracies, and after normalization the basis is strict indecomposable flags with projective-free increments, modulo isomorphism, equivalently nonzero indecomposable diagrams starting with the arrow out of zero and all arrows nonisomorphisms. Differential deletes, then takes all indecomposable summands, suppressing summands with an identity arrow and split projective jumps. Exact stable Morita functors taking projectives to projectives preserve these operators. In particular inverse such functors give isomorphic based complexes since the external errors on a flag split.

Filter by the ordinary length of Y on normalized generators. Faces d₀,d_r strictly lower, and each middle face preserving total length has exactly one surviving summand (if there were several summands their individual lengths would be smaller). Modulo smaller length, at each total isoclass only inner faces matter. If Y semisimple only the simple stalks occur. If Y is nonsemisimple, the following acyclic matching contracts every remaining flag except for one with total each indecomposable projective, in degree two.

Let j be the last index with F_j not containing rad Y. Insert or delete F_j+rad Y immediately afterwards, which is proper by Nakayama. This preserves the entire ordinary endomorphism ring and hence indecomposability. For an indecomposable flag a projective summand of any increment splits off, so the only excluded partner is the single-stage projective flag. The critical flags left are 0<rad P_i<P_i. The coefficient of each paired face is ±1 by the strictly different dimensions of the flag at different stages. A gradient path inserting F_j+rad Y and deleting any other vertex that allows another insertion must delete F_j itself, as otherwise the new flag still contains the indicated inserted step. The index and length of the last stage not containing rad Y both decrease in that step. Thus the matching admits integral elimination in each weight with finite reach for every generator. Eliminate also the lower-weight terms in increasing weights, obtaining a homotopy equivalence with a complex in degrees 1 and 2 only.

The latter complex is exactly the Cartan map. In degree 1 the projection to the simple stalks is ordinary composition vector. Indeed the face of 0<U<X of length two is [X/U]−[X]+[U] with the classes of projectives zero, and elimination of [X] uses proper submodules and quotients with no projective summands if X is indecomposable nonprojective. The face of 0<rad P_i<P_i is [top P_i]+[rad P_i], with no projective summands and composition vector that of P_i. Thus degree 1 homology and degree 2 homology give the Cartan cokernel and kernel.

Omitting d₀, or trying to retain only projective-total diagrams, does not give the desired comparison. The two outer faces supply the part of the differential that sees the full projective composition vectors. In particular normalization is not compatible with dropping d₀ when the first edge is a repetition. With two fixed nonzero endpoints and the inner faces one may require both end arrows radical, but radical insertions can violate this requirement.

## Marking projective totals over finite fields

For a projective-free tester H write

    g_H(M)=dim Hom_C(H,M),   p_H(f:M→N)=dim ker Hom_C(H,f),
    d_H(X)=dim P_A(H,X),

where P denotes the ideal of maps factoring through projectives. For an ordinary inclusion X⊆Y with quotient V and stable arrow f:M→N, put U_X=P_A(H,X) and L_X=Hom_A(H,X), viewed as subspaces of L_Y. The map U_Y→P_A(H,V) is onto by projectivity and has kernel U_Y∩L_X. Hence

    dim U_Y/U_X = p_H(f)+d_H(V),
    dim L_Y/U_X = g_H(N)+p_H(f)+d_H(V).

In a reduced flag, write w_A(f)_H for this second dimension. It depends only on f since V is the projective-free cone. For H=S_i one has d_H(V)=0. Projective factors from S_i to a projective-free module vanish since a map out of an indecomposable projective to it kills the essential socle. Thus the increase in multiplicity of I_i is p_{S_i}(f). The projective multiplicity vector a of X_l has entries a_i=Σ_j p_{S_i}(f_j). In particular if W_l=0 then X_l=⊕ I_i^{a_i} and

    Σ_j p_H(f_j) = Σ_i [H:S_i] a_i − Σ_j d_H(V_j).

All these formulas apply to any other stable model B on C. In particular a second system T_j of simples provides a simultaneous marking b_j=Σ p_{T_j}(f) when W_l=0. Over a finite field either single marking gives finite coefficients as strict flags in an ordinary module of bounded size have bounded length and only finitely many possibilities over k.

A further elementary consequence is that a reduced indecomposable strict flag of positive length with projective total is obtained by appending the injective hull to a reduced indecomposable flag with nonzero stable total. A proper injective summand outside that hull would split off, and in C this operation just appends the terminal zero, preserving decomposability and strictness exactly when the former terminal object is nonzero. The additional projective marking is the vector of dimensions g_{S_i}(W_{l−1}), on either side using its own simples.



From here on take k finite and write D for the Serre functor on C. A path is a sequence
   0=W₀→W₁→…→W_r=0
with all arrows nonisomorphisms. We sum over nonzero indecomposable diagrams up to isomorphism, with sign (−1)^r. They correspond to reduced strict indecomposable submodule flags of projective total. Isomorphisms in the diagram category are pointwise. Indecomposability is equivalent to having local endomorphism algebra.

## A direct matching

For a strict flag F_i with projective total P insert or delete F_k∩rad P just before the first F_k not contained in rad P. This is an equivariant involution on all nonempty strict flags, by essentiality of rad P. It preserves the entire endomorphism algebra because every endomorphism of P preserves the radical and the inserted submodule is a functorial intersection. Thus it preserves indecomposability. A nonreduced indecomposable strict flag is exactly a single jump at the only stage, to an indecomposable projective. Excluding these leaves just 0<rad P_i<P_i unmatched. In the path language the unmatched paths are 0→D S_i→0 up to Nakayama reindexing. For each simple tester S_i define p_i(f)=dim ker Hom(S_i,f). The sum of p over the arrows counts the injective summands of P, so the signed sums weighted by these markings give precisely the individual labels.

## The matching for a finite tester

In fact one can match by any finite basic object C₀, subject to cutting down to the subspace where some arrow has nonzero kernel on H=Hom(C₀,−). A left detector, meaning H(X)≠0 when X≠0, suffices for every nonzero path by applying H at the last arrow. Write R=End(C₀). The H(DU), U∈add C₀, give all injective right R-modules. For every X, the natural map
    Hom(X,DU) → Hom_R(H X,H(DU))
is an isomorphism by Serre duality.

At the first arrow f:X→Y for which L=ker Hf≠0, choose an injective hull L→H(DU). Extend its inclusion over H X by injectivity and write g:X→DU for the corresponding map. Then (f,g):X→Y⊕DU is H-monic and projection to Y has kernel H(DU) on H. Factor through this pair to insert a term, except if (f,g) is an isomorphism. The choice of g has no effect up to isomorphism, as changes of the injective hull extend via endomorphisms of DU and the residual maps vanish on L, hence factor through Hf using injectivity again. This gives the appropriate triangular change of the middle term.

The restriction from endomorphisms after insertion to endomorphisms before insertion is onto, by the same extension argument for any compatible maps on X and Y. Its kernel is in the radical. For such an endomorphism the DU-component on DU vanishes on L after applying H, hence is in the radical by essentiality, and the other components are strictly triangular. In particular the insertion preserves indecomposability.

The exceptional case is exactly when f is a split projection with kernel DU for nonzero U∈add C₀. In that case write h:W→Y⊕DU for its predecessor, which is H-monic. The intersection of im Hh with H(DU) is essential in H(DU), unless the entire indecomposable path is 0→D C_i→0 for an indecomposable summand C_i of C₀. Indeed otherwise choose a nonzero injective direct summand H(DU₂) disjoint from that image. To do so take a simple socle summand disjoint from the intersection and lift its injective hull inside H(DU). Any nonzero intersection with that hull would contain the chosen simple. Writing U=U₁⊕U₂ accordingly, the DU₂-component of h is then a map from the image in H(Y⊕DU₁) to H(DU₂). Extend by injectivity and realize by a morphism Y⊕DU₁→DU₂. Subtracting it via a change of the middle term splits off a diagram supported at that single vertex. Indecomposability forces the stated exception, with r=2 since no arrow is an isomorphism.

Thus outside the exception, delete the middle term. Its replacement arrow f h has H-kernel isomorphic to the essential intersection, so is not an isomorphism. Reapplying the preceding insertion recovers the original path exactly up to isomorphism, by uniqueness of the injective hull and H-monicity of h. This proves the claimed matching.

Define u_i(f) as the multiplicity of the i-th simple in the socle of ker Hf. Their path sums are preserved by the common matching. In fact the replacement kernels are zero and an injective hull of the old kernel. A critical path has marking a single coordinate vector. If C₀ contains the A-simple list as summands, each u-total bounds all p-totals from above via the composition vectors of the corresponding injective hulls. Thus only finitely many paths occur at fixed u. The weighted signed sum equals the sum of coordinate monomials for C₀, with no exchanges of summation involved.

## Finite-width and infinite exchange

Let S,T be two disjoint generating orthogonal systems of scalar bricks, with S the ordinary simples. For C₀=S⊕T (using sums) write the syllable markings p_S,p_T,u_S,u_T as above. The radical of R has square zero since each nonzero two-step composite would split a map between two different indecomposable labels. Put M_{ij}=dim Hom(S_i,D T_j)=dim Hom(T_j,S_i), N_{ji}=dim Hom(T_j,D S_i). Then
    u_S≤p_S≤u_S+M u_T,      u_T≤p_T≤u_T+N u_S.
Indeed these are the dimension bounds from the socle and injective hull.

Matching just at S preserves p_S and u_T. In the insertion step any t:T_j→X in the T-socle of the common H-kernel composes to zero with all maps S→T_j. Thus it is killed by g:X→D S^a, by Serre duality. No other T-socle element appears in ker H(f,g), and the split projection contributes only S-socle. Dually the T matching preserves p_T and u_S. Denote by ∑ the signed sum over paths. We obtain
    ∑ x^u_S y^u_T = Σ x_i + Σ y_j,
    ∑ x^p_S y^u_T = Σ x_i,        ∑ x^u_S y^p_T = Σ y_j.
All three series have finite coefficients. The compatibility of any two at one fixed u_T gives a finite-width relation in p_S,u_S, but finite width does not authorize exchanging the two sums. Indeed for each unit u_T the two totals already visibly differ.

For context, on the stable labels define m_Z(f) to be the kernel dimension of the map at the indecomposable label Z in the semisimple quotient of the additive category (use the residue division field). A common front matching preserves every m_Z outside the set D C₀ since only those labels are added or deleted. Moreover, when one takes C₀=D⁻¹ applied to all the labels in any fixed finite additive subcategory in which paths are to be considered, the u-marks are precisely m. This follows by identifying H on that subcategory with the complete injective-module category for R and the socle maps with the semisimple residue matrices. In particular the same finite-width issue persists on finite label subcategories.

The alternating path from a critical label D T_j for C₀ against the S matching is unbounded when M e_j≠0. It begins by inserting the minimal left approximation g:D T_j→D S^a with a=M e_j, yielding 0→D T_j→D S^a→0. The approximation induces an isomorphism on Hom(S,−) by construction, and kills the socle of H(D T_j). The common matching inserts the graph of g, followed by the split projection from D S^a⊕D T_j to D S^a. This graph is split monic. The S matching now sees that projection as the first singular arrow and factors it using the same g on its D T_j summand. The same two steps repeat with identity maps added on the accumulating D S^a terms. Every new arrow in the prefix is split monic. This is an actual infinite alternating path of indecomposable diagrams, entirely within a fixed finite additive subcategory.

## Canonical implications

The alternating differential gives a common integral model for the two Cartan complexes. Its homotopy type retains the kernel and cokernel. The projective-total matching counts each simple over a finite field with its own markings. The actual infinite path above prevents using that matching to identify the two unmarked counts.
