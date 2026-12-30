# Faithful bricks as extensions across the two-sided socle

Date: 2026-10-25T20:10:27+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Let A be a connected, nonsemisimple, basic finite-dimensional algebra over
an algebraically closed field k of arbitrary characteristic. All modules
are finite-dimensional left modules. Write

    J = rad A,
    I = {a in A : Ja=0=aJ},
    C = A/I.

Thus I is the two-sided socle, not either one-sided socle. This note gives
an exact extension model for the faithful bricks of A. It includes the
obstruction to lifting a proposed I-action from C. For the finite-size
uniqueness problem the model supplies a necessary dimension equality; it
does not bound its varying C-module input.

## The socle detects faithfulness

The ideal I is nonzero and meets every nonzero two-sided ideal of A.
Indeed, every such ideal, regarded as an A-bimodule of finite length,
contains a simple bimodule. Since A/J is split semisimple, simple
bimodules are annihilated by J on both sides, and hence lie in I.

Also I is contained in J. To check the only possible obstruction, suppose
an element of e_i I e_i has nonzero image in e_i(A/J)e_i=k. That element
is a unit in the local algebra e_i A e_i. Its annihilation by J on both
sides forces J e_i=0=e_i J. The idempotent e_i then gives a semisimple
direct block of A, contrary to connectedness and nonsemisimplicity.
Off-diagonal blocks of I already lie in J. Consequently I^2=0, and I is
a semisimple module on either side.

For any A-module B, faithfulness is therefore equivalent to injectivity of
the restricted action map

    I -> End_k(B).

The reverse implication follows because a nonzero annihilator ideal would
meet I. If B is faithful, S=IB is nonzero and proper, is semisimple, and
Q=B/IB is a C-module. If B is also a brick, then

    Hom_C(Q,S)=0.                                         (1)

Otherwise a nonzero map Q -> S, composed with the canonical quotient and
inclusion, gives a nonzero noninvertible endomorphism of B.

## Extension classes and their socle actions

Fix a nonzero C-module Q and a nonzero semisimple module S satisfying
(1), and put E=Ext^1_A(Q,S). For an extension class xi with middle term
B_xi, define

    alpha_xi : I tensor_C Q -> S,
    alpha_xi(i tensor q) = i times a lift of q to B_xi.    (2)

This is well defined because I kills Q and S. It is C-linear, depends
only on the extension class, and is linear in xi. The image of alpha_xi
is precisely IB_xi, viewed inside the specified copy of S.

Let Omega be the locus in E where alpha_xi is surjective and the map

    I -> Hom_k(Q,S),
    i |-> (q |-> alpha_xi(i tensor q))                    (3)

is injective. Both requirements are open rank conditions. Thus Omega is
an invariant open subset, possibly empty, and it consists exactly of the
faithful extensions for which the specified S is IB_xi.

Every map between two middle terms in Omega preserves their specified
submodules, because these are IB_xi and IB_eta. The usual lifting
criterion for maps of extensions, together with (1), gives

    Hom_A(B_xi,B_eta)
      = ker[(End_C(S) direct-sum End_C(Q)) -> E],
          (u,v) |-> u_*xi - v^*eta.                     (4)

There is no additional Hom_C(Q,S) term. In particular, B_xi is a brick
exactly when the kernel at xi=eta is the scalar line. Isomorphism classes
of middle terms in Omega are precisely the orbits of
Aut_C(S) x Aut_C(Q). Ranging over Q and S with (1), and retaining the
brick points of Omega, gives every faithful brick of A.

## The obstruction to lifting a socle action

Let P -> Q be a minimal A-projective cover, and let K be its kernel.
Since I kills Q and I is contained in J,

    IP subset K subset JP,
    IK=0.

Thus K is a C-module. Reducing the projective cover modulo I gives a
minimal C-projective cover P/IP -> Q, and its kernel is K/IP=Omega_C Q.
There is a short exact sequence of C-modules

    0 -> IP -> K -> Omega_C Q -> 0.                      (5)

There is also a natural identification

    IP = I tensor_A P = I tensor_C Q.

For the second equality, apply I tensor_A - to K -> P -> Q -> 0.
The map from I tensor_A K to I tensor_A P is zero: K is contained in
JP, while IJ=0. The first equality uses projectivity of P. Since the
right action of J kills I, one can also write

    I tensor_C Q = I tensor_(A/J) top Q.                 (6)

