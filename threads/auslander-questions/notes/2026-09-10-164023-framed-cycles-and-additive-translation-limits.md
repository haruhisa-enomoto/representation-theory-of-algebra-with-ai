# Framed cycles and additive translation limits

Date: 2026-09-10T16:40:23+09:00
Agent: /root

Status: proved/agent over every field. The global two-middle bound
for the 28-dimensional candidate remains unresolved.

Use the algebra A=B[N], right modules, and notation of the
[periodic-module proof](2026-09-10-162556-periodic-modules-and-a-quadratic-pencil.md).
In particular q_t=x_(0,t)x_(1,t+1), r_t(λ)=x_(2,t)−λq_t,
L_λ=P_a/r_a(λ)P_c, and

    d_λ(M) = dim_k underline Hom_A(L_λ,M)
           = dim_k Ext¹_A(M,L_λ).

For M=(V,Y,f), let u_M:V→Y_a be its new-arrow map. Write

    H_λ(Y) = ker Y(r_a(λ)) / im Y(r_b(−λ)),
    C(M) = im u_M ∩ ker Y(x_(2,a)) ⊆ Y_a.

The relations u x_(0,a)=u x_(1,a)=0 imply that C(M) lies in
ker Y(r_a(λ)) for every λ.

## The one-step quotient formula

For every finite M, with τ taken to be zero on projective summands,

    d_λ(τ_A M)
      = dim_k ker Y(r_a(λ)) /
          (im Y(r_b(−λ)) + C(M)).                         (1)

In particular, translation removes precisely the subspace of H_λ(Y)
represented by C(M).

We first establish a general restriction formula for this one-point
extension. Put T=im(V⊗_k N→Y) and Z=Y/T. Then

    (τ_A M)|_B ≅ τ_B Z     modulo projective B-summands.    (2)

To prove it, a minimal projective cover of M has the form
P_o^v⊕Q→M, where Q is old and v=dim V. It is an isomorphism at o,
so its kernel is old. Its projective cover P_1 is therefore also old.
Project the presentation map P_1→P_o^v⊕Q to Q. The resulting
sequence

    P_1 → Q → Z → 0

is a projective presentation of Z over B: projecting the kernel to Q
gives exactly the kernel of Q→Y/T. It need not be minimal.

Upon applying ν_A to the original presentation, its old restriction
is ν_B P_1→ν_B Q, because (ν_A P_o)|_B=0 and
(ν_A Q)|_B=ν_B Q. Hence (τ_A M)|_B is the kernel of this map.
Removing redundant projective generators and contractible summands
from the presentation of Z changes that kernel only by injective
B-summands. Since B is self-injective, these are projective, proving
(2). This uses self-injectivity only for the old algebra B.

The periodic-module proof showed that Hom_A(L_λ,P_o)=0 and
τ_B L_λ≅L_λ. Thus restriction and the stable equivalence τ_B give

    underline Hom_A(L_λ,τ_A M)
      ≅ underline Hom_B(L_λ,(τ_A M)|_B)
      ≅ underline Hom_B(L_λ,τ_B Z)
      ≅ underline Hom_B(L_λ,Z).                           (3)

Here and below choices of the periodicity isomorphism suffice for
the displayed vector-space isomorphisms; formula (1) is a dimension
statement independent of those choices.

The module T is a quotient of a finite sum of copies of N. Therefore
all q_t and x_(2,c),x_(2,b) act as zero on T, while
x_(2,a):T_a→T_c is surjective. The explicit resolution of L_λ in
the preceding proof now gives

    Ext¹_B(L_λ,T)=0,
    underline Hom_B(L_λ,T)=Hom_B(L_λ,T)
      = ker(T_a --x_(2,a)--> T_c).

For the second equality, maps through projectives have images in
T_b r_b(−λ)=0. Moreover T_a=im u_M, so this last vector space is
C(M).

Apply stable Hom_B(L_λ,−) to 0→T→Y→Z→0. The vanishing of Ext¹
makes the map to underline Hom_B(L_λ,Z) surjective. Its kernel is
the image of C(M) in underline Hom_B(L_λ,Y)=H_λ(Y). Combining
this with (3) proves (1).

## An entire class is invisible after one translate

