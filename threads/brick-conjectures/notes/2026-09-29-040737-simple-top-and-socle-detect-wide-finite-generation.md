# Simple top and socle detect wide finite generation

Date: 2026-09-29T04:07:37+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## The test and the witnesses

Let A be finite-dimensional over an algebraically closed field k of
arbitrary characteristic. Use finite left modules. Fix a nonempty
finite semibrick S={B_1,...,B_r}, and put

    W=Filt_A(S),       B=direct-sum_i B_i,
    b=min_i dim_k B_i,
    h_in(M)=dim_k Hom_A(B,M),
    h_out(M)=dim_k Hom_A(M,B).

Top, socle and Loewy length below are intrinsic to W unless labelled
ambient. They can differ from the corresponding A-module notions.

**Theorem.** The following conditions are equivalent:

1. W has a finite intrinsic projective generator.
2. Dimensions of the objects M in W with h_in(M)=h_out(M)=1
   are bounded.
3. There is a constant c>0 such that every M in W satisfies

       dim M<=c min(h_in(M),h_out(M)).                       (1)

These are also equivalent to functorial finiteness, covariant
finiteness, contravariant finiteness, or finite generation of W,
by the individual-wide criterion in Claim 59.

If these conditions fail, then for every q>=1 there is an M_q in W
with simple intrinsic top and simple intrinsic socle, intrinsic
Loewy length q, and

    h_in(M_q)=h_out(M_q)=1,
    dim M_q>=b q,
    dim End_A(M_q)<=dim M_q/b.                              (2)

After passing to a sequence of unbounded q, the intrinsic top and
socle types can both be fixed. These modules are indecomposable.
They are not asserted to be ordinary bricks.

Thus failure of finite generation has witnesses with two fixed Hom
dimensions and a linear upper bound on the endomorphism dimension.
Any finite-valued dimension bound in terms of these two Hom
dimensions, even one weaker than (1), would exclude that failure.

## Construction over the complete basic model

Use the exact complete model of a finite-semibrick category recorded in
Four-target Claim 118 and its
[realization proof](../../brick-semibrick-bicompact/notes/2026-09-09-005250-canonical-length-parts-have-complete-algebra-models.md).
After taking the opposite if necessary, write

    W equivalent to fl(Gamma),
    Gamma/J=k^r,
    Gamma=inverse-limit_q Gamma/J^q,
    dim_k Gamma/J^q<infinity.

Here fl(Gamma) denotes finite radical-nilpotent left modules.
The equivalence is k-linear and exact; the i-th simple goes to B_i.
It identifies intrinsic radicals, socles and Hom spaces. In particular,
the two Hom dimensions above equal the total multiplicities in the
intrinsic socle and top, respectively.

If Gamma is finite-dimensional, its finite projective generator
transports to one of W. Thus when W lacks such a generator, Gamma
is infinite-dimensional. In that case J^(q-1)/J^q is nonzero for
every q>=1. Indeed equality of two consecutive radical powers would
force that power into every later one; separatedness would make it
zero, and the finite-dimensional radical quotients would then make
Gamma finite-dimensional.

Set R_q=Gamma/J^q. Choose primitive idempotents e_i,e_j and a nonzero

    v in e_j rad(R_q)^(q-1)e_i.

For q=1 this means a nonzero primitive idempotent. Choose a k-linear
functional lambda:R_q e_i -> k supported on e_j R_q e_i and satisfying
lambda(v)!=0. There is an R_q-linear map

    phi:R_q e_i -> D(e_j R_q),
    phi(x)(y)=lambda(yx)       for y in e_j R_q.             (3)

Let X_q be its image. It is a nonzero quotient of the indecomposable
projective R_q e_i, so its top is the i-th simple. It is a nonzero
submodule of the indecomposable injective D(e_j R_q), whose simple
socle is essential, so its socle is the j-th simple.

Furthermore phi(v)(e_j)=lambda(v)!=0. Since v is in the (q-1)-st
radical power of R_q e_i, the (q-1)-st radical power of X_q is
nonzero. Its q-th radical power is zero. Hence X_q has Loewy
length exactly q. Its image M_q in W has the same intrinsic
Loewy length and simple top and socle.

Let ell_q be the Gamma-length of X_q. Basicness gives
ell_q=dim_k X_q. Every endomorphism of X_q is determined by the
image of its cyclic generator, giving an injection of vector spaces

    End_Gamma(X_q) -> e_i X_q.

Consequently dim End_A(M_q)<=ell_q. Exactness of the equivalence gives

    dim_A M_q=sum_t [X_q:S_t] dim_A B_t>=b ell_q>=b q.

This proves (2). There are only r^2 choices for (i,j), so at least
one fixed pair occurs along unbounded values of q.

