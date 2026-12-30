# Rigid heads and twisted auxiliary tails

Date: 2026-09-09T00:24:38+09:00
Agent: /root/boundedness_construction; independently audited and extended with /root and /root/gsc_n2

Status: proved/agent; independently audited. The Boundedness target remains open.

## 1. A finite pencil construction with exact Ext in all degrees

Let k be a field with q in k^* of infinite multiplicative order. Use
right modules and traversal-order path multiplication. Put

    A=k<x,y>/(x^2,y^2,xy+q yx),
    r_mu=x+mu y,                  N_mu=A/r_mu A,

with mu nonzero. Writing z=yx, the right ideal r_mu A has basis r_mu,z,
and

    ann_r(r_mu)=r_(mu/q) A,
    Omega_A N_mu = r_mu A isomorphic to N_(mu/q),
    Omega_A^2 N_mu = r_(mu/q) A isomorphic to N_(mu/q^2).    (1)

For example r_mu(alpha x+beta y)=(mu alpha-q beta)z, which proves
the annihilator assertion. The quotient N_mu has basis u,v with
ux=-mu v, uy=v, and vx=vy=0.

Choose pairwise distinct scalars c_1,...,c_m and nonzero mu_1,...,mu_m.
Construct a three-vertex algebra Gamma with vertices 1,2,o, arrows

    a,b:1->2;      z_i:2->o (1<=i<=m);      x,y:o->o.

Use the old relations for A and, for each i, impose

    a z_i = b z_i(c_i+r_(mu_i)).                           (2)

This is the triangular algebra with Kronecker head and old corner A.
Its old parts at the two head projectives are both A^m; the bimodule
pencil has b=id and a=diag(c_i+r_(mu_i)). Equivalently, a basis consists
of a basis of the Kronecker algebra, a basis of A, and

    z_i t, b z_i t       (1<=i<=m, t in {1,x,y,z}).

The triangular multiplication directly verifies that these are
independent and exhaustive, so dim Gamma=8+8m. The relations are
admissible, Gamma is split basic, and n(Gamma)=3.

Let Q_1,Q_2,Q_o be its indecomposable projective right modules. Define

    X_i=coker[Q_2 --left(a-c_i b)--> Q_1].                  (3)

Its dimension vector is (1,1,2). On the head it has a=c_i,b=1; its old
part is N_(mu_i). The arrow z_i sends the head basis vector to u, and
every other z_j is zero. Formula (2) verifies this representation.
For i!=j the scalar part c_j-c_i makes c_j-c_i+r_(mu_j) invertible in A.
Consequently the kernel in (3) lies in the i-th old summand and equals

    K_i=z_i r_(mu_i/q) A isomorphic to Omega_A^2 N_(mu_i).   (4)

The distinction between Omega and Omega^2 in (4) is essential.
The exact minimal resolution of X_i has initial maps

    Q_o --left(z_i r_(mu_i/q))--> Q_2
        --left(a-c_i b)--> Q_1 -> X_i,

and subsequent maps between copies of Q_o are left multiplication by
r_(mu_i/q^2), r_(mu_i/q^3), and so on. Thus every X_i has infinite
projective dimension.

Apply Hom_Gamma(-,X_j). The cochain terms are

    C^0=k, C^1=k, C^n=N_(mu_j) for n>=2.

The differentials are

    delta^0=c_j-c_i,
    delta^1=0 if i!=j,
    delta^1(1)=mu_i(q^(-1)-1)v if i=j,
    delta^n(u)=(mu_i/q^n-mu_j)v, delta^n(v)=0 for n>=2.    (5)

These formulas prove every assertion in the following table:

    Hom(X_i,X_j)=k if i=j, and 0 otherwise;
    Ext^1(X_i,X_j)=0 for every i,j;
    Ext^2(X_i,X_i)=0;
    dim Ext^2(X_i,X_j)=1+[mu_j=mu_i/q^2] if i!=j;
    dim Ext^n(X_i,X_j)
       =[mu_j=mu_i/q^n]+[mu_j=mu_i/q^(n-1)] for n>=3.      (6)

Here a bracket is 1 when its equality holds and 0 otherwise.
In particular each X_i is a self-orthogonal brick of infinite
projective dimension. If the mu_i lie in pairwise distinct q^Z-orbits,
the only positive Ext between different X_i is Ext^2, of dimension one.
Such finite parameter sets exist, for example over C with q=2.

