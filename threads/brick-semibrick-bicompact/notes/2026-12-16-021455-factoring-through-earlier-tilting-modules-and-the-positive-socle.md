# Factoring through earlier tilting modules and the positive socle

Date: 2026-12-16T02:14:55+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B over algebraically closed k, with a strict separator θ for the
cut (t,f), and the notation of the
[small quotient calculation](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md).
Write C for the basic Cartan matrix with columns the composition
vectors of the indecomposable left projectives. Let U_g be the
presilting of nonzero integral class g sufficiently close to θ in
direction, M_g its cokernel, N_g=τM_g and E(g,h)=hom(M_h,N_g),
where hom counts dimensions over k. In this neighborhood U_g is a
resolution, and its Nakayama image is N_g[1] up to quasi-isomorphism.

## A fixed torsion class

Take any functorially finite torsion class D contained in t,
and let L be its basic support τ-tilting generator. Use r_D for
the torsion radical and f_D for the quotient. For g,h sufficiently
near θ in direction, independently, we have

    Hom(M_g,M_h) / [add L] ≅ Hom(f_D M_g,f_D M_h),
    dim Hom(f_D M_g,f_D M_h) = gᵀ C_D h + E(g,h).                (1)

Here [add L] is the subspace of maps factoring through sums of L
and C_D is a fixed nonnegative integer matrix. It is the stabilized
matrix of corner dimensions of the natural-operator algebra of the
interval with lower endpoint D and upper endpoint tending to the
cut from above. In particular

    [f_D M_h] = C_D h,              q_D = θᵀ C_D θ > 0.           (2)

As D increases along a cofinal chain of lower chambers,

    C_D θ ↓ b,                     q_D ↓ 0,                       (3)

where b is the common limiting weight of the two regular modules
of the interval limit. The arrows mean nonincreasing convergence.
In fact for D⊆D' we have q_D=q_D' iff r_D M_h=r_D' M_h for
every sufficiently near h. Thus the limiting dimension of the
factorization space divided by the two scale factors is
θᵀ C θ − q_D. For lower g,h this space is contained in the ideal
of projectively trivial maps of the heart f[1]*t. The threshold
throughout may depend on D, and in the equality test also on D'.

### Proof

Every fixed member of t belongs to Fac M_g eventually by strictness
on its nonzero quotients and the numerical torsion class test. This
uses the strict torsion class of a presilting weight, including
weights on faces. Hence D⊆Fac M_g by testing L. It follows by
projective dimension one and the presentation pairing that
Ext¹(M_g,D)=0.

Take a right add L approximation of r_D M_h. It is surjective and
its kernel belongs to D. Indeed for the support pair of D its
weight evaluates on both middle and quotient as the dimension of
Hom from L. This equality passes to the kernel by surjectivity
on Hom. By the presentation pairing this says that Hom to τL
and Hom from the projective part vanish, which characterizes D.
Thus every map M_g→r_D M_h lifts to the approximation. All maps
through L have image in r_D M_h, proving that [add L] consists
precisely of the maps with this image constraint. Applying the
Ext vanishing also to r_D M_h gives surjectivity onto the Hom
space on the right of (1), since a map into f_D M_h kills r_D M_g.

For a fixed T∈t set V(T)=fτT. Then for every sufficiently near h,

    hom(T,M_h) = −h[V(T)].                                        (4)

