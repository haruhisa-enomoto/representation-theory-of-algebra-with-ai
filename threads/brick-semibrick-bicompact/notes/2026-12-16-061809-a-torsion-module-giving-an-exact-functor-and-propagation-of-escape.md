# A torsion module giving an exact functor and propagation of escape

Date: 2026-12-16T06:18:09+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B→F over algebraically closed k, from a minimum-rank model. Set
𝒯=lim→ t, 𝓕=t^⊥ and H=Ind h for h=f[1]*t. Write D for k-duality,
including on infinite vector spaces. A stage means a finite-dimensional
subalgebra of F over B with both relative sign conditions. Escape
refers to the simples of the [original interval algebras](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md).

## Statement

Escape is equivalent to existence of a nonzero object L of H with

    Hom_H(L,−) nonzero and exact on h.                             (1)

It is also equivalent to existence of an ordinary nonzero L∈𝒯 with

    pd_B L ≤ 1,       Ext¹_B(L,T)=0 for every T∈t.                   (2)

One can take L in (2) countably dimensional, a sequential colimit
along projectively trivial maps between sums of lower tilting
generators. For any such L satisfying (2), at **every** stage A,

    L_A=A⊗_B L

is nonzero and satisfies (2) over A with the induced cut. Thus
escape at B implies escape at every stage. If escape occurs at
any stage one can use that stage as base and have escape throughout
the remaining tower.

