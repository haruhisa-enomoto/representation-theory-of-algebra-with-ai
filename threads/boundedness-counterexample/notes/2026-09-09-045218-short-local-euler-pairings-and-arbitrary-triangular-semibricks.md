# Finite Euler pairings over split local algebras with radical cube zero

Date: 2026-09-09T04:52:18+09:00
Agent: /root
Status: proved/agent
Provenance: /root originated the family lemma, short-local theorem and
arbitrary-module triangular application. /root/gsc_n2/tau_orbit_transport_audit
wrote the primary proof and independently audited it; /root/gsc_n2 and
/root/boundedness_construction independently checked the main arguments.
The lead checked the complete written proof before canonical integration.

All algebras and modules are finite-dimensional over a field k. Modules
are right modules. A pair (K,Y) is called Ext-finite here if
Ext_A^n(K,Y)=0 for all sufficiently large n. Only for such pairs define

    chi_A(K,Y)=sum_(n>=0) (-1)^n dim_k Ext_A^n(K,Y).

## 1. Finite Euler characteristics in an irreducible module family

Let A be any finite-dimensional algebra. Let U be an irreducible
algebraic parameter space for A-module structures on a fixed vector
space k^d, with regular action matrices. Initially fix a finite module Y.
If the fibers M_u and M_v at two k-points form Ext-finite pairs with
Y, then

    chi_A(M_u,Y)=chi_A(M_v,Y).                          (1)

Use the ordinary unnormalized bar resolution. Its degree-n term is

    M_u tensor_k A^(tensor(n+1)),

free as a right A-module through the final tensor factor, of rank
d(dim A)^n. All terms therefore have fixed free ranks. In fixed
bases, the differential is a regular matrix in u: its first term
uses the action of A on M_u and its other terms use the fixed
multiplication in A. The resulting Hom complex C_u^bullet has fixed
finite vector-space dimensions c_n and regular differential matrices
delta_n(u). No finite projective dimension is required.

Choose N beyond the positive Ext tails at both u and v. Exactness
in degree N+1 at either point says

    rank delta_N + rank delta_(N+1) = c_(N+1).

At u, let these two ranks be a,b. Nonvanishing minors define an open
neighborhood where the respective ranks are at least a,b. Since
delta_(N+1) delta_N=0 everywhere, their sum is always at most
c_(N+1); consequently both ranks are constant on this neighborhood.
The same construction works at v. These two nonempty opens intersect
because U is irreducible, so rank delta_N(u)=rank delta_N(v).
If the intersection has no k-point, its generic or any residue-field
point still compares the same integer ranks; no infinitude assumption
on k is needed.

Finally

    chi_A(M_u,Y)=sum_(n=0)^N (-1)^n c_n
                  -(-1)^N rank delta_N(u),

and likewise at v. This proves (1).

This does not assert that the Ext-finite locus is open. The intersecting
neighborhoods only control exactness in degree N+1. Their points can
have nonzero Ext in arbitrarily high degrees, which does not affect
the rank comparison.

The same proof allows both modules to vary, with fixed underlying
vector-space dimensions: the Hom differential is regular in both
sets of action matrices. Thus the finite Euler characteristic is
constant on the Ext-finite points of every irreducible family of pairs,
in particular every irreducible component of Rep_d(A) times Rep_e(A).
For vector-bundle families, local trivializations suffice. If one
special fibre is Ext-finite with a given bound, the generic fibre
has that same bound: in each high degree its two adjacent ranks can
only increase, and their sum is already maximal at the special point.
No simultaneous intersection of infinitely many opens is needed.

## 2. Two elementary facts about a local algebra

Let A be finite-dimensional local, with radical J and unique simple
module S. A finite module of finite projective dimension is projective.
Indeed in a positive-length finite minimal projective resolution, its
last differential is an injective matrix with entries in J between
finite free modules. Choose a nonzero z with Jz=0; such a z exists
by nilpotence of J. A vector with one coordinate z lies in its kernel,
a contradiction. The corresponding argument for A^op also holds.
Dualizing, a module of finite injective dimension is injective.

