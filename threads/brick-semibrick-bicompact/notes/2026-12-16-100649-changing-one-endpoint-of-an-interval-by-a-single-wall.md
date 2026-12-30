# Changing one endpoint of an interval by a single wall

Date: 2026-12-16T10:06:49+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use finite left modules over a basic finite-dimensional algebra B
over an algebraically closed field. Consider functorially finite
torsion classes

    L ⊆ V' ⋖ V

with faithful classical intervals as in the
[natural operator calculation](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md).
Put G=L^⊥, H=V∩G, H'=V'∩G and let ρ:S→S' be restriction of
natural operators on the underlying vector spaces from H to H'.
Write K=ker ρ, C=coker ρ, D for vector space duality, and

    W=V∩(V')^⊥=Filt(U)

for the wide category of the wall, with brick label U. Thus W
is contained in H. Write J for the indecomposable injective of
W. Here we use the usual functorially finite cover interval
with W equivalent to modules over a finite-dimensional local
algebra, by the rank-one reduction used in
[the adjacent calculation](2026-12-07-020806-mixed-differences-of-shifted-hom-across-wide-torsion-intervals.md).
All H-objects have their natural S-actions. In particular the
translation in the following definition is over S. Put

    A = Hom_S(D S,J),            T = t_L (τ⁻_S J),

where t_L takes the L-radical on restriction to B. We regard
D S as the dual of the right regular module. Its right S-action
gives the left action on A.

## The change

As left B-modules both D K and D C belong to W. More precisely

    D K = (D S)/t_{V'}(D S),
    Hom_S(D K,J) ≅ A,            Hom_S(D C,J) ≅ T                 (1)

with the two Hom identifications as left S-modules. The algebra
actions on K,C are the outer S-actions. For e_i primitive in B
write M(S) for the n by n matrix with entries dim e_i S e_j.
Then with columns in ordinary B-composition coordinates,

    M(S') − M(S) = ([T]−[A]) [U]ᵀ.                               (2)

Here A∈G and T∈L. The change is zero only for an isomorphism ρ.
For g in the interior of the L chamber the pairing g([T]−[A])
is strictly positive in every nontrivial step.

When U has no self-extension we get bimodule formulas

    K ≅ A ⊗ₖ D U,                 C ≅ T ⊗ₖ D U.                  (3)

If also K⊆rad S then K²=0 and KU=0. The radical condition holds
for instance when restriction of the S'-simples spans the
composition lattice of S, as on the cofinal intervals at a
minimum-model cut. All conclusions have dual versions for
raising the lower endpoint.

## The two right modules

Use the two
[finite presentations](2026-12-12-203404-lifting-the-maximal-labels-of-a-length-cutoff-to-the-interval-algebra.md#3-the-interval-algebra)
of the regular and dual regular modules. In particular S embeds
in a member of H with cokernel in H. On the other side we have

    0 → I₁ → I₀ → D S → 0,                                      (4)

with I₁,I₀ in add I, where I=t_V N for the ordinary Ext-injective
cogenerator N of G. Here N is given by the cotilting module at L,
and I is an Ext-injective cogenerator in H. The maps are S-linear.
We use also that every B-map between S-modules with source in V
or target in G is S-linear, by the interval signs.

Take the same presentation for S' with V' in place of V. We get
a map of the primed sequence into (4), the inclusions of
I'_i=t_{V'} I_i on the first two terms and Dρ on the last.
Indeed for X∈H the first two terms of (4) represent the
presentation of D X by Hom(X,I₁)→Hom(X,I₀). This follows by
using the original coresolution on the opposite side before
applying t_V, or by applying Hom(X,−) to (4) and using the
source test. Restriction to H' replaces the two representing
objects by their V'-radicals. Identifying an operator on D X
with its matrix on this presentation gives the stated map on
the cokernels by Yoneda, or equivalently dualize the inclusions
of the two kernels presenting the natural operators.

For clarity about the remaining right action, a right multiplication
on D S by an element of S lifts to a chain endomorphism on (4).
This uses the right add I approximation I₀→D S, since Hom from
add I is exact there. On Hom(X,−) the induced endomorphism of
D X is the prescribed natural operator on duals. The restricted
chain map on the primed terms therefore gives the right action
through ρ. All identifications obtained below from this diagram
are equivariant. Different choices of lift are homotopic, with
the homotopy restricting to the primed terms.

Put Z_i=I_i/I'_i∈W. The snake lemma gives

    0 → D C → Z₁ → Z₀ → D K → 0.                                (5)

W is wide, so both end terms lie in W. In particular the quotient
of D S by the image of Dρ is in (V')^⊥, while that image lies
in V' by the primed presentation. This proves the first equality
in (1). Since J∈(V')^⊥, the first Hom identification follows.
Applying Hom(−,J) to (5) is exact, since we may compute inside W.
Use Hom(Z_i,J)=Hom(I_i,J). All these Hom spaces are unchanged
over S, so (4) yields

    Hom_S(D C,J) ≅ ker[Ext¹_S(D S,J) → Ext¹_S(I₀,J)].            (6)

## Identifying the kernel

For S-modules, belonging on restriction to G is equivalent to
embedding over S in a sum of copies of I. Indeed any B-map
S→N extends through the embedding of S into an H-object from
the regular presentation. Its cokernel is in G and N is
Ext-injective there. The image is consequently in I, by the
source in V after extension. Using an epimorphism from copies
of S, all B-maps from an S-module to N thus land in I.
Maps to I are S-linear by the target test. Now use that N
cogenerates G. In particular the S-projectives embed in sums
of I. The L-radical of every S-module is S-stable, by the
usual V-submodule test since L⊆V.

By Auslander–Reiten duality the dual of (6) is

    Hom_S(τ⁻_S J,D S) / {maps factoring through add I}.

Indeed I₀→D S is a right add I approximation, and projective
factorizations may be discarded since S-projectives embed in
sums of I and D S is injective. By the preceding paragraph
the common kernel of all maps τ⁻_S J→I is precisely T. Maps
to D S killing T factor through a sum of I by injectivity.
Consequently the quotient is Hom_S(T,D S), proving (1)
with its stated equivariance. Also A embeds in a sum of
copies of S on the left, by embedding J into a sum of D S.
Thus A∈G.

## Matrices and the loopless case

For Y in W the W-length is hom(Y,J), with hom denoting dimension.
Apply this to D(e_i K) and D(e_i C). Their lengths by (1)
are [A]_i and [T]_i. This gives (2) and the strict pairing
assertion by the opposite signs on the two torsion classes.
When W=add U, (3) follows by evaluation. More explicitly
A identifies with Hom on the right from D U to S, and K is
the sum of all those images. If K⊆rad S, every composite

    D U → S → D U

of right S-maps vanishes. Otherwise it is invertible by brickness
and would split off a nonzero direct summand of the regular module
inside its radical. Hence (D U)K=0, proving both annihilations.
The sufficient lattice condition forces every S-simple to occur
as a composition factor on restriction. Since K annihilates all
those restrictions it lies in the radical.

Finally consider a square of faithful classical intervals, raising
the lower endpoint across a wall P and lowering the upper across
U, with L'⊆V'. Write S_{ij} for their algebras, first index for
the lower move. There is an integer c with

    M(S₁₁)−M(S₁₀)−M(S₀₁)+M(S₀₀) = c [P][U]ᵀ.                    (7)

Indeed (2) and the opposite formula give the row and column
directions, and both wall classes are primitive by chamber duality.
No sign on c is asserted here.
