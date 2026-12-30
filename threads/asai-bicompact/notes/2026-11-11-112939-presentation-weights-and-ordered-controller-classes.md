# Presentation weights and ordered controller classes

Date: 2026-11-11T11:29:39+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Modules are finite-dimensional right modules over a finite-dimensional
k-algebra A. Put nu P=D Hom_A(P,A). A projective presentation need not be
minimal: for sigma:P -> Q its cokernel is M and its class is

    g_sigma=[Q]-[P] in K_0(proj A).

The corresponding weight on X is dim Hom_A(Q,X)-dim Hom_A(P,X).
The positive projective cone consists of the classes of actual projective
modules, including zero. Inequalities between projective classes refer to
this cone, not to their evaluations on a chosen module.

## Results

**Theorem 1.** Let (T(M),F(N)) be a bicompact torsion pair over any field.
If some projective presentation sigma of M has g_sigma weakly separating
the pair, then the pair is functorially finite.

Thus a rational weak separator alone is not the condition used here: it
must be the class of a presentation of a torsion generator. A presentation
with extra projectives in degree -1 is allowed.

**Corollary 2.** Let sigma:P -> Q and tau:R -> S be projective maps and put
M=coker sigma and N=ker(nu tau). If these modules generate a torsion pair
and g_sigma >= g_tau, that pair is functorially finite. In particular this
holds when the two maps have the same class; they need not be equal.

**Corollary 3.** Over algebraically closed fields, there is a bound on the
least nonzero common-Hom-orthogonal witness, uniform in bounded dim A,
dim M and dim N, for orthogonal M,N admitting the presentations in
Corollary 2. No explicit bound for this larger class is obtained.
For the same-map subcase, the previously proved bound is d+d^2 mn.

The general Asai conjecture and the network goal remain open.

## 1. Fitting decomposition for a projective endomorphism

If f:E -> E is an endomorphism of a finite projective B-module, Fitting
decomposition gives E=E_inv direct-sum E_nil, with f invertible on the
first summand and nilpotent on the second. Both summands are projective.
The successive quotients of the image filtration of f|E_nil are quotients
of coker f. Consequently

    T_B(coker f)=Fac_B(E_nil).                         (1)

Indeed E_nil is filtered by such quotients, and conversely coker f is a
quotient of E_nil. The class Fac_B(E_nil) is extension-closed because
E_nil is projective. A torsion class of the form Fac of a finite module is
functorially finite. Thus (1) is a functorially finite torsion class.
In particular Theorem 1 follows immediately when g_sigma=0, since then
P and Q are isomorphic.

## 2. Localize a presentation weight on its wall

First suppose k is algebraically closed and theta=g_sigma is nonzero.
Use the recorded [rational weak-separator theorem](../../brick-semibrick-bicompact/notes/2026-09-24-072327-bicompact-boundaries-have-no-generic-grains.md):
theta is rigid. There is a two-term presilting complex
C=[P_C --rho--> Q_C] with [Q_C]-[P_C]=theta. Here theta being integral
allows integral multiplicities of the presilting rays: their classes
extend to a silting basis of K_0(proj A).