Each X_i also has infinite injective dimension. For every old module T,
Ext_Gamma^n(old T,X_i)=Ext_A^n(T,N_(mu_i)); the old projective
resolutions remain projective over Gamma. The nonprojective N_(mu_i)
has infinite injective dimension over the self-injective algebra A.

The construction therefore does create rigid heads with nonperiodic
auxiliary syzygies, but no two displayed modules form a self-orthogonal
direct sum. The surviving class is the actual top-to-socle map
K_i->N_(mu_j). For different head parameters delta^0 in (5) is an
isomorphism and delta^1 is forced to be zero, so that class cannot be
removed by the head. This family is not a Boundedness counterexample,
including when m>3.

The q^Z separation is needed only for the convenient vanishing of
cross Ext in all degrees >=3. Individual self-orthogonality and the
nonzero cross Ext^2 hold without it. The convention yx=-qxy would
replace every displayed power of q by its inverse.

### Formal dg algebra of the complete pencil family

Now impose the pairwise q^Z separation and put U=direct-sum_i X_i.
The dg algebra RHom_Gamma(U,U) has cohomology E with

    E^0=k^m,
    e_j E^2 e_i=k if i!=j and zero if i=j,
    E^n=0 for all other n.

The product of positive-degree elements is zero. This dg algebra is
formal. To check this without an ordinary-unit ambiguity, use a
minimal A_infinity model relative to the separable algebra S=k^m of
the actual summand idempotents. The contracting data can be chosen
S--S-linearly, and the transferred structure is strictly unital
relative to S. Thus every higher operation with an input in E^0=S
vanishes. If all s inputs have degree two, m_s has output degree
2s+2-s=s+2, which is absent from E for s>=3. The ordinary product
is already the stated square-zero one. This proves formality over
every field under the displayed parameter hypotheses.

Consequently the enhanced category thick(U) is equivalent to perf(E),
with X_i corresponding to the i-th indecomposable projective dg module.
The [independently proved classification](2026-09-09-002438-presilting-classification-in-the-degree-two-category.md) states that the only nonzero presilting objects of perf(E)
are finite sums of copies of one (e_i E)[s]. Hence every nonzero presilting object in
thick(U) is X_i[s]^t for one i, one integer s, and t>=1. In particular
arbitrary iterated cones and direct summands of this pencil family
cannot evade its incompatibility by producing a new presilting type.
The calculation and formality above establish the hypotheses of that
abstract classification.

## 2. A structural obstruction for the three-vertex NRS head

Let H be the three-vertex NRS algebra with colours 1,...,m:

    a_j:1->2, b_j:2->3;      a_j b_k=0 for j!=k.

Write r=m-1 and let V_i be its thin colour module. Its minimal
projective resolution is

    0 -> P_3^(r^2) -> P_2^r -> P_1 -> V_i -> 0,            (7)

with maps indexed by j!=i and (j,k) with j!=i,k!=j. We already know
dim Ext_H^2(V_i,V_i)=r(r-1)>0 for m>=3.

Let A be any finite-dimensional algebra and L an H--A-bimodule. Form
Gamma=[[H,L],[0,A]], with the old A corner a sink relative to H.
Let e be the sum of the H idempotents and put Q_v=P_v tensor_H eGamma.
Define X_i=coker(Q_2^r->Q_1), equivalently
X_i=V_i tensor_H eGamma.

Assume

    Tor_2^H(V_i,L)=0,            (e_3 L)_A is injective.    (8)

Then there is a surjection

    Ext_Gamma^2(X_i,X_i) ->> Ext_H^2(V_i,V_i).              (9)

In particular X_i is not self-orthogonal when m>=3.

Proof. Tensor (7) with eGamma. Its degree-two and degree-one homology
are old modules Tor_2^H(V_i,L) and K=Tor_1^H(V_i,L). Thus the first
condition in (8) gives an exact sequence

    0 -> Q_3^(r^2) -> ker(Q_2^r->Q_1) -> old K -> 0.       (10)

For old modules, projective resolutions remain old projective
resolutions over Gamma, so

    Ext_Gamma^1(old K,Q_3)=Ext_A^1(K,e_3 L)=0.

