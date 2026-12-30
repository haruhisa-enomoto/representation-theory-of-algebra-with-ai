# Multisource duality and cross-input pencils

Date: 2026-10-17T11:31:05+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

Let k be algebraically closed, of arbitrary characteristic. Let R be basic
finite-dimensional and let M_1,...,M_m be finite left R-modules, with m>=1.
Allow zero inputs. Set

    S=k^m,       M=direct-sum_j M_j,
    Lambda=[[S,0],[M,R]],

where the right S-action selects the indicated summands. A finite left
Lambda-module is (V_1,...,V_m,N,f), with

    f: direct-sum_j (M_j tensor_k V_j) -> N.

Call it source-generated if f is epic. Put l_j=dim_k M_j. This note extends
the [single-source kernel duality](2026-10-17-110345-kernel-duality-and-commutant-obstructions.md)
and gives a constraint on the canonical relative inputs of a general
algebra satisfying finite-size uniqueness.

## 1. Kernel duality with several semisimple sources

Dualizing ker f gives an exact contravariant equivalence of the
source-generated category with that for the inputs DM_j over R^op. Its
ordinary Hom identification and exactness are the same annihilator and
snake-lemma arguments as in the single-source proof: a morphism is determined
by the block-diagonal source map (alpha_j), and it descends precisely when
that source map carries one framing kernel into the other. Taking
annihilators reverses this condition. Double duality is the inverse.

The dimension transformation is

    (u_1,...,u_m,d) |-> (u_1,...,u_m,sum_j l_j u_j-d).       (1)

No mixing of different source vertices is allowed in a morphism. The
semisimplicity of S is essential to this construction; it is not an
assertion for arbitrary nonsemisimple source algebras.

Suppose now that R is local. Every brick except its old ordinary simple is
source-generated. Indeed a mixed brick with a nonzero framing cokernel has
a nonscalar endomorphism obtained by mapping that cokernel through the old
simple into the old socle. The only old-only brick is the old simple.
Consequently duality preserves brick-finiteness.

It also preserves U for the full m+1-simple algebra. If an (m+1)-element
semibrick contains the old simple, it contains no mixed module, since the
old simple embeds into every nonzero old part. It must therefore be the
ordinary-simple set. Every nonordinary (m+1)-element semibrick lies entirely
in the source-generated category. Its reflected semibrick still has m+1
members there and cannot be the ordinary-simple set, which contains the
old simple. Applying the inverse proves equivalence of U on both sides.

For stability write the weight as (a_1,...,a_m,b). Any mixed stable brick
has b<0, by its old socle. The reflected weight is

    a'_j=-a_j-l_j b,       b'=b.                           (2)

For a submodule of a reflected object, first take its source-generated
part with the same source spaces. Exact duality takes this to a quotient
of the original object; (2) negates its weight. Any additional old part
only decreases weight because b<0. This proves preservation of stability
for mixed bricks whose reflection is mixed. The exceptions are among the
finitely many source simples and source projectives. Thus an infinite
fixed-dimension stable family transports in either direction, and the
E-infinitude/stable-family equivalence proves preservation of E-finiteness.

## 2. Independent subquotients of the inputs

Under the local R hypothesis, brick-finiteness, E-finiteness and U each pass
from the given inputs to arbitrary simultaneous subquotients

    M'_j/M''_j,       M''_j subset M'_j subset M_j.

Reflect all inputs, take the algebra quotient supplied by DM_j -> DM'_j,
reflect back, and then take the quotients by M''_j. Zero inputs simply
leave isolated source simples. This argument changes no old algebra and
requires no unsupported passage to quotients of powers of an input.

## 3. Cross-input Hom spaces of dimension two give stable pencils

Here R need not be local. If j!=k and

    dim Hom_R(M_k,M_j)>=2,                                (3)

then Lambda has an infinite common-weight stable semibrick.

Choose independent maps h_0,h_1:M_k -> M_j, and put h_lambda=h_0+lambda h_1.
Take the module X_lambda with old part M_j, source spaces k at j and k,
all other source spaces zero, and framing maps

    id_(M_j) at j,       h_lambda at k.

An endomorphism is scalar: the identity framing forces its old component
to be a id, and the nonzero second framing forces the other source scalar
to equal a. For lambda!=mu, a morphism X_lambda -> X_mu would satisfy

    a h_lambda=b h_mu.

Independence forces a=b=0, and hence the entire morphism is zero. This
proves ordinary Hom-orthogonality in both directions for every pair of
distinct parameters.

