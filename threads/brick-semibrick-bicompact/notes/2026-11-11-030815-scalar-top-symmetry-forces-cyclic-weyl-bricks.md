# Scalar top symmetry forces cyclic Weyl bricks

Date: 2026-11-11T03:08:15+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let k be algebraically closed of characteristic zero and let A be the
15-dimensional Weyl window algebra, with right modules and path
composition in traversal order. Use the group B and the bases H_1,H_2
from the [invariant projective calculation](2026-11-11-025421-invariant-projective-quotients-of-the-weyl-window.md).
Thus B fixes the vertices and acts by

    t -> t,  x -> s x+a t,  y -> s^(-1)y+c x+b t.

Write P_i=e_i A. A compatible group action on a module is semilinear
with respect to this action on A, as in Claim 176.

## Theorem

Let V be a finite-dimensional vector space with trivial B action, and
let K be a B-invariant A-submodule of P_0 tensor_k V, with K_0=0.
If (P_0 tensor V)/K is a brick, then dim V=1. The same statement holds
for P_1 and P_2, with zero kernel at the generating vertex.

Equivalently, a B-equivariant brick with top S_i^r, on which B acts by
scalars, must have r=1. This also holds for a compatible action of the
common central extension Gamma in Claim 176 when Gamma acts by one
character on the top: character twists do not change invariant kernels.

For a canonical label generated at vertex 0, the following sufficient
condition is equivalent to scalar projective top action: its top is
concentrated in one degree for the Weyl grading

    deg t_i=0,  deg x_i=1,  deg y_i=-1.                 (1)

In particular such a label is cyclic. Consequently a hypothetical
bicompact class in the crossed Weyl interval has, on each boundary,
a label whose top at vertex 0 occupies at least two degrees in (1).
This holds without a bound on the number of top generators.

## 1. The common coefficient subspace

Put r=dim V. The kernel K consists of subspaces

    K_1 subset H_1 tensor V,
    K_2 subset H_2 tensor V,       K_1 H_1 subset K_2.

Let

    U = {v in V : t^2 tensor v belongs to K_2}.

The torus weights on H_1 are distinct, so K_1 is the direct sum of
coefficient subspaces at t,x,y. Multiplication by H_1, followed when
necessary by the translation operators partial_x,partial_y, shows that
every such coefficient lies in U. Hence

    K_1 subset H_1 tensor U.                            (2)

For K_2, all nonzero-weight spaces have their coefficients in U:
partial_x(tx)=t^2, partial_y(ty)=t^2,
partial_x^2(x^2)=2t^2 and partial_y^2(y^2)=2t^2.
The only repeated weight is zero. Write a vector in its part as

    t^2 tensor v + xy tensor w.

Applying partial_x partial_y gives t^2 tensor w, so w is in U.
The coefficient v need not lie in U; retaining that possibility is
essential. These are all possible terms in K_2 by torus decomposition.

## 2. A proper nonzero U gives a nilpotent endomorphism

Suppose 0<U<V. Choose a nonzero linear map beta:V->V that vanishes on U
and has image in U. Then beta^2=0. The A-linear map 1 tensor beta on
P_0 tensor V preserves K. It kills K_1 by (2), kills every nonzero-
weight component of K_2, and sends the displayed zero-weight vector to

    t^2 tensor beta(v),

which belongs to K_2 by the definition of U. It therefore induces a
square-zero endomorphism of (P_0 tensor V)/K. This endomorphism is
nonzero on the top V, since K_0=0. The quotient cannot be a brick.

If U=0, the same coefficient observations force K_2=0 and K_1=0.
The quotient is P_0^r, which is a brick only for r=1.

## 3. When U=V, two flags split the quotient

It remains to consider U=V. Now t^2 tensor V is contained in K_2,
so its zero-weight part splits into this subspace and an xy coefficient
subspace. Write

    K_1 = t tensor T + x tensor X + y tensor Y,

    K_2 = t^2 tensor V + tx tensor A_1 + ty tensor A_2
          + x^2 tensor A_3 + xy tensor A_4 + y^2 tensor A_5.