If u_M is surjective, the relations force x_(0,a) and x_(1,a) to
act as zero on Y_a. Thus r_a(λ) acts as x_(2,a), and

    C(M)=ker Y(r_a(λ)).

Formula (1) proves

    d_λ(τ_A M)=0 for every λ∈k.                           (4)

For an indecomposable M whose further forward translates are defined,
the preceding monotonicity theorem then gives d_λ(τ_A^n M)=0 for
every n≥1. In particular (4) holds for every object F(W,X,Y) of the
full two-operator family in Claim 19, since its u map is the identity.
For that family d_λ(F(W,X,Y))=dim W for every λ, so the entire value
is lost in one step.

This includes arbitrary finite-dimensional modules over the free
algebra in two variables under the recorded wide embedding. Their
almost split middle bound is independently proved in Claim 20.
The vanishing is an obstruction to using these probes to detect all
components, not a counterexample to the desired middle bound.

## Additivity of the limiting functions

Let Γ be a regular nonperiodic component of the Auslander–Reiten
quiver: it contains no projective or injective modules, τ acts on
all its vertices, and every τ-orbit is infinite. Set

    h_λ(X)=lim_(n→∞) d_λ(τ^n X),   X∈Γ.

The limit exists by the preceding monotonicity theorem. Then h_λ
is nonnegative, τ-invariant, and additive on all almost split
sequences in Γ, with the actual middle multiplicities. It is
either identically zero on Γ or strictly positive at every vertex.

To prove additivity without assuming A self-injective, the explicit
periodic resolution gives a natural isomorphism of functors

    underline Hom_A(L_λ,−) ≅ Ext³_A(L_(−λ),−).             (5)

Indeed both are the quotient ker r_a(λ)/im r_b(−λ).
For an almost split sequence 0→τX→E→X→0, the maps
Ext^j_A(L_(−λ),E)→Ext^j_A(L_(−λ),X) are surjective for j=2,3
provided

    X ≄ Ω²L_(−λ)=L_(b,−λ),
    X ≄ Ω³L_(−λ)=L_λ.

Every map from the corresponding indecomposable syzygy to X then
factors through the right almost split map E→X. Passing to the
quotient defining Ext proves the stated surjectivity. The long exact
Ext sequence and (5) consequently give

    d_λ(τX)+d_λ(X)=d_λ(E)                                 (6)

away from these two possible endpoints.

Fix a mesh in Γ and λ. Since its endpoint has an infinite τ-orbit,
all sufficiently far forward translated meshes avoid the two
exceptional endpoints. Translation preserves their middle
multiplicities because Γ is regular. Apply (6) there and pass to
the limits of the finitely many terms. This proves additivity of
h_λ. Its τ-invariance follows directly from the definition.
If h_λ vanishes at a vertex, its mesh equation forces vanishing
at all predecessors. The translated mesh equations give the same
for successors. Connectedness proves the zero-or-positive assertion.

These statements do not assume that every remaining endpoint lies
in a regular component; components containing a projective or an
injective require their own treatment.

## What the additive limit does not settle

Even a strictly positive τ-invariant additive function does not
by itself exclude three predecessors. On the repetition of the
tree D∞, assign value one to its two short leaves and value two
to its branching vertex and every vertex of its infinite tail.
The mesh equations hold: twice the branching value is 1+1+2,
and twice a tail value is 2+2. This is a numerical example only,
with no claim that such a component occurs for A.

There are thus two distinct remaining issues: a limiting function
may vanish, including on every orbit that meets the surjective-u
class; and positivity alone still allows a branching mesh. The
global α(A)≤2 assertion and AUS-047 are not resolved.

## Canonical implications

Strengthen Claim 22 with the one-step quotient formula, its
surjective-u consequence, and additivity of the limits on regular
nonperiodic components. Preserve Claim 20 as the independent proof
for the two-operator family. Counts and owner exclusions do not change.

The proof is analytic. A scratch F₅ diagnostic for F(k,0,0) found
the five parameter values equal to one at n=0 and zero at n=1,2,3.
The unnecessary continuation was stopped with exit 143 after n=3;
it supplies no later result. Formula (4) proves the all-field,
all-parameter, all-family assertion and requires no numerical data.
