# The effective stabilizer of a lift and the lower end of the quotient interval

Date: 2026-12-20T09:10:27+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.
Context: 2026-12-20-090006-a-socle-lift-as-a-subspace-problem-on-a-single-extension.md, 2026-11-11-124311 Theorem 3 and
2026-11-18-124844. For comparison see the large visible stabilizer
examples in 2026-11-27-063452-quadratic-stabilizer*.

Use R,A=R/kz,u,v,D,Δ,E,I,O from 2026-12-20-090006-a-socle-lift-as-a-subspace-problem-on-a-single-extension.md. Write (U,V)
for the ordinary A torsion pair of D. Let X be a two-term presilting
over R with reduction P∈add D, and assume

    Hom_R(M,V)=0,    Ext¹_R(M,U)=0,        M=H⁰ X.

These hold automatically. The first follows by adjunction, and
for the second one uses the inclusion of Ext¹_R(M,−) in degree-one
Hom from X, followed again by adjunction. For simplicity assume M
is nonzero indecomposable. This holds for the growing summands near
a missing class in the application below.

Use T=top_u M with w=dim T, and define

    K=ker(M→S_u⊗T),       Z=t_U K,       C=M/Z,        N=K/Z.

Here K is killed by z and the radical t_U is the torsion radical
in A-mod. Thus N∈V. In the Δ-module category take the map

    P → E⊗T

corresponding to the splitting s_P:O(P)→E(P) of 2026-12-20-090006-a-socle-lift-as-a-subspace-problem-on-a-single-extension.md,
with O(P)=Dₖ T and Dₖ the vector-space dual. Strictly, P denotes
its corresponding projective for this arrow. Write B for the image.
The following hold.

1. The quotient (E⊗T)/B is N[1]. The effective stabilizer

       {g∈Endₖ T : (1_E⊗g) B ⊆ B}

   is the image of End_R M on T, and equals End_R C. The tangent
   map Endₖ T→Hom_Δ(B,N[1]) is onto, so

       hom_Δ(B,N[1]) = w² − dim End_R C.

2. The module C is indecomposable or zero. Put L=Tors_R(U).
   For every torsion class L'⊇L with Ext¹_R(M,L')=0 set
   C'=f_{L'} M, the torsion-free quotient. Then C' is a quotient
   of C. The effective stabilizer of part 1 induces on zC' the
   full image of End_R C', acting faithfully. Here zC' is a
   quotient of T under action by z. The assertion applies
   simultaneously to any number of distinct lines z with the
   same L' containing the respective L.

## Proof

Over R, E splits in the derived category by the canonical roof
of 2026-12-20-090006-a-socle-lift-as-a-subspace-problem-on-a-single-extension.md. A map E→Y[1] over A, for Y∈V, is a map
rad R e_u→Y modulo those extending to R e_u. This follows from
the two-term description of E and projectivity of A e_u over A.
Thus its space is Ext¹_R(S_u,Y), and composition with the split
inclusion of S_u over R gives exactly this identification.

Consequently maps from the quotient (E⊗T)/B to Y[1] are the kernel
of

    Ext¹_R(S_u⊗T,Y) → Hom_{Dᵇ(R)}(X,Y[1]).

Indeed the map on the left of this description is composition
with the defining arrow P→E⊗T, and termwise adjunction gives
the target. By the splitting formula this composition is pullback
along M→S_u⊗T followed by the injection Ext¹_R(M,Y) into the
displayed target. Using Hom(M,Y)=0 the kernel is

    Hom_R(K,Y) = Hom_A(N,Y).

The quotient itself is in V[1]. In fact any map E→W in the
forward heart with W∈U factors through O, and a map from O⊗T
whose composite from P is zero is zero, since a nonzero map
S_u⊗T→W has a nonzero component detected by the universal
projection M→S_u⊗T. Thus there is no map from the quotient
to U. Applying Yoneda on V proves the description as N[1].

