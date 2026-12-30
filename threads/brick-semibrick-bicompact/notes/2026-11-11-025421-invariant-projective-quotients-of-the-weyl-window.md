# Invariant projective quotients of the Weyl window

Date: 2026-11-11T02:54:21+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Let k be algebraically closed of characteristic zero. Let A be the
15-dimensional algebra with vertices 0,1,2, arrows t_i,x_i,y_i from
i-1 to i, and relations

    t_1 x_2 = x_1 t_2,   t_1 y_2 = y_1 t_2,
    x_1 y_2 - y_1 x_2 = t_1 t_2.

Modules are right modules and paths are written in traversal order. Write
P_i=e_i A. This is the algebra of the Weyl-controller and crossed-interval
notes, used here with its connected solvable symmetries.

## Result

There is a connected solvable group B acting on A and fixing its vertices
such that P_0 has exactly 16 invariant submodules, including 0 and P_0.
Its 15 nonzero invariant quotients are pairwise nonisomorphic. P_1 has
five invariant submodules and P_2 has two.

More precisely, the simple-top modules having open orbits are exactly

    S_0, S_1, S_2, P_0, P_1, P_0/rad^2(P_0).            (3)

All six are bricks. Thus every canonical label with simple top belongs
to this explicit list.

Consequently every bicompact torsion pair over A is functorially finite
if all labels on either one of its canonical boundaries have simple tops.
The same conclusion holds if all labels on either boundary have simple
socles. These are sufficient conditions, not assertions that all
canonical labels satisfy them.

For a hypothetical bicompact member of the crossed Weyl interval, choose
the side S_1 in F as in Claim 174. Then each boundary must contain a
label with top S_0^r for some r>=2. In particular, searching only among
cyclic lower or cyclic upper labels cannot produce a counterexample.

## 1. The symmetry group

Identify each arrow space with H_1=span(t,x,y) and the length-two path
space with

    H_2=span(t^2,tx,ty,x^2,xy,y^2),   xy-yx=t^2.

The substitutions, applied simultaneously at both arrow levels,

    t -> t,
    x -> s x + a t,
    y -> s^(-1) y + c x + b t,

where s is nonzero and a,b,c are arbitrary, preserve all three
relations. They form B, the semidirect product of the translation group
in x,y with the upper triangular subgroup of SL_2. This is a smooth
connected solvable group. Its natural action on P_i is compatible with
the action on A.

The diagonal torus has weights 0,1,-1 on t,x,y. Translations and the
upper triangular shear give the infinitesimal operators

    partial_x: x->t, y->0, t->0,
    partial_y: y->t, x->0, t->0,
    E: y->x, x->0, t->0.

In characteristic zero an invariant subspace can be checked using the
torus and these nilpotent operators, since the associated additive
subgroups act by their finite exponentials.

## 2. The invariant subspaces in degrees one and two

The invariant subspaces of H_1 are exactly

    0,  kt,  span(t,x),  H_1.                           (1)

Indeed torus weights separate the three lines. The translations force
t when either x or y occurs, and E forces x when y occurs.

The invariant subspaces of H_2 are exactly

    0,
    span(t^2),
    span(t^2,tx),
    span(t^2,tx,ty),
    span(t^2,tx,x^2),
    span(t^2,tx,ty,x^2),
    span(t^2,tx,ty,x^2,xy),
    H_2.                                               (2)

To see completeness, the weights are 0,1,-1,2,0,-2. The only repeated
weight is span(t^2,xy). If an invariant subspace contains a vector
alpha t^2+beta xy with beta nonzero, applying partial_x and partial_y
forces ty and tx, applying partial_x to tx forces t^2, and applying E
to the original vector forces x^2. Thus it contains t^2 and xy
separately. Every invariant subspace is therefore spanned by a subset
of the six displayed monomials. The implications among them are

    tx => t^2,
    ty => tx,t^2,
    x^2 => tx,t^2,
    xy => x^2,ty,tx,t^2,
    y^2 => xy,x^2,ty,tx,t^2.

For the last line, E(y^2)=xy+yx=2xy-t^2 and partial_y(y^2)=2ty.
Characteristic zero permits the factors of two to be removed. The
eight subsets closed under these implications are precisely (2).
This is a symbolic classification, not a sampled computation.

## 3. The projective lattices

The representation P_0 has spaces k,H_1,H_2. A proper submodule has
zero component at vertex 0, so it is a pair (K_1,K_2) with

    K_1 subset H_1,   K_2 subset H_2,   K_1 H_1 subset K_2.

Invariance requires K_1 and K_2 to occur in (1) and (2).

| K_1 | Required subspace of K_2 | Number of possibilities |
|---|---|---:|
| 0 | 0 | 8 |
| kt | span(t^2,tx,ty) | 4 |
| span(t,x) | span(t^2,tx,ty,x^2,xy) | 2 |
| H_1 | H_2 | 1 |

There are 15 proper invariant submodules, including zero, and one more
submodule P_0. Distinct proper kernels give nonisomorphic quotients:
Hom_A(P_0,P_0/K)=(P_0/K)_0=k, so an isomorphism of two quotients would
identify their quotient maps up to a nonzero scalar and force the
kernels equal.

