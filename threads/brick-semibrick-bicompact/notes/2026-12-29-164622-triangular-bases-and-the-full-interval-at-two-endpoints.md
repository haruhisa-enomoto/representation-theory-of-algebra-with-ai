# Short resolutions at both ends of a vertex

Date: 2026-12-29T16:46:22+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use a sufficiently distant vertex in the setting of the [unbounded vertices theorem](2026-12-29-161257-unbounded-vertices-with-two-separated-sets-of-labels.md), with positive length d having ℚ-linearly independent
coordinates. Write z for the vertex, W₀ and W₁ for the semistable
categories of slopes 0 and 1. Write Π and Ξ for their stable lists.
They include just the stable factors of active labels. Indeed the
active classes span, and the intersection of the two rational spans
of the full stable lists is annihilated by d, hence zero. Within
each list the classes are independent. Put

    T = t∩W₀,       U = f∩W₁.

Each is filtered by its active labels, by additivity of z or z−d.
They are Hom-orthogonal in both directions. All categories in the
note are full. Write D for vector space duality.

## Triangular bases

There are positive active labels P_A indexed by A∈Π and negative
active labels N_B indexed by B∈Ξ with short exact sequences

    0 → A → P_A → P⁺_A → 0,       0 → N⁻_B → N_B → B → 0,         (1)

where P⁺_A∈T and N⁻_B∈U. The W₀-socle of P_A is precisely A,
and the W₁-top of N_B is B. Each change of classes within its
own list is nonnegative unitriangular in a suitable order.

In fact every A embeds into an object of T by taking the quotient
by a term of a stable filtration of an active label. Choose P_A
shortest among these T-objects admitting A. A second simple in
the W₀-socle gives a shorter T-object by quotienting it out.
Thus the socle assertion holds. No proper nonzero T-subobject
can occur by that assertion and minimality, and P_A itself is
an active label by the active filtration. For every stable factor
A′ of P⁺_A the shortest choice P_(A′) is no longer than P⁺_A, by
taking the appropriate quotient. This proves unitriangularity.
Use the opposite argument on the other side.

## What obstructs orthogonality of the full stable lists

For A,B as in (1), set P=P_A, P⁺=P⁺_A, N=N_B, N⁻=N⁻_B. There is
a natural map

    Hom(A,B) → Ext²(P⁺,N⁻)                                       (2)

by composition with the two boundaries. Its image is killed by
pullback to P and by pushout to N. Moreover

    dim ker(2) =
        dim ker [Ext¹(P,N⁻) ⊕ Ext¹(P⁺,N) → Ext¹(P,N)]
                           − ext¹(P⁺,N⁻).                        (3)

The map on the right uses the sum of the two induced maps.
In particular the right side is nonnegative, and at least one
pair (A,B) has a positive value in (3) or a nonzero class (2).
No vanishing for the double boundary is assumed.

For the formula, apply Hom(A,−) to the second sequence in (1).
The kernel of its first boundary in Hom(A,B) has dimension
hom(A,N)−hom(A,N⁻). By Hom-orthogonality and the first sequence
these two terms are dimensions of the kernels of pullback from
P⁺ to P on the respective Ext¹ groups. The first boundary maps
ker(2) onto the image of restriction to A of the subspace

    {a∈Ext¹(P,N⁻) : i_* a ∈ im[Ext¹(P⁺,N)→Ext¹(P,N)]}

where i:N⁻→N is the inclusion. Indeed its image must be killed
by i_* and must lift to P, which are exactly the indicated tests
by the two long exact sequences. The kernel of restriction on this
subspace is the full image of pullback from Ext¹(P⁺,N⁻).
Adding dimensions gives (3). The nonvanishing alternative uses
that the two full stable lists cannot be mutually orthogonal by
the vertex theorem.

## Opposite finite algebras

Let C₀,C₁ be finite module algebras for W₀,W₁ respectively, with
faithful exact embeddings into mod B given by restriction, allowing
repetitions in the projective generators. Such a choice is possible
by the finite semistable reduction at a covered weight. More
explicitly the ordinary underlying-space functor on each W is
exact and is represented by a projective generator, and its
natural endomorphisms give the required algebra over B.

Take the quotient A₀ of C₀ by the annihilator of T, and the quotient
A₁ of C₁ by the annihilator of U. These quotients lose no simple
types by (1). The algebras contain B since an active label on each
side is faithful over B at every sufficiently distant vertex.
The embeddings B→Aᵢ are ring epimorphisms by full restriction.
The regular A₁-module belongs to U, since it embeds into a finite
sum of members of U and U is subobject closed in W₁. Dually DA₀
belongs to T. Thus

    A₀⊗_B A₁=0,       DA₁⊗_B DA₀=0,       A₁⊗_B A₀≠0.

For the first two use the two vanishing Hom groups between A₁
and DA₀. For the last, a nonzero map between stable factors in
the remaining direction gives a nonzero map from A₀ to DA₁ by
composing with an epimorphism and a monomorphism.

In fact B→A₀×A₁ is its own map to the double centralizer on
DA₀⊕A₁. The first centralizer is the direct product of the
endomorphism algebras by orthogonality and fullness. Commuting
with these two independent endomorphism algebras gives precisely
the two indicated regular actions.

## An interval with all active labels exact simple

Write T_(>s), T_(≥s) for the numerical torsion classes with all
Harder–Narasimhan slopes subject to the indicated inequality.
Set

    V=t∨T_(>0),       L=t∩T_(≥1),       H=V∩L^⊥.

Then H consists precisely of the objects of slopes in [0,1]
whose slope-zero factor is in T and slope-one factor is in U.
Indeed V contains T_(>0) and lies in T_(≥0). On W₀ it cuts out
exactly T. To see the latter assertion, objects with nonnegative
slopes and lowest factor at zero in T form a torsion class:
inside T_(≥0) impose vanishing of all maps to f∩W₀ by using the
torsion pair restricted to W₀. This torsion class contains t.
The converse follows from the slope filtration. The opposite
argument applies to L^⊥, since this is the join of f and the
strictly below one torsion-free class.

All active labels are exact simple in H with its inherited
short exact sequences. At the lower end a decomposition in H
has both terms in W₀ by additivity of z and hence in T.
The upper end is dual. Each other exact simple of H is stable
at a strictly intermediate slope. Indeed the slope filtration
stays in H, as do the stable factors of an intermediate
semistable module, and at either end the active filtration stays
in H. An exact simple lies in t or f, by the torsion sequence
and L⊆t⊆V. Every intermediate exact simple in t is orthogonal
to U in both directions by the slope and cut orders. Dually
every intermediate exact simple in f is orthogonal to T.
