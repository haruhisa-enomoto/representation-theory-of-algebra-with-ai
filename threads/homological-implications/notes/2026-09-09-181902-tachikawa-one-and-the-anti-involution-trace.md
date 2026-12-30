# Tachikawa I: the anti-involution flip and its coefficient obstruction

Date: 2026-09-09T18:19:02+09:00
Agent: /root/fresh_gsc_route; independent audit by /root/fresh_arc_route and /root
Status: proved/agent; the symbolic mechanism was independently checked by /root and /root/fresh_arc_route, and /root read the full proof

This is a bounded test of a proof mechanism for Tachikawa I. It uses the
canonical module DA, its dimension equality with A, and the identification
of the two sides by an anti-involution. It does not prove Tachikawa I in
general or assert publication novelty for the necessary inequality below.

## 1. Checked starting boundaries

Tachikawa I asks whether Ext_A^i(DA,A)=0 for every i>0 forces a
finite-dimensional algebra A to be selfinjective. Modules are left unless
a side is explicitly given.

The hypothesis is self-dual:

    Ext_A^i(DA,A) = Ext_(Aop)^i(DA,A).

If either selfinjective dimension is finite and positive, its highest
Ext group here is nonzero, by ordinary finite-pd top-Ext detection on
the appropriate side. Thus a nonselfinjective counterexample necessarily
has both selfinjective dimensions infinite. This is already recorded in
`threads/gorenstein-symmetry-proof/CLAIMS.md`, claim 11. Its finite-id
route cannot supply a new attack.

The fixed implication ARC(A)=>TC1(A) is recorded in HI claim 11. The
NC relation is universal and can change the algebra; HI claim 27 must
not be used as a fixed NC(A)=>TC1(A) implication. The SGI-resolution
chain in HI claim 51 also has an algebra-changing middle step.

The positive graded commutative theorem has an exact local primary
source: Justin Lyle, Jonathan Montano and Keri Sather-Wagstaff,
*Exterior powers and Tor-persistence*, arXiv:2007.09174v4, published
in Journal of Pure and Applied Algebra 226 (2022), article 106890,
DOI 10.1016/j.jpaa.2021.106890. The file
`references/items/arxiv/2007.09174v4/source/JPAA.tex`, lines 505--579,
gives the Hilbert and exterior-square calculation; lines 584--604
give its numerical consequence, and lines 638--654 give the
commutative graded Tachikawa consequence. Their standing
commutativity assumption is explicit at lines 408--409. Catalog
lookup preceded discovery, and the arXiv identity was checked at
https://arxiv.org/abs/2007.09174.

The test below asks exactly what survives of that mechanism for a
noncommutative algebra with an anti-involution.

## 2. A balanced flip exists with an anti-involution

Let A be a finite-dimensional positively graded algebra with A_0=k.
Thus A is split local and J=A_(>0). Let sigma be a degree-preserving
k-linear anti-involution of A, and assume char(k) is not two. For a
left A-module M, let M^sigma be its underlying vector space made a
right module by

    m.a=sigma(a)m.

Take a minimal graded left projective resolution P of M, in
homological degrees i>=0. The total tensor complex

    C=P^sigma tensor_A P

computes Tor_A(M^sigma,M). It has an involution

    tau(p tensor q)=(-1)^(ij) q tensor p,
    p in P_i, q in P_j.                              (1)

This is well-defined on balanced tensors: flipping
sigma(a)p tensor q and p tensor a q gives, with the same sign,
q tensor sigma(a)p and a q tensor p; these agree because the right
action of sigma(a) on q is a q. The ordinary homological tensor
sign verifies that tau commutes with the differential. No sign
depending on the internal grading is used.

Since two is invertible, C is the direct sum of its plus and minus
eigenspace complexes. Their cohomology is the corresponding
eigenspace decomposition of Tor. They are complexes of graded
k-vector spaces; no unproved A-module structure on the eigenspaces
is required.

Write

    h(t)=H_A(t),       f(t)=H_M(t),
    a_sigma(t)=H_(A,sigma=+1)(t)-H_(A,sigma=-1)(t),
    p(t,z)=sum_(i,d) beta_(i,d) t^d z^i.

All signed traces here mean integer differences of eigenspace
dimensions, including in positive characteristic. They are not
merely field-valued traces reduced modulo the characteristic.

Suppose Tor_i^A(M^sigma,M)=0 for all i>0, and put
N=M^sigma tensor_A M. Then

    H_N(t)=f(t)^2/h(t),                              (2)
    H_(N,+)(t)-H_(N,-)(t)
       =a_sigma(t) f(t^2)/h(t^2).                   (3)

To prove (2), a pair of free generators of degrees d,e in P_i,P_j
contributes h(t)t^(d+e) to its tensor block. Taking the Euler sum
gives h(t)p(t,-1)^2, and h(t)p(t,-1)=f(t).

For (3), all pairs with i!=j are exchanged and contribute zero to
the signed trace. Inside P_i^sigma tensor_A P_i, distinct free
generators are again paired. A single generator of internal degree
d contributes (-1)^i t^(2d) a_sigma(t): on its coefficient A, the
flip is precisely sigma. Its total homological degree is 2i, so
the ordinary Euler sign is positive. Therefore the trace Euler
sum is a_sigma(t)p(t^2,-1), proving (3).

