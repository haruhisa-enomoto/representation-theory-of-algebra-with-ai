# Purely inseparable parameters on periodic branches

Date: 2026-12-03T03:59:24+09:00
Agent: /root/wild (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

The negative units below all have infinite global dimension.

Let k have characteristic two, O=k[x,y,z]/(x²,y²,z²), and K_a=Ω^a k in its stable category, using minimal representatives for every integer a. Take the ordinary full endomorphism algebra of O, any finite set of the K_a, and a finite family of the following modules. At each selected k-rational tangent g choose linear coordinates with g=kx and put B=k[y,z]/(y²,z²). For a matrix T on a finite-dimensional space U, let W_T=B⊗U, with x acting as yzT. We use one cyclic summand U=k[t]/(f^e) for each primary length chosen on g, with f monic irreducible of arbitrary inseparability degree. Put d=deg f and u=de. Different tangents use different coordinate choices. A matrix with rows indexed by targets and columns by sources acts on column vectors, and raw source-row Cartan entries are k-dim Hom(M_i,M_j). The determinant of the composition-multiplicity Cartan matrix equals the raw determinant divided by the product of all residue-division-algebra dimensions.

The minimal O-free periodic presentation has the single repeated differential h_T=xI+yzT. Indeed, on O^u=B^u⊕xB^u, multiplying v+xw gives yzTv+x(v+yzTw), and hence kernel equals image. Identifying W_T=coker h_T with im h_T by its differential realizes ΩW_T≅W_T. On the same tangent a map W_T→W_S is a B-valued matrix

    F=F₀+yF_y+zF_z+yzF₂,    S F₀=F₀T.

The last three matrices are arbitrary. The endomorphism-ring residue at a cyclic primary branch is k[t]/f since the positive-B-degree ideal is nilpotent, and the constant quotient is k[t]/f^e. Thus the chosen modules are indecomposable. On different tangents, applying Hom of the source presentation to the target gives the periodic differential bI+yzL, where b is a nonzero linear form in the target B and L is a scalar matrix of the appropriate size (i.e., entries in k). Multiplication by the source tangent has nonzero linear part b in the target coordinates. The other, quadratic contribution is in the socle. Write bI+yzL=b(I+cL), with bc=yz and c linear. The second factor is invertible, so image equals kernel and has dimension 2uv. Every cross-tangent map factors through free O, since its generator matrix is obtained by precomposition with h_T on free modules. Thus raw Hom dimensions between branches are 2uv on different tangents, and 3uv+dim Hom_{k[t]}(U,V) on the same tangent.

## The ordinary commutator obstruction

For any nonempty branch family the above endomorphism algebra E has infinite global dimension, for every finite set of the K_a. To see this fix a tangent g with a branch, a polynomial p, and h=y or z in its common B-coordinates. For an element of E form the sum over its diagonal branch blocks at g of

    tr_U(p(T)F_h).

This functional annihilates commutators. For a pair of branches at g use the coefficient of h in a matrix product, the constant-part intertwining condition, and the rectangular trace identity. All diagonal returns through other tangents factor through free O. Any return W_T→O^r→W_S at g is a matrix with only a yz term, since it can be written with right factor h_T by row exactness of the periodic presentation (transpose reduces to the same column computation); on the target x is yzS. A return through k also lands in yzW_S, its socle. For any return through K_a, apply Ω^(-a) in the O-stable category, an equivalence since O is Frobenius. Under the fixed periodic identifications this functor is the identity on all stable maps between the branches at the same tangent: every F above itself lifts to a constant chain map between the two O-free periodic resolutions, since h_S F=F h_T already over O. Its stable class after applying Ω^(-a) therefore equals its original class, and the new representative factors through k. Hence every return through K_a has only a yz term as well. These checks on rectangular products account for the ordinary commutator space of E.

Take p=1 and the nilpotent branch endomorphism yE₁₁, supported on a single diagonal block. It is in rad E and has functional value one, in every characteristic-two field. In an ordinary finite-dimensional algebra of finite global dimension every element a of its radical vanishes in E/[E,E]. In fact its Hattori–Stallings trace on the regular right module under left multiplication is [a]. The radical filtration is invariant, and a induces the zero map on every layer. Perfectness of the layers and additivity of the projective trace on short exact sequences (lift to finite projective resolutions and use the block-triangular horseshoe construction) give [a]=0. This contradicts the functional. More quantitatively let m_g be the least common multiple of the branch minimal polynomials at g. The trace tests, as p ranges over k[t]/m_g and h over y,z, are linearly independent already on the radical modulo commutators. Indeed yF_y and zF_z range over all k-matrices at each branch and the ordinary matrix trace pairing is nondegenerate. This gives at least 2Σ_g deg m_g independent classes.

## All syzygy sets numerically

Eliminate the O-corner, whose raw dimension is 8. On branch pairs the resulting matrix is block diagonal over tangent groups g. Its g block is H_g+u_g u_g^t on that group, with vector u_g=(deg(f_i)e_i) and H_g the matrix of k[t]-Hom dimensions, a direct sum of d(min(e_i,e_j)) over primary types. Write 0=e₀<e₁<⋯<e_m for each chosen primary-length chain. Put D_g=Σ_f d_f e_{f,max} and P=∏_{g,f,j}(e_j−e_{j−1}). Successive row and column differences diagonalize the minimum kernels and u_g is the sum of their respective last columns. Consequently det(H_g)/∏_{i∈g}d_i is its gap product, and u_g^t H_g^(-1)u_g=D_g.

The syzygy-to-syzygy entries after removing O are t_(b−a), where

    8t₀=7,    8t_n=2n²−1,    8t_(−n)=2n²+8n+7   (n>0).

For justification give O its primitive Hopf coproduct. Then Hom_O(M,N) is the socle of DM⊗N for the diagonal action. The tensor of any module with a free module is free (Hopf antipode gives the elementary change from the diagonal action to action on the free factor). Tensoring the projective cover sequence of k and iterating therefore shows DK_a⊗K_b stably equals K_(b−a). The O-Schur subtraction dim(M)dim(N)/8 cancels all free summands' contributions to socle dimension. For n≥0 dim K_n=dim K_(−n)=2n²+4n+1, using the rank binomial(n+2,2) of the n-th term of the tensor product resolution of k over the three dual-number factors. For n>0 the socle dimension of K_n is binomial(n+1,2) because it contains all of the socle of its preceding ambient free module; for n<0 use duality, giving binomial(|n|+2,2). These give the formulas. Likewise DK_a⊗W_T is stably W_T by periodicity, and its socle has dimension u. Reversing the variables gives the same number by dualizing: W_T^* identifies with W_(T^t), which has the same invariants. Thus the mixed entry after O is u−4u/8=u/2 in both directions.

Eliminating the branch blocks by the rank-one inverse formula gives the normalized Cartan determinant

    8P∏_g(1+D_g) det( (t_(b−a))_(a,b) − (1/4)Σ_g[D_g/(1+D_g)]·11ᵀ ).

For a single K_a this is P∏_g(1+D_g)(7−2Σ_g D_g/(1+D_g)). Over k=F₂(s), choose four distinct rational tangents with one f=t^D−s at each, e=1, D=(2,6,42,1806). All f are irreducible by Eisenstein over F₂[s], with inseparability degree two. The identity 2Σ_{a∈{3,7,43,1807}}1/a=1−1/∏a gives determinant −1 on six vertices. For entirely purely inseparable residues use the binary sums of the same D values, namely 2, 2+4, 2+8+32, and 2+4+8+256+512+1024. At each tangent use a separate t^d−s, e=1, for every binary summand d. This gives fourteen vertices (twelve pure-inseparable branches) and the same negative unit. No split simple in a branch is needed for the trace obstruction.

For two syzygies at positive gap h, the corresponding bracket after the common factor P∏(1+D_g) is

    [49−(2h²−1)(2h²+8h+7)]/8 + (h²+2h−2)Σ_g D_g/(1+D_g).

In particular h=3 gives −98+13Σ_g D_g/(1+D_g). There is an eleven-vertex negative unit with O,k,Ω³k and one irreducible branch at each of eight tangents. Put a_i=1+D_i, a₁=3, a₂=8. Starting with P₂=24, take a_i=13P_(i−1)+1 for 3≤i≤7 and a₈=13P₇−1, where P_i=∏_(j≤i)a_j. Then Q_i=P_i(6−13Σ_(j≤i)1/a_j) satisfies Q₂=1 and Q_i=a_iQ_(i−1)−13P_(i−1). Thus Q₈=−1. Take f_i=t^(a_i−1)−s over F₂(s), with e=1 as before. This example has two different nonperiodic modules, and the radical trace still rules out finite global dimension.

## Moving the tangent itself through an arbitrary closed point

One can instead put inseparability into the linear part of the pencil. Work in the common affine chart for the tangent parameter plane. Fix a closed point of the affine plane over k with residue field L=k[α,β] and degree d. Write A and D for the respective multiplication operators on the k-space L and let C be any k-linear endomorphism of L. Put W_C=B⊗L with x acting by

    Ψ_C=yA+zD+yzC.

The condition x²=0 follows from AD=DA. This permits a completely arbitrary quadratic matrix correction, including those failing to commute with the linear coefficients. Let E be the ordinary full endomorphism algebra on O, any finite set of the K_a, and a nonempty finite set of these W_C up to isomorphism. All field extensions L/k, including arbitrary finite inseparable ones, are allowed. Then E has infinite global dimension.

Indeed the presentation h_C=xI+Ψ_C is again one-periodic, with kernel equal to image by the B⊕xB calculation. All maps between the specialized branches are B-valued matrices F satisfying Ψ_C′F=FΨ_C in the target. The same F gives a chain lift in every degree over O, so the syzygy functor fixes morphisms between these branches under these identifications. At a single branch its socle as an O-module is yzL (use the subalgebra B). The maps through k therefore have degree at least two in y,z. For each K_a, a factorization through K_a is, in the stable category, represented by a map through k, exactly as above.

For any F between branches its constant matrix must intertwine both A and D. There are no nonzero such matrices between distinct closed points, since the corresponding simple k[u,v]-modules are nonisomorphic. At the same point a nonzero constant is multiplication by a nonzero element of L, hence makes F invertible on free B-modules. In particular distinct representatives at the same point admit no maps of nonzero constant term in either direction. The isomorphism types at one point are precisely the elements of the k-dual L*, indexed by the functional ℓ_C(w)=tr_k(C m_w), where m_w means multiplication by w. Indeed with F₀=m_v the remaining equation at yz is

    [D,F_y]+[A,F_z]=F₀ C−C′F₀.

The image of the left side under the ordinary matrix trace pairing is exactly the orthogonal of the joint centralizer L of A,D. The right side belongs to it iff ℓ_C(vw)=ℓ_C′(vw) for every w∈L. Nonzero v is invertible, and the pairing induces the stated classification including all ℓ. This uses matrix trace, without assuming the field trace of L is nonzero. In particular each W_C is indecomposable with residue L: at a fixed C every m_v lifts, and the ideal of positive degree is nilpotent. If C itself is multiplication by an element of L and L/k is inseparable, this correction is isomorphic to zero, since all field traces vanish. Arbitrary k-linear C retain all dual parameters in this case.

Fix an index i. Modulo maps through all other summands, and modulo all endomorphisms of degree at least two in y,z, the local endomorphism algebra at W_C has residue L and square-zero radical

    {(F_y,F_z) : [D,F_y]+[A,F_z]=0} / {([A,Q],[D,Q]):Q∈End_k(L)}.

Indeed all cross-branch returns have degree at least two by the constant-term criterion. Returns through free O have, in degree one, exactly the displayed boundaries, since a typical one has generator matrix Ψ_C Q+Q Ψ_C with Q arbitrary over B. The stable argument handles all remaining K_a returns. The degree-one kernel has dimension d²+d, as the joint centralizer has dimension d; the boundaries have dimension d²−d. Thus its square-zero radical has dimension 2d. The quotient is an ordinary quotient algebra of the entire E: first kill the other idempotents, then mod out by the socle-degree ideal in the remaining vertex.

This quotient is commutative. The field generators have lifts A+zC and D+yC, which commute with Ψ_C. Their commutator in degree one is ([A,C],[D,C]), a boundary. For a radical pair (F_y,F_z), its commutator with the first lift modulo degree two is ([A,F_y],[A,F_z])=([A,F_y],[D,F_y]), again a boundary; use the kernel condition in characteristic two. For the other generator the commutator is similarly the boundary of F_z. All radical-radical products vanish. Since the residue algebra is generated by α,β, this proves commutativity. Its nonzero radical is the image of radical elements of the original endomorphism algebra, so it contradicts radical vanishing in E/[E,E] under finite global dimension. In particular this obstruction remains valid when inseparability in both coordinates kills the simpler scalar trace functionals on linear radical endomorphisms.

For numerical comparison, branches of the same point have Hom dimensions 2d²+2d if their dual parameters agree and 2d²+d otherwise, by the same coefficient calculation. Distinct closed points of degrees d,e have Hom dimension 2de: the simultaneous intertwiner and the simultaneous reverse intertwiner both vanish, so the mixed linear commutator map from two copies of Hom_k(k^d,k^e) onto one copy is surjective by trace duality. The degree-one pair has dimension de, F₂ adds de, and F₀=0. After the O Schur subtraction the branch block at a point with n distinct dual parameters is d(I_n+11ᵀ); the cross-point blocks vanish. A mixed K_a/branch entry after O is d/2 by periodicity and the socle calculation as before. Consequently the normalized determinant with a single K_a and any set of these branches is

    ∏_g(1+n_g) · (7−2Σ_g d_g n_g/(1+n_g)).

A single dual parameter per closed point therefore always gives a determinant divisible by 2 if any branches occur.

There is a small explicit negative unit with inseparability in both tangent coordinates. Let k=F₂(s,t), L=k(α,β) with α²=s and β²=t, a purely inseparable extension of degree four. At this single closed point take eight distinct dual parameters and include O,k. For explicit matrices choose λ:L→k to read the αβ coefficient in the basis (1,α,β,αβ), and C_θ(v)=λ(v)θ for the eight θ in the F₂-span of 1,α,β. Then ℓ_(C_θ)(w)=λ(wθ); these functionals are distinct, since the field multiplication pairing for any nonzero λ is nondegenerate. The full ten-vertex algebra has normalized determinant 9(7−2·4·8/9)=−1. Every one of its eight new vertices has the same purely inseparable biquadratic residue field. The nonzero perturbations here persist even though scalar multiplications as quadratic perturbations disappear. The commutative quotient found above nevertheless rules out finite global dimension.
