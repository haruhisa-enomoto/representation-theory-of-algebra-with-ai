# Exterior rank constraints for a rigid stable brick

Date: 2026-10-27 13:32:02 JST
Agent: /root/structural_route; partial-annihilator generalization and numerical applications by /root; promoted by /root
Status: proved/agent; not independently audited or owner-checked.
Scope: a new necessary condition for the commutative Artinian Gorenstein
stable-brick realization route. No universal ARC conclusion or construction
of a counterexample is claimed. No new QPA calculation was needed.

## 1. The statement

Let (R,m,k) be a commutative Artinian local Gorenstein ring, and put
e=dim_k(m/m^2). A coefficient field is not assumed: mixed characteristic
is included. Let M be a nonzero module with no free summand, and let

    ... -> P_1 -> P_0 -> P_-1 -> P_-2 -> ...

be its minimal complete free resolution, with M=coker(P_1->P_0).
Write beta_i=rank_R P_i, for every integer i. Suppose that

    m * stableEnd_R(M)=0,             Ext_R^1(M,M)=0.       (1)

Then there are nonnegative integers c_i, indexed by all integers, such that

    beta_i = sum_{j=0}^e binom(e,j) c_{i-j}.              (2)

More precisely, the graded vector space W=k tensor_R P, with W_i=k tensor
P_i, admits a graded free module structure over the exterior algebra on
e generators of degree +1. The numbers c_i are the numbers of its free
generators in degree i.

The stable-brick assumption stableEnd_R(M)=k implies the first condition
of (1), because radical scalars have nilpotent images in the field k.
Thus (2) applies already to a rigid stable brick; all positive self-Ext
vanishing is not needed for this condition.

## 2. Scalar homotopies become exterior generators

Choose x_1,...,x_e in m whose classes form a k-basis of m/m^2. Write d
for the differential of P, of homological degree -1. The first condition
in (1), and the equivalence between the stable category and the homotopy
category of complete resolutions, supply R-linear homotopies h_a of
degree +1 with

    d h_a + h_a d = x_a id_P.                             (3)

There is no claim yet that these chosen homotopies strictly anticommute.
Nevertheless, h_a^2 and h_a h_b+h_b h_a commute with d. Indeed (3) gives

    d h_a^2 - h_a^2 d = x_a h_a-h_a x_a=0,

and the mixed identity follows in the same way. These are degree +2
chain maps, hence classes in complete self-Ext of cohomological degree -2.

For a commutative Artinian Gorenstein ring, stable duality has Serre shift
-1 with respect to D=Hom_R(-,R). In particular

    D stableHom_R(M,M[-2]) = Ext_R^1(M,M).

This formula remains valid in mixed characteristic: D is the exact
Matlis duality of finite R-modules, since R is its own injective hull of
k. One algebraic derivation starts with

    stableHom_R(X,Y)=Tor_1^R(Tr X,Y),
    D Tor_1^R(Tr X,Y)=Ext_R^1(Tr X,DY),

and uses Tr X stably equal to Omega^-2(DX), then dualizes stable maps.
It yields D stableHom(X,Y)=stableHom(Y,Omega X), the asserted shift.

The second condition in (1) therefore makes both types of degree +2
chain maps nullhomotopic. Since P is minimal, d has entries in m;
every nullhomotopic map reduces to zero modulo m. If H_a is h_a modulo
m, we obtain

    H_a^2=0,          H_a H_b+H_b H_a=0.                 (4)

These identities hold in every characteristic, including characteristic
two. Thus the H_a give an honest exterior-algebra action on W. This
argument kills only the quadratic defects after reduction. It does not
assert a strict Koszul dg action on P over R.

## 3. The linear part of d supplies contractions

Reduce each matrix of d modulo m^2 and expand its entries in the chosen
basis of m/m^2:

    d mod m^2 = sum_a x_a D_a.

Here each D_a is a k-linear operator W_i->W_{i-1}. Reducing (3) modulo
m^2 and comparing coefficients gives

    D_a H_b+H_b D_a = delta_ab id_W.                     (5)