In (2), given any finite T∈t and any U∈f, some ordinary epimorphism
L→T has kernel K with Hom_B(K,U)=0. Still no L in (2) admits an
action over any proper stage. The kernels of L→L_A exhaust L. At
an elementary extension from S, with positive and negative labels
T,U over S as in [Claim 92](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md),
the kernel of L_S→L_{S'} contains an infinite direct sum of copies
of T. If the elementary extension has no further radical quotient
the full kernel is

    T ⊗ₖ Tor₁^S(D U,L_S).                                          (3)

## The colimit

By [Serre simplicity](2026-12-16-060701-every-injective-gives-the-same-ideal-in-the-finite-tilted-heart.md),
(1) implies faithfulness. Take any nonzero X
in h and a nonzero map L→X. Restrict along an arrow Y→L from h
to get a nonzero composite. It lifts along every epimorphism onto
X in h by (1). Thus 𝒫(−,X)≠0 for the ideal of projectively trivial
maps, and [Claim 103](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md)
gives escape. Conversely (2) implies (1) by computing Ext¹ in
the heart on objects in t and f[1]. The functor is nonzero
since L has an ordinary simple quotient by nilpotence of the
radical of B, and this quotient lies in t.

Under escape choose a nonzero p₀:M₀→X in 𝒫 with X a finite
nonzero torsion module and M₀ a finite sum of lower tilting
generators as in Claim 103. By [idempotence and the choice of intermediate objects](2026-12-16-005006-an-adjoint-pair-and-idempotence-of-the-lifting-ideal.md#composing-lifting-maps)
we can write p_i=p_{i+1} a_i with both factors in 𝒫 and with
a_i:M_i→M_{i+1} going to a finite sum for a still later lower
generator. Take L=lim→ M_i. It belongs to 𝒯 and is nonzero by
the maps to X. It has projective dimension at most one since
each M_i does, Tor commutes with filtered colimits and flat modules
over B are projective. The maps Ext¹_B(M_{i+1},T)→Ext¹_B(M_i,T)
are zero for T∈t by projective triviality. Thus Ext¹_B(L,T)=0,
for example by dualizing Tor₁^B(D T,L) and using that T is finite.

## Exactness at every stage

For any L as in (2),

    Tor₁^B(V,L) = 0 for V∈D t,        V⊗_B L = 0 for V∈D f,

by duality and the torsion pair. Thus Tor₁^B(A,L)=0 by D A∈t
using the right action on A, and L→L_A is epic by D(A/B)∈f.
Induction of a projective resolution is a resolution and

    Ext¹_A(L_A,T) = Ext¹_B(L,rT) = 0          (T∈t_A),

where r denotes restriction. Also L_A belongs to 𝒯_A by ordinary
generation from finite torsion modules and the induced signs.
Explicitly the induced module of a finite T∈t is a quotient of
T on restriction, hence is in t_A. For nonzero T∈t_A the ordinary
Hom_A(L_A,T) is nonzero by adjunction and faithfulness in (1).
Now use the [minimum-rank hypotheses at the stage](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
to conclude escape there.

For completeness, the sequential construction also gives a module

    Y = Tor₁^B(D B,L) = lim→ τ M_i ∈𝓕

with Y[1] fp-injective in H and, for Z∈h,

    D Hom_H(Z,Y[1]) ≅ Hom_H(L,Z).                                 (4)

Indeed Nakayama duality for M_i has Nakayama object (τ M_i)[1],
since Hom_B(M_i,B)=0. For fixed T∈t the maps on Hom_B(T,τ M_i)
vanish by projective triviality and this duality, proving Y∈𝓕.
For Z∈h the same duality gives Hom in the derived category from
Z to (τ M_i)[2] equal to zero, using Hom(M_i,Z[−1])=0.
Pass to the colimit, using finite projective terms in a resolution
of Z to compute these groups. For (4) dualize the colimit in
degree one and use that L is also the colimit in H. In the same
way Tor₁^A(D A,L_A) identifies with Hom_B(A,Y) by applying the
Nakayama calculation at A and inducing the resolution of L.

## Ordinary quotients

Hom_H(L,−) takes infinite dimension on every nonzero object by
the same Serre argument. Given T,U as in the statement, let Z be
the sum of U[1] and the ordinary simple quotients of T, which
belong to t. There is a single map a:L→T inducing an injection
on Hom_h(T,Z) by precomposition. This is the maximum rank argument
in the [simultaneous factorization](2026-12-16-060701-every-injective-gives-the-same-ideal-in-the-finite-tilted-heart.md#one-simultaneous-factorization),
using exactness and infinite rank for each nonzero arrow T→Z.
The simple quotients ensure that a is an ordinary epimorphism.
Since Hom_B(L,U)=0 and Ext¹_B(T,U)→Ext¹_B(L,U) is injective,
Hom_B(ker a,U)=0 as claimed.

In particular if L admitted a proper stage A one could use
U=D(A/B) on the right to get an A-stable kernel, by
(A/B)⊗_B ker a=0 and the unit of induction. The failure of
admissibility also follows directly from the next kernel calculation.

## The growing kernels

For stages S⊊A one has

    0 → Tor₁^S(A/S,L_S) → L_S → L_A → 0.                           (5)

Use the two vanishing statements over S, with the same sign
tests since the stages are nested. For each nonzero right module
V∈D f_S, the dual of Tor₁^S(V,L_S) is Hom_{H_S}(L_S,(D V)[1])
and therefore infinite dimensional. This applies to V=A/S. An
action over A would split the unit, contrary to (5) with S=B.
The kernels out of L exhaust L by F⊗_B L=0 since F kills t.

For an elementary step S↪W↠S' we have W/S≅T⊗ₖD U. In case
W=S' formula (5) is (3). In general use the surjection

    T⊗ₖD U → S'/S.

Each nonzero v∈T gives an injection D U→S'/S by evaluation at
v, by the no-complete-slice property of Claim 92. Since L_S has
projective dimension at most one, Tor₁^S(−,L_S) preserves these
injections. Consequently in the map

    T⊗ₖ Tor₁^S(D U,L_S) → ker(L_S→L_{S'})

each v≠0 gives an infinite-rank operator on the coefficient space.
Modulo any finite-dimensional submodule of the target, these
operators still have infinite rank. The maximum rank argument gives
a coefficient at which the resulting map on T is injective even
in that quotient. Iterating with the finite direct sum already
chosen gives the assertion. This need not identify the entire
kernel with the displayed tensor in the presence of a radical
quotient.

## Canonical implications

Claim 103 gains the exact functor criterion and propagation in
the direction of larger stages, with the kernel test above. No
converse to this propagation is used.
