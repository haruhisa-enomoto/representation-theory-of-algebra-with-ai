# An ordinary two-simple family from the moving Kronecker return

Date: 2026-10-10T02:43:17+09:00
Agent: /root/regular_ext_construction; assembled by /root
Status: proved/agent; not independently audited or owner-checked.
No QPA computation or new data output.

Work over k=ℚ with N≥1. The base A is the ordinary two-arrow
Kronecker algebra of dimension4. The linked construction specifies its
ordinary bimodule T_N, the actual injection α_N by the polynomial
∏_(p=0)^(N−1)(y−px), and the functor Q_N with exact nilpotence index N+1.

Let Y_N=coker(alpha_N:A->T_N), with the ordinary bimodule structure
in the [moving Kronecker construction](2026-10-10-023938-moving-kronecker-cones-and-serre-invariant-kernels.md), section2. Keep right-module conventions. For the automorphism
phi(x)=x, phi(y)=y+x, let A_phi be the bimodule with its usual left
action and right action b dot a=b phi(a). Then

    U(M)=M tensor_A A_phi=M_phi.

Since Q_N=U composed_with C_N, its ordinary bimodule is

    X_N=Y_N tensor_A A_phi=(Y_N)_phi.                   (12)

Thus the LEFT action on X_N is unchanged, while the RIGHT action is
twisted: u dot a=u phi(a), with the expression on the right evaluated
in the old Y_N. In particular its right x-action is unchanged and its
right y-action is the old y-action plus the old x-action. The tensor
in (12) is ordinary because A_phi is free as a left A-module. It
follows that dim_k X_N=4N, and

    Q_N=- tensor_A^L X_N.

The actual functor nilpotence proved in that note, section3 implies

    X_N^(tensor_A^L(N+1))=0 in D(A^e).                 (13)

Indeed evaluate Q_N^(N+1)=0 on the regular right module A. This says
the underlying right-module complex of the displayed bimodule power
is acyclic, hence its underlying vector complex is acyclic and it is
zero also as a derived bimodule. Its N-th power is nonzero, because
otherwise Q_N^N(R_0) would vanish, contrary to its section3.

Define the ordinary split square-zero extension

    R_N=A semidirect X_N,
    (a,u)(b,v)=(ab, a v+u phi(b)),                     (14)

where u,v are written in the untwisted vector space Y_N and its old
actions are used on the right side. Products of two elements of X_N
are zero. The polynomial-space presentation of T_N, together with (12) and (14), gives the complete finite
algebra by polynomial spaces and multiplication, without an expanded
quiver presentation. Its dimension and number of simples are exactly

    dim_k R_N=4N+4,       R_N/rad(R_N)=k times k.        (15)

The simple count follows because X_N is a nilpotent ideal and the
quotient is A, whose semisimple quotient is k times k.

The base A has global dimension one on both sides. Canonical claim2
(the evaluation-cone criterion for a square-zero extension) applies.
Writing its two evaluation cones as K_r and K_l, equation(13) gives

    K_r tensor_A^L X_N^(tensor_A^L(N+1))=0,
    X_N^(tensor_A^L(N+1)) tensor_A^L K_l=0.

Therefore both regular injective dimensions of R_N are finite:

    id(_(R_N) R_N)<infinity,
    id((R_N)_(R_N))<infinity.                          (16)

No numerical value for either injective dimension is asserted, and
the intrinsic exponent N+1 is not substituted for such a value. The
family is a concrete ordinary realization of the moving-kernel
construction, with both finite sides rather than a GSC refutation.

Provenance: root requested this ordinary-family completion after the
moving-kernel note was recorded. The load-bearing extension criterion
is canonical claim2, with proof in
`2026-10-07-094556-square-zero-dual-regular-test.md`; it is used as an
existing result, not independently audited here.