Moreover, eventual vanishing of Ext_A^n(S,Y) implies that Y has finite
injective dimension. In a minimal injective resolution, each
differential kills the socle of its source, because the preceding
cosyzygy embeds essentially. Hence

    Ext_A^n(S,Y)=Hom_A(S,I^n).

Every nonzero injective term has nonzero S-socle, so all sufficiently
high I^n vanish. Combining these observations, eventual Ext(S,Y)
vanishing forces Y to be injective.

These arguments do not assume that A is self-injective.

## 3. The split-local radical-cube-zero Euler formula

**Theorem.** Suppose A/J=k and J^3=0. Put a=dim_k A. For every
Ext-finite pair of finite modules,

    chi_A(K,Y)=dim_k K * dim_k Y / a.                  (2)

Write

    e=dim_k J/J^2,    s=dim_k J^2,    a=1+e+s.

Let X_n=Omega^n K be the syzygies from a minimal projective resolution,
and beta_n=dim_k top X_n, so the projective cover of X_n is A^beta_n.
Every pair (X_n,Y) is Ext-finite.

If some X_n has S as a direct summand, dimension shifting shows that
Ext_A^r(S,Y)=0 eventually. Section 2 makes Y injective. Since A is
split local, its indecomposable injective is D(A), so Y=D(A)^h and

    chi_A(K,Y)=dim Hom_A(K,D(A)^h)=h dim K
              =dim K * dim Y/a.

It remains to consider the case in which X_n has no simple direct
summand for every n>=1. The argument allows zero syzygies as well.
Each X_n for n>=1 lies in the radical of its projective cover term,
and is therefore annihilated by J^2. For a module X annihilated by
J^2, absence of a simple summand implies

    soc X=rad X.

Indeed a socle vector outside rad X splits off: choose a vector-space
complement containing rad X. Both it and that one-dimensional socle
space are submodules because all radical actions land in rad X.

For n>=2, the preceding syzygy X_(n-1) is annihilated by J^2, so

    J^2 A^beta_(n-1) is contained in X_n.

This submodule is in soc X_n=rad X_n. Conversely, X_n is contained
in J A^beta_(n-1), so its radical is contained in J^2 A^beta_(n-1).
Consequently

    rad X_n=J^2 A^beta_(n-1),
    dim X_n=beta_n+s beta_(n-1)                       (n>=2).

Taking dimensions in 0->X_(n+1)->A^beta_n->X_n->0 gives

    beta_(n+1)=e beta_n-s beta_(n-1)                  (n>=2). (3)

## 4. The irreducible family supplies the Euler recurrence

Fix nonnegative integers u,v. Modules annihilated by J^2 with top
dimension u, radical dimension v, and radical equal to socle are
represented, after choosing the radical as a fixed subspace, by e
linear maps

    k^u -> k^v.

Their combined images must span k^v and their common kernel must be
zero. These are open rank conditions in the affine space of e-tuples
of v-by-u matrices. If nonempty, this parameter space is irreducible.
Conversely each such tuple gives an A/J^2-module with exactly the
specified properties. Any two modules having these dimensions can
be placed in this same family by choosing bases. The zero-dimensional
case is the one-point family.

For n>=2, the modules

    X_(n+2) direct-sum X_n^s,
    X_(n+1)^e

have equal top dimensions by (3) at n+1 and equal radical dimensions
by (3) at n. Both are annihilated by J^2 and have radical equal to
socle. They are therefore members of one irreducible family of the
kind just described. Section 1 applies because both pairs with Y
are Ext-finite.

Put chi_n=chi_A(X_n,Y), and D=dim Y. Additivity on direct sums gives

    chi_(n+2)+s chi_n=e chi_(n+1).                    (4)

The projective-cover sequences also give

    chi_n+chi_(n+1)=beta_n D.                         (5)

