# Two distinct parameters give an endomorphism algebra of Gorenstein dimension six

Date: 2026-09-09T02:42:35+09:00
Agent: /root and /root/gsc_n2; independent audits by /root/gsc_n2/tau_orbit_transport_audit and /root/boundedness_construction
Status: proved/agent; symbolic proof with independent audits.

Let Lambda=Lambda(q) be the established 36-dimensional skew Markov
algebra. Let k be any field and let q,lambda,mu be nonzero, with
lambda!=mu. All modules below are finite right modules. Set

```text
E=U_lambda direct-sum U_mu,
M=Lambda direct-sum E direct-sum S1 direct-sum S2,
Gamma=End_Lambda(M), using ordinary composition.
```

Then

```text
id(_Gamma Gamma)=id(Gamma_Gamma)=6,
findim(Gamma)=findim(Gamma^op)=6,
gldim(Gamma)=infinity.
```

Here findim denotes the little finitistic dimension. Gamma has dimension
56, seven simple types, and integer Cartan determinant 4. No relation
between q,lambda,mu beyond the displayed assumptions is required. In
particular mu=q lambda and parameters in different q-orbits give the
same answer whenever the parameters are distinct. The theorem includes
q=1. It closes this family as a Gorenstein-symmetry counterexample
candidate, without resolving the general conjecture.

## 1. Inputs, conventions, and fixed Kronecker modules

The algebra, all-field normal basis, self-injectivity, and simple
resolutions are established in
[the skew Markov construction](../../periodicity-conjecture-proof/notes/2026-09-08-222812-twisted-periodic-algebra-with-a-nonperiodic-module.md).
The Nakayama and translation conventions are established directly from
the Frobenius form in
[the finite-parameter endomorphism theorem](2026-09-08-234425-finite-parameter-endomorphism-algebras-are-two-gorenstein.md).

For clarity the arrows are

```text
a,A:1->2; b,B:2->3; c,C:3->1,
```

and multiplication of paths is in traversal order. The relations are

```text
ab=q^-1 AbCaB,  AB=q aBcAb,
bc=BcAbC,      BC=bCaBc,
ca=CaBcA,      CA=cAbCa,
abC=bcA=caB=ABc=BCa=CAb=0.
```

Write Pi=e_i Lambda. Each Pi has dimension vector (4,4,4) and simple
socle Si. The exact minimal simple resolution, with cyclic indices, is

```text
0 -> Si -> Pi -> P_(i+2)^2 -> P_(i+1)^2 -> Pi -> Si -> 0.
```

Thus Omega^4 Si=Si. The Nakayama functor N fixes the simples and twists
the arrows by a->a, A->qA, b->b, B->q^-1B, c->c, C->C. The module
U_nu has dimension vector (1,1,0), with a=nu,A=1. The established formulas
are

```text
Omega^2 U_nu=U_(q nu),  N U_nu=U_(nu/q),
tau=Omega^2 N,          tau U_nu=tau^-1 U_nu=U_nu.
```

Put Ti=tau Si=tau^-1 Si=Omega^2 Si. These are actual isomorphisms of
projective-free modules. In particular

```text
top T1=S3^2, soc T1=S2^2;
top T2=S1^2, soc T2=S3^2.
```

Let K' have dimension vector (1,2,0) and two independent arrow columns
a,A. Let K have dimension vector (2,1,0) and two independent arrow rows.
They are the unique modules with these properties, and both have
endomorphism ring k. The path basis identifies

```text
K'=P1/rad^2 P1,            K=soc^2 P2.
```

The distinct parameters give exact sequences

```text
0 -> K' -> E -> S1 -> 0,                                      (1)
0 -> S2 -> E -> K -> 0.                                      (2)
```

Use the sum of the top quotients for (1) and nonzero components of the
socle inclusions for (2). The two columns of the kernel in (1) can be
taken as (lambda,-mu) and (1,-1); their independence is precisely
lambda!=mu. In (2), the images of the two vertex-1 vectors in K are
independent for the same reason.