For P_1 the spaces are 0,k,H_1. Its proper invariant submodules are
the four possibilities (1) at vertex 2. Adding P_1 gives five. P_2
is simple. In particular, the invariant subquotients of each P_i have
only finitely many underlying A-isomorphism types.

## 4. Which simple-top modules have open orbits?

Every module with simple top S_i is a quotient of P_i and has
one-dimensional component at i. Its endomorphisms are scalar, so it
is a brick. For P_0, quotient kernels classify isomorphism classes
without identifications, as proved above. If a quotient has an open
orbit, its kernel must be an isolated point of the relevant submodule
variety: trivialize the universal quotient on an open chart, and pull
back that open orbit. Its inverse image is just the singleton kernel.

Write (1,a,c) for the dimension vector of a cyclic quotient of P_0.
The full kernel varieties, without imposing B-invariance, are as follows.

- If a=3, K_1=0 and K_2 is an arbitrary (6-c)-dimensional subspace of
  H_2. The Grassmannian is positive-dimensional for 1<=c<=5 and is a
  point for c=0 or c=6.
- If a=2, K_1=kl for l nonzero in H_1. The space l H_1 has dimension
  three. To check this without a domain theorem, reduce l v=0 modulo t.
  If l is not proportional to t, the polynomial ring k[x,y] forces
  v to be proportional to t; independence of t^2,tx,ty then gives v=0.
  Multiplication by t is visibly injective as well. Therefore the kernel
  variety is a Grassmannian bundle over P(H_1)=P^2, with fibres the
  (3-c)-subspaces of H_2/l H_1. It is nonempty exactly for 0<=c<=3,
  and has no isolated points.
- If a=1, write the first arrow scalars as (d,a_1,b_1), not all zero.
  For d nonzero, the relations force all second arrow images to vanish,
  so c=0. For d=0 the relations give t_2=0 and
  a_1 y_2=b_1 x_2 on the generator, so c<=1. Thus the c=0 variety is
  P^2; the c=1 variety is P^1, with first scalar triple (0:a_1:b_1).
  Neither has an isolated point.
- If a=0, generation at vertex 0 forces c=0 and the quotient is S_0.

The only isolated kernels therefore give S_0, P_0/rad^2(P_0), and P_0.
For P_1, the quotients with dimensions (0,1,c) are parametrized by
Gr_(3-c)(H_1), whose only isolated cases are c=0 and c=3. These give
S_1 and P_1. P_2=S_2 supplies the last case.

Conversely, all six modules have open orbits. The projectives do;
the simples have no self-extensions because the quiver has no loops;
and for V=P_0/rad^2(P_0), the kernel rad^2(P_0)=S_2^6 has no maps to V,
so Ext^1(V,V)=0. Vanishing self-Ext^1 gives an open orbit. This proves
(3). It classifies simple-top open-orbit modules, not all open-orbit
modules or all canonical labels.

## 5. Applying the common-action criterion

Let (T,F) be bicompact. Use the common central extension Gamma of B
acting on its labels, as constructed in Claim 176. If a label V has
simple top S_i, it is a quotient of P_i. Since A is acyclic,
dim V_i=1, and this line is stable under Gamma; write chi for its
character. Give P_i the natural B action pulled back to Gamma and
twisted by chi. The quotient P_i->V, determined by a nonzero vector
of V_i, is then Gamma-equivariant.

Scalar character twists do not change invariant subspaces, and Gamma
surjects onto B. Therefore invariant submodules of V correspond to an
interval in the finite invariant submodule lattice of P_i. Invariant
quotients and invariant submodules of every such label have finitely
many underlying isomorphism types. If all labels on either boundary
have simple tops, Claim 176 proves functorial finiteness.

For simple socles, use the vertex-reversing anti-automorphism that fixes
t, exchanges x and y, and exchanges levels 1 and 2. Composing vector
space duality with it identifies the opposite algebra with A and
transports B to another connected solvable symmetry group. The
injective version of the same finite-lattice argument proves the
simple-socle assertion. This does not require the same chosen B to
work for the top and socle tests simultaneously.

## 6. Consequence for the crossed interval

Claim 174 places any bicompact member of the Weyl interval on the side
S_1 in F after duality, with T subset Fac P_0. Hence every lower label
is generated at vertex 0. Every upper label is either S_1, S_2, or
is generated at vertex 0: a nonsimple upper label has all its proper
quotients in T, so its simple top quotients can only be S_0.

Such a bicompact member would not be functorially finite, by the
crossed-interval theorem. The simple-top result therefore forces a
label with top S_0^r, r>=2, on each boundary. This rules out all
candidates with one-generator labels on either entire boundary.

## Canonical implications

The exact invariant projective lattices and the six simple-top
open-orbit modules give a concrete application of
Claim 176 and a further necessary condition in Claim 174's Weyl test.
They do not classify invariant submodules of labels with multiple top
generators; the latter are quotients of P_0^r, whose invariant submodule
lattices need not be finite. No bicompact counterexample or proof of
Asai for the whole Weyl algebra has been established.
