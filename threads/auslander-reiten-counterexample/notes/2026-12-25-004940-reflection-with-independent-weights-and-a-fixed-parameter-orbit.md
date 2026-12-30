# Reflection with independent weights and a fixed parameter orbit

Date: 2026-12-25T00:49:40+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Fix a field k of characteristic zero and put s=1, or take any
field k with a specified s of infinite multiplicative order.
There will be r freely varying nonzero scalars x₁,…,x_r, r≥1.
Every choice works, including over every extension field of k.
The number of vertices in the diagram for the adjunction is
24 independently of r. We give a way of reading the parameters
back from its ordinary eight-vertex factor, up to finite ambiguity.
The uniform passage to ordinary counterexample algebras is a
separate issue.

## What part of the reflection depends on the weights?

Use two vertices P,Q and m arrows in each direction, a_j:P→Q
and b_j:Q→P. Take units w_j and an involution σ of the indices
with

    w_j w_{σ(j)}=1,                    ∑ w_j = s+s⁻¹.                   (1)

We require m≥2. Let R be the quiver algebra with central variable
t (one loop at each vertex commuting with the arrows), u=1+s t,
and relations in composition order

    ∑ b_j a_j = t I_P,                 ∑ w_j a_j b_j = u I_Q.          (2)

For example take m=2+4r and the list

    s, s⁻¹,      x_i, x_i⁻¹, −x_i, −x_i⁻¹     (one block per i).       (3)

The four new arrows in each direction contribute zero to the sum,
including in characteristic two.

Here is also a version with no constraint on the sum. Let H=∑w_j
and replace u by 1 in (2). In this version put

    t′ = 1/(H−t)

and require H−t invertible on the source. In the first version put
t′=s u and require u invertible. In both versions the target
requires t′ invertible. We prove the equivalence on all modules.

Write A=(w_j a_j)_j and B=(b_j)ᵗ. Thus AB=u, with u=1 in the
second version. Set K=ker A, i:K→P^m the inclusion, p its retraction
with ip=1−Bu⁻¹A. Write π_j,I_j for projections and inclusions.

    P′=K,     Q′=P,     a′_j=π_{σ(j)} i,     b′_j=t′ p I_{σ(j)}.

The two sums in (2) become respectively t′ and

    t′(H−u⁻¹t).

For (1) this last expression is 1+s t′. In the second version
it is 1. Conversely recover t by the inverse coordinate change
on both primed spaces, P=Q′, and recover i,p from a′,b′/t′ with
the index permutation undone. The first primed relation gives
pi=1. Put Q=ker p, take B its inclusion and A=u(1−ip) with
codomain Q. Now AB=u, and the second primed relation gives
∑ b_j a_j=t by the displayed formula read backwards. The
identifications are natural by the split decompositions, including
for arbitrary central operators. This gives a Morita equivalence.
It uses just direct summands of finite free sums at both vertices
and works over any commutative coefficient ring with the given units.

Start at P=k, Q=0, t=0. With (1) we have

    t_{n+1}=s+s² t_n,        u_n=∑_{j=0}^n s^{2j} ≠ 0.

In the second version put f₀=0, f₁=1 and f_{n+1}=H f_n−f_{n−1}.
Then t_n=f_n/f_{n+1} and the condition is precisely f_n≠0 for
all n>0. In characteristic zero this works in particular with
**all weights one for any m≥2**, since H=m and the positive
integer sequence is strictly increasing from f₁ on. In either
version the dimensions are

    (d_{n+1},d_n),     d₀=0,     d₁=1,      d_{n+1}=m d_n−d_{n−1}.

In the unweighted second version the successive parameters are
the slopes d_n/d_{n+1}. In (3) the parameter orbit is independent
even of m. For s=1 we have t_n=n with exponential dimension growth
as soon as m>2. This separates the scalar dynamics from growth
of the modules.

## The finite construction

As in the [two-arrow calculation](2026-12-25-001333-a-doubled-kronecker-reflection-gives-the-origin-for-arc.md),
move t to the right and eliminate b₁a₁ and a₂b₂. Use degree-lex
order with t first, b₁ highest among the b's and a₂ highest
among the a's. The two leading arrow pairs have no overlap,
and moving t past either gives the same normal form in both
orders by centrality. The longest chain of forbidden adjacencies
has three letters. This proof works over the Laurent coefficient
ring. Normal words are a free basis. After central localization
the algebras are still flat over the coefficients, by filtered
colimits.

The [ordinary criterion](2026-12-25-001249-ordinary-localizations-and-morita-equivalence-suffice-for-arc.md) uses four layers,
indexed 0 through 3. Write B(w) for this algebra, with the
maps between layers i≤j given by paths of filtration ≤j−i in R.
At P we have t=∑ b_j a_j, so t belongs to the ideal generated
by the Q vertex. All modules vanishing on Q disappear on
inverting t. Hence the [single-copy lift](2026-12-25-002010-inverting-the-parameter-at-one-vertex-suffices-for-a-single-copy.md)
applies. Its algebra for the adjunction is B(w)⊗W with W on
three vertices. Over every field on which the indicated orbit
continues, the [missing-predecessor construction](../../representation-at-infinity/notes/2026-12-24-103701-losing-the-first-representation-produces-ordinary-counterexamples.md)
gives an ordinary algebra with an injective simple of infinite
grade.

## Reading the parameters in the ordinary diagram

In the following argument retain the labels of the vertices of
B(w). A label-preserving isomorphism from B(w) to B(v) forces
the lists w and v to coincide up to a common scalar and permutation.
We may work over any extension field. In fact the first three
layers suffice.

Between neighboring layers, the same-vertex spaces L_P,L_Q
each have basis 1,t and the cross spaces A,B have bases a_i,b_i
respectively. Use subscripts 0 and 1 for the two successive gaps.
A label-preserving isomorphism acts by invertible maps on these
spaces. We can first align primitive idempotents by conjugation,
since the two systems lift the same labelled simples.

For an arrow a and a linear form l in 1,t we have

    a₁ l_{P,0} = l_{Q,1} a₀,

where the numerical subscript on a now indicates the gap.
Both multiplication maps to the two-step cross space are
isomorphisms from the corresponding tensor products, after
interchanging factors. Indeed the normal basis is a_j,a_j t.
Thus if U_i are the two changes of basis on A and D_{P,i},D_{Q,i}
the changes on the same-vertex spaces, we get

    U₁ ⊗ D_{P,0} = U₀ ⊗ D_{Q,1}.

In particular U₁ is proportional to U₀. The same argument gives
proportionality for the changes on B.

In the P to P two-step space, divide out all products through
the intervening P. The kernel of multiplication from B₁⊗A₀
to this quotient is the line spanned by ∑ b_j⊗a_j. Similarly,
the Q to Q kernel, flipped into B⊗A, is spanned by ∑ w_j b_j⊗a_j.
Indeed the only mixed relations at these endpoints in filtration
two are (2). Consequently one and the same pair of basis changes
takes the two lines to their respective target lines. The first
tensor is invertible as a map A*→B. Composing the second with
its inverse gives diag(w_j) up to conjugation and common scaling,
proving the assertion.

In (3) the product of all weights is one. Thus the common
scalar has m-th power one. A given labelled diagram allows at
most m·m! ordered parameter tuples, even under isomorphism over
the algebraic closure. This upper bound also covers repeated weights.