The epimorphism E->K is a minimal right add(M)-approximation. Each
Hom(U_nu,K)=k is supplied by its component; the simple socle map from
S2 lifts through either component; Hom(S1,K)=0; and maps from
projectives lift through the epimorphism. Dually, K'->E is a minimal
left approximation: maps to U_nu and S1 are supplied, Hom(K',S2)=0,
and maps to injectives extend. Minimality also follows from the
independent top vectors in (2) and independent socle quotients in (1).
Thus

```text
Omega_M K=S2,             Omega_M^-1 K'=S1.                  (3)
```

## 2. Period four for K and K'

The top quotient U_nu->S1 is nonzero in the stable category, and its
stable Hom space is one-dimensional. Indeed its ordinary Hom space is
k. A factorization through a projective can contribute to S1 only
through P1, but every map U_nu->P1 lands in soc P1 and its composite
with P1->S1 is zero. Similarly the socle inclusion S2->U_nu spans
the one-dimensional nonzero stable Hom space: a factorization through
P2 is zero on its socle, since a map P2->U_nu nonzero there would be
a split embedding of the injective P2.

Apply tau^2 to the stable triangle of (1). It fixes each U summand and
S1. Each nonzero component map is changed by a nonzero scalar, which
can be absorbed by rescaling that summand. Uniqueness of cones gives
tau^2 K'=K' stably. Applying the same argument to (2) gives tau^2 K=K.
The Nakayama twist fixes K and K': it preserves the independence of
their two rows or columns. Therefore

```text
Omega^4 K'=K',  Omega^4 K=K,
tau K'=Omega^2 K',  tau^-1 K=Omega^-2 K=Omega^2 K.             (4)
```

All these stable isomorphisms are ordinary isomorphisms: minimal
syzygies and cosyzygies over a self-injective algebra have no projective
summands, and Krull-Schmidt cancellation upgrades stable isomorphism
between such modules. No assertion that tau^2 fixes the whole stable
category is used.

## 3. First hard right and left approximations

Write alpha_nu for the class of 0->S2->U_nu->S1->0. The two classes
alpha_lambda and alpha_mu are independent in Ext^1(S1,S2)=k^2.

Choose U_nu->T1 to represent the tau-transport of U_nu->S1. Its
stable Hom space is k. Under natural Auslander-Reiten duality, the
image of restriction

```text
underline Hom(U_nu,T1) -> underline Hom(S2,T1)
```

is the annihilator line of k alpha_nu. This follows by applying
Ext^1(S1,-) to the defining extension: the map
Ext^1(S1,S2)->Ext^1(S1,U_nu) is onto with kernel k alpha_nu,
because Ext^1(S1,S1)=0. Ordinary and stable Hom(S2,T1) agree: any
factorization through a projective would extend from the envelope P2
of S2, and a map P2->T1 nonzero on its essential socle would split
off a projective summand of T1. Thus the two chosen maps supply all
of the two-dimensional socle of T1.

Adding the projective cover gives the minimal right approximation

```text
P3^2 direct-sum E -> T1.                                   (5)
```

Maps from projectives lift; maps from U_nu are supplied modulo such
factorizations; Hom(S1,T1)=0. The P3 multiplicity is forced by the
top S3^2. Each U summand is needed for its nonzero stable map, since
Hom(U_lambda,U_mu)=Hom(U_mu,U_lambda)=0. This proves minimality.
Transporting the triangle of (1) by tau identifies the kernel stably
with tau K'. The kernel has no projective summand: such a summand
would split off the approximation domain inside the kernel and violate
minimality. Hence the first kernel is actually tau K'=Omega^2 K'.

Here is the dual argument in the original right-module category, without
assuming an anti-isomorphism of Lambda. Choose T2->U_nu by transporting
S2->U_nu under tau^-1. Apply Ext^1(-,S2) to the same extension.
The map Ext^1(S1,S2)->Ext^1(U_nu,S2) is onto with kernel k alpha_nu.
The inverse AR pairing identifies the image of composition

```text
underline Hom(T2,U_nu) -> underline Hom(T2,S1)
```

with its annihilator line. The two resulting lines span Hom(T2,S1).
Ordinary and stable Hom(T2,S1) agree: a map through P1 nonzero after
the top quotient would split a projective summand off T2. Also
Hom(T2,S2)=0. The minimal left approximation is therefore

```text
T2 -> P3^2 direct-sum E,                                   (6)
```

where P3^2 is its injective envelope, forced by soc T2=S3^2.
Its cokernel is tau^-1 K=Omega^-2 K, by transporting (2). Minimality
and removal of projective summands follow by the dual of the argument
for (5).

## 4. The remaining hard right kernels

Since K'=P1/rad^2 P1, Omega K'=rad^2 P1 has dimension nine and cover
P3^2, generated by aB and Ab. Thus Omega^2 K' has dimension fifteen
and socle S3^2.

Its top is S1^3. One independent proof applies Ext^2(-,Si) to (1).
The U resolution alternates single projectives P1,P2, so
Ext^2(E,S1)=k^2, Ext^2(E,S2)=Ext^2(E,S3)=0, Ext^3(E,S1)=0.
The simple resolution gives Ext^2(S1,S1)=0 and Ext^3(S1,S1)=k,
with Ext^3(S1,S2)=Ext^3(S1,S3)=0. Consequently

```text
0 -> k^2 -> Ext^2(K',S1) -> k -> 0,
Ext^2(K',S2)=Ext^2(K',S3)=0.
```

Its cover is therefore P1^3. The socle S3^2 excludes any maps to
Omega^2 K' from U_lambda,U_mu,S1,S2. Thus the cover is already its
minimal right add(M)-approximation. Its kernel Y=Omega^3 K' has
dimension twenty-one and socle S1^3.

Periodicity (4) identifies Y with the minimal cosyzygy P2^2/K'.
In this essential embedding, K' contains soc P2^2 and is contained
in soc^2 P2^2 because it is annihilated by rad^2 Lambda. Thus

```text
soc^2(P2^2)/K'=S1^3=soc Y.
```

The quotient map P2^2->Y is its projective cover. Adding all three
simple socle maps gives the minimal approximation

```text
P2^2 direct-sum S1^3 -> Y.                                 (7)
```

Every U_nu->Y kills soc U_nu=S2 and factors through S1. There are no
S2 maps. The S1 maps do not lift through P2^2, since its socle is
S2^2; together with the cover this proves minimality. Projection of
the kernel to P2^2 identifies it with the preimage of soc Y, namely
soc^2 P2^2=K^2. Two copies of (2) then terminate at S2^2.

The complete hard right sequence of minimal approximation domains and
kernels is

```text
object             approximation domain          kernel
T1                 P3^2 direct-sum E             Omega^2 K'
Omega^2 K'         P1^3                           Omega^3 K'
Omega^3 K'         P2^2 direct-sum S1^3           K^2
K^2                E^2                            S2^2.
```

The first two kernels are indecomposable of dimensions fifteen and
twenty-one, and K is indecomposable of dimension three. None is in
add(M), while the last kernel is. Thus M-resdim(T1)=4 exactly.

## 5. The remaining hard left cokernels

This section verifies the actual right-module maps, rather than infer
them by a symmetry of the presentation. The injective envelope of
K=soc^2 P2 is P2. The quotient P2/K has dimension nine and socle
S3^2, as its two length-four normal paths form its entire socle.
Thus its injective envelope is P3^2. The map P2->P3^2 is radical,
so the quotient Omega^-2 K has top S3^2. By (4) it is Omega^2 K.

Put Q'=Omega K=ker(P1^2->K). Normalize the independent rows of K as
a=(1,0), A=(0,1). In the degree-one part of P1^2 the kernel is
generated modulo rad^2 P1^2 by

```text
u=(A,0),       v=(0,a),       w=(a,-A).
```

These three vectors generate Q'. Indeed their radical products generate
rad^2(P1^2), whose generators may be taken as the four length-two
normal paths in the separate copies. Explicitly

```text
ub=(Ab,0),       vB=(0,aB),
wB=(aB,-AB),     wb=(ab,-Ab).
```

The correction (0,AB)=q(0,aBcAb) belongs to v Lambda rad Lambda,
and (ab,0)=q^-1(AbCaB,0) belongs to u Lambda rad Lambda. Hence the
four length-two generators are in rad Q'. Conversely Q' is contained
in rad P1^2, so rad Q' is contained in rad^2 P1^2. We obtain

```text
rad Q'=rad^2 P1^2,        top Q'=S2^3.                     (8)
```

The projective cover P2^3->Q' has kernel Omega^2 K, whose socle is
S2^3. Consequently its injective envelope is P2^3, with cokernel Q'.
The top S3^2 of Omega^2 K excludes all maps to U_lambda,U_mu,S1,S2,
so this injective envelope is its minimal left add(M)-approximation.

Next Q' embeds essentially in P1^2, and its top quotient S2^3 gives
the minimal approximation

```text
Q' -> P1^2 direct-sum S2^3.                               (9)
```

Maps to injectives extend from P1^2. The source is generated at vertex
2, so every map to U_nu lands in soc U_nu=S2 and factors through the
top quotient. There are no maps to S1. The three top maps cannot
extend across P1^2, since Hom(P1,S2)=0. This proves the approximation
property and minimality. The cokernel of the graph map (9) is

```text
P1^2/rad Q'=(P1/rad^2 P1)^2=(K')^2.
```

Two copies of (1) terminate at S1^2. Including (6), the entire hard
left sequence is

```text
object             approximation target          cokernel
T2                 P3^2 direct-sum E             Omega^-2 K=Omega^2 K
Omega^2 K          P2^3                           Omega K
Omega K            P1^2 direct-sum S2^3           (K')^2
(K')^2             E^2                            S1^2.
```

The nonterminal cokernels have indecomposable summands of dimensions
fifteen, twenty-one, and three. Therefore M-coresdim(T2)=4 exactly.

## 6. The two easy sequences

The socle S3^2 of T2 excludes maps from E,S1,S2. Thus its ordinary
projective cover P1^2 is its minimal right approximation, with kernel
Omega^3 S2=P2/soc P2. The latter has socle S1^2. Its next approximation
is P2 direct-sum S1^2: all U maps kill S2 and factor through S1.
Its kernel is soc^2 P2=K. Sequence (2) finishes the resolution:

```text
object             approximation domain          kernel
T2                 P1^2                           Omega^3 S2
Omega^3 S2         P2 direct-sum S1^2             K
K                  E                              S2.
```

For the easy left sequence, top T1=S3^2 excludes maps to E,S1,S2,
so its minimal approximation is its injective envelope P2^2, with
cokernel Omega S1. This is rad P1, with top S2^2; all its maps to U
factor through S2. Adding its two top quotients to its envelope P1
gives cokernel P1/rad^2 P1=K'. Sequence (1) finishes:

```text
object             approximation target          cokernel
T1                 P2^2                           Omega S1
Omega S1           P1 direct-sum S2^2             K'
K'                 E                              S1.
```

Minimality follows from the forced projective or injective multiplicity
and the independent simple maps that cannot factor through those terms,
exactly as above. Each nonterminal object is outside add(M). Hence

```text
M-resdim(T2)=3,           M-coresdim(T1)=3.                 (10)
```

## 7. Both self-injective dimensions are six

For ordinary composition, H=Hom_Lambda(M,-) takes values in right
Gamma-modules. Minimal right relative resolutions become minimal
projective resolutions under H, so pd H(X)=M-resdim(X); the left
analogue uses Hom_Lambda(-,M) and relative coresolutions. The exact
injective-resolution starts established in the finite-parameter note
are, for any nonprojective summand V of M,

```text
0 -> H(tau V) -> H(N P1(V)) -> H(N P0(V))
  -> D Hom_Lambda(V,M) -> 0,

0 -> Hom_Lambda(tau^-1 V,M) -> Hom_Lambda(N^-1 I1(V),M)
  -> Hom_Lambda(N^-1 I0(V),M) -> D H(V) -> 0.
```

The middle terms in each sequence are Gamma-projective on the indicated
side. The injectives associated with Lambda-projective summands of M
are projective; those associated with U_lambda,U_mu have projective
dimension at most two since tau and tau^-1 fix the U modules.
The two simples have relative lengths 3 and 4 on each side, as proved
above. Dimension shifting in these exact starts therefore gives

```text
id(_Gamma Gamma)=2+max(3,4)=6,
id(Gamma_Gamma)=2+max(3,4)=6.                              (11)
```

For example a nonzero degree-four Ext out of H(T1) shifts to a
nonzero degree-six Ext out of the corresponding right injective, so
no assumption that the two displayed projective terms are minimal
is needed for the equality.

This agrees with Hongxing Chen and Steffen Koenig, *Ortho-symmetric
modules, Gorenstein algebras and derived equivalences*, arXiv:1506.03337v1,
source `references/items/arxiv/1506.03337v1/source/arxiv-source.tex`:
the relative-dimension formulas are at lines 1182–1202 and the explicit
n=0 validity at 1266. Their left-module and diagrammatic-composition
conventions are at 323–331. Applying their theorem to Lambda^op makes
their endomorphism algebra Gamma^op; translating it gives exactly
id(_Gamma Gamma)=2+M-resdim(tau M) and
id(Gamma_Gamma)=2+M-coresdim(tau^-1 M), as used here. Their hypothesis
that M is a nonprojective, noninjective generator-cogenerator holds.

## 8. Dimension, Cartan determinant, and finitistic dimensions

In the order P1,P2,P3,U_lambda,U_mu,S1,S2, the integer matrix whose
row V and column W is dim_k Hom_Lambda(V,W) is

```text
4 4 4 1 1 1 0
4 4 4 1 1 0 1
4 4 4 0 0 0 0
1 1 0 1 0 1 0
1 1 0 0 1 1 0
1 0 0 0 0 1 0
0 1 0 1 1 0 1.
```

The projective rows come from the dimension vectors. Projective columns
come from weak symmetry and injectivity. For the remaining block, the
only off-diagonal nonzero maps are the two socle inclusions S2->U_nu
and two top quotients U_nu->S1. Each indecomposable has residue
endomorphism field k. Thus Gamma is split basic with seven simple
types; the displayed matrix is its Cartan matrix up to transpose. The
sum of its entries is 56.

Its bottom-right 4-by-4 block has determinant 1. Eliminating that block
gives the Schur complement

```text
3 2 4
4 3 4
4 4 4,
```

whose determinant is 4. Thus det C_Gamma=4 as an integer, independently
of the characteristic. Finite global dimension would make the Cartan
matrix invertible over the integers: alternating classes of finite
projective resolutions express every simple class in terms of the
projective classes. Hence gldim Gamma is infinite.

Finally a nonzero module of finite projective dimension d has
Ext^d(-,Gamma)!=0, by its minimal projective resolution. The two
injective dimensions in (11) therefore bound finite projective
dimensions by six on both sides. The duals of the respective regular
modules attain six. Consequently both little finitistic dimensions
are exactly six.

## 9. Evidence and canonical implications

The lead checked the four approximation chains, source and target
conventions, minimality, and dimension shifts. Separate agents audited
the hard right chain and both right and left chains; the lead also
checked the dual generators and integer Hom matrix. The proof above
contains the complete argument and uses no computational evidence.

This proves GSC claim 92 and excludes this two-parameter family as a
counterexample to Gorenstein symmetry. Distinct extension classes permit
the relative resolutions to terminate, whereas the one-parameter
family in [claim 90's proof](2026-09-09-022227-mixed-markov-generators-have-infinite-self-injective-dimensions.md)
has both self-injective dimensions infinite. The general classical
conjectures remain open in this campaign, and the resolution count
is unchanged. No publication-novelty claim is made.
