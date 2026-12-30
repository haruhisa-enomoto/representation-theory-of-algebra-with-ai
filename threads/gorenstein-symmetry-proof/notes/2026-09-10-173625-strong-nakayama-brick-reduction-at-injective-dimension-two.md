# Full regular-orthogonality reduces to bricks at injective dimension two

Date: 2026-09-10T17:36:25+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent; full proof independently audited by /root and /root/fresh_arc_route
Scope: Artin algebras and finitely generated LEFT modules
Provenance: the evaluation-kernel and square-zero descent were developed by
/root/fresh_gsc_route; /root checked the full brick reduction and pointed out
the Artin-algebra scope and filtration consequence. The earlier derived
square-zero calculation was independently audited by /root/fresh_arc_route.

Let A be an Artin algebra with id(_A A)≤2. Write

    X*=Hom_A(X,A),        X**=Hom_right-A(X*,A).

Thus X* is a right module, X** is a left module, and evaluation is the
left A-linear map e_X:X→X**, e_X(x)(f)=f(x). All modules below are
finitely generated. Put

    P={X : Ext_A^i(X,A)=0 for every i>0},
    O={X : Ext_A^i(X,A)=0 for every i≥0}.

The condition defining O includes Hom. A brick here means a nonzero
module whose endomorphism ring is a division ring. Length means ordinary
composition length.

## 1. The theorem

Every nonzero M∈O contains a nonzero submodule B∈O that is a brick.
Consequently every M∈O has a finite filtration

    0=M₀⊂M₁⊂⋯⊂M_l=M

in which every M_j lies in O and every factor M_j/M_(j−1) is a brick
in O. Conversely, any module admitting such a filtration belongs to O.

In particular a minimum-length nonzero full regular-orthogonal module
has division endomorphism ring. Over an algebraically closed field its
endomorphism ring is k. The theorem asserts neither that the bricks are
ordinary simple modules nor that distinct factors are Hom-orthogonal.

The proof uses a more general closure property: the largest submodule
of X having zero regular Hom belongs to O whenever X belongs to P.

## 2. Evaluation kernels preserve positive regular-orthogonality

Every finite regular dual is torsionless. Indeed, a finite free
epimorphism onto its source dualizes to a monomorphism into a finite
free module on the opposite side. Both the source and its regular
dual are finite over an Artin algebra, so this applies in both
directions. In particular X** and every submodule of X** embed into
finite projective left A-modules.

For a torsionless left module L, choose 0→L→P₀→Z→0 with P₀
finite projective. The self-injective-dimension bound gives

    Ext_A²(L,A) ≅ Ext_A³(Z,A)=0.                          (1)

