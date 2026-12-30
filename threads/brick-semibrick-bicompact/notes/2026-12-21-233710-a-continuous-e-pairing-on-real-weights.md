# A continuous E-pairing on real weights

Date: 2026-12-21T23:37:10+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional E-finite algebra over any field k,
of rank n. Use the notation of [fixed tests for rigidity](2026-12-21-233610-testing-rigidity-in-the-limit-by-fixed-modules.md)
for presentations and the [weak-cut notation](2026-12-21-233452-hom-at-a-weakly-separated-torsion-pair.md)
T_x,F_x,T_x⁺,F_x⁺ at each weight x. The superscript indicates weak
inequality. In the order of the arguments below, the first object
is the **source** of a degree-one map of complexes.

## The pairing and its zeros

There is a unique continuous function E on pairs of real projective
weights that on integral weights gives

    E(g,h) = dim Hom_K(R_g,R_h[1]) = hom(M_h,N_g)

and is positively homogeneous separately in the two arguments.
It is separately subadditive, nonnegative and zero on the diagonal.
For all real x,y

    E(x,y)=0  ⇔  T_y ⊆ T_x⁺  ⇔  F_x ⊆ F_y⁺  ⇔  T_y∩F_x=0.    (1)

If Z is a nonzero member of T_y, set δ_y(Z) equal to the least
y-weight of a nonzero quotient of Z. Then

    E(x,y) ≥ δ_y(Z) B_x(Z) / |Z|³.                             (2)

The bound is positive whenever Z also belongs to F_x.
In particular vanishing of E in both orders is equivalent to
the existence on every finite module of a submodule maximizing
both weights. Moreover for every fixed y the functions of x
in the two orders are support functions up to sign, as described
below. The term pairing does not imply bilinearity.

## Extension from rational weights

The two computations

    E(g,h) = B_g(M_h) = H_h(N_g)

give separate homogeneity on the positive integers and separate
subadditivity, by direct sums and maxima. Thus there is an
unambiguous rational version. Each argument satisfies a Lipschitz
bound with constant D² times the ℓ¹ norm of the other argument,
where D=max(1,dim A). This follows from the continuity estimates
for H,B and the module bounds |M_g|,|N_g|≤D‖g‖₁. Joint extension
and the asserted formal properties follow.

One also has a mixed limit theorem. For arbitrary two-term
presentations d,u of positive sizes, put x=g_d/s_d and y=g_u/s_u.
With Δ the uniform discrepancy of the fixed-test note,

    |e(d,u)/(s_d s_u) − E(x,y)| ≤ D(Δ(d)+Δ(u)).                 (3)

In fact replace b_d(M_u) first by B_{g_d}(M_u)=c_u(N_{g_d})
and then by H_{g_u}(N_{g_d}), using the two dimension bounds.
Thus if the normalized profiles of d and u converge pointwise to
canonical profiles at x₀ and y₀, their normalized mixed dimension
converges to E(x₀,y₀). The two families may vary independently.

## A lower bound by compositions

Here is an elementary bound valid without E-finiteness. For
finite X,Y,Z with Z nonzero let

    a = hom(X,Z) − max_{K⊊Z} hom(X,K).

Then hom(X,Y)≥a hom(Z,Y)/|Z|³. If a=0 this is immediate. Begin
with no chosen vectors of X. Restrict Hom(X,Z) to the subspace
of maps killing the vectors already chosen. As long as its
codimension is less than a, the images of its maps span Z.
Otherwise all of them would land in one proper submodule.
Choose at most |Z| new vectors v_i and maps f_i in that subspace
so that the f_i(v_i) span Z. Requiring vanishing on the new
vectors costs codimension at most |Z|². Thus at least a/|Z|²
rounds can be performed.

At each round consider the subspace of Hom(X,Y) killing the old
vectors and evaluate on the new ones. If the image has dimension
b, each individual projection has dimension at most b. The map

    Hom(Z,Y) → ⊕_i Y,     u ↦ (u f_i(v_i))_i

is injective, and each coordinate belongs to the corresponding
projection. Thus hom(Z,Y)≤|Z|b. These successive codimension
drops add, proving the bound over k itself.

For integral y and X=M_y, the number a is δ_y(Z) on T_y.
Indeed H_y(Z)=y[Z] and the largest H_y(K) for K proper is the
largest weight of any proper submodule. Put Y=N_x and rescale
to obtain (2) for rational weights. The strict condition on Z
is open by finiteness of quotient classes. Continuity yields (2)
for the stated real weights.

## Passing through a weak cut

The three torsion conditions in (1) agree by the torsion pairs,
using quotient closure of T_y and submodule closure of F_x.
By (2), E(x,y)=0 implies them. For the converse choose rational
approximations to y,x and clear denominators separately, giving
integral h,g with h/t→y and g/s→x for positive scales t,s.
Use the [moving Hom estimate](2026-12-21-233452-hom-at-a-weakly-separated-torsion-pair.md)
at the weight x with X=M_h and Y=N_g. Their dimensions divided
by t and s stay bounded. For every fixed D₀∈F_x

    hom(M_h,D₀)/t → H_y(D₀)=0

by F_x⊆F_y⁺. For every U∈T_x⁺, including all x-stables,

    hom(U,N_g)/s → B_x(U)=0.

Consequently hom(M_h,N_g)/(ts) tends to zero. This proves (1)
even at an irrational weight with nonzero semistable objects.

On a given module the smallest and largest x-maximizing submodules
are the T_x and T_x⁺ radicals, respectively. A submodule
maximizes precisely when it belongs to T_x⁺ and its quotient to
F_x⁺, by intersection and sum. The two smallest radicals at x,y
are contained in both largest ones under mutual vanishing.
Their sum belongs to both weak torsion classes and its quotient
to both weak torsion-free classes. Thus it is a common maximizer.
The converse follows by testing modules in each strict class.

## Convex bodies and cones

For integral h let P(M_h) be the convex hull of the composition
vectors of submodules and Q(M_h) the analogous quotient body.
Then E(−x,h) is the support function of Q(M_h) at x, and E(h,x)
that of P(N_h). Taking h/t→y gives uniquely determined compact
convex bodies Q_y and P'_y as limits of Q(M_h)/t and P(N_h)/t,
respectively. Indeed the normalized bodies are bounded and the
support functions converge uniformly on the unit sphere. The
cone dual to Q_y with the nonnegative convention is the set
of x with T_y⊆T_x⁺. In particular

    closure cone Q_y = closure cone { [Z] : Z∈T_y }.

This follows by duality since T_y is quotient closed. Dually
the closed cone of P'_y is that of the classes in F_y.
Thus finite presilting approximations recover the full closed
cones of the strict numerical classes even when those classes
have no finite generator or cogenerator.

If a family of weights satisfies mutual vanishing for every
pair, let t be the join of their strict classes. Then

    T_x ⊆ t ⊆ T_x⁺

for every member x, by (1). The radical for t maximizes all the
weights on every module. Equivalently the family is contained
in a single [TF closure](2026-11-28-124002-the-shape-of-real-tf-equivalence-classes.md).
To see the last assertion, sum a finite basis drawn from the
family to form z. A z-maximizer maximizes every basis member.
A common maximizer for the whole family exists. Comparing with
it and using the basis shows that every z-maximizer maximizes
every member. The converse follows by using the maximizers at
the defining weight of the closure. This includes the zero
family with z=0.
