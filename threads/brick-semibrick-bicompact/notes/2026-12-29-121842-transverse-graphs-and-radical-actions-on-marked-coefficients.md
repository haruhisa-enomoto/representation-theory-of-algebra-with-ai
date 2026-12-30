# Transverse coefficient graphs, rectangular matrix spaces, and nilpotent compressions

Date: 2026-12-29T12:18:42+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Discovery by the geometry subagent. Proved/agent conditional linear algebra, pending owner review.

All vector spaces here are finite over an algebraically closed field. Suppose Ω is a unital subalgebra of End(D⊕W) preserving D, with matrices written as

    z = [ a_z   c_z ]
        [ 0     b_z ].

Assume z↦c_z is onto Hom(W,D). Equivalently the complement W of D belongs to the open orbit of the units on the complement chart, by the tangent calculation. In the dual socle model the notation is Ω the effective image of the amplified coefficient algebra Γ_m, D the amplified mark J(m) and W a generic complement. Write H for the subalgebra c_z=0. Suppose a Γ_m-invariant subspace of (D⊕W)⊗V is transverse to W⊗V and write it as the graph of T:D⊗V→W⊗V, where r=dim V. In formulas below tensoring scalar-space maps with 1_V is implicit. Invariance gives

    T c_z T=b_z T−T a_z.                                             (1)

For ω∈W* and d∈D put T(ω,d)=(ω⊗1)T(d⊗1)∈End(V). Assume that these slices act irreducibly on V. This follows, for instance, if all nonzero proper U⊂V give an intersection of the graph with (D⊕W)⊗U of dimension strictly smaller than (dim D)(dim U), since an invariant U gives equality. For r>1 the span B of the slices is then the full matrix algebra. Indeed for every ω,d,η,e choose z with c_z=d⊗η. Equation (1) gives

    T(ω,d)T(η,e)=T(ω b_z,e)−T(ω,a_z e).                           (2)

Thus B is an algebra and a nonzero ideal in the unital algebra it generates, which is End(V) by Burnside's theorem.

## Rectangular slice spaces

Let P⊂D and L⊂W be Ω-submodules. Define

    F(P)={v∈V : T(P⊗v)=0},
    G(L)=span of the images of T(ω,d) for all ω vanishing on L.

Then the span of T(ω,d) with ω vanishing on L and d∈P is precisely

    Hom(V/F(P), G(L)) ⊂ End(V).                                      (3)

To see this, (2) makes the unrestricted-row space for P a left ideal of B and the unrestricted-column space for L a right ideal. These ideals are the matrices vanishing on F(P), respectively those with image in G(L), by the elementary description of matrix ideals. Their product in right-ideal times left-ideal order equals their intersection and is in the restricted space by (2). The opposite containment is automatic. In particular

    (r−dim F(P)) dim G(L) ≤ (dim P) (dim W/L).

For any finite lists of P and L one may sum these spaces, so the rank of the sum of the tensor rectangles on the right controls the rank of the sum of the corresponding rectangles on the left.

## Faithfulness and square-zero ideals

Say that the graph has no nonzero pure coefficient subspace and its coefficient contractions span D⊕W. Equivalently T(d⊗V)=0 forces d=0, and (ω⊗1)T=0 forces ω=0. These conditions are preserved by passage from a configuration to an amplification with all vertex multiplicities positive. Then H acts faithfully on D and W separately. Indeed for x∈H one has x_W T=T x_D. If either restricted action is zero, the corresponding hypothesis forces the other one to vanish.

For all x,y∈H the projection of x Ω y is precisely the space of maps W→D with image in xD and kernel containing ker y_W. This follows at once from c_{x z y}=x_D c_z y_W. In particular, for x,y nonzero,

    dim x Ω y ≥ (rank x_D)(rank y_W)>0.

Thus H meets any square-zero two-sided ideal of Ω trivially. This includes the radical power with exponent at least half the Loewy length. The last conclusion uses neither irreducibility of the slices nor (3).

## Uniform nilpotence of compressed slices

