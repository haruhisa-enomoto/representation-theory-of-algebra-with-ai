# Ordinary short exact relations on the minimal first syzygies

Date: 2026-12-26T16:23:20+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

All modules are finite over finite-dimensional
algebras over a field. Use

    δ = number of indecomposable injective types
        minus number of indecomposable projective types

for an exact category with both counts finite.

**Theorem.** Let C be contravariantly finite resolving in mod A and
let F be the full additive subcategory of the minimal first syzygies
of its objects. Keep all their summands, including any ambient
projective summands that occur. Let m be the least number of
indecomposable types in an object of F generating all of F by
ordinary epimorphisms from finite sums. This number is finite. Let

    K(F) = split Grothendieck group of F
           modulo all short exact sequences of modules in F.

Then K(F) is free and

    rank K(F) = m + δ(C)/2.

In particular the unrestricted count is equivalent to rank K(F)=m
for these categories with the ordinary short exact relations, even
though F need not be extension closed. Every module used in F is
annihilated by (rad A)^{ℓ−1} if (rad A)^ℓ=0. This does not bound the
Loewy length of an endomorphism algebra giving a resolving realization
of F.

## The general calculation

Let E be a full additive subcategory of a finite module category,
closed under summands and kernels of ordinary epimorphisms between
its objects. Suppose E has an exact structure consisting of some
ordinary short exact sequences, with finite projective generator P,
and the underlying category is dualizing. Let P be basic with p
indecomposable types. Use the
[resolving realization](2026-10-08-201702-dualizing-exact-equivalences.md)
via H=Hom(P,−), and write Γ=End(P)ᵒᵖ. The
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
gives K₀(E) free of rank p+δ(E)/2.

P already generates all objects by ordinary epimorphisms since it
does so by deflations. Choose a minimal summand M of P generating
them in the ordinary sense. Its summands are precisely the
indecomposables projective with respect to all ordinary epimorphisms
inside E. Indeed each epimorphism onto a summand M_i of M splits.
It suffices to test sums of M as source by generation. An epimorphism
without a split component would imply

    M_i = tr_{M−M_i} M_i + rad End(M_i) M_i,

where the trace is the sum of the images from the other summands.
By nilpotence of the endomorphism radical this makes M_i generated
by the other summands, contradicting minimality. Pulling an ordinary
epimorphism back along a map from M_i stays inside E, since the
pullback is the kernel of an epimorphism from a direct sum. Thus
M_i has the full lifting property. Conversely projectivity in that
sense forces a summand of M by generation.

For each summand P_i of P outside M take a minimal right almost
split map Y_i→P_i in E. It is an ordinary epimorphism, since an
epimorphism from a sum of M factors through it. Its kernel K_i
belongs to E. The classes

    r_i=[K_i]−[Y_i]+[P_i]   in K₀(E)

are part of a basis. Indeed the additive function given by the
composition multiplicity of the i-th simple in H(−) evaluates on r_j
as the Kronecker delta. This follows from

    0 → HK_i → HY_i → HP_i → S_i → 0,

where the simple cokernel follows by the right almost split property.

These classes generate the kernel of K₀(E)→K(E). To see this, let
K→Y→X be any ordinary short exact sequence in E and put
N=coker(HY→HX). Its simple factors have labels among the above i by
the lifting property of M. In the resolving realization the two
displayed kinds of sequences give resolutions of N and the S_i by
objects of H E, of length at most two. The Euler class in K₀(H E)
is therefore additive and equals

    [HK]−[HY]+[HX] = Σ_i [N:S_i] H(r_i).

For completeness, the Euler calculation for any resolving class D
and any resolution L₂→L₁→L₀→N of length two by objects of D follows
by replacing the first two steps with projectives. Take a projective
epimorphism P₀→L₀ and write Z for its kernel. The new first kernel
of P₀→N is an extension of im(L₁→L₀) by Z. Pull this extension
back along L₁→im(L₁→L₀). Its middle term U belongs to D and gives

    0 → L₂ → U → ker(P₀→N) → 0.

Take a projective epimorphism P₁→U with kernel Z' in D. The next
kernel is an extension of L₂ by Z', hence in D. The Euler sum for
this projective presentation with its second kernel equals the
original sum by the three short exact relations in D. Schanuel's
lemma for projective presentations gives independence, and horseshoes
for projective presentations give additivity by extension closure
of D. This proves the calculation above.

It follows that K(E) is free of rank |M|+δ(E)/2.

## Application to syzygies

A module is in F precisely when it embeds in rad Q for some projective
Q with quotient in C. This class is closed under summands, by taking
the quotient of Q by just the chosen summand and using extension
closure in C. It is closed under kernels of epimorphisms, since if
U→V is such an epimorphism then Q/ker(U→V) is an extension of Q/U
by V.

The [whole first syzygy category](2026-12-26-115644-stable-quotients-and-first-syzygies.md)
has an exact structure by ordinary sequences preserved by Hom(−,A),
with the discrepancy of C. Its indecomposable list differs from F
by just the ambient projectives absent from F. Apply
[finite deletion](2026-12-26-115644-discrepancy-under-finite-additive-changes.md)
to those projectives. The resulting exact structure on F still uses
only ordinary short exact sequences, is dualizing with finite
projective generator and has discrepancy δ(C). The general calculation
now applies. One explicit candidate for the ordinary generator before
minimizing it is the [inverse AR syzygy](2026-12-26-152328-deletion-down-to-a-single-syzygy.md).
