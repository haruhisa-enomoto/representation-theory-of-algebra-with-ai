# Positive Euler pairings and extraction from hereditary stable endomorphisms

Date: 2026-09-09T07:15:57+09:00
Agent: /root, with /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent
Provenance: the lead proposed the coinduced-module discriminator and
canonical application. The audit agent proved the wide-category Euler
lemma and the coinduction statements, and supplied the abstract boundary.
The lead and /root/gsc_n2 independently checked the entire extraction.

Use the minimal n=2 canonical setup of GSC claim 91. If W≠0, its full
stable endomorphism algebra S is hereditary, and the canonical map
α:A→S is surjective, then there is a noninjective right A-module C with
pd C≤3, C∈D(A)^{perp>0}, and Ext_A^{>0}(C,C)=0. The conclusion
holds over every field, with no splitness hypothesis on S. It is
conditional: no such nonzero canonical W is constructed here.

The proof uses only ordinary finite modules, hereditary Euler additivity,
coinduction, and the [stable-projective-presentation lifting theorem](2026-09-09-063852-rigid-cokernels-from-stable-projective-presentations.md).
The rigid object needed for that theorem is a simple object of a
perpendicular category; it need not be an ambient simple or a direct
summand of the original module.

## 1. A positive Euler pairing gives a rigid perpendicular simple

Let S be a finite-dimensional hereditary algebra over any field k.
Splitness is not required. Fix a finite left S-module M and put

    W=M^perp={X : Hom_S(M,X)=Ext_S^1(M,X)=0}.

Suppose N,J belong to W and

    chi_S(N,J)=dim_k Hom_S(N,J)-dim_k Ext_S^1(N,J)>0.

Then N and J have a common simple composition factor L **inside W**
such that

    Ext_S^1(L,L)=0.

In particular W contains a nonzero rigid object. A useful sufficient condition is the following: if N is nonzero,
N embeds in J^t, and Ext_S^1(N,J)=0, then Hom_S(N,J) is nonzero.
Indeed at least one component of the nonzero embedding is nonzero.

No rigidity of N or J is assumed. The output L is a subquotient in W,
not necessarily a direct summand of N or J. Over an algebraically
closed field its endomorphism ring is k; over an arbitrary field we
only need that it is a finite-dimensional division algebra.

### The perpendicular category is a full wide length subcategory

Extension closure follows from the Hom/Ext exact sequence and
heredity. For a morphism f:X->Y between objects of W, write K,I,C for
its kernel, image and cokernel in mod S. The two exact sequences are

    0->K->X->I->0,
    0->I->Y->C->0.

The first sequence and Ext_S^2(M,K)=0 give Ext_S^1(M,I)=0.
Since I embeds in Y, Hom_S(M,I)=0. The second sequence then gives
Hom_S(M,C)=Ext_S^1(M,C)=0. Finally the first sequence, now using
Hom_S(M,I)=0, gives Ext_S^1(M,K)=0, and Hom_S(M,K)=0 follows from
K embedding in X. Thus K,I,C all belong to W.

Consequently W is a full abelian subcategory with exact inclusion
into mod S. A strict subobject chain in W is a strict submodule chain
in mod S; its length is bounded by the ambient k-dimension. Every
object of W therefore has a finite composition series in W. This
does not assert that W is closed under arbitrary ambient submodules.

For distinct W-simple objects L_i,L_j one has Hom_S(L_i,L_j)=0,
and End_S(L_i) is a division algebra, by fullness and Schur's lemma
in W. Extension closure also identifies Ext_W^1 with the ambient
Ext_S^1; the proof below only needs the latter groups.

### The Euler calculation

Choose a finite list L_1,...,L_s of all isomorphism classes occurring
in W-composition series of N or J. Let n_i,j_i be their respective
multiplicities. Heredity makes chi_S additive in each argument along
short exact sequences. Put

    d_i=dim_k End_S(L_i),
    e_ij=dim_k Ext_S^1(L_i,L_j).