A linear endomorphism of T preserves B exactly when its composite
on P→E⊗T factors through this same map by an endomorphism of P,
since P is projective in Δ-mod. Composing with E→O identifies
the induced action on the multiplicity space. By 2026-12-20-090006-a-socle-lift-as-a-subspace-problem-on-a-single-extension.md
the indicated factorizations are precisely liftable endomorphisms
of P. Every endomorphism of M lifts to X by projective
presentations. This proves the stabilizer identification. The
tangent map is onto since Aut(P)×GL(T) has open orbit at the
arrow P→E⊗T in the entire space of such arrows, by the Grassmannian
form of the lift. Its tangent is onto by (2) of 2026-12-20-090006-a-socle-lift-as-a-subspace-problem-on-a-single-extension.md
or smoothness of the stabilizer as an open part of a linear
subspace. For any map B→N[1] lift its composite from P to a map
P→E⊗T using projectivity. Write the lift in this tangent image.
The End(P) term vanishes on projection to N[1], leaving the
desired map from Endₖ T.

Every endomorphism of M preserves K and Z, and End_R M→End_R C
is onto by Ext¹_R(M,Z)=0. Thus C is indecomposable when nonzero.
The top at u is unchanged and a map M→C with zero top lands in
N∈V, hence vanishes. This proves all of part 1, including the
case of T=0 if then C=0. If T=0, then K=M∈U
by reduction, and C=0=f_L M.