Hence (10) splits. Restriction to the direct summand Q_3^(r^2) is a
surjection from Hom_Gamma(ker(Q_2^r->Q_1),X_i). Taking the quotient by
restrictions of Hom_Gamma(Q_2^r,X_i) gives the surjection (9): by
adjunction these latter spaces and restriction maps are precisely the
last Hom maps in (7). No assumption about later syzygies or Ext groups
is used. This proves (9).

The natural separated block pencil falls under this obstruction.
Take A self-injective, R_3=A, R_2=A^m, R_1=A^m; let b_k act by the
k-th coordinate inclusion A->A^m, and let a_j act from A^m to A^m by
projection onto coordinate j followed by multiplication on the left
by an arbitrary r_j in A into the j-th output coordinate. The mixed
relations hold because a_j b_k=0 for j!=k. The relation map in (7)
tensor L is injective: it inserts a copy of A in every coordinate
k!=j in the j-th block. Thus Tor_2=0, and e_3L=A is injective.
The r_j can carry independent quantum-exterior parameters, but (9)
still retains the head's positive second self-Ext.

This rules out that genuine block-matrix repair. It does not cover a
choice with nonzero Tor_2^H(V_i,L), or a noninjective terminal e_3L.
Over a self-injective old corner, the latter requires e_3L to be
nonprojective. Those are precise remaining ways for this head to
evade the argument.

## 3. Stable twisted return of the original rigid object

Here is a general boundary for proposed cyclic recycling. Let B be a
finite-dimensional algebra over ANY field k, M a finite right module,
and phi a k-algebra automorphism. Suppose

    Ext_B^1(M,M)=0,
    Omega_B^d M is stably isomorphic to M_phi for some d>0.

If k is algebraically closed, then after some positive number s of
repetitions, Omega_B^(ds) M is stably isomorphic to M. Over any field,
a self-orthogonal M satisfying this recurrence must be projective.

Over an algebraically closed field, a rigid module is fixed up to
isomorphism by Aut(B)^0. Indeed its twists are rigid, their module
orbits are open, and the connected group cannot map into more than
one of the finitely many disjoint open rigid orbits of the fixed
dimension. The algebraic group Aut(B) has finitely many components,
so some phi^s belongs to Aut(B)^0. Syzygy commutes with twisting in
the stable category, and its iterates preserve stable isomorphisms,
even when B is not self-injective. Iterating the proposed return
therefore proves the stable isomorphism with M.

If M is not projective, its stable identity is nonzero. There is a
surjection

    Ext_B^(ds)(M,M) ->> stableHom_B(Omega_B^(ds)M,M),

since the quotient defining Ext kills only restrictions through the
preceding resolution projective, whereas stable Hom kills all maps
through projectives. The stable isomorphism makes the target nonzero.
No equality between this Ext group and stable Hom is asserted.

For a general field, extend to an algebraic closure. Ext^1, projective
resolutions, twists, and the stable isomorphism base change. A
nonprojective M stays nonprojective because projectivity descends
under faithfully flat scalar extension. Apply the preceding argument
and use Ext base change to obtain a nonzero positive self-Ext over k.

The fixed-orbit ingredient overlaps earlier rigidity records; the
use here permits a stable return of one module over a nonselfinjective
algebra and makes the all-field consequence explicit. It must not be
applied to a merely eventual return of an auxiliary syzygy: the
self-orthogonal simple of BC claim74 has an auxiliary periodic tail
and is already a boundary example. Section 1 realizes nonperiodic
auxiliary tails directly. The conclusion is limited to a return to
a twist of the ORIGINAL rigid module.

## Scope and next gap

The square-zero repair of claim80 is closed by its second Tor module.
The pencil above changes the mechanism to an actual nonperiodic old
tail, but the remaining cross class is actual Hom, not higher old Ext.
The NRS-head lemma excludes the first block-matrix attempt to absorb
that class. No finite-dimensional construction with an all-degree
oversized self-orthogonal certificate has been obtained. A viable
continuation needs nontrivial terminal Tor or a noninjective terminal
old module, together with cancellation of the actual-Hom residue;
a periodic return of an original rigid brick cannot supply it.

## Canonical implications

Claim 83 records the explicit family and the classification of presilting
objects in its entire thick closure. Claim 84 records the terminal-Tor
criterion excluding the stated NRS block repair. Claim 85 records the
all-field obstruction to a stable twisted return of an original
self-orthogonal module. These do not resolve Boundedness.
