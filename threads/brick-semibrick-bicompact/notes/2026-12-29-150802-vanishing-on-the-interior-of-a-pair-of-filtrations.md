# Vanishing on the interior of a pair of filtrations

Date: 2026-12-29T15:08:02+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the setting and notation of the [two simultaneous removals](2026-12-29-141951-multiplicities-after-removing-both-lists-of-stage-simples.md)
at a stage. In particular an exact simple X of ℰ₂ has a canonical
ordinary exact sequence of class η,

    0 → N → X → P → 0,               N∈𝒰, P∈𝒲.

Choose any simple quotient π:N→U_i in 𝒰 and any simple subobject
a:T_s→P in 𝒲. The statements here use the open orbit and the
smaller pairs theorem for X.

## One row and one column

The map

    Ext¹_B(P,N) → Ext¹_B(P,U_i) ⊕ Ext¹_B(T_s,N),
    ξ ↦ (π_*ξ, a^*ξ)

is injective, with image exactly the pairs matching in Ext¹_B(T_s,U_i).
In particular

    Ext¹_B(P/a(T_s), ker π)=0.                                   (1)

Indeed the linear map

    End(N) ⊕ End(P) → Ext¹_B(P,N),     (c,d) ↦ c_*η − d^*η

has one-dimensional kernel by brickness and Hom(P,N)=0. It is
therefore surjective by the open orbit dimension formula. If the
image class vanishes under π then d must be scalar. In fact πc
is a scalar multiple of π by the multiplicity-free top and the
extension π_*η corresponds to a monomorphism P→I_i. Subtract
the common scalar from c,d. Then d=0 and vanishing on a gives
c=0 by the surjection I'_s→N. This proves injectivity.

Every extension of P by U_i is a pullback of π_*η by an endomorphism
of P. Indeed Hom(P,I_i) has a nonempty open set of monomorphisms,
all with the same image by the finite distributive lattice.
Dually every extension of T_s by N is a pushforward of a^*η.
This gives dimensions dim End(P) and dim End(N) for the two target
spaces. The two evaluations to the one-dimensional Ext¹_B(T_s,U_i)
are onto by the nonzero value on η. The dimension formula therefore
gives the image assertion.

Finally pullback along P→P/a(T_s) and pushforward along ker π→N
both induce injections on the relevant extension groups by
Hom(𝒲,𝒰)=0. Their composite lands in the kernel just proved zero.
This proves (1).

## All interior pairs of factors

List the 𝒰-factors of N from the top down and the 𝒲-factors of P
from the socle up, in arbitrary composition series,

    U_(i₁),…,U_(i_r),          T_(s₁),…,T_(s_l).

Then

    Ext¹_B(T_(s_q),U_(i_p))=0          for all p≥2, q≥2.           (2)

Indeed truncate N to the quotient through p and P to the subobject
through q. The resulting marked extension is exact simple by the
smaller pairs theorem. Apply (1) at the first two factors U_(i₁)
and T_(s₁) of these lists. Now U_(i_p) is a subobject of the
kernel there, and T_(s_q) is a quotient of the indicated quotient.
The same two injectivity statements prove (2).

In fact for at least one of N and P the distinguished end is simple
and occurs only once in the entire object. Otherwise the top of N
contains a U_i which can be placed after the first position in some
series, by using either a repeated occurrence or a different top
factor first. Likewise a T_s in the socle of P can be placed after
the first position. Their extension space must be nonzero by the
simultaneous bounds, contradicting (2). In particular at least one
of N and P is a brick. A module with simple top occurring just once
is a brick, since any nonzero proper image of an endomorphism would
still contain this factor while lying in the radical. Use the dual
argument for the socle.

## A class criterion for exact simplicity

Let Γ be the bipartite graph with an edge i−s when
Ext¹_B(T_s,U_i)≠0. For multiplicity columns u,v replace its
vertices i,s by u_i,v_s copies respectively, retaining every
edge between copies. Write m(u,v) for the largest size of a
matching in this finite graph.

For **every** nonzero X∈ℰ₂ one has

    X is exact simple in ℰ₂    ⇔    m(u(X),v(X))=1.

Thus a single occurrence of one stage simple meets every edge
between constituents of an exact simple. The number of factors
in any ℰ₂-filtration by exact simples is bounded by the matching
number.

To prove this take first an exact simple with N having a simple
top U_i occurring just once. Then for every p≥2,

    Ext¹_B(T_(s₁), U_(i_p))=0.

Indeed let N_p be the quotient through p in the chosen series, so
it has the same top property. It is a brick, and the surjection
I'_(s₁)→N_p of the smaller pairs theorem identifies
Ext¹_B(T_(s₁),N_p) with End(N_p) as vector spaces, as in the
proof of (1). Consequently this one-dimensional extension space
maps injectively to Ext¹_B(T_(s₁),U_i), since the value of the
chosen extension on the simple endpoints is nonzero.
The extension space with target U_(i_p) injects into the one
with target N_p by Hom(𝒲,𝒰)=0, and is killed by projection to
U_i. This proves the vanishing.

Combining with (2) proves that every edge meets this unique copy
of U_i. When instead P has the corresponding socle property the
dual argument gives the result. There is always at least one edge
by the nonzero evaluation on the simple endpoints.

Finally any nonzero ℰ₂-object has a finite filtration by exact
simples using ordinary length. Each contributes at least one edge
and the multiplicities are additive, so these edges can be chosen
disjointly in the graph with copies. This proves both assertions.