All sums here are direct as vector spaces. Invariance and multiplication
give exactly the needed inclusions

    Y subset X subset T,
    A_5 subset A_4 subset A_2 intersect A_3,
    A_2 + A_3 subset A_1,
    T subset A_2,   X subset A_4,   Y subset A_5.         (3)

For example, the shear y->y+c x gives A_2 subset A_1,
A_4 subset A_3 and A_5 subset A_4; the translations give the other
degree-two inclusions. Multiplying t,x,y by H_1 gives the final three.
The t^2 term in yx=xy-t^2 introduces no further restriction because
U=V.

Every coefficient subspace in (3) belongs to one of the two flags

    Y subset X subset T subset A_2 subset A_1 subset V,
    A_5 subset A_4 subset A_3 subset A_1 subset V.

Two flags in a finite-dimensional vector space have a common adapted
basis. One elementary construction chooses complements successively
in the intersections of their steps, modulo the sum of the preceding
row and column intersections. A basis of these complements splits
every step of both flags.

Choose such a basis v_1,...,v_r of V. Then K is the direct sum of its
intersections with the A-submodules P_0 tensor k v_j. Its quotient
is a direct sum of r nonzero cyclic modules, each retaining the top
line k v_j. It can be a brick only for r=1. This completes the proof
for P_0.

For P_1, its radical is H_1. An invariant kernel in H_1 tensor V is
described by three nested coefficient subspaces, from the flag (1) in
the earlier projective calculation. A basis adapted to that one flag
splits the quotient into r cyclic summands. The assertion for P_2 is
immediate.

## 4. Canonical labels and top weights

For a canonical label D with top S_i^r, the compatible Gamma action
preserves its generating vertex component, which identifies with its
top because there are no paths from i back to i. If that action is a
single character chi, the natural projective cover

    P_i tensor D_i -> D

is equivariant when the source has the natural B action twisted by chi.
Its kernel is therefore invariant under the diagonal B action used in
the theorem. Scalar twists do not change invariant subspaces. Hence r=1.

There is also a well-defined projective action of B on the top: the
kernel of Gamma->B acts by scalars on a label, so it disappears in
PGL(D_i). If the torus in (1) acts with a single top weight, this
projective action is trivial on the torus. The three additive root
subgroups of B have nonzero torus weights 1,-1,2. For any of them,
triviality on the torus forces its projective image at a parameter z
to equal its image at s^w z for every s in k^*. It is consequently
constant on nonzero parameters and, by regularity at zero, trivial
everywhere. The torus and these subgroups generate B. Its whole
projective top action is thus trivial, and Gamma acts by scalars.

Conversely scalar Gamma action plainly has a single torus weight.
The projective action is independent of scalar choices of lifts. A
grading supplied by Claim 172 implements the same projective torus
action, so the condition can be checked in any compatible grading
of the label, up to its harmless overall degree shift.

## 5. The remaining Weyl case

In the crossed interval, normalize by duality so S_1 belongs to F.
All lower labels have top S_0^r. Every nonsimple upper label does too;
the other possible upper labels are S_1 and S_2. The preceding
projective calculation excludes an entire simple-top boundary. Hence
on each boundary at least one label has r>=2, and the present theorem
forces at least two torus weights on that top.

The reduction is uniform in r. It does not address a non-scalar
representation of B on the top: then P_0 tensor V has a different
action, and the coefficient-space arguments above do not apply.
In particular, two-flag splitting has not been proved for arbitrary
multiple-generator labels.

## Canonical implications

Strengthen the necessary condition in Claim 174 from multiple top
generators to multiple top degrees for (1), and retain the explicit
uniform scalar-top theorem here as evidence. This is a restriction
on a potential counterexample, not a proof that the crossed interval
has no bicompact member. Asai and the full campaign goal remain open.
