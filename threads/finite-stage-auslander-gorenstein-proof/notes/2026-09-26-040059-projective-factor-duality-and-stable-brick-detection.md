# Projective-factor duality and stable-brick detection

Date: 2026-09-26T04:00:59+09:00
Agent: /root
Status: proved/agent

The proof has been checked by its author, not independently or by the
owner. Publication novelty is unassessed. This strengthens the preceding
graded result from ordinary bricks to modules with semisimple stable
endomorphism algebra. It does not settle the universal campaign target.

All modules are finite LEFT modules over an arbitrary field k. For a
graded vector space V, the shift V<a> raises occupied degrees by a, so
H_(V<a>)(z)=z^a H_V(z). A map of internal degree d raises degrees by d.
Stable endomorphisms mean ordinary module endomorphisms modulo maps
factoring through finite projective modules.

## 1. The stronger finite detection statement

Let Gamma be a finite-dimensional symmetric algebra with a nonnegative
integer grading, Gamma_0=k^s, and top degree L>=1. If a nonprojective
ordinary module M of dimension m has semisimple stable endomorphism
algebra, then

    Ext_Gamma^i(M,M) != 0 for some 1<=i<=L(s+2m-2).       (1)

If Gamma is generated in degree one, the upper bound is sL+2m-2.
In particular the assertion includes every stable brick, meaning a
nonprojective module whose stable endomorphism algebra is a division
algebra. Its ordinary endomorphism ring may have a nonzero radical of
maps through projectives.

Here is the underlying graded result. Work on one block and put

    E = End_Gamma(M),
    P = {endomorphisms of M factoring through projectives},
    B = E/P,
    b_M(z) = H_B(z).

For every finite graded M, without Ext assumptions,

    P is isomorphic to (DP)<L> as graded E-bimodules.     (2)

Consequently H_P(z)=z^L H_P(z^-1). If M has width w and its positive
self-Ext vanishes through sL+2w, then

    b_M(z)=z^L b_M(z^-1).                              (3)

The shorter sufficient range from the preceding note also applies
when M is generated in one internal degree. In particular, if M is
nonprojective under this finite vanishing hypothesis, then

    dim_k B_L = dim_k B_0 >= 1.                        (4)

When L is odd, (3) also forces dim_k B to be even. These are identities
between integer dimensions, independent of the characteristic of k.

## 2. The graded symmetric evaluation sequence

The preceding
[Cartan note](2026-09-26-033817-graded-cartan-symmetry-and-self-extension-detection-for-bricks.md),
section 2, proves that every such block has a symmetrizing functional
t:Gamma->k supported in degree L. It also proves that block idempotents
are homogeneous of degree zero. Fix this t.

Put M*=Hom_Gamma(M,Gamma), with its natural right Gamma-action, and
form V=M tensor_(Gamma^op) M*. Define

    Psi: V -> (DE)<L>,
    Psi(x tensor f)(h)=t(f(h(x))),   h in E,

    mu: V -> E,
    mu(x tensor f)(y)=f(y)x.

The right Gamma^op-action on M is x gamma^op=gamma x, and the left
Gamma^op-action on M* is gamma^op f=f(-)gamma. Both displayed maps
are therefore balanced. Their E-bimodule actions are by composition
on M and M*, as in the
[ungraded evaluation proof](2026-09-25-234347-the-second-tor-of-a-gendo-symmetric-quotient.md).
That proof does not need M to be a generator for this evaluation step.

The map Psi is an isomorphism: t identifies M* with (DM)<L>, and
finite tensor--Hom duality identifies the dual of DM tensor_Gamma M
with End_Gamma(M). The grading shift can be checked directly. If x
and f have degrees a and b, respectively, Psi(x tensor f) pairs only
with endomorphisms of degree L-a-b. It thus has degree a+b-L in DE
and degree a+b in (DE)<L>. Both Psi and mu are degree-zero maps to
their displayed targets.

Set sigma=mu Psi^(-1):(DE)<L>->E. For x tensor f and y tensor g,
the two evaluation pairings are

    Psi(x tensor f)(mu(y tensor g))=t(g(x)f(y)),
    Psi(y tensor g)(mu(x tensor f))=t(f(y)g(x)).

They agree by symmetry of t. Thus sigma is self-adjoint for the
ordinary evaluation pairing of DE and E, with the displayed degree
shift. Its image is P: every factorization through a finite projective
is a sum of factorizations through Gamma, precisely the maps mu above.
Self-adjointness then says that ker(sigma) is the annihilator of P
inside DE, namely DB, with the same shift. We obtain an exact sequence
of graded E-bimodules

    0 -> (DB)<L> -> (DE)<L> --sigma--> E -> B -> 0.      (5)