For common stability, restrict to a nonempty open parameter set on which
rank h_lambda=d is constant. Put l=dim M_j. Give source j weight
2l-2d+1, source k weight 2d-1, every old vertex weight -2, and all remaining
sources weight zero. A submodule with source j alone has the full old part
M_j and strictly negative weight. One with source k alone contains the
d-dimensional image and also has strictly negative weight. Both source
spaces generate the full module, and an old-only nonzero submodule has
negative weight. This checks all proper nonzero submodules. The argument
uses basicness to identify old dimension with the sum of old vertex
coordinates; equivalently one may weight old simples by their k-dimensions.

The whole construction is characteristic-free. In particular E-finiteness
or U forbids (3).

Combining this with Section 2, for local R and either E-finiteness or
U(Lambda), every pair of nonzero subquotients U of M_j and V of M_k at
distinct source vertices satisfies

    dim Hom_R(U,V)=dim Hom_R(V,U)=1.                       (4)

The upper bound is the pencil obstruction; the lower bound follows by
mapping the simple top quotient of one module into the simple socle of the
other. There can be no common nonsimple subquotient isomorphism type:
a nonsimple module over a local algebra has an endomorphism ring of
dimension at least two (use a noninvertible map through its simple top and
socle). In particular different source inputs share no length-two interval
type when the inputs are uniserial.

## 4. A simultaneous presentation bound

Let R be local of dimension r. Write P_j for the source projectives and
Q for the old projective. Then

    End(P_j)=k,     Hom(P_j,P_k)=0 for j!=k,
    dim Hom(Q,P_j)=l_j,     dim End(Q)=r.

The presentation inequality from Claim 35, applied to

    Q^2 -> direct-sum_j P_j^(l_j),

shows that E-finiteness requires

    sum_j l_j^2 < 4r.                                    (5)

Thus inputs must pass a collective test, not only their separate local
framing inequalities. Equation (5) is necessary, not sufficient.

## 5. Application to the canonical inputs at a vertex of A

Let A be basic with n simples and assume E-finiteness (in particular, U(A)
suffices). Fix i and put e=1-e_i. Define

    J_i=A rad(eAe) A + A(eAe_i)A,       C_i=A/J_i.

Both summands of J_i are in rad A, so all vertices survive. The quotient
has semisimple source algebra eC_i e=k^(n-1), no old-to-source block, and
local old algebra R_i=e_i C_i e_i. It is therefore a multisource framing.

Its source projective at j!=i is exactly the previously recorded module

    F_ij=Ae_j / A rad(eAe)e_j.

Indeed the first ideal gives this quotient projective. The second ideal
already annihilates it: multiplying an element of eAe_i by an element of
Ae_j gives an element of rad(eAe)e_j. Its old input is consequently

    V_ij=rad F_ij=e_i F_ij.

E-finiteness descends to C_i. Each nonzero V_ij is uniserial. To see that
the projective-quotient obstruction already excludes it under E-finiteness,
a nonuniserial local input has a radical layer of dimension at least two.
Varying a hyperplane in that layer gives infinitely many submodules of the
same dimension, and the corresponding source-one quotients are pairwise
Hom-orthogonal bricks. All are stable for weight (d,-1), where d is their
common old dimension: a proper submodule has source zero. Thus this would
be an infinite stable family, not just an arbitrary semibrick.

Sections 2--3 now give the additional uniform constraint: for j!=k, any
nonzero subquotients U of V_ij and V of V_ik have one-dimensional Hom spaces
in both directions. One may compute these Hom spaces over e_iAe_i or over
R_i; the actions factor through R_i, so the Hom spaces agree.

This restricts interactions between the finite relative-simple chains in
the projective-generated reformulation. It does NOT identify all objects
of Fac Ae with modules over C_i: extensions can restore actions killed by
J_i. In particular it does not bound arbitrary extension multiplicities or
resolve the remaining rank-two problem, where there is only one source and
the cross-input condition is vacuous.

## Canonical implications

Strengthen Claim 138 to semisimple multisource framings over a local old
algebra. Add the cross-input stable pencil as a reusable independent claim,
including its canonical-input consequence under E-finiteness. The stable
weight makes this stronger than merely applying Claim 9's ordinary
extension-family argument. The collective inequality (5) is an application
of Claim 35, not a separate catalog milestone.
The general finite-size goal remains open. No new data output is produced.
