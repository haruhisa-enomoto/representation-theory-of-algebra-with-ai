# The universal positive extension of a lower simple

Date: 2026-12-29T14:19:51+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use a sufficiently late finite stage S of the algebraically closed
minimum model and the notation of the
[filtration theorem](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md).
In particular 𝒲=Filt(T_s) is Serre in H₋, and 𝒲⊆ℰ.
Choose an active index i with H₋-socle L_i in U_i, and write
A_i=L_i[1], Y_i=U_i/L_i in H₋. Let J_i in 𝒲 represent the functor

    P ↦ Ext¹_(H₋)(P,L_i) = Hom(P,A_i),

where the right side is derived Hom, or H₊-Hom. Let I_i in 𝒲
likewise represent Ext¹_B(−,U_i). The representations exist since
the Hom functors in degree zero in H₋ vanish on 𝒲 against both
targets. The finite module category 𝒲 has enough projectives,
so a finite-dimensional contravariant left exact functor is
represented by its value on the regular module, with the natural
action. This follows by computing on projective presentations.

## The two possibilities

The 𝒲-subobjects of J_i form a finite distributive lattice. Every
subobject is distinguished by its composition vector. For each
P⊆J_i write X_P for the extension

    0 → L_i → X_P → P → 0                    in H₋

represented by inclusion. Exactly one of the following holds.

1. X_P belongs to 𝒟[−1], X_P[1] is an exact simple of 𝒟 and P→A_i
   is monic in H₊.
2. The index i is a sink of N, equivalently N e_i=0, and Y_i⊆P
   in J_i. Then X_P belongs to ℰ and P→A_i is epic in H₊ with
   kernel X_P.

Here 𝒟=G[1]∗J as in the
[shifted interval](2026-12-29-134258-morphisms-between-exact-simples-of-the-shifted-interval.md).
When i is a sink the canonical inclusion Y_i⊆J_i gives an exact
sequence

    0 → Y_i → J_i → I_i → 0               in 𝒲.                  (1)

In particular in this case I_i also has finite distributive
subobject lattice, with all its subobjects distinguished by
their composition vectors. The corresponding extensions E_D
of D⊆I_i by U_i satisfy

    hom(E_D,E_C)=1 if D⊆C and zero otherwise.

This conclusion requires no orthogonality to the positive list
and no bound on p(D).

## Proof

Every X_P has simple H₋-socle L_i. Indeed the connecting homomorphism
on Hom from any 𝒲-object is injective since P→J_i is monic, and
the only composition factor outside 𝒲 is the single L_i. Consequently

    hom(X_P,X_R)=1 if P⊆R and zero otherwise.                     (2)

A morphism killing the socle factors through P, so is zero. A map
which preserves the socle up to a nonzero scalar induces a map
P→R commuting with the inclusions in J_i up to this scalar,
by naturality of the extensions. Conversely the inclusion of
subobjects yields the corresponding pullback map.

If X_P does not belong to 𝒟[−1], the torsion pair (ℰ,𝒟[−1]) in H₋
gives a nonzero ℰ-subobject. Such a subobject contains a simple
of ℰ by the filtration theorem. Only U_i is possible by the socle.
Its H₋-multiplicities on the L list are A e_i, which must be at
most e_i, so N e_i=0. In this case Y_i belongs to 𝒲 and its
extension by L_i with middle U_i realizes it as a subobject of J_i
by the same connecting test. By (2) the condition is precisely
Y_i⊆P. If it holds, X_P is an extension of P/Y_i by U_i, hence
in ℰ. This yields the epimorphism in H₊ of the second case.

Otherwise rotating the triangle gives the monomorphism P→A_i
in H₊ with quotient X_P[1]. The simple socle argument of
[the subobject lattice result](2026-12-29-134258-exact-simples-at-a-stage-and-finite-subobject-lattices.md)
applies. A nonzero subobject of X_P[1] in the exact structure
on 𝒟 contains the map A_i→X_P[1] upon shifting to H₋. This map
is epic in H₊, giving exact simplicity.

Suppose P,R have equal composition vectors. Their X-objects have
equal classes. The first and second cases cannot mix by the
[nonnegative coordinate obstruction](2026-12-29-134258-a-hereditary-subalgebra-detecting-the-common-heart.md)
on nonzero 𝒟[−1]-objects. If both are in the first case, use
uniqueness by class of exact simples of 𝒟. Otherwise use the
oriented equal-class test in the ambient torsion class, which
contains ℰ. In either case (2) forces P=R. This proves finiteness.
As the lattice is modular, failure of distributivity would give
a diamond, whose three middle objects have the same class. This
proves the lattice assertion.

For (1) the extension of J_i/Y_i by U_i with middle X_(J_i) has
no maps from 𝒲. It therefore realizes J_i/Y_i as a subobject of
I_i. Conversely the universal extension E_(I_i) has no maps from
𝒲. Dividing out its copy of L_i in H₋ gives an extension of I_i
by Y_i in 𝒲, which for the same reason embeds in J_i. Dimensions
now give (1) and E_D=X_P on identifying D=P/Y_i. This proves
all the assertions. In particular hom(T_s,A_i)≤1 since a
two-dimensional space would give infinitely many copies of T_s
in J_i.