The ideal P is graded because mu is graded and has image P; no choice
of a graded factorization of each ordinary map is being assumed.
Dualizing 0->P->E->B->0 and using (5) gives

    P ~= (DE)<L>/(DB)<L> ~= (DP)<L>,

which proves (2). Equivalently P carries a nondegenerate symmetric
pairing between degrees d and L-d. This assertion concerns the ideal
as an E-bimodule, not an assertion that P has a multiplicative identity.

## 3. Passing the Euler symmetry to the stable quotient

Write E_M(z)=H_E(z). The finite Cartan calculation in the preceding
note gives

    E_M(z)=z^L E_M(z^-1)

under vanishing through sL+2w. But E_M=H_P+b_M and (2) already makes
H_P symmetric in exactly this sense. Subtracting its identity proves
(3). Thus the radical of projective factorizations cannot hide a
failure of this degree symmetry in the stable endomorphism algebra.

If M is nonprojective, its identity survives in B_0, so (4) follows.
The parity assertion pairs the coefficients in degrees d and L-d;
when L is odd these are always different integer degrees.

Suppose B is a division algebra. Every homogeneous element of a
nonzero integer degree is nilpotent, because B has finite graded
support. Such an element must be zero in a division algebra. Hence
b_M(z)=dim_k B is a nonzero constant, contradicting (3) for L>=1.
This proves finite detection for a graded stable brick.

## 4. Removing the supplied grading and allowing semisimple B

Suppose an ordinary nonprojective M has semisimple stable endomorphism
algebra and that all the Ext groups in (1) vanish. Split M into ordinary
indecomposable summands and choose a nonprojective summand X. The corner
of stable End(M) at X is stable End(X). It is semisimple, and it is
local because it is a nonzero quotient of the local ring End(X).
Therefore stable End(X) is a division algebra.

Self-Ext vanishing passes to X. In particular Ext^1(X,X)=0, so the
all-field gradability lemma in
[the bicharacter note](../../homological-implications/notes/2026-09-13-000457-bicharacter-twists-and-tachikawa-for-quantum-complete-intersections.md),
sections 1--2, gives a compatible integer grading on X over k itself.
Write m_X=dim_k X<=m. The connected occupied-degree graph used in the
preceding Cartan note bounds its width by L_b(m_X-1), or by m_X-1
if Gamma is generated in degree one. Here b is its support block,
with s_b<=s and 1<=L_b<=L. Nonprojectivity excludes a semisimple block.

The range in (1) therefore contains 1 through s_b L_b+2 width(X).
Section 3 contradicts the division stable endomorphism algebra of X.
This proves (1), its degree-one improvement, and its full field scope.

## 5. Checks and the remaining obstruction

For a projective graded M, B=0 and P=E; (2) is the usual graded
symmetry of its endomorphism algebra. For Gamma=k[x]/(x^2), |x|=1,
and M=k, one has P=0, E=B=k, and (5) reads

    0 -> k<1> -> k<1> -> k -> k -> 0,

with the middle map zero. The required symmetry of B fails, in
agreement with the nonzero first self-extension.

For the symmetric exterior algebra on three degree-one generators,
take M=rad Gamma. Extension of maps into the injective regular module
identifies E with Gamma^op/soc Gamma, so

    E_M=1+3z+3z^2,
    b_M=1,
    H_P=3z+3z^2.

Here the ordinary radical is nonzero and its Hilbert polynomial is
symmetric about degree 3/2. The stable constant term is precisely
what prevents E_M from satisfying the required Euler symmetry. This
checks that projective-factor endomorphisms genuinely occur in the
new scope. These checks are direct algebraic arguments, not a computer
calculation or an independent proof audit.

The earlier note left stable division endomorphisms open, allowing a
possible nonzero projective-factor radical in every syzygy. The present
duality argument closes that case under its grading assumptions.
More generally every indecomposable nonprojective fully self-orthogonal
module over such Gamma must have a nonzero radical in its STABLE
endomorphism algebra. On its graded support block it must have a
nonzero stable endomorphism in internal degree L_b. Such maps are
nilpotent, but they do not factor through projectives.

Nothing here extracts a stable brick from an arbitrary self-orthogonal
module. Nor does it produce the required positive grading on an
arbitrary symmetric algebra. The universal Auslander--Gorenstein
conjecture remains open. The theorem about modules generated in one
internal degree from the preceding note is retained unchanged.

## Canonical implications

Strengthen campaign claim 8 by the projective-factor duality, the stable
endomorphism symmetry, and the finite detection theorem for semisimple
stable endomorphism algebras. Replace the ledger's earlier open
stable-brick boundary with the actual remaining stable-radical boundary.
The claim remains proved/agent and the full campaign remains active.