All maps from P to the semisimple module S vanish on K, so the projective
presentation identifies Ext^1_A(Q,S) with Hom_C(K,S). Similarly,
Ext^1_C(Q,S)=Hom_C(Omega_C Q,S). Applying Hom_C(-,S) to (5) and dimension
shifting gives the exact sequence

    0 -> Ext^1_C(Q,S) -> Ext^1_A(Q,S)
      --rho--> Hom_C(I tensor_C Q,S)
      --partial--> Ext^2_C(Q,S).                        (7)

Using pushouts of the projective presentation to represent extensions,
restriction from K to IP is exactly the map xi |-> alpha_xi in (2).
Thus rho is the socle-action map.

In particular, a proposed action alpha lifts to an A-extension if and
only if partial(alpha)=0. When it lifts, its lifts form an affine
translate of Ext^1_C(Q,S). The obstruction partial cannot be omitted:
replacing A by the split square-zero extension C semidirect I would
change the lifting problem. No transfer of U or of brick-finiteness to
that split algebra is asserted here.

## Open brick orbits force an exact equality

Suppose Omega contains a brick. Set

    delta = dim Ext^1_A(Q,S) - dim End_C(Q)
            - dim End_C(S) + 1.

The [canonical extension-fibre theorem](../../brick-conjectures/notes/2026-09-28-215823-canonical-extension-fibres-and-semibrick-uniqueness.md)
applies, because Omega is open and all maps preserve S=IB. It gives:

- delta is nonnegative;
- if delta>0, every brick in Omega lies in an infinite semibrick of
  this fixed dimension vector;
- if delta=0, Omega has at most one brick isomorphism class;
- if a brick in Omega has an open orbit, then delta=0.

In particular, U(A) forces delta=0. Combining this with (7) gives

    dim End_C(Q) + dim End_C(S) - 1
      = dim Ext^1_C(Q,S) + dim ker partial.             (8)

For a more explicit form, write S as the direct sum of S_i^(m_i), where
S_i are the ordinary simples, and define

    h(Q) = dim End_C(Q),
    e_i(Q) = dim Ext^1_A(Q,S_i),
    t_j(Q) = multiplicity of S_j in top Q,
    d_ij = dim e_i I e_j,
    p_i(Q) = sum_j d_ij t_j(Q),
    r_i(Q) = rank partial_(Q,S_i).

Then every open faithful brick satisfies

    h(Q) + sum_i m_i^2 - sum_i m_i e_i(Q) = 1,          (9)

where

    e_i(Q) = dim Ext^1_C(Q,S_i) + p_i(Q) - r_i(Q).      (10)

In addition, (1), surjectivity in (2), and injectivity in (3) imply,
respectively,

    m_i t_i(Q)=0,
    m_i <= p_i(Q),
    d_ij <= m_i t_j(Q).                                 (11)

For the last inequality, the action of e_i I e_j factors through the
S_j-isotypic top of Q and takes values in S_i^(m_i). Faithfulness makes
the resulting linear map from e_i I e_j injective.

As one immediate algebra restriction, the left and right vertex supports
of I are disjoint whenever A admits a faithful brick. A vertex belonging
to both would have m_i>0 and t_i(Q)>0, contradicting (11). Equivalently,
I tensor_(A/J) I=0. This is stronger than multiplication I^2=0; it is a
restriction on the support of the socle bimodule.

## What remains in the uniqueness problem

For a minimal brick-infinite counterexample to U(A) => brick-finite,
C=A/I is brick-finite and all but finitely many A-bricks are faithful.
The construction above therefore covers a cofinite set of its bricks.
It makes the next task precise: bound the C-modules Q that can satisfy
(8)--(11) and admit a brick extension in Omega, or show that an unbounded
family forces a positive-dimensional brick fibre somewhere.

Brick-finiteness of C does not make Q a brick, make C representation-finite,
or place Q in the additive closure of a fixed finite module. The existing
[quotient torsion separators](2026-10-25-193052-unfaithful-factor-maps-and-quotient-torsion-separators.md)
place Q in a fixed Fac class after passing to one of finitely many brick
profiles. They supply no bound on Q. Nor has a suitable general lower
bound on h(Q), or vanishing of the obstruction partial, been established.
Equation (9) controls the fibre with Q fixed; it is not a bound as Q
varies. The finite-size uniqueness goal remains open.

## Canonical implications

Record the extension model and its lifting obstruction as Claim 155, an
independently reusable description of faithful bricks. Update the active
minimal-counterexample route with the explicit varying-module problem.
This note does not strengthen the evidence status of the full conjecture.
There was no QPA computation and no data/ artifact was produced.
