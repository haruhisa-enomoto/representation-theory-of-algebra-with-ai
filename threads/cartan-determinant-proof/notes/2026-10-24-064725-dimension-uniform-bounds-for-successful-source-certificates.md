# Dimension-uniform bounds for successful source certificates

Date: 2026-10-24T06:47:25+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
The algebra is split basic over an arbitrary field. The bounds below
exist uniformly over fields; no effective numerical formula for the
resolution-length bound is supplied.

There is a function N(D) with this property: if a D-dimensional split
basic algebra A admits a finite multiplicative filtration F with
F^0 A=A, F^1 A=rad A and gr_F A of finite global dimension, then it
admits a source-minor certificate with

    radical weights <= W(D)=ceil(6^(D/2)),
    resolution length <= N(D),
    number of projective summands in degree r <= D^r per simple,
    generator shifts in degree r between 0 and r W(D).

The ordinary source complexes are the minimal A-resolutions with
finitely many contractible projective disks and A-linear coordinate
changes. Their sizes, including stabilization, are bounded by D alone.
This is a completeness bound for certificates when a good filtration
exists, not a construction of a good filtration.

## 1. The classical finiteness mechanism and its arithmetic version

The existence of a dimension-only bound on finite global dimension is
classical: Schofield, *Bounding the global dimension in terms of the
dimension*, Bull. London Math. Soc. 17 (1985), 393–394,
DOI 10.1112/blms/17.4.393. The argument is usually formulated using
upper semicontinuity on varieties of algebra structures. We give the
needed split version directly, including uniformity over fields, using
constant semisimple quotients and relative bar complexes. The proof
below does not use a numerical bound from that paper.

Fix n and nonnegative integers d_ij with

    n + sum_(i,j) d_ij = D.

Let E_Z=Z^n and let J_Z be the E_Z-bimodule with a specified free
rank-d_ij group in the i,j block. Introduce integral coordinate variables
for every Peirce-compatible multiplication J_Z tensor_(E_Z) J_Z -> J_Z.
Extend by the fixed multiplication and action of E_Z. Impose the finite
polynomial equations for associativity and for every D-fold product of
J_Z-basis elements to be zero. Their affine scheme X is of finite type
over Z and hence Noetherian.

Every field-valued point of X gives a D-dimensional split basic algebra
with radical exactly J: the ideal J is nilpotent, and the quotient E is
split semisimple. Conversely, every split basic D-dimensional algebra
with the specified Peirce dimensions gives a point after choosing its
primitive idempotents and bases of the radical blocks. Its radical
satisfies J^D=0. There are only finitely many possible n and d_ij for
fixed D.

Over X consider the normalized relative bar complex computing
Tor^A(E,E). Its term in homological degree r is

    C_r = J tensor_E ... tensor_E J  (r factors),
    C_0 = E.

These are finite free modules over the coordinate ring, with ranks
determined by the d_ij. After tensoring the usual relative projective
bar resolution with E, the end action terms vanish; the differential
is the alternating sum of adjacent multiplications. Its matrices have
polynomial entries in the structure constants. Every field-valued
specialization computes the stated Tor groups, since E=k^n is separable
and the bar terms before tensoring are projective A-modules.

For g>=0 let U_g be the locus where the homology in degree g+1 vanishes.
It is open. Indeed, if c is the rank of C_(g+1), its field-valued condition
is

    rank(d_(g+1)) + rank(d_(g+2)) = c.

The inequality <=c is automatic because consecutive maps compose to
zero. The opposite inequality is a finite union of intersections of
nonvanishing-minor conditions, and so is open.

At a field-valued point,

    Tor_(g+1)^A(E,E)=0  iff  gldim A<=g.

For this equivalence take minimal projective resolutions of the simple
modules. Tensoring with E kills all differentials and detects every
projective generator; zero Tor in one degree means every resolution
has already terminated. Thus U_g is contained in U_(g+1). Noetherianity
of X implies that this increasing sequence of open subsets stabilizes.
Consequently there is an integer N_X such that every field-valued point
of finite global dimension belongs to U_(N_X).

Taking the maximum over the finitely many Peirce dimension patterns
gives N(D), simultaneously for all fields and characteristics. It is
harmless to replace it by max_(d<=D) N(d) when a monotone function is
wanted. The argument does not produce a numerical stabilization index.
One observed equality U_g=U_(g+1) alone would not certify all subsequent
equalities; no stopping algorithm is inferred from it.

## 2. Bound all projective terms and internal shifts

Let B be a D-dimensional split basic positively graded algebra with
B_0=E and all radical basis weights at most W. Suppose gldim B is
finite. Section 1 gives gldim B<=N(D).

Resolve a simple S_i in internal degree zero by a minimal graded
projective resolution P_*. Let b_r be the total number of indecomposable
projective summands in P_r. Then

    b_0=1,    dim_k P_r<=D b_r,
    b_(r+1)<=dim_k ker(P_r->P_(r-1))<=dim_k P_r.

