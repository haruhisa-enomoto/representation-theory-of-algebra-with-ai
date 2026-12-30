# The largest common stage at two endpoints

Date: 2026-12-29T16:46:22+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Conditional on the minimum model of Claim 95 as in the [vertices argument](2026-12-29-161257-unbounded-vertices-with-two-separated-sets-of-labels.md). All modules are finite left modules over an algebraically closed field. Fix an additive positive length d and z such that z≥0 on t and h=z−d≤0 on f. Assume positive and negative active labels both exist, so by the vertices note both lists are finite. Write P for the direct sum of the positive active labels and U for that of the negative ones. Write S for the largest genuine stage acting on both lists. It exists by the sum and exhaustion arguments of 2026-12-15-235429, applied to this finite list. All the labels remain labels over S by restriction of the cut. They have respective semistable slopes 0,1 for z/d over S and over the base B.

## The maximality test

Use the restricted signs over S, still denoted by t and f. For any T in t and V in f a tensor in

    Hom_{Sᵉ}(T⊗D V,F/S) ≅ Hom_S(T,τ⁻V) ≅ Hom_S(τT,V)

vanishes if all the composites T→τ⁻V→P and U→τT→V vanish, where the first arrow of the first composite and last arrow of the second are the two corresponding maps. Indeed otherwise the preimage in F of the tensor image is a larger genuine stage acting on every active label, by the two loss tests of 2026-12-15-235429 and its opposite. In particular

    Hom_S(τT,V)=0    if Hom_S(T,P)=0 and Hom_S(U,V)=0.             (1)

The same applies when the corresponding maps factor through another AR pair in the following sense. Suppose L is a module with

    Hom_S(L,P)=0,        Hom_S(U,τL)=0.

Then for arbitrary maps T→L, τL→V, the induced composite τT→τL→V is zero. Indeed AR translation induces maps modulo injectives. Composing into V kills the ambiguity since all injectives lie in t. In the other description the corresponding map T→τ⁻V factors through L modulo projectives, again with zero ambiguity since projectives lie in f. Thus both composite tests vanish. Here the two AR descriptions identify by the usual stable equivalence, equivalently by the transpose formulas in 2026-12-12-215101. In particular

    τL∈f  implies  L∈f,         L∈t  implies  τL∈t.              (2)

For the first assertion use the torsion radical of L and the identity of τL. For the second use the identity of L and the torsion-free quotient of τL.

## Covered endpoints

Suppose z,h are covered by the two-term fan over B. Write R_g for a basic presilting whose cone contains g in relative interior and M_g=H⁰R_g, N_g=H⁻¹νR_g. Both z and h are covered over S as well. Indeed N_z over B belongs to f, since no submodule of N_z can have nonnegative z-weight. Dually M_h belongs to t. With Q=S/B having Q∈t and D(Q)∈f on the two sides,

    Hom_B(Q⊗_B M_g,N_g)=0

for g=z,h, using the left sign for z and the right for h. By the two-term tensor test this gives presilting after extension to S, of the same class via the unimodular isomorphism, and we may basicize. To spell out the test, for any two-term presilting R one has Hom(R,(Q⊗R)[1])=D Hom(Q⊗H⁰R,H⁻¹νR) by truncation and two-term Nakayama duality. Use the triangle for B→S, then adjunction. A sufficiently far vertex with rational length has covered endpoints by local integral coverage, homogeneity and rationality from the active equalities.

From now on use M_g,N_g **over S**. Then

    M_z,N_z ∈ f,         M_h,N_h ∈ t.                             (3)

Indeed N_z and M_h have the claimed signs by strict submodule and quotient tests. For T in t take V=N_z. Since τ⁻N_z belongs to add M_z it has no maps to P by semistability, and U has no maps to N_z. Thus Hom_S(T,τ⁻N_z)=0 by the maximality test. This deals with every nonprojective summand of M_z, and projectives are already in f. The opposite argument gives N_h∈t. In particular M_z has all slopes in (0,1], and N_h has all slopes in [0,1).

Also R_z is a projective resolution of M_z since Hom_S(DS,N_z)=0, by applying Hom_S(DS,−) to its Nakayama image. The dual assertion is that νR_h is an injective coresolution of N_h shifted by one. Hence every summand of R_z has nonzero H⁰ and every summand of R_h has nonzero H⁻¹ν.

## The minimal tensors

For every minimal tensor of 2026-12-12-215101 over S with labels T,V and pullback algebra W we have

    all slopes of T and V belong to [0,1].