For part 2 the quotient assertion holds since Z∈U⊆L'. The map
End_R M→End_R C' is onto by Ext¹_R(M,L')=0. Any map acting
as zero on T has image in Z on M, as proved above. Moreover

    C'/zC' ∈ U,       ann_{C'} z ∈ V,

by Hom(M,V)=0 and Hom(U,C')=0 respectively. Therefore a map
of C' killing zC' would be a map from C'/zC' to ann_{C'} z,
hence zero. This proves faithfulness and the simultaneous
assertion. We make no identification of C itself with f_L M.

## Uniform quadratic visibility at every nonzero element

Added 2026-12-20T09:11:57+09:00. Same provenance and status.
Dependencies: the endomorphism and class formulas of
2026-12-07-052430-the-algebra* and the maximum formula used in
2026-12-07-013612-bilateral*.

Suppose R is E-finite with brick-finite proper quotients, and θ
is a missing nonzero real weight. For every integral g use the
unique presilting with this class and denote its ordinary module and
Nakayama kernel by M_g and N_g. There is a neighborhood of θ in
direction and a constant c>0, independent of g and of nonzero
a∈R, in which

    dim im(End_R M_g → Endₖ(a M_g)) ≥ c ‖g‖².                      (4)

One may use the same constant for N_g in place of M_g. In particular
every nonzero element acts with rank at least √c ‖g‖ on each.
This also gives embeddings of a linearly large number of regular
modules, and surjections to the same number of dual regular modules,
by incidence as in 2026-12-20-085221-large-labels-at-a-least-dimensional-family-of-quotients.md.

First fix a functorially finite torsion class L in R. Let
d₁,…,d_n be the columns of its g-matrix D. Then

    [f_L M_g] = −D⁻ᵀ (max_{Z⊆N_{d_i}} g[Z])_i.                 (5)

Indeed the maximum is hom(M_g,N_{d_i}). By evaluation at d_i
it equals hom(M_{d_i},M_g)−d_i[M_g]. All maps in this last
Hom space factor through the L-radical of M_g, so its dimension
is d_i[t_L M_g]. This proves (5). Consequently g[f_L M_g] is
given everywhere by a continuous piecewise rational quadratic
function Q_L on finitely many rational polyhedral cones. It is
nonnegative on integral points because f_L M_g is a quotient of
M_g, and vanishes there exactly when M_g belongs to L.

Let C_L be the cone of weights g for which L⊆bar T_g, the torsion
class defined by nonnegative weight on all quotients. This is a
rational polyhedral cone, by testing the finitely many quotient
vectors of a finite generator of L. On C_L, the zero set of Q_L
is exactly the closed chamber of L. Indeed on rational points this
is the test T_g⊆L⊆bar T_g by the usual two-term fan equivalence.
For real weights in C_L, take a rational polyhedral piece containing
a chosen zero. On the span of the minimal face containing that zero,
the quadratic is nonnegative in a relative neighborhood and vanishes
at an interior point. Its symmetric form there is positive semidefinite
with the given point in its kernel. The kernel is rational, so such
zeros are limits of rational zeros. This proves the assertion.
In particular every fixed L gives a strict positive lower bound
Q_L(g)≥c_L ‖g‖² on C_L near the missing direction θ, allowing the
intersection to be empty.

Moreover in C_L at integral g, writing C'=f_L M_g,

    dim End_R C' = Q_L(g),        End_R M_g ↠ End_R C'.             (6)

The first equality follows from factorization of all M_g→C' through
the quotient, and the evaluation already used. The surjection uses
Ext¹_R(M_g,L)=0 since L⊆bar T_g, including when g belongs to a
proper face.

Now take a simple bimodule kz in the ideal generated by a. If z
is not radical it generates an isolated simple block. Such a
factor is impossible here since its complement is a brick-finite
proper quotient and the resulting product is brick-finite. Set
A=R/kz. Choose any silting chamber over A whose closure contains
g, with torsion pair (U,V), and put L=Tors_R(U). This is
functorially finite by E-finiteness and the equal-class theorem
2026-12-16-032436. We have g∈C_L since all ordinary quotients of
U are in U. Also M_g/zM_g∈U by reduction of the presilting to
a face of this chamber. Therefore C'/zC'∈U and ann_{C'} z∈V.
As in part 2 the action of End_R C' on zC' is faithful, even
if M_g is decomposable. These arguments work for any z endpoint
signs, and a diagonal z would force C'=0 and hence rule out this
chamber near θ.

It remains to bound the list of L uniformly. Fix a primitive pair
of endpoints and vary the line kz in the two-sided radical socle
between them. The finite fans of R/kz have uniformly bounded
g-vectors. In fact at any given line choose all its finitely many
maximal siltings, in minimal form. Their differentials lift over
the family locally by lifting the projective maps using fixed
representatives in R. All projective corner dimensions are
constant and tangent surjectivity is open, including for the
direct sums, so on an open neighborhood the corresponding lists
are still presilting with the same classes. This already covers
every cone on that neighborhood by sums of compatible complexes
of the given vectors. For the uniform generator bound we may take
the torsion class at the interior sum of each such list, using its
zeroth cohomology as generator. Indeed one can if necessary choose
a maximal fan cone containing the list, as compatible presiltings
complete to a silting. Since their fixed vectors are a basis, the
positive sum is interior. To see that these give every chamber
at the new line, take an interior point of any chamber off the
boundary hyperplanes of the old subdivision. The original cone
containing the point has its whole interior inside that same
new chamber. Quasi-compactness of the parameter projective space
now gives a uniform bound on the sizes of the generators.

Every torsion class generated by a module of bounded length over
R comes from a bounded list of bricks by the filtration argument
of 2026-12-16-032436, and only finitely many such bricks exist
by E-finiteness. This yields the desired uniform finite list of L.
Use the minimum positive constant and common neighborhood in (6).

Finally an endomorphism annihilating a M_g kills (RaR)M_g, hence
kills z M_g and acts trivially on zC'. Its image in End_R C' must
therefore vanish. Surjectivity in (6) proves (4). Apply the same
argument to the opposite algebra at −θ, using the shifted projective
dual and the fact that the rank and endomorphism image on a map's
image are unchanged under linear duality.

## The mixed assertion in the minimum model

Added 2026-12-20T09:13:22+09:00, same provenance and status.
Use the minimum-rank and minimum-dimension model of
2026-12-07-065515, with algebra R (called B there), and the
strict separator θ of the cut (t,f). Global E-finiteness is
unnecessary. For any nonzero a∈R let

    K_a(g,h)={u∈Hom_R(M_g,M_h) : u(a M_g)=0}.

There is a neighborhood of θ in direction and a constant c>0
such that for all integral g,h in that neighborhood,

    codim( Σ_{a≠0} K_a(g,h) ) ≥ c ‖g‖ ‖h‖.                       (7)

The same holds for the N-modules. There is one fixed lower
functorially finite chamber L⊆t for which all maps in the sum
become zero on taking f_L, whereas the entire space maps onto
Hom_R(f_L M_g,f_L M_h). Dually there is one fixed upper chamber V
for the N-modules with functor t_V. Every nonzero object X of
the common interval V∩L^⊥ is faithful. Moreover rank(a on X)≥c'|X|
for one constant c'>0 and every a≠0 simultaneously.

For each radical socle line kz the restrictions of (t,f) to
A=R/kz are functorially finite. Indeed the intersection of the
ambient class 𝒦 with A-mod is brick-finite, by the quotient
argument in 2026-12-07-065515. In particular t∩A-mod is generated
as a torsion class by a finite list of bricks. Their torsion
class in R is functorially finite by 2026-12-16-032436 and its
intersection with A-mod is precisely t∩A-mod by filtrations.
Thus θ is interior to the corresponding quotient chamber by
strictness. An isolated simple block would force the same strict
separation and functorial finiteness also for the complementary
factor, impossible for the chosen pair. Hence every simple
bimodule in R is radical.

Uniformly in z we can choose a common neighborhood of θ lying
inside those quotient chambers, and generators and cogenerators
of both sides of uniformly bounded dimensions. Use the same open
lifting of a finite list of presilting differentials as above, now
only for the single chamber at θ at each given line. Its cone
contains a neighborhood of θ, remaining inside some chamber on
an open set of lines. The positive sum of the same list gives
the generator and its Nakayama kernel the cogenerator. Take a
finite subcover for each of the finitely many primitive pairs.
Consequently for fixed chambers L,V sufficiently near θ from
strictly below and above respectively one has simultaneously

    t∩A-mod ⊆ L,         f∩A-mod ⊆ V^⊥.

Indeed the restrictions coincide at these chamber weights. Take
a smaller neighborhood of θ with L⊆T_g and V^⊥⊆F_g on its
integral points, using fixed finite generators and cogenerators
and strict separation. These nearby integral points are covered
as in the same minimum-model reference.

If X belongs to H=V∩L^⊥, then

    X/zX∈t∩A-mod,        ann_X z∈f∩A-mod.

The first assertion follows by testing Hom to the restricted f
and the second dually. Thus any map between H-objects is detected
on z-images. The rank bound uses a bounded generator P for the
restricted t. One has Hom(P,X)=0 and

    |X/zX| ≤ |P| hom(P,X/zX) ≤ |P| ext¹_R(P,zX) ≤ C |zX|.

Use a simple line kz⊆RaR to get the bounds for arbitrary a
as above.

Put C_g=f_L M_g. Then C_g belongs to H because M_g∈V by the
fixed upper sign. Every map C_g→C_h lifts to M_g→M_h by
Ext¹_R(M_g,L)=0. Maps in K_a(g,h) kill the z-image and
therefore induce zero on the C's. Finally

    hom(C_g,C_h)=hom(M_g,C_h)≥g[C_h].

Formula (5) extends the lower bound on the right to a continuous
bihomogeneous function of g,h. At (θ,θ) it is strictly positive
by the same rational quadratic argument. To apply that argument
when R is not globally E-finite, work throughout on a closed
rational polyhedral neighborhood in direction inside the cone of
integral coverage, with θ interior. This suffices for the rational
zero-set argument there. Hence the lower bound in (7) follows.
Dualize for N by taking shifted projective duals. The proof on
that side uses the same local integral coverage and the same
fixed quotient torsion pairs.