The [translation argument](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md#the-ordinary-torsion-class)
works on the entire neighborhood. Indeed Hom(T,B)=Hom(DB,N_h)=0,
so translation gives ordinary Hom from τT to N_h. The fixed tτT
belongs to Fac M_h, while Hom(M_h,V(T))=0 eventually by strict
negativity on all nonzero submodules of V(T). The pairing gives (4).

For each primitive projective B e_a choose a left D-approximation
B e_a→T_a with cokernel W_a. The image of Hom(T_a,M_h) under
restriction is exactly the a-coordinate of r_D M_h, by applying
the approximation to maps into r_D M_h. Its dimension is

    −h[V(T_a)] + h[V(W_a)].

As [M_h]=C h, this proves linearity in (2) with integral coefficients.
For any sufficiently close upper full chamber the
[interval formula](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md)
computes the same vectors by the corner matrix on that chamber.
Use n independent weights there to identify the matrices. Subtracting
g[r_D M_h] from hom(M_g,M_h) now proves (1).

Choose a fixed T in t outside D. For all sufficiently near g it is
in Fac M_g, so f_D M_g≠0. On the diagonal of (1) this proves
gᵀ C_D g≥1. The quadratic is nonnegative on a neighborhood of θ
by homogeneity and density. Vanishing at θ would put θ in the
kernel of C_D+C_Dᵀ, a rational subspace, contradicting the bound
at integral directions approaching θ in that subspace.

For D⊆D' the difference (C_D−C_D')h is the vector of
r_D' M_h/r_D M_h in D'. This gives coordinatewise monotonicity
at θ by continuity. There is a positive lower bound on the
θ-value per unit dimension in nonzero D'-modules since D' has
a finite generator in t and such modules are filtered by
quotients of this generator. Hence q_D≥q_D', with equality only
when (C_D−C_D')θ=0. A linear map nonnegative coordinatewise in
an open neighborhood and vanishing at its center is zero.
This proves the equality test.

The fixed-lower-endpoint calculation in the
[regular weight formula](2026-12-12-164738-the-limiting-weights-of-the-two-regular-modules-and-the-tangent-of-shifted-hom.md#the-gradient-as-a-length),
as extended to both cases in the
[quadratic calculation](2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md),
gives C_D θ→b for nested chambers tending to θ from strictly below.
As θ·b=0 this proves (3). Cofinality and the monotonicities give
the same limits for every cofinal chain. Finally all maps L→M_h
for late lower h are projectively trivial. By the
[source test](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md)
the dual dimension is ext¹(M_h,V(L))=−h[V(L)] since M_h has
projective dimension one. Compare (4).

## Joint evaluation after a tilt

Suppose the cut is minimal among non-functorially finite torsion
classes. Use the [change of heart](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md)
at O={T∈t : τT∈t}. Let P_a be the positive ordinary simples of
the resulting module category G=O^⊥*O[−1], viewed as old modules
in t∩O^⊥. Put V_a=fτP_a in the **old** module category. Then
for h sufficiently near θ the joint evaluation

    ⊕_a P_a ⊗ₖ Hom(P_a,M_h) → M_h                                (5)

is an ordinary monomorphism with multiplicities −h[V_a]. In
particular

    0 < Σ_a θ[P_a] (−θ[V_a]) < θᵀ C θ.                           (6)

For every D as above containing all P_a the middle expression is
at most θᵀ C θ − q_D. Such D exist by finite generation inside t.

Indeed O is functorially finite, so (4) applied to its generator
puts M_h in O^⊥, hence in G. In G the evaluation is monic by
simplicity and the distinct simple types. Its ordinary kernel
lies in O^⊥, so is zero by testing the monomorphism in G. The
source test in the unchanged heart shows V_a≠0 since the new O
is zero. There is at least one positive simple since the new
torsion class is nonzero.

Applying Hom(M_g,−) to (5) gives a subspace of dimension

    Σ_a g[P_a] (−h[V_a])

in Hom(M_g,M_h) by the presentation pairing. Its maps satisfy
the image constraint for D, so (1) proves the upper bound and
strictness in (6). For g=h these products form a square-zero
ideal. Indeed every composite P_a→M_g→P_c is zero. Otherwise
simplicity in G gives a split summand P_a of M_g. This would
make τP_a a summand of N_g, impossible since tτP_a is nonzero
by the old source calculation and belongs to Fac M_g eventually.

## Canonical implications

The small endomorphism quotients of Claim 104 admit a complementary
estimate by fixed factorizations. At a minimal cut the joint
positive socle already accounts for a strictly positive part of
the limiting endomorphism dimension. Neither estimate bounds the
nilpotence indices.