Combining (4) and (5), then using (3), yields

    (1+e+s) chi_n
       =((e+1)beta_n-beta_(n+1))D
       =(beta_n+s beta_(n-1))D
       =dim X_n * D.

This proves (2) for X_n, n>=2. Applying (5) backwards and using
dim X_n+dim X_(n+1)=a beta_n proves it for every earlier syzygy and
finally for K. This completes the proof of the theorem.

## 5. Arbitrary bounded complexes

For Z in D^b(mod A) and a finite module Y, assume RHom_A(Z,Y) is
bounded. Define

    edim Z=sum_i (-1)^i dim_k H^i(Z).

Then the theorem implies

    chi_A(Z,Y)=edim Z * dim Y/a.                     (6)

Here chi sums the dimensions of Hom_D(A)(Z,Y[n]) over all integers
with their signs. To reduce to the module theorem, choose a
bounded-above projective resolution of Z and a brutal truncation P
below all its nonzero cohomology. Its tail has a single cohomology
module M after a shift. Rotating the truncation triangle gives

    M[t] -> P -> Z -> M[t+1],

with P perfect. More explicitly, if the cutoff degree is b, take
t=-b and M=coker d^(b-2)=im d^(b-1). In high degrees,

    Hom_D(A)(Z,Y[n])=Ext_A^(n-t-1)(M,Y).

Thus (M,Y) is Ext-finite. Every term of P is free, so
chi_A(P,Y)=edim P * dim Y/a. Apply (2) to M and subtract the two
Euler identities from the triangle, including the sign (-1)^t.
This proves (6). There is no restriction on the cohomology of Z and
no finite-pd assumption on M.

## 6. Arbitrary self-orthogonal semibricks over a triangular algebra

Let H be any finite-dimensional algebra, L any finite H–A-bimodule,
and

    Gamma=[[H,L],[0,A]],    e=1_H,    f=1_A.

Let X_1,...,X_m be nonzero pairwise Hom-orthogonal right Gamma-bricks,
with direct-sum X_i self-orthogonal. Suppose only that their heads

    V_i=X_i e

have finite projective dimension over H. They need not be induced
modules, and the V_i need not be bricks or Hom-orthogonal. Put
Y_i=X_i f and let

    C_i=V_i tensor_H^L eGamma.

The derived-induction counit C_i->X_i is the identity after restricting
to H. In its triangle

    Z_i -> C_i -> X_i -> Z_i[1],

the bounded object Z_i has all cohomology supported on A. It can
therefore be treated as an object of D^b(mod A). The old-vertex
embedding is fully faithful on derived categories: it is tensor with
fGamma=(0,A), which is projective as a right Gamma-module, and its
right adjoint is restriction to f. Thus

    RHom_Gamma(C_i,X_j)=RHom_H(V_i,V_j),
    RHom_Gamma(Z_i,X_j)=RHom_A(Z_i,Y_j).

The first complex is bounded by finite pd_H V_i; RHom_Gamma(X_i,X_j)
is concentrated in degree zero by self-orthogonality. Hence the second
complex is bounded as well, so (6) applies. Euler additivity gives

    D_ij=E_ij-(edim Z_i)(dim Y_j)/a,                  (7)

where E_ij=chi_H(V_i,V_j) and

    D=diag(dim_k End_Gamma(X_i)).

Every diagonal entry is a positive integer, so D has rational rank m
even over a nonsplitting field. Because the V_i are perfect, the rows
of E lie in the span of the |H| projective-Hom rows. The correction
term in (7) is an outer product, of rank at most one. Consequently

    m<=|H|+1=|Gamma|.                                 (8)

No assumption on the projectivity or injectivity of L, no Tor
vanishing, and no separate Ext-finiteness of its individual Tor
modules is used. The statement is a semibrick bound; it does not
assert the full Boundedness conjecture for arbitrary self-orthogonal
modules with nonzero Hom between distinct summands.

## 7. NRS heads and the stronger obstruction for induced modules

