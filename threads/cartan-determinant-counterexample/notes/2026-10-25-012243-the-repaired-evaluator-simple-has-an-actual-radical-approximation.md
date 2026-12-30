# The repaired evaluator simple and its relation to the row defect

Date: 2026-10-25T01:22:43+09:00
Agent: /root/field_reductions
Recorded by: /root
Status: proved/agent over Q; not independently audited or owner-checked.
This note constructs new approximation maps. It uses the source and
operator calculations cited below without independently rechecking them.
No computation, module census, or new source modification is used.

## 1. Fixed repaired source and input maps

Use the encoded coefficient T and the repaired terminal actions u=f,
v=h. Let C_i be its chosen basic projective representatives. Write

    G=R_inflated + sum_i E_i + Z,
    Lambda=End_B(G),       H=Hom_B(G,-),
    E_i=U_i(first)+U_i(second),
    0 -> K_i -> U_i --rho_i-> X_i ->0.

Every U_i is an ordinary R-projective. The augmentation label is f.
Put D=k_epsilon, and let pi:P1 -> Z be the path cover. The supplied
coefficient resolution has Tor_1(D,D_left)=0, so

    U_D=P1,       X_D=Z,       K_D=ker pi.

The actual all-pairs operator theorem and basicness are those used in
`2026-10-25-005812-an-actual-new-vertex-loop-closes-the-original-encoded-negative-unit.md`.
The repaired stable reverse bimodule, supplied by /root/graded_realization,
is

    Hom_R(X,K)/[add(R+Z)] = _epsilon Q,
    Q=(1-f)T/k zeta.                                       (1)

Its proof is in
`2026-10-25-005812-an-idempotent-terminal-action-removes-the-loop-but-retains-a-derived-socle-defect.md`.

The same agent's
`2026-10-25-005812-the-idempotent-repair-has-an-explicit-two-vertex-defect-and-projective-prefix.md`
(SHA256 `0a5b678315843f97ec0ac1300440bd1133b63c55c2cb8cff555b5bfe621f28f5`)
constructs F and proves

    0 -> s_f -> F -> s_Z ->0,
    0 -> H(K_D) -> H(P1) -> H(Z) -> F ->0.                  (2)

Here F is represented at E_f by the first-X_f augmentation direction
and at Z by its identity. Both components have dimension one.

## 2. The minimal radical map at Z

Let a_f:U_f -> U_D=P1 be the tensor map induced by C_f -> D, and set

    r:E_f -> Z,       r(v,w)=pi a_f(v).                    (3)

Choose the standard R-decomposition U_f=P0^(dim fI)+P1. The inclusion
of its P1 summand into the FIRST copy of E_f is an actual B-map

    iota:P1 -> E_f,       r iota=pi.                       (4)

Every radical map from a summand of G into Z factors through r.
An old projective map lifts through pi and then (4). A balanced-source
map has a first-X_i and a second-U_i component. Both vanish unless
i=f. The first component is (3); the second factors through pi,
since U_f is R-projective. The only Z endomorphisms are scalars, so
there is no remaining radical map from Z. Thus (3) is the full radical
right add(G)-approximation, and is minimal because E_f is indecomposable.

Put

    M_f=ker r
       =ker[U_f -> Z](first)+U_f(second).                  (5)

Its B-action is inherited evaluation from the second U_f into the
first K_f. Applying H gives the actual minimal prefix

    0 -> H(M_f) -> H(E_f) -> H(Z) -> s_Z ->0.               (6)

In particular H(M_f)=Omega^2 s_Z. The larger map (pi,r) from
P1+E_f is full but is NOT minimal; its P1 component is redundant
by (4).

## 3. An exact relation to the evaluator radical

Let

    L_f=ker[(pi,r):P1+E_f -> Z].

The map (p,e) -> (p,e+iota(p)) is a B-isomorphism

    L_f ~= P1+M_f.                                        (7)

Projection L_f -> E_f has ordinary kernel K_D. After applying H,
its image consists exactly of maps b:G_i -> E_f for which rb lifts
through pi. By the definition of F in (2), this is the kernel of

    H(E_f) --H(r) followed by quotient-> F.

The latter map has image precisely the submodule s_f in (2): its
class at E_f is the nonzero first augmentation, its class at Z is
zero, and every radical endomorphism acts by zero as in the actual
description of F. Hence its kernel is rad H(E_f). Consequently

    0 -> H(K_D) -> H(P1)+H(M_f) -> rad H(E_f) ->0           (8)

is exact. In the coordinates (7), the maps are

    k |-> (k,iota(k)),       (p,m) |-> m-iota(p).

Combining (2), (6), and (8) gives the precise simple-level relation

    0 -> Omega^2 F -> H(P1)+Omega^2 s_Z -> Omega s_f ->0.    (9)

