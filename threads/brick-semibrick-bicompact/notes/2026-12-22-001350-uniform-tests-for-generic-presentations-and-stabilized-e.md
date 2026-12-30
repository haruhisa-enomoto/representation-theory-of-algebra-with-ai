# Uniform tests for generic presentations and stabilized E

Date: 2026-12-22T00:13:50+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be any finite-dimensional algebra over an algebraically
closed field k. Use [the stabilized E-pairing](2026-12-22-001014-integrality-of-the-stable-e-pairing-and-descent-of-tameness.md)
E∞, obtained from independent generic presentations, and the
[fixed-test notation](2026-12-21-233610-testing-rigidity-in-the-limit-by-fixed-modules.md)
c_d,b_d,M_d,N_d,g_d,s_d,H_g,B_g. Thus |Z| is the k-dimension
of Z, D=max(1,dim A) and

    c_d(Z)=hom(M_d,Z),     b_d(Z)=hom(Z,N_d),
    c_d(Z)−b_d(Z)=g_d[Z],  H_g(Z)=max_{U⊆Z} g[U],  B_g=H_g−g.

For a presentation of class g, c_d≥H_g and b_d≥B_g. Put

    δ(d) = sup_{Z≠0} (c_d(Z)−H_g(Z))/|Z|.

Unlike the earlier Δ, this does not divide by the size of d.
All presentations, including those with common projective
terms, are allowed.

## Moving tests without a finiteness hypothesis

For two maps of classes g,h we have

    0 ≤ e(d,u)−E∞(g,h) ≤ D(s_u δ(d)+s_d δ(u)),
    δ(d) ≤ 4D² √e(d,d).                                         (1)

Here e(d,u)=hom(M_u,N_d). In particular any sequence with
subquadratic self dimensions has the canonical profile at
every limiting direction and converges uniformly after dividing
the fixed Hom tests by their own dimension and the presentation
size. The mixed dimensions converge after scaling to E∞ if
both sequences have this property. The lower bound on e(d,d)
uses E∞ even when E(g,g) does not scale linearly.

There is a second conclusion, valid for all real x,y. If Z
is a nonzero module all of whose nonzero quotients have positive
y-weight, let η_y(Z) be their least weight. Then

    E∞(x,y) ≥ η_y(Z) B_x(Z) / |Z|³.                             (2)

In particular

    E∞(x,y)=0  ⇒  T_y ⊆ T_x⁺.