Let I⊂rad Ω be a linear subspace contained in H, and write ℓ for the Loewy length of Ω. All the slices of T restricted to I D, meaning the span of the images xD for x∈I, generate a nilpotent algebra of index at most 4^(2ℓ). In particular the submodule Ω I D of D has F(Ω I D)≠0 when V≠0. Dually the quotient of W by the largest Ω-submodule contained in the common kernel of I on W has restricted slice space with proper total image in V.

For one x∈I the compression to D'=xD and W'=xW makes sense because x_W T=T x_D. On D'⊕W' take the action of the nonunital algebra x Ω. Its radical length is at most ℓ, and the off-diagonal blocks span Hom(W',D') by surjectivity for Ω followed by x_D. The graph is invariant under this action on these compressed spaces, so (1) and (2) still hold for it. For a basis x_1,...,x_t of I apply the same argument once to the diagonal operator with those blocks in Mat_t(Ω), using the diagonal amplification of T. Its slice span is exactly the sum of the individual compressed slice spaces.

Here is the quantitative step for a nilpotent algebra C with C^ℓ=0 replacing Ω. For p,q≥0 take the span B_{p,q} of the slices with ω in (W')* C^p and d in C^q D'. Use full spaces for zero powers. Formula (2) makes B_{p+1,q} a right ideal and B_{p,q+1} a left ideal in B_{p,q}, and B_{p,q}²⊂B_{p+1,q}+B_{p,q+1}. If the two smaller algebras have nilpotence bounds a,b, a product of a+b terms each chosen in one of the two vanishes. Indeed either at least a factors belong to the right ideal and we absorb intervening factors to their right, or the dual assertion applies to the left ideal. Thus B_{p,q} has nilpotence bound 2(a+b). Since it vanishes if either index reaches ℓ, the stated bound follows. No irreducibility is needed for this argument.

For v in the common kernel of these slices, T(I D⊗v)=0. The set of d with T(d⊗v)=0 is Ω-stable by (1), hence contains Ω I D. For the dual statement the common annihilator λ of the images satisfies (1⊗λ) T(D⊗V)⊂ker I_W, since x_W T=T x_D. In the original graph the coefficient projection via λ is an Ω-submodule of D⊕W. Its image in W is therefore contained in the largest Ω-submodule of ker I_W, which proves the assertion.

These restrictions are conditional on transverse graph hypotheses as indicated above. The scalar-brick condition by itself gives scalar centralizer of the slices, which is weaker than irreducibility.

## Local marked coefficients have no nonzero admissible configurations

Use the marked duality statement in [the theorem on marks](2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md) where indicated.

Let Γ be a finite-dimensional local algebra over an algebraically closed field, D⊂E a submodule and E=D⊕W a vector-space decomposition. Write the action of z in block form [a_z,c_z;0,b_z]. Assume the units of Γ have a dense orbit on the complements to D. This orbit is the entire affine complement chart: the scalar subgroup acts trivially and unipotent orbits on affine varieties are closed. Here one may use Kostant–Rosenlicht as in the [2026-12-06-232422](2026-12-06-232422-invariant-submodules-in-the-socle-line-chamber.md) note. Equivalently one can choose W in the open orbit and work only with it below. At such W the map

    R=rad Γ → Hom_k(W,D),        z ↦ c_z,

is surjective. Indeed the stabilizer is the unit locus of a linear subalgebra, hence smooth, and scalars contribute zero to the derivative.

For a Γ-submodule K⊂E⊗V, suppose K contains no D⊗v for nonzero v. Then

    K∩(W⊗V)=0.

When V has finite positive dimension one even has dim K < (dim D)(dim V). Dually if (1⊗λ)K is not contained in D for any nonzero coefficient functional λ, the projection of K to D⊗V is onto and dim K > (dim D)(dim V) when V is finite and nonzero. In particular there is no nonzero finite admissible configuration. There is also no infinite one, as explained below.

### Proof through one socle vector

Write π:E⊗V→N for the quotient and W_q=R^q W, where R acts on W by the quotient action b. No nonzero subspace X⊂V satisfies

    π(D⊗X) ⊂ π(W_q⊗X)                                               (1)

for any q≥0. Otherwise take q largest. Such q is bounded since the left side is nonzero by the purity hypothesis and the radical is nilpotent. The left side is a nonzero Γ-module, so contains a nonzero vector y killed by R. Write y as π(Σ w_i⊗v_i) with w_i independent in W_q, v_i in X and Y=span{v_i} nonzero. For z∈R,

    0 = z y = π(Σ c_z w_i⊗v_i + Σ b_z w_i⊗v_i).

The first sum ranges over D⊗Y by surjectivity and independence. The second sum belongs to W_{q+1}⊗Y. This gives (1) at q+1 with Y, a contradiction.

If there is a nonzero relation Σ w_i⊗v_i∈K with w_i independent in W, the same equation with y=0 yields (1) at q=1. Thus projection to D⊗V is injective. It cannot be onto for V≠0, since that gives (1) at q=0 with X=V. This proves the strict dimension assertion. Finite duality gives the other assertion by applying this proof to the annihilator in E*⊗V* with mark D^⊥. For infinite V the same duality gives surjectivity: E is finite, so (E⊗V)*=E*⊗V*, and a proper image would admit a nonzero annihilating functional contradicting the injectivity assertion for the dual configuration. This proves simultaneous impossibility in arbitrary dimension.

The argument also controls arbitrary K that need not pass either marked test. Put F={v:D⊗v⊂K}, and let G be the support of the image of K in W⊗V, meaning the span of its coefficient contractions. For any finite nonzero U⊂V, if dim(K∩E⊗U)≥(dim D)dim U, the subspace U meets F nontrivially. For any finite-codimension proper U⊂V, if the projection of K to E⊗(V/U) has dimension at most (dim D)dim(V/U), then U+G≠V. This follows by applying the two assertions on the indicated subspace and quotient.

### Indecomposable marked summands

Assume now that Γ need not be local, and the hypotheses of [the theorem on marks](2026-12-29-121842-removing-semistable-quotients-of-a-generic-brick-and-open-orbits-at-a-mark.md) hold for (Γ,E,J). Let C be any larger unital algebra of operators on E containing the image of Γ. It need not preserve J. Put B={a∈C:aJ⊂J}, which does contain the image of Γ. Each primitive idempotent e of B gives a local action on eE preserving eJ and transitive on complements to eJ, by applying the duality theorem to the enlarged algebra B with projective Be. In particular eJ is a waist, meaning comparable with every eBe-submodule. Indeed if a submodule M were incomparable, the dimension of M∩W would vary over complements W of eJ. To see this let N be its image in the quotient by eJ and U=M∩eJ. Then a complement given by a graph meets M in the kernel of the difference between its induced map N→eJ/U and the fixed one defining M/U. Both spaces are nonzero by incomparability.

In fact eCe=eBe. Take a composition series of eE for eCe. Every term is an eBe-submodule. If eJ were not itself a term, successive terms M⊊N would satisfy M⊊eJ⊊N. By density the action of eCe on N/M is the full matrix algebra. Under this action eBe is precisely the inverse image of the stabilizer of eJ/M, because the operators in eCe vanish on (1−e)E. This would give a quotient of the local algebra eBe onto a proper parabolic algebra with two simple factors. Thus eJ is a term, establishing the equality. In particular every primitive idempotent of B is primitive in C.

Apply this to C={a∈End(E):(a⊗1)K⊂K} for any configuration, without assuming admissibility. The algebra C is the endomorphism algebra of the representation of the r-arrow Kronecker quiver with spaces K,E and arrows the coefficient contractions in a basis of V*, since all operators on K in a morphism are determined by the operator on E. Thus an indecomposable summand after adding the mark J is already indecomposable before adding it. Its mark is the unique invariant subspace of that dimension for the full unmarked endomorphism algebra, by the waist property. This argument uses only finite V in the quiver interpretation.

### A uniform bound for iterated saturation

Define U₀=0 and

    U_{h+1}={v∈V: π(D⊗v)⊂π(E⊗U_h)}.

These subspaces increase. Let d,w be positive integers with R^d D=0 and R^w W=0. The iteration stabilizes by step 1+L(0,0), where L(d,q)=L(p,w)=0 and

    L(p,q)=L(p+1,q)+L(0,q+1)+1        (p<d, q<w).

The terminal subspace is the largest X with π(D⊗X)⊂π(W⊗X), or equivalently the largest X for which K∩(E⊗X) projects onto D⊗X. The bounds depend only on Γ and the two modules and hold also for infinite V.

Indeed put D_p(X)=π(R^p D⊗X) and W_q(X)=π(R^q W⊗X). Induct on q decreasing, and then p decreasing, to show

    D_p(X)⊂W_q(X)  ⇒  D_p(X)⊂π(E⊗U_{L(p,q)}).

This is immediate at the boundary indices. Apply the induction at (p+1,q), then quotient V by U_l and N by π(E⊗U_l), with l=L(p+1,q). In this quotient the corresponding saturation sequence is U_{l+h}/U_l by definition. The image of D_p(X) is killed by R. Write each nonzero y in this image as π(Σ w_i⊗v_i) with w_i independent in R^q W, and put Y=span{v_i} in the quotient coefficient space. Applying R as before gives D_0(Y)⊂W_{q+1}(Y) in the quotient. By induction there Y is contained in its saturation term L(0,q+1)+1. Thus the expression for y is contained in the image of E tensored with that term, as required. This proves the implication.

Now D_0(X)⊂W_0(X) implies X⊂U_{L(0,0)+1}. Conversely π(E⊗U_h)=π(W⊗U_h) at every step by induction, so every term satisfies that condition. This proves stabilization and maximality. Every endomorphism of the configuration preserves the entire saturation sequence by its definition.


### Uniform strict loss on one side of a mark

There are constants c>0 and C depending only on the local data such that, for F and G above and every finite V of dimension r,

    (dim D)r + c r − C codim_V G  ≤  dim K  ≤  (dim D)r − c r + C dim F.

The same estimate holds on any coefficient subspace or quotient, with its actual induced configuration. For the upper bound, the case D=0 is immediate with F=V, so suppose u=dim D>0 and put v=dim W. Retain D_p(X),W_q(X) above and put a_{p,q}(X)=dim(D_p(X)+W_q(X))/W_q(X). We claim

    dim D_p(X) ≤ C_{p,q} (a_{p,q}(X)+dim F)

for all X, with fixed positive constants. This is immediate with constant one when p=d or q=w. For decreasing q and then decreasing p, the term dim D_{p+1}(X) is bounded by C_{p+1,q}(a_{p,q}(X)+dim F). Choose a basis of D_p(X)∩W_q(X), lift each vector to W_q⊗X where W_q=R^q W, and take Y⊂X to be the span of all their coefficient supports. Applying arbitrary radical elements to the lifts gives D_0(Y)⊂D_{p+1}(X)+W_{q+1}(Y). Indeed for each individual lift its coefficients at independent W_q vectors can be independently mapped to every vector of D, and the action on the element downstairs lands in D_{p+1}(X). Therefore

    dim D_0(Y) ≤ C_{0,q+1} (dim D_{p+1}(X)+dim F).

The map Y→Hom(D,D_0(Y)) induced by π has kernel Y∩F. Thus dim Y≤u dim D_0(Y)+dim F. The intersection D_p(X)∩W_q(X) has dimension at most v dim Y. Adding a_{p,q}(X) proves the inductive bound. Finally

    a_{0,0}(V) = (dim D)r − dim pr_D K,
    r ≤ u dim D_0(V)+dim F.

This bounds dim pr_D K from above by (dim D)r−c r+C dim F. To bound the kernel of pr_D on K, repeat the lift argument on a basis of K∩(W⊗V), whose images downstairs are zero. The corresponding Y now satisfies D_0(Y)⊂W_1(Y), giving dim Y≤(u C_{0,1}+1)dim F. The kernel has dimension at most v dim Y, as needed. Duality supplies the lower bound.
