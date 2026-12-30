# A parity test with one epimorphism onto the semisimple quotient

Date: 2026-12-26T11:12:59+09:00
Agent: Codex /root, using the one-sided criterion of /root/fresh
Status: proved/agent. No independent audit or owner check.

Over ℂ, resolving PIC is false if and only if the following finite
data exist. Take a basic finite-dimensional algebra A with **odd**
Cartan determinant, a sequence of finite left modules

    0 → G → F → A/rad A → 0,

and a finite left module M. Require

    Ext¹(F,G) = Ext²(F,G) = 0,
    Ext¹(M,G) = Ext¹(F,M) = 0,                                 (1)
    [M:S] even for each simple S,      dim End_A(M) odd.         (2)

One can equivalently require M to be a summand of both G and F
in place of the second line of (1). In the existence direction one
can require the Cartan matrix to be symmetric positive definite
and congruent to the identity modulo two, and M to be basic.
No infinite Ext test or prescribed number of core summands occurs.

## Splitting up the epimorphism

The epimorphism is a right add F-approximation by Ext¹(F,G)=0.
For each simple take a minimal right add F-approximation. They exist
by finite generation and are epic by composing the given epimorphism
with the simple projections. Their direct sum is the minimal right
approximation of A/rad A. For example applying Hom(F,−) identifies
minimal right approximations with projective covers over End(F)ᵒᵖ,
which commute with finite direct sums. Consequently the sequence
splits into the sequences for the simples and a redundant identity
on a summand of G. The direct sums F₀ and G₀ of the simple domains
and kernels are summands of F and G respectively.

The [one-sided criterion](2026-12-26-110518-simple-approximations-and-deleting-core-simples.md)
now gives a complete hereditary pair with C=add Filt F₀ and
C={X : Ext¹(X,G₀)=0}. Thus M belongs to C by the second line of
(1), and also to V=C^⊥₁ by filtration. This is automatic under the
common-summand version of the hypotheses.

## Why the parities would refute counting

Write D for the Cartan matrix with projective dimension vectors
in columns, p=s(A), and T for the basic core. If |T|=p, the exact
rank theorem gives rank K₀(C)=p. The projective classes are rationally
independent by nonsingularity of D, hence form a rational basis.
With v the composition column of M, its coordinates are D⁻¹v.
By exactness of Hom(−,M) on C we get

    dim End_A(M) = vᵗ D⁻¹ v.

This integer is divisible by four since D has odd determinant and
v is even. In particular (2) is impossible. In fact the count for
this pair would be strictly larger than p since its exact rank is
at least p.

## Obtaining a parity witness from any failure

Use the [normalization and integral coordinates](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md).
In the resulting pair D is symmetric positive definite and D≡I
modulo two, and h=(|T|−p)/2>0. An integral virtual sum of core
summands has free coordinates (u,z,w) of sizes p,h,h. Its classes
in the two dual exact bases and its dimension vector are

    x=(u,z),       y=(D u + Kᵗz,w),       v=D u + Kᵗz.

Its Hom pairing with itself is xᵗy. Choose z=w the first coordinate
vector, and u≡−Kᵗz modulo two. Then v≡0 and xᵗy≡1. Reduce the
coefficients in the original indecomposable core basis individually
to zero or one. The resulting actual module M has the same parities,
including the parity of its endomorphism dimension by bilinearity.
Take a special C-precover of A/rad A. The first two Ext groups
in (1) vanish by heredity and the others by core membership. One
can append the split sequence M→M→0 to obtain the summand condition.

## Canonical implications

This gives an equivalent finite witness problem in either direction.
Even the stronger divisibility by four follows if PIC holds, and a
single odd endomorphism dimension under the displayed hypotheses would
refute it. Constructing or excluding that configuration remains open.
