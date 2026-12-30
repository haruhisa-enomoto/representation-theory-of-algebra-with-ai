# Quadratic endomorphism bounds for brick-finite radical-square-zero algebras

Date: 2026-09-29T07:34:25+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statement

Let A be a nonzero basic finite-dimensional algebra over an algebraically
closed field k of arbitrary characteristic. Use finite-dimensional left
modules. Suppose A is brick-finite and J=rad A satisfies J^2=0. Then there
is an explicit real constant kappa_A>0 such that every A-module M satisfies

    dim_k End_A(M) >= kappa_A (dim_k M)^2.                 (1)

This includes representation-infinite A. No projective or injective
dimension restriction is imposed on M.

Here is one constant. Let Q be the Gabriel quiver, with n vertices and
a arrows, counting loops and parallel arrows. Form its separated quiver
Q^s with vertices i^+,i^- and arrows i^+ -> j^- for arrows i -> j of Q.
For each choice sigma of exactly one of i^+,i^- at every i, let Q_sigma
be the full subquiver on the chosen vertices. All these quivers are
disjoint unions of Dynkin quivers. Put

    L_sigma = sum_Y (dim_k Y)^2,
    L       = max_sigma L_sigma,                         (2)

where Y ranges over the indecomposable representations of Q_sigma, up
to isomorphism. The sums and maximum are finite, and L>0. One may take

    kappa_A = [2 sqrt(L)+(2+a L) sqrt(n)]^(-2).            (3)

The argument supplies another class of corners to which
[Claim 58](../CLAIMS.md#58-corner-endomorphisms-control-deleted-top-and-socle-multiplicities)
applies. It does not establish (1) for arbitrary brick-finite algebras.

## The finite hereditary pieces

The radical-square-zero finiteness criterion of Adachi, in Aoki's form,
says that A is tau-tilting finite exactly when every single subquiver of
Q^s has Dynkin underlying graph. Together with the brick-finite and
tau-tilting-finite equivalence, this gives the assertion about Q_sigma.
For the exact source, see Aoki, arXiv:1803.03795v2, Corollary
`tau-tilt-finite`, source lines 2089--2148, and the existing
[source record](../SOURCES.md#aoki-sign). Aoki works with right modules
over arbitrary fields. Over our algebraically closed field the valued
graphs reduce to the ordinary simply laced Dynkin graphs. Passing to
the opposite algebra reverses arrows and interchanges the two copies
in the separated quiver, preserving this criterion for left modules.

For any representation X of Q_sigma, write X as a direct sum of
indecomposables Y with multiplicities m_Y. Its endomorphism space
contains the diagonal matrix blocks on these summands. Therefore

    dim End(X) >= sum_Y m_Y^2,
    (dim X)^2 = (sum_Y m_Y dim Y)^2
              <= L_sigma sum_Y m_Y^2.

Writing kappa=1/L, we obtain the uniform estimate

    dim End_{kQ_sigma}(X) >= kappa (dim X)^2              (4)

for every choice of sigma and every representation X of Q_sigma.

## Endomorphisms and overlapping top and radical

Let R=JM and choose a vector-space complement T of R in M that is
compatible with the primitive idempotents. Both R and M/R are
semisimple. Set

    t_i=dim e_i T,       r_i=dim e_i R,
    d=dim M,            H=dim End_A(M).

The arrow maps take T_i into R_j and kill R. They define a
representation X of Q^s with spaces T_i at i^+ and R_i at i^-.

Every A-endomorphism preserves R. Relative to M=T direct-sum R, its
diagonal blocks form an endomorphism of X; its blocks T_i -> R_i
are arbitrary; and all blocks R_i -> T_i vanish. Conversely, these
conditions describe an A-endomorphism: the diagonal blocks commute
with all arrow maps, while the T_i -> R_i blocks commute automatically
because J kills R and maps M into R. Consequently

    H = dim End_{kQ^s}(X) + sum_i t_i r_i.                (5)

At each original vertex, retain whichever of T_i and R_i has larger
dimension, breaking ties arbitrarily. This defines a choice sigma.
Let X_sigma be the restriction to the retained vertices and put

    b=sum_i min(t_i,r_i).

Thus dim X_sigma=d-b. Since min(t_i,r_i)^2<=t_i r_i,
Cauchy--Schwarz and (5) give

    b <= sqrt(n sum_i t_i r_i) <= sqrt(n H).              (6)

## The cost of restoring the deleted spaces

Extend an endomorphism of X_sigma by zero on the deleted vertex
spaces. It already commutes with arrows whose endpoints are both
retained or both deleted. For an arrow crossing between the two sets,
commutation imposes at most the product of the endpoint dimensions
linear equations on the extended endomorphism.

At least one endpoint is deleted. Its dimension is at most b, and the
other endpoint has dimension at most d. There are a arrows, so the
total number of additional equations is at most a d b. The common
kernel of these equations embeds in End_{kQ^s}(X). It follows that

    dim End_{kQ_sigma}(X_sigma)
       <= dim End_{kQ^s}(X)+a d b
       <= H+a d b.                                      (7)

Combining (4) and (7),

    kappa (d-b)^2 <= H+a d b.

Taking square roots and using the elementary inequality
sqrt(uv)<=u/2+v/2 for nonnegative u,v yields

    d <= b+kappa^(-1/2) sqrt(H)+sqrt((a/kappa) d b)
      <= b+kappa^(-1/2) sqrt(H)+d/2+(a/(2 kappa)) b.

Now use (6):

    d <= 2 kappa^(-1/2) sqrt(H)+(2+a/kappa) b
      <= [2 sqrt(L)+(2+a L) sqrt(n)] sqrt(H).

This proves (1) with (3). The proof also covers a=0 and M=0. It uses
only vector-space dimension inequalities and the stated finiteness
criterion, so it is valid in arbitrary characteristic.

## Canonical implications

Claim 58's quantitative corner comparison and finite-wide-generator
consequence now apply whenever the corner is brick-finite with radical
square zero. The
[central and socle reduction theorem](2026-09-29-045150-central-and-socle-reductions-for-endomorphism-bounds.md)
also propagates this bound to any algebra that reduces to such an
algebra by the specified central nilpotent and projective-injective
socle quotients, with explicit transferred constants.

This is an endomorphism estimate for all modules, rather than a new
resolution of a brick conjecture for radical-square-zero algebras.
Enomoto's conjecture for that class is already recorded in
[brick-semibrick-bicompact:63](../../brick-semibrick-bicompact/CLAIMS.md#63-enomotos-conjecture-holds-for-radical-square-zero-algebras).
The bound for a general brick-finite corner remains open here.
The finite-size semibrick goal is also unresolved: the estimate alone
does not exclude proportional growth of the deleted top and socle.

No module computation or data artifact was used or produced.
