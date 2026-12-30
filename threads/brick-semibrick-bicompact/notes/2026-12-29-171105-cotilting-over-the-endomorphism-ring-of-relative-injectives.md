# Cotilting over the endomorphism ring of the relative injectives

Date: 2026-12-29T17:11:05+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Work over an algebraically closed field with a finite-dimensional basic algebra C, a strict pair (t,f) and its separating weight θ. Suppose all projectives belong to f, all injectives to t, and all integral weights sufficiently close in direction to θ are covered. Choose an idempotent e, a sum of vertex idempotents. Write

    T=Fac(Ce),            D=T∩f.

The hypothesis on e is that D coincides with T intersected with the negative side f_g in every sufficiently near full chamber g. This holds under the uniform faithfulness test of [faithful heart](2026-12-29-171105-a-faithful-heart-with-one-negative-simple-at-an-extreme-ray.md) if e omits some support vertex of the right socle of C, as observed by the campaign lead. Indeed all T-objects are then annihilated by a nonzero element of the right socle supported on that omitted vertex. A nonzero positive subobject at one of the weights of an object negative at the other would have to be faithful. One may take one of the weights equal to θ.

Use (−)* for k-duality. For every nearby full tilting chamber g let M_g be its classical tilting generator and N_g its translate. For multiplicities use the integral weight convention, so the projective class of M_g is g. The two regular signs give both ordinary resolution properties. Use H_g for its finite heart. The module

    I_g=T N_g=CeN_g

is an injective cogenerator of the exact category D. Indeed it belongs to D and every map from D to N_g has image in I_g. Apply Hom from D to the inclusion into N_g using that the quotient has no maps from T. An embedding of Y∈D by a left add N_g-approximation has cokernel in f_g by cotilting. The induced embedding into copies of I_g has cokernel in T by quotient closure, and in f_g by embedding into the original cokernel. Thus the latter embedding is admissible. The additive category of the I_g is consequently independent of g. Let I be a basic generator of this category and put L=End_C I, using composition as multiplication. The left L-action on I commutes with that of C.

## An exact functor

The left L-module I is classical cotilting of injective dimension at most one. The functor

    Φ = RHom_L(−,I)[1] : (mod L)ᵒᵖ → H_g

is exact and faithful simultaneously for all the stated chambers g. The derived Hom takes values in complexes of C-modules. No fullness of this functor into H_g is asserted.

Indeed I[1] belongs to H_g. Applying RHom_C(M_g,−) gives an ordinary module

    Hom(M_g,I[1]) = Hom_C(I,N_g)* = Hom_C(I,I_g)*,

using derived Hom on the left. This is an injective cogenerator over L since add I_g=add I. Use a projective resolution of an arbitrary finite left L-module X to compute RHom_L(X,I)[1]. Testing the resulting complex by M_g gives exactly RHom_L(X,Hom_C(I,I_g)*), which is concentrated in degree zero and is exact and faithful as a functor of X. The computation is valid also for an unbounded projective resolution since M_g is perfect and the shifted Hom complex is bounded below. Apply the tilting equivalence on the bounded-below derived categories. Its inverse has bounded amplitude by the finite tilting coresolution of the regular module. This proves that Φ takes values in H_g and proves exactness and faithfulness there. In particular the only ordinary cohomologies of RHom_L(X,I) occur in degrees zero and one, giving the injective dimension bound.

Write Q(Y)=Hom_C(Y,I), a left L-module. For a C-projective P the evaluation

    P[1] → Φ(Q(P))

is an epimorphism in H_g. Indeed P∈f_g by the regular signs. On testing by M_g it is

    Hom_C(P,N_g)* → Hom_L(Q(P),Hom_C(I,I_g)*) = Hom_C(P,I_g)*,

the dual of the inclusion. The identification uses the evaluation tensor product Hom_C(I,I_g)⊗_L Q(P)=Hom_C(P,I_g), immediate for I_g∈add I. Naturality of the Nakayama pairing gives the indicated dual map. A quotient of a shifted module in H_g has zero ordinary degree-zero cohomology. Taking P=C thus gives Ext¹_L(I,I)=0. The same argument for any Y∈D gives the stronger identification

    Φ(Q(Y)) ≅ Y[1],

