# A hereditary subalgebra in the lower tilting heart

Date: 2026-12-29T13:42:58+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the notation of [the individual stage coordinates](2026-12-29-130818-perfect-complexes-realizing-the-individual-stage-multiplicities.md), with their
choices of maps f_R. Put H₋=J^⊥ ∗ J[−1] and identify it with the
module category of the basic algebra

    Λ = End(⊕_i P_i ⊕ ⊕_s Q_s)ᵒᵖ,
    P_i=X_i[−1],          Q_s=W_s[−1].

Use the quiver Δ with vertices i and s corresponding to P_i and
Q_s. For every map P_i→R occurring as a component of f_R put an
arrow from the vertex of R to i. Thus its arrow multiplicities
are N_ji from j to i and E'ₛᵢ from s to i. It is acyclic.

## Restriction to the path algebra

The component maps give a **unital embedding** kΔ→Λ using the
primitive vertex idempotents. Under restriction to kΔ every
object of ℰ is injective, and U_i,T_s become the indecomposable
injectives indexed by i,s respectively. In fact if J_v is the
injective at a vertex v, then

    res H ≅ ⊕_i J_i^{u_i(H)} ⊕ ⊕_s J_s^{v_s(H)}       (H∈ℰ).

The individual coordinate functors of the presentations are the
corresponding socle functors after restriction. In particular this
applies to modules over every later stage, via their restriction to B.
The dual statement holds in the opposite upper heart.

For the proof first take the indicated algebra map. For any vertex
v of an acyclic quiver and its vertex simple S_v, the usual
length-one projective resolution computes Ext¹(S_v,A) as the
cokernel of the joint arrow map out of A_v. Its kernel is Hom(S_v,A).
Applied to the restriction of H∈ℰ these are exactly the tests
of the presentations at f_R. Thus all those first Ext groups
vanish. Since every finite-dimensional kΔ-module is filtered by
the vertex simples, this proves injectivity and the decomposition.
In particular the restrictions of the U_i,T_s together contain
all indecomposable injectives. Their sum is faithful over kΔ,
so the algebra map is injective.

The derived induction along kΔ→Λ takes the simple S_i to
C_i[−1] and S_s to D_s. This follows by inducing the same
length-one resolutions. The subcategory in H₋ on which all
the joint maps are onto is a torsion class containing ℰ,
since injectives over a hereditary algebra are closed under
quotients and extensions.

## The maps between opposite simples

For a nonzero B-map U_i→T_s its restriction J_i→J_s lies
in the radical but **outside its square** in the additive
category of kΔ-injectives. Consequently the arrows from s to i
may be chosen to include this map in the identification of
the opposite path algebra with the endomorphisms of the sum
of the injectives, allowing a change of arrow lifts.

In fact the map factors through Y'ᵢ=U_i/L_i in H₋ and is epic
there by simplicity of T_s. Here L_i is the simple H₋-socle
of U_i. After restriction L_i gives exactly the socle of J_i.
We have a short exact sequence in H₋

    0 → L_i → U_i → Y'ᵢ → 0.

The map Y'ᵢ→T_s is nonzero between objects of ℰ with source
in t. By faithfulness of the coordinate functor on such maps
it is nonzero on the s-socle after restriction. This says that
the original map J_i→J_s is nonzero on the second socle layer.
Every radical map between injectives kills the socle, proving
the assertion. The arrow-lift formulation follows by selecting
a basis modulo the square of the radical at each pair and
lifting to the path algebra. Such lifts generate by nilpotence
of the radical and hence give an automorphism by dimension.

## An obstruction to simultaneous presilting

For the signed coordinate presentations there are inequalities

    dim Hom(C_i,C_j[1]) ≥ N_ij,       dim Hom(D_s,D_l[1]) ≥ M_ls.

In the first case compute between the two lower presentations.
The two-term complexes over the classical tilting have radical
differentials. Thus the components from copies of X_j in degree
−1 to X_j in degree zero give independent classes by taking
scalars modulo the radical. Use the upper presentations of D
for the second assertion.