The same bound at r=0 uses the augmentation P_0->S_i. Hence b_r<=D^r.

The generator shifts are bounded as well. The generators of P_0 have
degree zero. If every generator of P_(r-1) has degree at most (r-1)W,
then every nonzero homogeneous vector of that projective has degree at
most rW. Its kernel is a graded submodule, so a homogeneous basis of
the kernel's top can be chosen in degrees between zero and rW. These
are the generator shifts of P_r. Induction proves the claimed bound.

These estimates bound the entire finite resolution for every simple,
not only its Euler class. Their roughness is intentional; no practical
search is proposed using D^N(D).

## 3. Apply the bounds to source certificates

Suppose A has one good finite filtration F. Claim 88's weight compression,
applied with a fixed semisimple complement and Peirce-adapted basis,
gives another filtration G whose radical weights are at most W(D),
and an ungraded E-algebra isomorphism

    gr_G A ~= gr_F A.

Thus B=gr_G A has finite global dimension. Its graded minimal simple
resolutions satisfy Section 2. By Claim 81, each lifts strictly to a
filtered projective A-resolution with the same summands and shifts.
Every underlying source resolution decomposes as its ordinary minimal
resolution plus finitely many projective disks. Choosing that ordinary
isomorphism supplies the coordinate changes in Claim 87.

Strictness says that each augmented differential preserves its scalar
rank under associated grading. Therefore at least one full-rank minor
survives. It has nonzero source determinant and zero total weight gap.
Together with the multiplication and differential inequalities these
are exactly the finite source-minor certificates of Claim 87. All their
projective terms and weights satisfy the displayed bounds.

If gamma_r counts disks in degrees r,r-1, the nonnegative equality

    beta_r^B = beta_r^A + gamma_r + gamma_(r+1)

bounds every gamma_r by the corresponding adjacent B-Betti multiplicity.
In particular the total number of disks per simple is at most
sum_(r=0)^(N(D)) D^r. Disk generator coordinates need not be filtered in
the original direct-sum decomposition; Claim 87 allows A-linear shears.

This is a source certificate bound conditional only on existence of a
good filtration. The argument does not assume the original arbitrary
filtration is good, that its defects are perfect, or that a chosen
coordinate system realizes the bound without changing basis.

## 4. Consequences and the remaining existence problem

Over a fixed finite field there are finitely many radical bases and,
with the bounds above, finitely many candidate source coordinates,
projective multiplicities, weights and shifts. If a numerical N(D) were
supplied, this would be a terminating exhaustive decision procedure for
the existence of a good filtration at that dimension. The present
Noetherian argument does not supply that numerical input or claim an
effective general decision procedure.

Over an algebraically closed field, good-filtration existence is a
constructible condition on each fixed Peirce structure space. To see
this, enumerate the finitely many weight assignments bounded by W(D),
introduce an invertible Peirce basis-change matrix, impose multiplicativity
by setting the forbidden structure coefficients to zero, and retain the
structure coefficients of weight gap zero. Finite global dimension of
the resulting graded algebra is the open Tor-vanishing condition in
Section 1 at N(D). Projection from this finite-type incidence space
has constructible image. The union over the finitely many assignments
is still constructible. This statement concerns algebraically closed
points; it does not assert descent of the chosen basis to every
nonclosed ground field.

Neither Noetherianity nor constructibility proves that this locus
contains every finite-global-dimension source. The same argument applies
to many open conditions that can be empty on every positive-weight
boundary of a particular orbit. The universal task is still nonemptiness
of a successful certificate for each source, not the mere existence of
some dimension-dependent upper bound on successful certificate sizes.

Earlier route descriptions said that certificate lengths and stabilization
sizes were uncontrolled. The precise present statement is that uniform
non-effective bounds exist, while an explicit bound and a universal
existence construction have not been supplied. This distinction prevents
unbounded certificate size from being treated as an independent logical
obstruction to the grading route.

Bibliographic locator for the classical context: the local source
`references/items/arxiv/1209.2093v1/source/Happel-Zacharia-global.tex`,
lines 802–813, attributes the dimension-bound theorem to Schofield;
lines 1372–1374 give its bibliographic reference. That survey locator is
for attribution. The arithmetic split proof and certificate bounds are
constructed in Sections 1–3 above; they are not asserted to be new
versions of Schofield's theorem.

No computation or data output is used.

## Canonical implications

Claim 95 bounds every successful certificate by source dimension alone,
uniformly over fields, at the level of existence. It corrects the active
map's former unqualified statement that sizes are not bounded from source
data. The missing inputs are a universal existence theorem and an explicit
numerical bound; the Noetherian argument supplies neither. Claims 87 and
88 remain independently useful local and all-fibre mechanisms.
