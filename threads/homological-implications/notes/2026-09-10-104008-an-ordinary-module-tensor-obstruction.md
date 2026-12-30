# An ordinary module tensor obstruction

Date: 2026-09-10T10:40:08+09:00
Agent: /root
Status: verified-computationally over F_5, with the stated auxiliary arguments proved/agent

## Result and unresolved target

There are finite-dimensional F_5-algebras L and B of dimensions 3 and
10, a simple right L-module U, and a two-dimensional right B-module N,
such that

    q-dell_L U = 0 for every q>=1,
    dell_B N = ddell_B N = 1,
    ddell_(L tensor B)(U tensor N) = 1,
    dell_(L tensor B)(U tensor N) > 1.

Consequently the ordinary module inequality

    dell_(A tensor B)(M tensor N) <= dell_A M + dell_B N

is false. It fails even when the first factor satisfies the uniform
positive-degree hypothesis of union allocation 33. The proposed
arbitrary-positive-degree version fails already in degree one.

This does not refute the algebra-level target: N is not simple. In fact
the factors meet the target's hypotheses with m=0,n=1, and we establish

    ddell B = Findim B^op = 1,
    Findim((L tensor B)^op) = 1,
    1 <= ddell(L tensor B) <= 2.

The choice between 1 and 2 is unresolved. A proof of the latter value
would refute allocation 33; the module obstruction alone does not.

## Presentations and conventions

All modules below are finite right modules, and paths concatenate from
left to right. All tensor products are over k=F_5. Let

    L = k<u,v>/(u,v)^2,
    R = k<x,y,z>/(x^2,y^2,z^2,zy,yx+2xy,zx-xz,yz-xz).

The algebra B has vertices s,o, an arrow p:s->o, and loops x,y,z at o.
Impose the displayed R-relations and

    px-2py = 0,
    pab = 0 for every a,b in {x,y,z}.

The projective P_s=e_s B has dimension vector (1,3), with old part
M=span(p,py,pz); its radical is this old module M. The old projective
P_o=e_o B is R, of dimension six. Write S for the old simple and T for
the new simple. There is an exact sequence

    0 -> S^2 -> M -> S -> 0.

Let U be the unique simple L-module. Define N by dimension vector (1,1),
p acting as the identity, and x,y,z acting as zero. Then

    0 -> S -> N -> T -> 0,
    Omega_B N = S^2.

The algebra C=L tensor B has dimension thirty and vertices a_s,a_o.
The module F=U tensor N has vector (1,1), with a_p acting as identity
and all loop actions zero. Its first syzygy K has vector (2,8).

## Exact stable-summand test

Let Sigma=Tr Omega Tr on the stable module category. For a finite module
X, membership in the class Z_2 of stable summands of second syzygies is
equivalent to X being a stable retract of

    Q(X) = Omega^2 Sigma^2 X = Omega^2 Tr Omega^2 Tr X.

The last identity is stable, using Tr^2=id. This is the adjunction
criterion in Gélinas, *The depth, the delooping level and the finitistic
dimension*, arXiv:2004.04828v1, `source/depth.tex`, lines 439–480 and
606–634. The proof applies to a retract of any second syzygy: factor
the retract inclusion through the unit of (Sigma^2,Omega^2). Guo's
arXiv:2406.00253v2 also states the positive-degree form at
`Submission_v3.tex`, lines 151–185.

For a computational test one may add the projective cover P(X) and ask
whether X belongs to add(Q(X) direct_sum P(X)). This is equivalent:
projective summands of X occur in its projective cover, and maps from
any projective to X lift through that cover. Nonprojective stable
retracts lift to ordinary retracts after projective stabilization.
Conversely, every module in this additive closure is a stable second-
syzygy summand. The criterion uses the stable left adjoint, not an
identification with ordinary injective cosyzygies.

The QPA calculation gives the following dimension vectors:

| Module | X | Tr X | Omega^2 Tr X | Sigma^2 X | Q(X) |
|---|---|---|---|---|---|
| Omega_B N | (0,2) | (16,28) | (4,4) | (4,68) | (0,8) |
| K=Omega_C F | (2,8) | (87,152) | (9,8) | (54,770) | (12,68) |

The first module belongs to add(Q(X) direct_sum P(X)), so S belongs
to Z_2(B). For the second, put H=Q(K) direct_sum P(K). Its vector is
(18,122), and QPA computes

    dim End_C K = 9,
    dim Hom_C(K,H) = 146,
    dim Hom_C(H,K) = 172.