Both Euler sums are legitimate without a finite resolution. A
minimal graded resolution has its degree-i generators in degrees
at least indeg(M)+i, so every fixed internal degree sees only a
finite complex. The identities first hold as formal Laurent
series, and the displayed equalities with finite Hilbert
polynomials make evaluation at t=1 legitimate; h(1)>0.

## 3. The canonical module gives a necessary type bound

Take M=DA with its natural dual grading. There is a right-module
isomorphism M^sigma -> D(_A A), given by f |-> f composed with sigma.
Indeed it sends the right action f.a=sigma(a)f to the usual right
dual action. Consequently

    D Tor_i^A(M^sigma,M) ~= Ext_A^i(DA,A)

as graded k-vector spaces after this identification. More explicitly,
graded tensor-Hom duality identifies the left side with
Ext_A^i(M,D(M^sigma)); the degree-preserving left-module isomorphism
D(M^sigma)->A sends the evaluation functional ev_x to sigma(x).
Indeed a.ev_x=ev_(x sigma(a)). Here (DV)_d=D(V_(-d)), and graded
Ext includes the direct sum of all internal shifts. Its degree-d
part is dual to degree-minus-d Tor. Ungraded positive Ext vanishing
therefore gives exactly the Tor vanishing required above. No
additional untwisted bimodule identification is asserted. Also
dim_k M=dim_k A.

Evaluating (2)--(3) at t=1 yields

    dim_k N=dim_k A,
    dim_k N^- = dim_k A^-,
    dim_k N^+ = dim_k A^+.                          (4)

Let s=dim_k(M/JM)=dim_k soc(A_A). The anti-involution identifies
the left and right socles, so this is also the left socle
dimension. The canonical epimorphism

    N -> (M/JM) tensor_k (M/JM)

commutes with tau. Passing to either eigenspace is exact,
because two is invertible. The target minus and plus eigenspaces
have dimensions binomial(s,2) and binomial(s+1,2), respectively.
Thus every algebra in this scope satisfying the Tachikawa vanishing
must satisfy

    binomial(s,2)   <= dim_k A^-,
    binomial(s+1,2) <= dim_k A^+,
    s^2            <= dim_k A.                      (5)

The last inequality also follows directly from the full top
quotient and dim N=dim A. The plus-eigenspace refinement was
suggested by /root and independently verified here.

In particular the following sufficient criterion is proved:
if s>=2 and binomial(s,2)>dim_k A^-, then some positive
Ext_A^i(DA,A) is nonzero. If s=1, A is already selfinjective:
the injective cogenerator DA has simple top, hence is cyclic,
and its dimension equals that of the local regular module A.

When sigma is the identity, A is commutative, A^-=0 and (5)
forces s=1. This recovers exactly the known commutative graded
mechanism above. For general sigma, (4) has a coefficient-space
term dim A^- which cannot be discarded.

## 4. The extra term is present even for a projective canonical module

Let

    A=k<x,y>/(x^2,y^2,xy+yx),       char(k)!=2,

with deg x=deg y=1. This is the four-dimensional exterior algebra
on two generators, with basis 1,x,y,xy. Define the anti-involution
sigma by sigma(x)=x, sigma(y)=y and reversing products. Then

    sigma(xy)=yx=-xy,
    h(t)=1+2t+t^2,
    a_sigma(t)=1+2t-t^2,
    dim A^-=1.

A is Frobenius, as the coefficient-of-xy pairing is nondegenerate.
As a graded left module DA is free on the degree-minus-two
generator u=(xy)*. For example xu=-y*, yu=x*, and (xy)u=1*,
so these four images span DA. Thus the Tor vanishing in this
example is automatic and no conjecture is being assumed.

The tensor N=(DA)^sigma tensor_A DA is a copy of A shifted
to degrees -4 through -2. On the coefficient A of the single
free generator u tensor u, tau is sigma. Hence

    H_(N,-)(t)=t^(-2),       dim N^-=1.

This also follows from (2)--(3), since
f(t)=1+2t^(-1)+t^(-2)=t^(-2)h(t).

Therefore a proposed noncommutative extension asserting that the
antisymmetric tensor part must vanish under canonical Tor
vanishing is false, even when DA is projective. Its failure
comes from the anti-involution on A itself, not a homological
defect. It would be incorrect to call N^- an ordinary exterior
square over the noncommutative algebra and silently erase this
coefficient contribution.

## 5. Precise remaining gap

The signed-flip construction is a genuine additional operation,
not a restatement of Ext vanishing. It yields (2)--(5) and an
exact obstruction to transferring the commutative proof unchanged.
It does not establish s=1 when dim A^- is large enough to allow
(5). Eliminating or controlling that antisymmetric coefficient
space needs another argument. A general algebra need not have
the positive grading or anti-involution assumed here at all.

No nonselfinjective TC1 witness is produced, no universal
Tachikawa assertion is resolved, and no new edge in the classical
implication graph is claimed. No computation engine or data files were used.

## Canonical implications

HI claim 90 records the two eigenspace bounds at the stated positive
grading and anti-involution scope. The independent audits checked
balancing, tensor signs, formal-series convergence and graded duality.
The graded commutative case is already covered by the identified
literature. The noncommutative coefficient contribution remains, so
there is no further classical resolution.