## The finite direction

Suppose W has a finite intrinsic projective generator, and let
P_i and I_i be its indecomposable projective covers and injective
envelopes for B_i. For any M in W, a projective cover and an
injective envelope give, in the ambient A-category,

    dim M<=sum_i (dim P_i) dim Hom_A(M,B_i),
    dim M<=sum_i (dim I_i) dim Hom_A(B_i,M).

Taking c to be the maximum of the finitely many dimensions of the
P_i and I_i proves (1). Condition 3 implies condition 2 immediately.
The witnesses (2) prove that condition 2 implies condition 1.

The restriction to objects with simple top and simple socle is
essential to the stated test: bounded numbers of simple types alone
would not bound their multiplicities.

## A quantitative consequence for corners

Suppose A is basic, D=dim A, e is a nonzero vertex idempotent sum,
and C=eAe satisfies

    dim End_C(X)>=kappa (dim X)^2       for every finite C-module X, (4)

with kappa>0. Suppose every B_i has no ambient top or socle at
the deleted vertices. Equivalently S is Hom-orthogonal in both
directions to every ordinary simple killed by e.

**Corollary.** W has a finite intrinsic projective generator.
Every indecomposable intrinsic projective cover P_i, and dually
every intrinsic injective envelope I_i, satisfies

    dim_A P_i<=D^2/(kappa b),     dim_A I_i<=D^2/(kappa b).   (5)

To prove this, the two Hom vanishings propagate along S-filtrations.
Every M in W therefore has delta_e(M)=0 in the notation of
Claim 58. It is the intermediate extension of eM, so

    End_A(M)=End_C(eM),           dim_A M<=D dim_C(eM).

For a hypothetical sequence (2), condition (4) would give

    kappa (dim_A M_q)^2/D^2
       <=dim End_A(M_q)<=dim_A M_q/b,

hence dim_A M_q<=D^2/(kappa b), contradicting its unbounded
dimensions. This proves finite generation.

In its now finite basic model, each intrinsic P_i is cyclic,
so the same endomorphism upper bound applies to P_i. Each
intrinsic I_i is cocyclic, and duality gives that bound as well.
The same inequalities prove (5). In particular, a basic projective
generator has dimension at most r D^2/(kappa b).

Claim 58 supplies (4) when C is representation-finite, with
kappa=1/sum_X(dim X)^2 over its indecomposable classes, and when
C is a product of local algebras C_j, with
kappa=1/sum_j(dim C_j)^2. No quadratic endomorphism estimate for
an arbitrary brick-finite corner is being assumed.

## The remaining case under finite-size uniqueness

Under U(A), Claim 59 reduces P(A) to finite generation for finite
maximal semibricks. The theorem makes an equivalent test: for each
such S, bound the dimensions of its filtered modules having one
intrinsic simple top and one intrinsic simple socle. A bound on
dimensions of the bricks B_i themselves would not give this bound.

Take a minimal counterexample to U(A) => brick-finiteness as in
Claim 17, so every proper quotient and proper vertex corner is
brick-finite. If P(A) fails, choose a finite maximal S whose W
has no finite generator. Then:

- S has at most n-1 members, and none is an ordinary A-simple.
- The union of its ambient top and socle supports is all vertices.
- W is faithful as a category: the intersection of annihilators
  of all its objects is zero.
- The fixed-top, fixed-socle sequence in (2) exists, while its
  complete model retains the non-PI restrictions of Claim 59.

For the first extra assertion, if W contained an ordinary simple
S_i, it would contain all modules supported at i. Four-target
Claim 129 identifies W with the inverse image of a wide category
in the complementary corner and preserves functorial finiteness.
Brick-finiteness of that proper corner would make W functorially
finite, a contradiction. Maximality gives the full top--socle
support assertion, since an ordinary simple at a missing vertex
could otherwise be added to S.

For faithfulness, a nonzero common annihilator I would realize W
as a wide subcategory of mod(A/I). That quotient is brick-finite,
so W has a finite intrinsic projective generator, again a
contradiction. The latter property is intrinsic and gives ambient
functorial finiteness by Claim 59.

These statements concern the branch P(A) fails. A counterexample
with P(A) true would remain in the separate all-wide conjecture.
The sequence (2) does not resolve either branch: its members
need not be bricks, and the required Hom-dimension bound has not
been obtained from maximality.

## Canonical implications

Strengthen Claim 59 by the simple-top/simple-socle test and its
unbounded witnesses, retaining the precise distinction from ordinary
bricks. Strengthen Claim 58 by the quantitative finite-generator
consequence (5). The corner exclusion of ordinary simples uses the
existing Four-target Claim 129; it is not a new corner theorem.
The full goal remains open. No computation or data file was produced.