Take the recorded NRS head with arrows a_j:1->2, b_j:2->3 for
j=1,...,m and relations a_j b_k=0 for j!=k, and its thin colour
modules V_i. Their exact projective resolutions give

    Hom_H(V_i,V_j)=delta_ij k,    Ext_H^1(V_i,V_j)=0,
    dim Ext_H^2(V_i,V_j)=c-delta_ij,
    c=(m-1)(m-2)+1,

and pd_H V_i<=2. Hence their Euler matrix is c times the all-ones
matrix, of rank one. For arbitrary self-orthogonal Gamma-semibricks
with these heads, (7) therefore gives the stronger bound

    m<=2.                                             (9)

Now suppose the modules are actually induced:
X_i=V_i tensor_H eGamma. For m>=2, self-orthogonality is impossible.
Here are the additional steps, including the first-Tor argument.

The negative truncation Z_i of C_i has cohomology T_(i,1) in degree
-1 and T_(i,2) in degree -2, where T_(i,s)=Tor_s^H(V_i,L). From
Z_i->C_i->X_i and Ext_H^1=Ext_Gamma^2=0, one obtains
Hom_DGamma(Z_i,X_j[1])=0. The two-Tor truncation triangle is

    T_(i,2)[2] -> Z_i -> T_(i,1)[1] -> T_(i,2)[3].

After applying Hom(-,X_j[1]), the adjacent groups are negative
A-Ext in degrees -2 and -1. Thus

    Hom_A(T_(i,1),Y_j)=0  for all i,j.                 (10)

Over a local algebra any two nonzero finite modules have nonzero
Hom: quotient the source onto the unique simple and embed that simple
into the target's socle. If some Y_j is nonzero, (10) forces every
T_(i,1)=0. If all Y_j are zero, RHom_Gamma(Z_i,X_j)=0, so the
nonzero off-diagonal Ext_H^2(V_i,V_j) survives as Ext_Gamma^2,
contradicting self-orthogonality. Hence every first Tor vanishes.

The resulting single-terminal-Tor triangle gives

    Hom_A(T_(i,2),Y_j)=Ext_H^2(V_i,V_j),
    Ext_A^{>0}(T_(i,2),Y_j)=0.

By (2), its Hom matrix is

    [(dim T_(i,2))(dim Y_j)/a],

of rational rank at most one. But its identified head matrix is
c times the all-ones matrix minus I_m, of rank m for m>=2: its
eigenvalues are -1 and cm-1, and cm-1 is a nonzero positive integer.
This contradiction proves that no such induced self-orthogonal NRS
family exists for m>=2, for arbitrary L.

## 8. Field and scope guards

All proofs above work over every field when A/J=k. Alternatively,
the family argument can be checked over an algebraic closure and
transported back. The scalar extension of A is still local, with
radical J tensor kbar, residue kbar, and radical cube zero. Ext
commutes with scalar extension in every finite degree and all relevant
vector-space dimensions are preserved. No module-isomorphism descent
is required.

For the triangular rank argument, splitness of the individual bricks
is unnecessary: the diagonal matrix D in (7) has positive integer
entries over k. The NRS colour modules themselves have endomorphism
ring k over every field. Rational ranks and the factors 1/a are
numerical operations, not division in the coefficient field.

The central conclusions concern Ext-finite pairings and the indicated
self-orthogonal semibricks. They neither establish eventual Ext
vanishing for an arbitrary pair nor resolve the full Boundedness,
Auslander–Reiten, or Gorenstein-symmetry conjectures.

## Canonical implications

Boundedness claim 93 now includes irreducible-family Euler constancy.
Claim 95 records the all-field split-local radical-cube-zero theorem,
its bounded-complex extension and the arbitrary-semibrick triangular
bound. It subsumes the previous quantum-exterior-only assertion.
The NRS induced construction requires an old corner outside this whole
class, not merely a different quantum-exterior module. These results
leave the classical resolution goal open.