Suppose X∈P and set X'=ker e_X and L=im e_X. Then L is
torsionless. The long exact sequence of 0→X'→X→L→0 contains

    Ext_A¹(X,A) → Ext_A¹(X',A) → Ext_A²(L,A),
    Ext_A²(X,A) → Ext_A²(X',A) → Ext_A³(L,A).

All outer terms vanish, by X∈P and (1). Thus Ext_A¹(X',A) and
Ext_A²(X',A) vanish, and every higher regular Ext vanishes by
id(_A A)≤2. We have proved

    X∈P  implies  ker e_X∈P.                             (2)

Iterate X₀=X and X_(j+1)=ker e_(X_j). If Hom_A(X_j,A)≠0,
then e_(X_j)≠0, so length X_(j+1)<length X_j. If Hom_A(X_j,A)=0,
then e_(X_j)=0 and the sequence is stationary. Finite length therefore
gives a terminal submodule t_A(X) with Hom_A(t_A(X),A)=0.

This terminal module is the largest submodule of X with zero regular
Hom. For if Z⊂X and Hom_A(Z,A)=0, every map X→A kills Z,
so Z⊂X₁. Inductively Z⊂X_j for every j. Conversely t_A(X)
itself has zero regular Hom. The construction thus does not depend
on an auxiliary choice.

Combining termination with (2) proves

    X∈P  implies  t_A(X)∈O.                              (3)

The zero module is permitted in (3). No bound on id(A_A) is used.

## 3. A square-zero endomorphism gives a proper orthogonal submodule

Let M∈O and let 0≠f∈End_A(M) satisfy f²=0. Set

    I=im f,       K=ker f,       C=M/I.

Because I is a quotient of M, precomposition with M→I gives

    Hom_A(I,A)=0.                                         (4)

Because I is also a submodule of M, the sequence 0→I→M→C→0
gives

    Ext_A²(I,A) ≅ Ext_A³(C,A)=0.                          (5)

The sequence 0→K→M→I→0 now gives

    Ext_A¹(K,A) ≅ Ext_A²(I,A)=0,
    Ext_A²(K,A) ≅ Ext_A³(I,A)=0.                          (6)

Higher Ext groups vanish as before, so K∈P. Since f²=0, we have
I⊂K. Equations (3)–(4), applied inside K, give

    0≠I ⊂ t_A(K) ⊂ K ⊊ M,       t_A(K)∈O.               (7)

The first nonzero assertion uses f≠0. The last inclusion is strict
because ker f≠M. Thus every nonzero square-zero endomorphism of an
object of O produces a strictly smaller nonzero O-submodule.

This argument does not require M to be indecomposable, and it does
not assume that all submodules of M belong to O.

## 4. Minimal submodules and the finite filtration

Fix nonzero M∈O and choose a nonzero submodule B⊂M of minimum
length among those belonging to O. Such a submodule exists since
M itself is eligible and lengths are positive integers.

The module B is indecomposable: any nonzero proper direct summand
would be a shorter submodule in O. Therefore E=End_A(B) is local
by the Fitting lemma. It is an Artin ring, since B is finite over
an Artin algebra; in particular its Jacobson radical is nilpotent.

If rad E≠0, choose 0≠a∈rad E. If a^m is its last nonzero power,
then f=a^m satisfies f≠0 and f²=0. Applying (7) to B contradicts
the choice of B. Hence rad E=0. A local ring with zero Jacobson
radical is a division ring, proving the submodule assertion.

The class O is closed under extensions and under cokernels of
monomorphisms between its objects, directly from the full regular
Ext long exact sequence. In particular M/B belongs to O. Induct
on length M, filter M/B by bricks in O, and take the inverse images
of the filtration terms in M. Extension closure ensures that all
the resulting intermediate submodules lie in O. The same extension
closure proves the converse assertion in section 1.

If A is finite-dimensional over an algebraically closed field k,
the resulting finite-dimensional division k-algebra End_A(B) is k.
For an arbitrary field or an Artin algebra the correct conclusion
is a division ring, with no splitness assumption.

## 5. The derived square-zero calculation and the pullback check

Here is an independent way to see the closing step in (7), relating
it to the earlier square-zero calculation. This section is not
needed for the elementary proof above.

Retain I,K,C from section 3, put H=K/I, and let
E=Ext_A¹(I,A), a RIGHT A-module. Derived duals have H^i=Ext^i.
Equations (4)–(5) and the two defining short exact sequences give

    RHom_A(I,A) ≅ E[−1],
    RHom_A(K,A) ≅ E,
    RHom_A(C,A) ≅ E[−2].                                 (8)

Dualizing 0→I→K→H→0 gives the triangle

    RHom_A(H,A) → E → E[−1] → RHom_A(H,A)[1].

The middle map vanishes because it is a negative-degree map between
ordinary right modules. Thus, with no unique splitting asserted,

    RHom_A(H,A) ≅ E⊕E[−2].                               (9)

In particular Ext_A¹(H,A)=0, and the connecting map

    δ:Ext_A¹(I,A) → Ext_A²(H,A)

is an isomorphism. If E=0 then I itself already belongs to O.
If E≠0, iterate evaluation kernels on H. The same long exact
sequences as in section 2 show that each cut preserves Ext¹=0 and
that restriction induces an isomorphism on Ext². Since Ext² stays
nonzero, the terminal module N=t_A(H) is nonzero. Thus

    Hom_A(N,A)=Ext_A¹(N,A)=0,
    Ext_A²(H,A) → Ext_A²(N,A) is an isomorphism.           (10)

Let J⊂K be the inverse image of N under K→H. Pullback gives
0→I→J→N→0. Naturality of the connecting maps and (10) identify
its boundary Ext_A¹(I,A)→Ext_A²(N,A) with an isomorphism.
Using Hom_A(I,A)=0, (5), and (10), the long exact sequence now
gives Hom_A(J,A)=Ext_A¹(J,A)=Ext_A²(J,A)=0. Hence

    0≠J⊂K⊊M,       J∈O.                                (11)

The nonzero second Ext in (9) is therefore not a terminal descent
obstruction: pulling back its zero-Hom submodule cancels it against
Ext¹(I,A). The shorter proof in sections 2–3 performs this descent
directly inside K.

## 6. Exact scope

This proves a brick test for full regular-orthogonality at LEFT
self-injective dimension at most two. It does not prove that the
class O is zero, that its bricks are ordinary simple modules, or
that they have vanishing self-Ext. No semibrick property, closure
under arbitrary kernels or submodules, or uniqueness of filtration
factors is asserted.

The Artin-algebra proof uses finite length, finite regular duals,
nilpotence of the radical of a finite endomorphism ring, and the
specific implication (1). It uses neither field duality nor a
right self-injective-dimension bound. At larger left self-injective
dimension, torsionless quotients need not satisfy Ext²=0, so (2)
is not established by this argument.

The full six-section proof was independently audited by /root and
/root/fresh_arc_route, including the Artin-algebra scope, the terminal
evaluation kernel, arbitrary-length descent and filtration, and the
optional pullback. No algebra computation or data output is used.
Publication novelty has not been certified.

## Canonical implications

Claim 111 records the evaluation-kernel closure and full brick reduction.
At left self-injective dimension at most two, Strong Nakayama is
equivalent to the assertion that no brick has all regular Ext zero.
This replaces the preliminary length-bounded square-zero conclusion.
The remaining brick case is open, and no classical conjecture is resolved.