For an E-tame algebra the converse holds for every pair of real
weights. Thus the zero criterion of [Claim 144](../CLAIMS.md#144-the-real-e-pairing)
holds under E-tameness already. Conversely the criterion on
all pairs implies E-tameness by the diagonal test.

## Fixed-module saturation

For any integral g and fixed Z,

    H_g(Z) = min_{m≥1, [d]=mg} c_d(Z)/m,
    B_g(Z) = min_{m≥1, [d]=mg} b_d(Z)/m.                         (3)

This is the presentation formula of
[Fei, Tropical F-polynomials and General Presentations](https://arxiv.org/abs/1911.10513v6),
source tropical-F-general-P-2-15-2023.tex lines 234–241 and
742–750. We include a proof valid in the present field conventions.
The linear algebra is the blow-up rank method and the second
Wong sequence, also used in the
[continuous rank argument](2026-12-20-083200-an-exact-rank-criterion-in-a-continuous-factor.md).

Fix terms P⁻,P⁰ of difference g. The minimum kernel dimension at
size m, divided by m, is an integer by the one-variable case of
the independent substitutions in the stabilization proof.
Consequently it is minimized at some m. Take a map attaining
this minimum. Write L for the space of all induced linear maps
Hom(P⁰ᵐ,Z)→Hom(P⁻ᵐ,Z) and T for the chosen one. Every block
matrix of size j with entries in L has rank at most j rank T.

Put I=im T, K=ker T and let S invert T on I into a chosen
complement of K, extended by zero. Start with W₀=0 and set

    W_{i+1}= L (T⁻¹ W_i),

taking linear spans. These increasing spaces stay inside I.
Otherwise at the first failure one has a product

    L_i S L_{i−1} S ⋯ S L₁ v ∉ I,       v∈K,  L_j∈L.

Indeed until failure T⁻¹ W=K+SW. Put T on the diagonal of
a block matrix and L₁,…,L_i on the first subdiagonal. The
diagonal pivots on the chosen complements of K are invertible
onto the copies of I after projection. Starting with v in
the first slot and successively using −S to cancel the I
components leaves a nonzero last component modulo I. This
gives rank greater than (i+1) rank T, a contradiction.

At stabilization take U=T⁻¹W. Then LU=W=TU, so

    dim K=dim U−dim LU.

Let V⊆Z be the sum of the images of the maps in U. Then
LU=Hom(P⁻ᵐ,V) since a map to V lifts to a sum of the copies
of P⁰ᵐ mapping onto V, by projectivity. Also U⊆Hom(P⁰ᵐ,V).
Thus dim K≤m g[V]≤m H_g(Z), proving (3) by the opposite
bound. Equality holds generically at this m and at all its
multiples by repetition. In fact it holds for all sufficiently
large m by subadditivity and integrality as in the stabilization
proof. If g is tame, equality holds generically at m=1 for
each fixed test, by dominance of direct sums of general
presentations. All these assertions allow finite lists of tests.

## Proof of (1)

By (3) applied with one argument fixed,

    E∞(g,h) = inf_{n≥1, [u]=nh} B_g(M_u)/n
             = inf_{m≥1, [d]=mg} H_h(N_d)/m.                   (4)

Terms can be taken to be disjoint in both infima, by the
common-summand elimination on a dense open set for each
pair of sizes. For the upper bound in (1), first replace
b_d(M_u) by B_g(M_u), at cost at most δ(d)|M_u|. By (3)
the latter is the infimum of c_w(N_v)/m with w=u and v
running over disjoint presentations of class mg. Replacing
c_u(N_v) by H_h(N_v) costs at most δ(u) D m‖g‖₁. Divide by m
and take the infimum to prove the bound. The lower bound is
immediate from the definition of E∞.

For the discrepancy fix a test Z. Take m as in (3), on m copies
of the terms of d. The tangent codimension of the direct sum
of m copies of d is m² e(d,d). The
[low-rank complement estimate](2026-11-27-050519-quadratic-translate-hom-and-rank-loss-of-projective-presentations.md)
reaches the generic open test condition by a change of rank
at most 4D²m√e(d,d). The kernel change is bounded by this rank
times |Z|. Divide by m and then |Z|. The constant is independent
of Z. Only the chosen perturbation may depend on Z.

## Uniformity for bounded-dimensional tests

We need the following extra step to prove (2). For fixed integral
y and each b<∞,

    sup_{0<|Z|≤b} (c_d(Z)−m H_y(Z))/m → 0

for general presentations d of class my as m→∞. More precisely
for any tolerance the bound holds on a dense open set of the
presentation space for every sufficiently large m. It does not
assert exact equality simultaneously for all tests.

First the generic minimum divided by m approaches H_y uniformly
for such modules. On each of the finitely many representation
varieties of bounded dimension stratify by the finite list of
possible values of H_y. These are constructible strata by the
submodule incidence condition. On each stratum the loci where
the generic minimum equals m H_y are open in the stratum, by
upper semicontinuity of kernel dimension and taking the union
over d. They cover as m varies by (3). Take a finite subcover
and a common multiple. This gives equality of generic minima
for all tests at that multiple, with the optimizing maps allowed
to vary. Remainders give a uniform O(1) excess before division.

For fixed Z the locus of maps with kernel dimension at least
a above the generic minimum has codimension at least a/b.
Choose scalar coordinates from fixed basis maps between single
indecomposable projective copies. Changing one coordinate
changes the test rank by at most |Z|. On an irreducible component
of the bad locus of codimension c, some set of all but c coordinates
projects dominantly, by a transcendence basis among the coordinates.
The projection meets that of the good open set, since the images
are dense constructible. One can then go from a point of this
component to a point of minimum kernel by changing at most c
coordinates. Hence a≤bc. The loss allowed may be rounded down
to an integer.

Take a larger than b times the largest dimension of the finitely
many parameter varieties of tests. By the dimension bound on
the constructible incidence sets of bad pairs their projections
to presentation space are not dense. This gives a uniform O(1)
excess for a **single** general map on all these tests, as claimed.

## Proof of (2) and the zero criterion

First suppose x,y integral. Take d,u general of classes mx,ny.
For large m,n their mixed dimension is mn E∞(x,y). We may
assume b_d(Z)=m B_x(Z) by (3). By bounded-test uniformity,

    hom(M_u,Z) − max_{K⊊Z} hom(M_u,K) ≥ n η_y(Z) − O(1).

Indeed H_y(Z)=y[Z], and the greatest H_y(K) on proper submodules
is the greatest y-weight of a proper submodule. Apply the
[composition bound](2026-12-21-233710-a-continuous-e-pairing-on-real-weights.md#a-lower-bound-by-compositions)
to M_u,Z,N_d and pass to the limit to obtain (2). Rescale
rationally and use continuity and openness of the strict
condition at this fixed Z. If T_y is not contained in T_x⁺,
take a nonzero torsion-free quotient at (T_x⁺,F_x) of an
object of T_y outside T_x⁺. This gives Z∈T_y∩F_x, so the bound
is strictly positive.

For the converse assume E-tameness. Approximate y by rational
weights h/n strictly below it on every simple. Take u of class
h with e(u',u)=0 for some other u' of class h. Then M_u belongs
to T_h⁺, since every quotient Q of M_u satisfies b_{u'}(Q)=0
and h[Q]=c_{u'}(Q)≥0. Thus M_u∈T_y. If T_y⊆T_x⁺ then
B_x(M_u)=0, giving E∞(x,h/n)=0 by (4), first for rational x
and then for real x by continuity of the upper bound. Let
h/n tend to y. The argument uses only the existence of such
tame approximations from strictly below y. Dually it suffices
to approximate x by tame rational classes strictly above x.