For every pair of basis maps f:K->H and g:H->K, the source-vertex
matrix of g f is the zero 2-by-2 matrix. The verifier checks all
146*172=25,112 products through QPA map composition. Therefore every
sum of maps factoring through H has zero source action, whereas the
identity of K has nonzero source action. The identity cannot factor
through any finite direct sum of H. Thus K is not in Z_2(C), proving
dell_C F>1. This includes the possibility of infinite ordinary level;
no exact larger value is asserted.

The computation uses qpa-rust 0.1.0 through its Python API over F_5.
The verifier, exact command, local certificate and reproduction scope
are recorded in the [result manifest](../../../results/homological-implications/tensor-module-delooping-obstruction.md).

## The factor invariants

The identity Omega_L U=U^2 proves U belongs to Z_d(L) for every d:
Omega^d U is a direct sum of 2^d copies of U. Also Findim L^op=0.
Indeed, over an Artinian local algebra every module of finite
projective dimension is projective. A last monomorphism in a nontrivial
minimal projective resolution would have all matrix entries in the
radical; multiplication by a nonzero element annihilating that radical
on the appropriate side gives a nonzero kernel vector. This works for
arbitrary projectives and therefore for the big finitistic dimension.

N is not torsionless. Any map N->P_s^r direct_sum P_o^t has zero
component at s: the image of N's old generator would have to be a linear
combination of the r copies of p, annihilated by y, but the corresponding
copies of py are linearly independent. Hence such a map cannot be
injective. Since Omega N=S^2 belongs to Z_2(B), dell_B N=1.
Its derived level is also one: ddell<=dell, and derived level zero is
equivalent to being torsionless.

S is torsionless, being a summand of the right socle of R. The exact
sequence 0->S->N->T->0 is a derived certificate of value one, because
dell N=1 and 2-dell S=0. Thus ddell B<=1.

For completeness, Findim B^op=1. For an arbitrary left B-module X of
finite projective dimension, its old restriction e_o X has finite
projective dimension over the local algebra R, and is therefore
R-projective. The natural map

    B e_o tensor_R e_o X -> X

is an isomorphism at o. Its kernel and cokernel are supported at s and
are projective left B-modules. Add the cokernel, lifted into X using
projectivity, to obtain a projective presentation of X with projective
kernel. Consequently pd_B X<=1. The old regular module R inflated to
B has projective dimension exactly one: the surjection B e_o->R has
nonzero source-supported kernel M, and R is not B-projective. This gives
both bounds, including arbitrary-module scope. Hence ddell B=1.

The classical tensor theorem of Claim 116 gives Findim C^op=1.

## Derived bounds for the tensor modules

The tensor lemma of Claim 71 gives

    U tensor S in Z_2(C),
    U tensor P_s and U tensor P_o in every Z_d(C).

Tensoring 0->S^2->P_s->N->0 gives a derived certificate of value one
for F. Restriction to B preserves projectives, so F cannot be
torsionless: its restriction is N. Thus ddell_C F=1, even though its
ordinary level exceeds one.

Rotate 0->S^2->M->S->0 through the projective cover P_o of S, obtaining

    0 -> Omega_B S -> S^2 direct_sum P_o -> M -> 0.

Append M->P_s->T and tensor with U. The resulting exact sequence is

    0 -> U tensor Omega_B S
      -> U tensor (S^2 direct_sum P_o)
      -> U tensor P_s -> U tensor T -> 0.

Its terms in positions 0,1,2 belong respectively to Z_1,Z_2,Z_3:
S in Z_2 implies Omega S in Z_3, and U is infinitely deloopable.
It is therefore a derived certificate of value two for U tensor T.
The other C-simple U tensor S is torsionless. We conclude

    1 <= ddell C <= 2.

The obvious tensor of B's value-one certificate has middle term F,
whose ordinary level is too large. Another value-one certificate for
U tensor T has not been excluded. Its existence is the precise
remaining question for this candidate.

## Canonical implications

Replace the proposed ordinary module tensor shortcut by this certified
obstruction. Retain C as a concrete thirty-dimensional candidate for
allocation 33, with exact remaining alternatives ddell C=1 or 2.
This is a route refutation and partial progress, not a resolution of a
recorded pool problem. The campaign goal stays active and all parallel
pool exclusions persist.