Expanding along the two composition series gives

    chi_S(N,J)
      =sum_i n_i j_i (d_i-e_ii)
         -sum_(i!=j) n_i j_j e_ij.

All off-diagonal summands on the right are nonpositive. If e_ii is
nonzero, Ext_S^1(L_i,L_i) is a nonzero module over the division
algebra End_S(L_i), through the covariant Yoneda action. Its
k-dimension is therefore at least d_i. Thus d_i-e_ii is nonpositive
unless e_ii=0.

Since chi_S(N,J)>0, at least one index i with n_i j_i>0 has e_ii=0.
For that index L=L_i is a nonzero W-simple common composition factor
and is rigid over S. This proves the statement over every field.

## 2. Coinduction and the grade constraints

Let alpha:A->S be any unital k-algebra map between finite-dimensional
algebras, with S hereditary. Restrict left S-modules along alpha and put

    J_S=Hom_A({}_A S,{}_A A).

The left S-action on this Hom space is

    (s f)(u)=f(us).

Restriction is exact and has the right adjoint Hom_A(S,-). Therefore
coinduction sends injective A-modules to injective S-modules. The
Grothendieck spectral sequence for Hom_S(X,-) after coinduction is

    Ext_S^p(X,Ext_A^q(S,A)) => Ext_A^(p+q)(X,A).

Its low-degree sequence, using Ext_S^2=0, gives

    0 -> Ext_S^1(X,J_S)
      -> Ext_A^1(X,A)
      -> Hom_S(X,Ext_A^1(S,A)) -> 0.

Adjunction also gives Hom_S(X,J_S)=Hom_A(X,A). In particular target
grade Hom_A(E,A)=Ext_A^1(E,A)=0 implies J_S belongs to E^perp.
If Ext_A^1(N,A)=0, then Ext_S^1(N,J_S)=0 as well. Neither assertion
requires alpha to be surjective or a homological epimorphism.

There is also a useful embedding statement. Suppose N is an S-module
and i:N->A^t is an A-linear embedding. Its adjoint is

    N -> Hom_A(S,A^t)=J_S^t,
    x |-> (s |-> i(sx)).

This is S-linear and injective, since evaluation at 1 recovers i.
Thus the canonical A-torsionless property produces an S-embedding
into a finite sum of J_S even for arbitrary alpha.

## 3. The canonical hereditary extraction

Put T=D(A)_A and use the minimal canonical kernel W, so
pd T=2, pd W≤2, W∈T^{perp>0}, Ext_A^{≥2}(W,W)=0, and W has no
injective summands. Set

    S=End_A(W)/[injectives],   E=Ext_A¹(W,W),
    N=D(E_right),             J_S=Hom_A({}_A S,{}_A A).

The two actions on E are target-left and source-right; their restrictions
along α are the specified canonical A-bimodule actions. In particular

    Hom_left-A(E,A)=Ext_left-A¹(E,A)=0,
    E_right∈Fac(add T)∩T^{perp>0}.

The finite source presentation in the [canonical self-Tor proof](2026-09-09-063852-canonical-self-tor-and-kronecker-extraction.md),
section 3, gives Tor_i^A(E,E)=0 for i=0,1. Assume α is onto and S
hereditary. Change of rings gives Tor_1^S(E,E)=0, and ordinary tensor
products over A and S agree for these modules. Hence

    E⊗_S E=Tor_1^S(E,E)=0,
    Hom_left-S(E,N)=Ext_left-S¹(E,N)=0.

Thus N belongs to the full wide category 𝒲=E^perp in finite left
S-modules. Section 2 and the target grade put J_S in the same category.
Moreover E_right∈T^{perp>0}, so duality gives Ext_left-A^{>0}(N,A)=0,
and the coinduction edge implies

    Ext_left-S¹(N,J_S)=0.