Indeed some active label must be lost. Suppose first that a positive active summand P₀ is lost. We have a proper epimorphism T→P₀. Its kernel K belongs to f, while every quotient K/L has nonnegative z-weight, by taking the difference between T/L∈t and P₀. Thus K has all slopes in [0,1], and so does T by extension. Both T and V admit W. The kernel K cannot be W-stable since otherwise P₀ would admit W, hence the larger stage by the loss tests. The nonzero action defect

    (W/S)⊗_S K → P₀

forces Hom_S(K,V)≠0 since W/S=T⊗D V. The image of such a map has minimum slope at least zero. Either the image equals V or the quotient belongs to t by the negative label property, hence in either case V has minimum slope at least zero. Its maximum slope is at most one since V∈f. The case of a lost summand of U is dual.

## A necessary sign change in the endpoint coordinates

Suppose the active classes span rank n and their two spans are complementary. Write a for the rank of the positive list, b for that of the negative one. Assume the stable classes at z and h over B also lie in these respective spans. This last assumption holds at a complementary vertex after choosing a locally generic length as explained below. Then the two endpoints over S have b and a distinct presilting summands respectively. Indeed their K₀ spans have dimension at least b,a by transfer from B, and the surviving active classes force the reverse bounds. Use the usual dimension equality between numerical semistable rank and presilting corank at a covered weight. Let G,H be the two matrices of summand classes in **basic** S-projective coordinates. Together their columns form a real basis since each matrix spans the annihilator of the corresponding active list. Write C for the basic Cartan matrix of S and θ for the strict separator in these coordinates. Then

    Gᵀ C G ≥ 0,       Hᵀ C G ≤ 0,      Hᵀ C H ≥ 0,

entrywise, both diagonal blocks having positive diagonal. Moreover

    θᵀ C G < 0,       Gᵀ C θ ≥ 0,      θᵀ C H ≥ 0,      Hᵀ C θ < 0.

For a two-term summand X with class x use x[Y]=hom(H⁰X,Y)−hom(Y,H⁻¹νX). Also Cx=[H⁰X]−[H⁻¹X] and xᵀC is the transpose of [H⁰νX]−[H⁻¹νX]. The projective kernel H⁻¹X belongs to f, and the injective quotient H⁰νX belongs to t. Therefore the θ inequalities follow from (3) and the one-sided exactness. The G-block follows from the resolution and presilting vanishing. For HᵀCG use H⁰R_h∈t, H⁰R_z∈f. The H-block is dual to the G-block. The omitted block Gᵀ C H can have a negative contribution from maps H⁰R_z→H⁻¹R_h and we make no claim on its sign.

Write θ=Gα+Hβ. Each of α and β has a negative entry by evaluation on U and P, respectively. At least one of them must also have a positive entry at a sufficiently far vertex. Indeed if M_h≠0 then Gᵀ[M_h] and Hᵀ[M_h] are nonnegative by (3) and presilting vanishing, whereas θ[M_h]>0. Dually if N_z≠0 the two evaluation vectors are nonpositive and θ[N_z]<0. Otherwise G and H have only ordinary and shifted projectives respectively so consist of complementary sets of signed unit columns. If all the coefficients are nonpositive, the corresponding S-simples are negative for G and positive for H by strictness. Each of them is therefore active. They form an n-element semibrick over B by the positive source and negative target tests and the two slope cutoffs. At sufficiently far vertices this contradicts the semibrick theorem in the minimum model. This last argument also applies whenever M_h=N_z=0 and the strict signs of the S-simples are as indicated, independently of transfer of individual indecomposable summands.

## Locally generic rational lengths

Start with the large vertex obtained using a length d with rationally independent coordinates in the vertices note. Local finiteness holds jointly in the length and weight. The two active spans are complementary. Solving the active equalities linearly for z as a function of d in a sufficiently small open ball preserves both lists and the vertex, since every additional active equality is then implied by the chosen independent ones within its own color. The maps d→z and d→h have images open in the annihilators of the two active spans respectively. Choose the ball in the local integral coverage region for both endpoint weights.

Among rational d in this ball maximize the sum of the two ranks of the B-presiltings. Each attains its bound b,a. Otherwise choose another nearby rational length moving the deficient endpoint outside its current presilting span. On the rational line segment between the two choices each of the endpoints lies in finitely many closed fan cones by bilateral mediant descent. For all small positive parameters each endpoint therefore lies in a face whose closure contains the initial one. At the deficient endpoint the rank strictly increases, a contradiction. This proves the simultaneous genericity assertion used above. The same rank argument shows that small changes of d in the chosen open product of faces preserve the two induced S-faces.