This step uses only the k-vector space m/m^2 and reduction of h_b modulo
m, so no coefficient field or characteristic assumption has entered.
No anticommutation relations between the D_a are asserted or required.

Here is a constructive linear-algebra lemma proving the required
freeness from (4)-(5).

**Lemma.** Suppose a graded vector space W has degree +1 operators H_a
satisfying (4), and degree -1 operators D_a satisfying (5). Then W is
graded free over E=Lambda_k(H_1,...,H_e).

**Proof.** Induct on e. For e=1, replace D=D_1 by D'=D H_1 D. From
DH_1+H_1D=1 and H_1^2=0, one obtains

    (D')^2=0,          D'H_1+H_1D'=1.

For example D^2 commutes with H_1, and
(D H_1 D)^2=D H_1 D^2 H_1 D=0. Put U=ker D'. Then

    W=U direct_sum H_1 U,

and H_1:U->H_1U is an isomorphism with inverse D'. This is the desired
free decomposition for one generator.

For the induction step, D'=D_1 H_1 D_1 anticommutes with every H_b for
b>1. Hence U=ker D' is preserved by those H_b. The projection onto U is
pi=D'H_1, and pi commutes with every H_b for b>1. Define operators on U
by

    D_b^U = pi D_b|_U,       b>1.

For b,c>1, equation (5) gives

    D_b^U H_c+H_c D_b^U=delta_bc id_U.

Induction makes U free over Lambda(H_2,...,H_e), and
W=U direct_sum H_1U identifies W with E tensor_k V for a graded
vector space V. Every graded piece of V is finite-dimensional when
the corresponding pieces of W are. Taking c_i=dim_k V_i proves (2).
This also proves the lemma in characteristic two. End of proof.

## 4. Finite numerical consequences

The criterion is a nonnegative integer convolution, not merely a formal
divisibility statement for a bilateral Laurent series. Any finite window
of known complete Betti ranks can be tested for compatibility with it.

If e>=2 and beta_i<e, the interior binomial coefficients in (2) are all
at least e. Therefore

    c_{i-1}=...=c_{i-e+1}=0,
    beta_i=c_i+c_{i-e}.

The neighboring ranks consequently satisfy

    beta_{i-1}+beta_{i+1} >= e beta_i.                   (6)

In fact three consecutive positive complete Betti ranks cannot all be
strictly less than e. If beta_{i-1}<e as well, its contribution from
c_{i-e} has coefficient e, forcing c_{i-e}=0. Then c_i=beta_i>0 and
beta_{i+1}>=e beta_i>=e.

At i=0, beta_0=mu_R(M), beta_-1=dim_k soc M, and beta_1=mu_R(Omega M).
Thus a candidate with mu_R(M)<e must satisfy the explicit rank test

    dim_k soc M + mu_R(Omega M) >= e mu_R(M).            (7)

This excludes candidates with more than one generator or cogenerator,
so it goes beyond the existing cyclic/cocyclic-orbit exclusion.

The following window consequences were supplied by /root while this
argument was being written. Since beta_i>0, at least one c_s>0 with
i-e<=s<=i. Its entire binomial block occurs in [i-e,i+e], so

    sum_{j=i-e}^{i+e} beta_j >= 2^e,
    max_{i-e<=j<=i+e} beta_j >= binom(e,floor(e/2)).       (8)

Every such window must therefore contain a substantial rank when the
embedding dimension is large. This is a cost for construction, not an
upper bound on permitted size or a universal exclusion.

## 5. Partial scalar annihilators

The following generalization was supplied by /root. It uses exactly the
same homotopy construction, with a smaller chosen independent set.

For an arbitrary nonfree rigid M, let

    J=Ann_R(stableEnd_R(M)),
    r=dim_k((J+m^2)/m^2).

Choose x_1,...,x_r in J whose classes are independent modulo m^2,
and extend their classes to a basis of m/m^2. Equations (3)-(4) are
available for these r generators. Comparing their coefficients in the
linear part of d supplies (5) for a,b<=r, even though no homotopies
have been chosen for the other e-r minimal generators. Hence

    beta_i=sum_{j=0}^r binom(r,j)c_{i-j},                 (9)

with nonnegative integers c_i. All the finite consequences above hold
with r in place of e. In particular they bound how many independent
radical directions can act through projectives on a rigid module.
Equivalently, the central scalar image R/J in stableEnd_R(M) has
embedding dimension e-r. This form applies even when stableEnd(M)
has dimension greater than one; it is useful for measuring how far a
rigid input is from the stable-brick target.

## 6. Application to the recorded 31-dimensional rigid module

This application was supplied by /root, using existing source and finite
data at their recorded status. It is not a new audit or numerical job.
For the Böhmler--Marczinzik module U over A30, those data give

    e=14,       (beta_-1,beta_0,beta_1)=(4,2,3).

The source's rigidity statement is used with its provenance in
`threads/commutative-auslander-reiten/notes/2026-10-27-112403-nonsplit-thickenings-and-universal-extensions.md`.
The source presentation is Böhmler--Marczinzik, arXiv:2608.09701v1,
`Mainfilenew_revised_1_.tex`, lines 885--963.

The first rank is also read from the recorded 4-dimensional minimal top
of DU, and the second from the 2-dimensional minimal top of U. The third
follows from the already computed lengths: Omega U has length
2*30-31=29, Omega^2 U has length 18+40+3=61, and hence its intermediate
minimal free cover has rank (29+61)/30=3. The relevant existing note is
`threads/commutative-auslander-reiten/notes/2026-10-27-122659-universal-extension-graded-support.md`,
with source-independent certificate
`data/commutative-auslander-reiten/quartic-seed-width.json`.

Let r be the dimension of the linear part of the scalar annihilator J
of stableEnd(U). If r>2, (6) with r in place of e gives

    7=4+3 >= 2r,

so r<=3. The same conclusion is automatic if r<=2. Consequently

    edim(A30/J)>=11,             dim_k stableEnd_A30(U)>=12.   (10)

Indeed A30/J embeds as the central scalar image in stableEnd(U), and
a local k-algebra of embedding dimension at least 11 has dimension
at least 12. In particular the original rigid U is far from a stable
brick: no change of its description can make its stable endomorphism
ring equal to k. Changing the module or realization remains permitted.
The finite input here is over F2, and the same bound persists after
field extension by the existing base-change scope of that certificate.

## 7. What remains open

The theorem supplies a new obstruction to the concrete target in
`threads/commutative-auslander-reiten/notes/2026-10-27-131447-two-term-dg-input-and-corner-calibration.md`.
An ordinary realization of its formal two-dimensional stable dg algebra
must now satisfy (2), as well as double centralizer and the all-degree
Tor conditions. The small four- and five-dimensional calibration
algebras in that note are used at their recorded status, without audit.

The exterior action here lives on the residue-field reduction of a
complete resolution. Lifting it to a strict action on P, or extracting a
finite construction of k inside thick(M), is not proved. Even an exact
Koszul reduction has homology annihilated by m, but that alone does not
make k belong to its thick subcategory: a nonzero perfect Koszul complex
over a singular local ring already warns against that implication.

The proposed generation route is precise: if one could prove

    k belongs to thick_stable(R)(M)

for a commutative Artinian Gorenstein stable brick, then an all-positive
self-orthogonal M would be impossible. The class of X for which
stableHom(M,X[n]) vanishes for all sufficiently large n is thick and
contains M under self-orthogonality. It would contain k; but a nonfree M
over a self-injective local ring has an infinite minimal free resolution,
and Ext_R^n(M,k) is nonzero in every nonnegative degree. No generation
implication has been established here.

Thus the completed result is the exterior-freeness theorem and its finite
rank obstructions. Higher coherence and generation remain the exact
missing compatibility in this continuation.