Even if N=M=0 the combined signed list is never presilting.
It then consists of X_i and Y_s. If Ext¹_B(X,Y) vanished,
every Y_s would be in ker Ext¹_B(X,−)⊆t by the two tilting faces.
This gives Fac Y⊆t, hence t=Fac Y, contrary to the failure of
functorial finiteness.

## Persistence inequalities

For stages S⊆S' let R be the nonnegative unimodular change matrix
whose columns are the new simples in old stage coordinates. Use
a subscript 2 on A,C for S'. In the order negative, positive put

    diag(A₂,C₂) R⁻¹ = [ a  −b ]
                       [−c   d ].

All four blocks a,b,c,d are nonnegative, and

    aN ≤ a+bE',      bM ≤ b+aD',
    cN ≤ c+dE',      dM ≤ d+cD'.

In fact each row pair (r,s)=(a,b) or (c,d) records the Euler
evaluations (−r,s) of a new face summand X' or Y' on U_i,T_s.
For X' the signs follow from Hom_B(X',U_i)=0 and
Ext¹_B(X',T_s)=0 by persistence of the exact approximations.
For Y' apply duality. In H₋ the minimal projective presentations
of both types have only P_i in degree −1 and Q_s in degree zero.
In H₊ both have only Z_i in degree −1 and Y_s in degree zero.
The actual multiplicities in each heart are respectively

    ( r−rN+sE', s ),             ( r, s−sM+rD' ).

For X' the upper presentation and its multiplicities follow
directly by persistence and the classes of U_i,R_s. For the
lower side the T_s-tests are already known. Every L_i is
either a module in f or V[−1] for some V∈J, by its embedding
in U_i and simplicity in H₋. In the first case the Hom test
from X' is concentrated in degree one. In the second this
uses Ext¹_B(X',V)=0 since J⊆J₂ and X' is Ext-projective in J₂.
Testing on the L_i and using their classes proves the assertion.
Duality over the opposite algebra gives the Y' case, using
the projective dual shifted by one as in the two tilting faces.

## The restriction test detects precisely ℰ

In fact the following three conditions on H∈H₋ are equivalent.

1. H belongs to ℰ.
2. Its restriction to kΔ is injective.
3. Every H₋-quotient of H has nonnegative coordinates in the
   basis of stage simples, via the ordinary class group.

The opposite criterion for H₊ uses projective restriction, with
every H₊-subobject having nonnegative coordinates.

Only the sufficiency of (3) needs proof. Recall the torsion pair
(ℰ,𝒟[−1]) in H₋, with 𝒟=G[1]∗J. In fact no nonzero D∈𝒟[−1] can
have nonnegative stage coordinates. Otherwise write [D]=[A]
for a nonzero sum A of stage simples. The canonical sequence of
D gives

    [G₀] = [A] + [J₀]             for G₀∈G, J₀∈J.

Both A and J₀ belong to the ambient torsion class K. Also
Hom_B(A,G₀)=0 by A∈V and Hom_B(J₀,G₀)=0 by the two signs.
This contradicts the oriented equal-class test. Now apply this
observation to the torsion-free quotient of H. The argument for
H₊ is dual. Explicitly a nonzero object of 𝒟 with nonnegative
coordinates would give [J₀]=[A]+[G₀] with J₀ in K, impossible by
Hom_B(J₀,A⊕G₀)=0.

In the numerical criterion for H₋ one may even retain just the
v-inequalities on all quotients. Indeed if D∈𝒟[−1] then
−C v(D) is the vector of Hom dimensions from the Y_s to D[1],
hence nonnegative. This vector is nonzero for D≠0. Vanishing
would put D[1] in the Serre subcategory of H₊ on the U_i,
contained in ℰ, contrary to the torsion pair (𝒟,ℰ).
Thus v(D) cannot be entrywise nonnegative. Dually one needs
just the u-inequalities in H₊.

Equivalently on H₋ it suffices to restrict to the bipartite
subquiver of Δ keeping only the arrows with source s. Surjectivity
of the joint maps at those sources implies the same for every
quotient, since restriction is exact. For an object H these maps
have source dimension [H:T_s] and target dimension
Σ E'ₛᵢ[H:L_i]. Their difference is exactly v_s(H). This proves
sufficiency, and necessity follows from the original tests.