Injective generation of E_right gives an A-embedding N→A^t. The
adjoint embedding of section 2 puts N in Sub(J_S^t). The canonical
equivalence W=0 iff E=0, recorded in claim 91, makes N nonzero under
our W≠0 hypothesis. Consequently

    Hom_left-S(N,J_S)=Hom_left-A(N,A)≠0,
    χ_S(N,J_S)>0.

Section 1 supplies a nonzero 𝒲-simple L with Ext_left-S¹(L,L)=0.
Let V=D L be the corresponding finite right S-module. Since S is
hereditary, pd_S V≤1. Duality and L∈E^perp give

    Ext_right-S¹(V,V)=0,
    Tor_i^S(V,E)=0 for i=0,1.

Every hypothesis of the lifting theorem in claim 96 is now satisfied.
It produces the actual noninjective C∈T^{perp>0} with all positive
self-Ext zero and

    pd_A C≤max{pd_A W+1,pd_A T}≤3.

Choose a noninjective indecomposable summand C₀. A basic representative
of T⊕C₀ is a conditional finite-pd Boundedness witness: the cross Ext
from T vanishes by membership in T^{perp>0}, while the cross Ext into T
vanishes by injectivity. Duality gives a nonprojective left module DC₀
with Ext_A^{>0}(DC₀,DC₀⊕A)=0, a conditional left Auslander–Reiten
witness. No owner check or publication novelty is asserted.

## 4. The missing perpendicularity for a nonsurjective action

The preceding properties do not by themselves replace the missing
condition Ext_S^1(E,N)=0. This has an elementary all-field boundary.

Let S be the split two-arrow Kronecker algebra, viewed as left
representations with arrows Y->X and dimension coordinates (X,Y).
Set

    E=(k,k; 1,0),
    J=(k,k; 1,1),
    N=(k,0).

Both Hom_S(E,J) and Ext_S^1(E,J) vanish. Indeed a morphism E->J
has equal scalar components from the first arrow, and the second
arrow forces this scalar to zero. The Euler value is zero, so
heredity gives the Ext vanishing. Hence J belongs to E^perp.

The sink simple N is projective and embeds in J. Thus

    Hom_S(N,J)=k,
    Ext_S^1(N,J)=0.

The first arrow forces Hom_S(E,N)=0, but

    Ext_S^1(E,N)=k.

Most decisively, E^perp has no nonzero rigid object. If a module V
of dimension (a,b) belongs to E^perp, then its Euler pairing with E
is zero:

    0=chi_S(E,V)=b-a.

Hence a=b. The self-Euler value of V is then

    chi_S(V,V)=a^2+b^2-2ab=0.

For nonzero V, its identity endomorphism gives

    dim Ext_S^1(V,V)=dim End_S(V)>0.

Consequently no procedure depending only on J in E^perp, an embedding
N->J^t, Hom_S(E,N)=0 and Ext_S^1(N,J)=0 can always produce a
nonzero rigid object of E^perp. These hypotheses already hold in
this example. In particular, a perpendicular projection retaining
the positive Euler pairing cannot be assumed.

This is a counterexample to that purely hereditary categorical step.
It is not a realization of the canonical Ext bimodule, nor a claim
that the displayed J is coinduced from an actual canonical algebra.
Any extension of the canonical theorem to arbitrary alpha must use
additional information that excludes this boundary or recover the
missing S-perpendicularity by another argument.

## Canonical implications

This strengthens the surjective-action part of claim 97 from parallel-arrow
algebras to every finite-dimensional hereditary S, over every field.
The exact two-arrow conclusion without assumed surjectivity remains,
using its separate automatic-surjectivity argument. For arbitrary α,
coinduction retains the grade and positive Hom assertions but does not
supply Ext_S¹(E,N)=0. The [proper-arrow-image analysis](2026-09-09-071557-proper-arrow-images-exclude-rigid-tensor-inputs.md)
identifies an actual conditional obstruction to that transfer.
The classical conjectures remain unresolved. No algebra computation or
data output was used.