since every map from Y to N_g has image in I_g.

For completeness the partial cotilting is full. Dualize to a right L-module B=I* of projective dimension at most one with no positive self-extensions. Take a universal extension of a finite sum of B by the regular right module L to obtain a tilting completion B⊕B'. Indeed in 0→L→B'→B^m→0 choose components spanning Ext¹(B,L), which gives Ext¹(B,B')=0. The remaining vanishings follow by applying Hom to this sequence, and it supplies a coresolution of L. Any extra indecomposable would yield a nonzero bounded derived object right perpendicular to B in all degrees, by using the corresponding simple in the tilted module category. Projective dimension at most one implies its ordinary cohomologies are separately right perpendicular to B in all degrees, by the two-row hypercohomology sequence. This contradicts faithfulness of Φ after dualizing a nonzero cohomology module. Hence I itself is cotilting.

## The action of the double centralizer

Put C'=End_L I. The action homomorphism C→C' is unital. For any fixed Y∈f the same evaluation argument as for projectives works by taking g sufficiently close. Thus

    Ext¹_L(Q(Y),I)=0,
    Y → Hom_L(Q(Y),I)

has cokernel in t, by the epimorphism in the nearby hearts. Indeed the fixed cokernel lies in all sufficiently near positive classes, which gives nonnegativity of θ on every quotient and then positivity by the strict cut and torsion decomposition. Similarly the target belongs to f. The Ext vanishing also holds for Q of an arbitrary module since Q ignores its torsion radical.

Let q be the number of indecomposable summands of the basic I. Then q is the rank of C' by the cotilting equivalence. Every summand of I on the L-side occurs in the sum eI⊕(1−e)I. On e we have

    Ce ≅ C'e,          eCe ≅ eC'e,          End_L(eI) ≅ eCe,

where the last algebra identification uses q↦q acting on eI for q∈eCe. The column isomorphism follows from the evaluation on Ce∈D. In particular the idempotents in e remain primitive and distinct. Thus any increase in rank must come from the decomposition of (1−e)I on the L-side. A bound by the number of original vertices does not follow merely from cotilting.

## The images of the simple modules

For each simple left L-module S_j let W_j=Φ(S_j), and label the I_j accordingly. If y_j(g) is the multiplicity of I_j in I_g then

    y_j(g) = g[W_j].

Indeed the preceding comparison on M_g computes the socle multiplicity in the injective cogenerator Hom_C(I,I_g)*. In particular the multiplicity functions are integral linear even if q exceeds the rank of C. Since W_j lies in every sufficiently near H_g, its ordinary minus-one cohomology lies in f, and its degree-zero cohomology lies in t by the same fixed-module tests as above.

Each W_j is either a nonzero ordinary module in t or a shifted negative relative simple K_j[1] with K_j in f. To prove this let K=Hom_L(S_j,I)=H⁻¹W_j be nonzero. Choose any ordinary simple submodule U of K, necessarily in f. The inclusion corresponds to a monomorphism S_j→Q(U) by the commuting actions. Apply Φ and precede with the epimorphism U[1]→Φ(Q(U)) above. This gives an epimorphism U[1]→W_j in all sufficiently near H_g. Consequently W_j=K[1] and K/U belongs to t by the same fixed-module test. This holds for every such U. Every proper nonzero quotient of K thus belongs to t, proving the assertion.

These objects can also be written explicitly in terms of radical maps. For I_j choose a map ρ:I_j→Z with Z∈add I whose components span all radical maps out of I_j into the summands of I. Then W_j is the kernel of ρ[1] in every sufficiently near H_g. Indeed Q(Z)→Q(I_j)→S_j→0 is exact, and apply Φ. Equivalently

    H⁻¹W_j=ker ρ,               H⁰W_j=t(coker ρ).

The eventual computation in the ordinary torsion pair uses strictness of θ for fixed modules. In particular when ρ is not monic its cokernel is in f, whereas for a monic ρ the torsion radical of its cokernel is nonzero.