Let B=A_rho. Its finite-dimensionality follows from the
[orthogonal invertibility theorem](2026-11-11-111519-orthogonal-invertibility-controllers-have-bounded-witnesses.md),
since presilting is equivalent to
Hom_A(coker rho,ker(nu rho))=0. Its restriction image is the wide category
W_theta of theta-semistable modules. This is the usual identification of
the perpendicular category of C with the wall category for a weight in
the relative interior of its cone, used in [Claim 10](../CLAIMS.md#10-weak-separators-give-finite-stable-walls-and-rank-reductions).

The equality of projective classes gives

    Q direct-sum P_C isomorphic to P direct-sum Q_C.

After tensoring with B, the map rho identifies (P_C)_B and (Q_C)_B.
Cancellation of finite projective B-modules therefore gives Q_B=P_B up
to isomorphism. If B=0 the wall category is zero and the reduction already
implies functorial finiteness. Otherwise sigma_B can be viewed as an
endomorphism of the finite projective module P_B. Right exactness gives

    M tensor_A B = coker(sigma_B).                     (2)

It remains to identify the generator in the reduced torsion class; ordinary
induction alone does not automatically preserve a torsion pair.

Put M_W=M/t_(T_theta)M. Since M belongs to bar T_theta, M_W belongs to
W_theta. Every map from M into W_theta kills t_(T_theta)M. Thus M -> M_W
is the universal map from M to this wide category. Tensor-restriction
adjunction gives exactly the same universal property for M -> M tensor_A B.
Consequently these two objects agree under the equivalence mod B=W_theta.
The wall-generator formula from the
[weak-separation note](../../brick-semibrick-bicompact/notes/2026-11-11-010646-weakly-separated-bicompact-classes.md)
now identifies

    T(M) intersect W_theta = T_B(M tensor_A B).

By (1) and (2) this reduced torsion class is functorially finite.
The Jasso interval correspondence preserves and reflects that property,
so T(M) is functorially finite. This proves Theorem 1 over an algebraically
closed field.

## 3. Arbitrary fields

Extend to an algebraic closure K. Bicompactness is preserved and functorial
finiteness is reflected by [Claim 5](../CLAIMS.md#5-algebraic-scalar-extension-preserves-bicompact-pairs-and-reflects-functorial-finiteness).
The presentation extends to one of M_K with the extended projective class.
Weak separation is also preserved here. Every quotient of a finite sum of
M_K, or submodule of a finite sum of N_K, together with its defining maps,
is defined over a finite extension L/k. On restriction to A its theta-value
is [L:k] times its value over L. The restricted quotient is in T(M), and
the restricted submodule is in F(N). The required signs follow; finite
filtrations then give them on both generated classes over K.
The algebraically closed case therefore proves Theorem 1 over k.

## 4. Comparing two controller classes

For any projective map eta, left exactness and projective-injective duality
give

    ker Hom_A(eta,X) = Hom_A(coker eta,X),
    D coker Hom_A(eta,X) = Hom_A(X,ker(nu eta)).

For X in T={}^perp N, Hom_A(tau,X) is surjective, so g_tau(X)>=0.
For Y in F=M^perp, Hom_A(sigma,Y) is injective, so g_sigma(Y)<=0.
If g_sigma-g_tau is the class of a projective module E, then on T

    g_sigma(X)=g_tau(X)+dim Hom_A(E,X)>=0.

Thus g_sigma weakly separates the pair, and Theorem 1 proves Corollary 2.
Alternatively append E in degree -1 to sigma with zero differential;
this keeps its cokernel and makes its class equal to g_tau.

The criterion is intrinsic to M,N. Write g_M for the class of a minimal
projective presentation of M. Write h_N for the class of the projective
map obtained by applying nu^{-1} to a minimal injective copresentation
0 -> N -> I^0 -> I^1. Any sigma presenting M decomposes, up to
contractible summands, as its minimal presentation plus E[1]. Dually any
tau with ker(nu tau)=N is its minimal copresentation map plus F[0]. Hence

    g_sigma=g_M-[E],     g_tau=h_N+[F].

There exist controllers with g_sigma>=g_tau exactly when g_M>=h_N.
This includes zero modules and zero projective summands.

## 5. Uniform geometric witnesses on this stratum

Fix bounds d,m,n and use the split-basic algebra/module parameter schemes
from the [uniform-detection theorem](../../brick-semibrick-bicompact/notes/2026-11-11-003725-bounded-silting-certificates-and-uniform-bicompact-detection.md).
The condition g_M>=h_N is constructible on these schemes. One direct
verification parametrizes the minimal projective presentation of M and
minimal injective copresentation of N. Their covers and envelopes are
characterized by radical and top/socle rank conditions. Their terms have
uniformly bounded multiplicities: the projective cover of M needs at most
m indecomposable summands, that of its first syzygy at most dm; dually
the two injective terms need at most n and dn. Thus finitely many choices
of ranks and module-map equations suffice. Comparing the two integral
projective classes is then a finite discrete test.

Restrict to this constructible stratum and Hom(M,N)=0. The absence of a
nonzero common-orthogonal module is equivalent to the generated classes
being a torsion pair. By Corollary 2 this is precisely the locus of
functorially finite torsion pairs, which is constructible by the existing
bounded-silting-certificate theorem. Therefore the witness-existence locus
is constructible. For each s, existence of a witness of dimension s is
constructible as well. These sets cover the witness-existence locus.
Compactness in the constructible topology gives a finite subcover.
Taking the maximum over the finitely many parameter schemes proves
Corollary 3, uniformly in characteristic.

## The remaining stratum is nonempty

The existing [four-vertex hereditary example](../../brick-semibrick-bicompact/notes/2026-11-11-100930-open-orbits-do-not-repair-the-cokernel-converse.md)
has M=D_a direct-sum D_d and N=U_b direct-sum U_c, with Hom(M,N)=0
and a least witness of dimension four. In the projective basis (P_0,P_1,P_2,P_3),
its minimal presentation and copresentation classes are

    g_Da=P_0-P_3,       g_Dd=P_2-P_1,
    h_Ub=P_2-P_3,       h_Uc=2P_0-P_1.

These follow from the projective covers of D_a,D_d and the injective
envelopes I_3 of U_b and I_1 of U_c: their injective cokernels are S_2
and S_0^2. In particular g_M-h_N=-P_0. More generally, for positive
multiplicities a,b,c,e, the difference of the weighted classes is

    (a-2e, e-b, b-c, c-a).

Coordinatewise nonnegativity would force a>=2e and e>=b>=c>=a,
which is impossible. Thus taking extra copies of the individual labels
does not put this example in the ordered-class stratum. It remains a
small-witness example, not an Asai counterexample or an unbounded family.

## Canonical implications

[Claim 10](../CLAIMS.md#10-weak-separators-give-finite-stable-walls-and-rank-reductions)
gains the presentation-weight sufficient condition. [Claim 13](../CLAIMS.md#13-bounded-generators-bound-silting-certificates-and-uniform-bicompact-detection-is-equivalent-to-asai)
gains the restricted uniform bound for ordered controller classes; the
explicit same-map bound remains the stronger quantitative subcase.
An attempted unbounded-witness family with bounded A,M,N must eventually
leave this ordered-class stratum. No general bound on its complement has
been proved.
