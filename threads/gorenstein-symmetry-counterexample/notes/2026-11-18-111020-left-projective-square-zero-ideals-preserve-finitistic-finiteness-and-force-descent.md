# Left-projective square-zero ideals preserve finitistic finiteness and force descent

Date: 2026-11-18T11:10:20+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let B be a finite-dimensional algebra over a field, X a finite B-bimodule
projective on the left, and R=B⋉X the split extension with X²=0.
Write f(A) for the right little finitistic dimension. Induction preserves
the projective dimension of each finite right B-module. The following
restrictions hold for every such choice of the right action on X:

    f(B) ≤ f(R) ≤ f(B)+s(B),
    id(_R R)<∞  implies  id(_B B)<∞.

Here s(B) is the number of simple types. Consequently, if R has finite
left and infinite right regular injective dimension, B already has the
same profile. This includes nonfaithful actions and arbitrary multiplicities
of the left projectives in X.

## The last possible Tor with the quotient

Put P_a=X^{⊗_B a}, with P₀=B. Each P_a is projective on the left:
the endofunctor F=X⊗_B− takes finitely generated left projectives to
projectives. The supports of these projectives descend since
add(P₁)⊂add(P₀). Once two consecutive supports agree, applying F
gives the same equality forever. They stabilize at some h≤s(B),
including the possibility P_h=0.

As a left R-module the quotient B has a projective resolution with
terms R⊗_B P_i. The differential multiplies the first R and X factors.
Under R=B⊕X the terms become P_i⊕P_{i+1} over B, and each positive
differential identifies the first summand with the second summand of
the preceding term and kills the remaining summand. This proves
exactness, with the usual quotient augmentation at degree zero.

For any finite right R-module M write μ:M⊗_B X→M for its action.
After tensoring the resolution, the degree-i differential for i≥1
is μ⊗P_{i−1}. Since P_{i−1} is left-projective, taking kernels,
images and quotients gives

    Tor_i^R(M,B) ≅ Tor_1^R(M,B) ⊗_B P_{i−1},       i≥1.

If M has finite pd, the left side vanishes eventually. The stabilized
support shows that it vanishes for every i>h. A minimal length-d
right R-projective resolution of M remains a minimal complex of
right B-projectives on tensoring with B: the primitive projective
types survive, and the radical matrices remain radical. If d>h,
truncate at degree h and augment that term by the cokernel of the
next differential. The result is a minimal projective B-resolution
of length d−h, since the higher homology has vanished. This proves
the upper bound f(R)≤f(B)+h. Conversely, induction from B is exact
because R is projective on the left over B. It takes any minimal
projective resolution to a minimal resolution with every nonzero
term still nonzero, giving the lower bound and equality of the
projective dimensions before and after induction.

## A finite regular side descends

All the complexes below are finite-dimensional over the field in each
degree. A complex is perfect if it is isomorphic in the derived category
to a bounded complex of finite projectives. Its dual is then represented
by a bounded complex of finite injectives on the opposite side.

For the shifted graded right R-module DR the two degree components are
DX and DB. Its action map is the evaluation

    DX⊗_B X → DB,     (φ⊗x)(b)=φ(xb).

Let K be its cone. Derived tensors by X are ordinary here because X is
left-projective. Finite id(_R R) implies that DX and every K⊗_B P_i
are perfect as right B-complexes. These are the lowest-layer and
successive cone conditions in the projective dimension formula of
Minamoto and Yamaura; it applies with any degree-zero algebra B.
Local versioned formula, line 2443,
[Minamoto and Yamaura, arXiv:1710.01469v1](https://arxiv.org/abs/1710.01469v1).

Set E_i=End_B(P_i)ᵒᵖ, with E₀=B. The structure maps B→E_i are the
right actions on P_i. The map E_i→E_{i+1} applies F to an endomorphism.
These are B-bimodule maps with the indicated structure maps. The dual
of B→E₁ is the displayed evaluation under D E₁≅DX⊗_B X.
For a left projective Y write η_Y:Y→Hom_B(X,X⊗_B Y) for the natural
map y↦(x↦x⊗y). In particular η_B is the right action B→E₁. Its
cone on any finite projective Y is, as a left B-complex, a summand
of a finite sum of the cones for B.

By tensor–Hom adjunction the map E_i→E_{i+1} is, on underlying left
B-modules, Hom_B(P_i,η_{P_i}). The left B-action is precomposition
by the right action on P_i. For any left B-complex Z, finite
projectivity of P_i identifies D Hom_B(P_i,Z) with DZ⊗_B P_i.
It follows that the dual cone of E_i→E_{i+1}, up to an overall shift,
is a summand of a finite sum of K⊗_B P_i as right B-complexes.
It is therefore perfect. By composing these maps, the cone of
B→E_a is represented by a bounded complex of left injectives for
every a.

If X=0 the descent is immediate. Otherwise choose a≥1 after
stabilization. If P_a=0, the last cone already gives finite id(_B B).
In the remaining case take e to be a sum of primitive idempotents
representing the support of P_a. Since add(Be)=add(P_a)⊂add(X)
and DX is perfect on the right, Be has finite left injective dimension.
Apply the right idempotent e to the cone of B→E_a. The resulting
cone of Be→E_a e is a direct summand in the category of left complexes,
so it too is represented by bounded injectives. Thus E_a e has finite
left B-injective dimension. Here and below e in E_a means its image
under the structure map.

Finally add(P_a e)=add(P_a): the first additive category is
add(F^a(Be)), and applying F preserves the stabilized category.
The corresponding idempotent e is therefore full in E_a. Hence the
left E_a-regular module belongs to add(E_a e); its splitting remains
valid on restricting to B. So E_a has finite left B-injective dimension.
The cone of B→E_a now proves finite id(_B B).

## Consequence for counterexample construction

Finite id(_R R) and infinite id(R_R) require f(R)=∞ by the
[regular cosyzygy argument](2026-11-18-110445-a-finitistic-dimension-bound-for-the-period-three-construction.md).
The two bounds give f(B)=∞. A finite-pd right module of pd d has
nonzero degree-d Ext into B, by the last nonzero term of its minimal
resolution. Thus id(B_B)=∞. The finite left side just proved yields
the claimed descent. To preserve unbounded projective dimensions from
a starting algebra with two infinite regular sides, a square-zero
construction must use a weaker condition than projectivity of its ideal
on the induction side.