No ordinary syzygy-preservation assertion or infinite-global-dimension
inference from a quotient is involved.

## 4. A full projective radical approximation at E_f

The following gives an actual projective prefix for s_f itself, although
it need not be minimal. Let

    j:C_L -> C_f

be the known coefficient projective cover of rad C_f. Its two source
types are the old P0 and Z labels in the supplied six-vertex completion;
neither is f. The map is the original radical cover of the augmentation
projective, transported through the one-point extension and Morita
encoding. Put C_minus=(1-f)T, an object in the additive closure of the
retained coefficient projectives, and let

    b:P_K -> K_f

be an ordinary R-projective cover. For a completely explicit, possibly
redundant choice one may use sum_a (K_f e_a) tensor_k P_a, with its
evaluation epimorphism. Thus every domain below belongs to add G.

There are two actual reverse maps specified by their coefficient-row
parameters in Hom_R(X,K)=T tensor_k T:

    gamma:X_(C_minus) -> K_f,      parameter f tensor (1-f),
    z_f:Z -> K_f,                 parameter f tensor zeta.

Define d into E_f by the following five summands:

    E_(C_L)       -> E_f: canonical tensor map j on both copies;
    E_(C_minus)   -> E_f: (q1,q2) |-> (0,gamma rho(q1));
    U_f inflated -> E_f: u |-> (u,0);
    P_K inflated -> E_f: p |-> (0,b(p));
    Z             -> E_f: z |-> (0,z_f(z)).                (10)

Every component is radical: none of its indecomposable domain types
is E_f. The first component generates all noninvertible coefficient
operators. The first-U_f and P_K components generate the three blocks
X_i -> U_f, U_i -> U_f, U_i -> K_f, and every reverse map factoring
through an ordinary projective.

For completeness, one Z component generates every remaining inflated
Z source map. Such a map Z -> K_f is coefficient-row valued and has
parameter in fT tensor k zeta. Its fI tensor k zeta part factors through
the ordinary P1: a B_r terminal generator in K, preceded by the
coefficient-row Z -> P1, yields r tensor x zeta. Since x zeta is a
nonzero scalar multiple of zeta, these generate all fI parameters.
The remaining quotient is represented by f tensor zeta. This class
is nonzero before factoring Z, by the supplied quotient _epsilon(T/fT).

Finally, after subtracting maps through old R and Z, the reverse blocks
into E_f are Hom_T(C_i,Q) by (1). The quotient C_minus -> Q is onto.
Every C_i is coefficient-projective, so these maps lift through
C_minus. The second component of (10), precomposed by the canonical
coefficient operators, therefore supplies every remaining reverse map.
This proves that d is the full radical right add(G)-approximation.

If Q_f^rad denotes its kernel, the resulting actual projective prefix is

    0 -> H(Q_f^rad) -> H(domain d) -> H(E_f) -> s_f ->0.     (11)

## 5. The exact ordinary kernel and its evaluation coupling

Write j_U for the tensor map on U. In the coordinates
(l1,l2) in E_(C_L), (q1,q2) in E_(C_minus), and u,p,z in the
last three domains, (10) is

    (j_U(l1)+u,
     j_U(l2)+gamma rho(q1)+b(p)+z_f(z)).

Eliminate u=-j_U(l1), and put

    V=ker[U_(C_L)+U_(C_minus)+P_K+Z -> U_f],
    (l2,q1,p,z) |-> j_U(l2)+gamma rho(q1)+b(p)+z_f(z).

Then the underlying R-module of Q_f^rad is

    U_(C_L) + U_(C_minus) + V.                             (12)

The two separate displayed U terms carry l1 and q2. Its actual action is

    (l1,q2; l2,q1,p,z) theta
      =(theta_L rho_L(l2),0;
        0,theta_minus rho_minus(q2),0,0).                  (13)

The formula is closed in (12). The relation defining V implies
j_X rho_L(l2)=0, so applying j to its first output gives zero;
the new q1 output lies in K_(C_minus), which rho kills. These are
the evaluation identities that make the eliminated u coordinate stay
zero. Thus (13) retains both coupled action channels explicitly.

Ordinarily the map defining V has image ker(U_f -> Z). Indeed j_U
has image ker(U_f -> U_D), by tensor right exactness, while K_f maps
onto K_D. This observation does not remove the coupling in (13) and
is not an H-exactness assertion for a further replacement.

Equations (8)--(13) are the completed scope of this note. The separate
active-terminal A/R0 recurrence found by /root/graded_realization may
settle the source's global dimension; no such conclusion is inferred
merely from the nonminimal prefix here.

Source provenance: frozen scratch SHA256 `761d0920f4adefd945ee4ff3f980a4be80748b11759ab6bda854bfaa4e0f5242` before date, link, and record normalization.
