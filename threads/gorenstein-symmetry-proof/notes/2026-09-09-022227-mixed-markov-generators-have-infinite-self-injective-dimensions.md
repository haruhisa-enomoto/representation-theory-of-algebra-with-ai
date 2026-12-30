# Mixed Markov generators have infinite self-injective dimensions

Date: 2026-09-09T02:22:27+09:00
Agent: /root and /root/boundedness_construction; independently audited by
/root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited, not owner-checked.

Let k be any field and q,lambda be nonzero elements of k. Let Lambda(q)
be the established 36-dimensional skew Markov algebra, and use finite
right Lambda-modules. Put

```text
U=U_lambda,  M=Lambda direct-sum U direct-sum S1 direct-sum S2,
Gamma=End_Lambda(M),
X0=P1/soc(P1),   Y0=rad(P2).
```

Endomorphisms multiply by ordinary composition. Then

```text
{X : M-resdim(X)<infinity}  = add(M direct-sum X0),
{Y : M-coresdim(Y)<infinity}= add(M direct-sum Y0).
```

Every finite relative dimension is at most one; X0 and Y0 have their
respective dimensions exactly one. Consequently

```text
id(_Gamma Gamma)=id(Gamma_Gamma)=infinity,
findim(mod-Gamma)=findim(Gamma-mod)=3.
```

The conclusion includes q=1. No finite resolution walk is a proof input.
This closes this endomorphism-algebra construction, not Gorenstein symmetry
in general.

The algebra Gamma is split basic with six simples and dimension 49.
Indeed, for N=U direct-sum S1 direct-sum S2, its endomorphism ring has
dimension five: besides the three identities, its only nonzero off-diagonal
Hom spaces are k p and k j from (3). The two Hom spaces between Lambda
and N each have dimension dim N=4, by projective Nakayama duality and
weak symmetry. Thus dim Gamma=36+4+4+5=49.

## 1. Algebra and module inputs

The arrows are a,A:1->2, b,B:2->3, c,C:3->1, and paths multiply in
traversal order. The presentation is

```text
ab=q^-1 AbCaB,   AB=q aBcAb,
bc=BcAbC,       BC=bCaBc,
ca=CaBcA,       CA=cAbCa,
abC=bcA=caB=ABc=BCa=CAb=0.
```

The canonical elementary path-basis proof gives self-injectivity,
dim(Pi)=12, dimension vector (4,4,4), soc(Pi)=Si, and exact minimal
sequences, with vertex indices taken cyclically,

```text
0 -> Si -> Pi -> P_(i+2)^2 -> P_(i+1)^2 -> Pi -> Si -> 0.   (1)
```

Thus Omega^4 Si=Si, Omega^3 Si=Pi/soc(Pi), and

```text
top(Omega^2 Si)=S_(i+2)^2,
soc(Omega^2 Si)=S_(i+1)^2,
soc(Pi/soc Pi)=S_(i+2)^2,
top(rad Pi)=S_(i+1)^2.                                  (2)
```

For the socle of Omega^2, its inclusion in P_(i+1)^2 bounds the socle
above, and the radical differential kills all of soc(P_(i+1)^2).
For the quotient Pi/soc(Pi), the two length-five normal paths give the
displayed socle directly.

The module U has dimension vector (1,1,0), a=lambda and A=1. There is a
nonsplit exact sequence

```text
alpha: 0 -> S2 --j--> U --p--> S1 -> 0.                  (3)
```

Its top is S1, its socle is S2, and End(U)=k. Its minimal projective
presentation begins P2 --left(a-lambda A)--> P1 -> U. The already audited
Nakayama computation gives nu(U_lambda)=U_(lambda/q), whereas
Omega^2 U_lambda=U_(q lambda). Hence tau U=U=tau^-1 U.
The Nakayama functor fixes every simple, so tau Si=Omega^2 Si and
tau^-1 Si=Omega^2 Si.

Exact inputs are recorded in:

- [The skew Markov construction](../../periodicity-conjecture-proof/notes/2026-09-08-222812-twisted-periodic-algebra-with-a-nonperiodic-module.md),
  the path basis, simple resolutions, and U recurrence;
- [The Nakayama and translation calculation](2026-09-08-234425-finite-parameter-endomorphism-algebras-are-two-gorenstein.md),
  Sections 1--2, the Frobenius form, translation convention, and resolutions
  of the Gamma-injectives.

All these elementary inputs hold over every field with q,lambda nonzero.
Algebraic closedness used elsewhere for bimodule periodicity is not needed
here.

## 2. Relative exact structures and minimality

A right M-approximation is an epimorphism M0->X, M0 in add(M), such
that Hom(M,M0)->Hom(M,X) is onto. Choose it right minimal, and iterate
on the kernel. The dual convention defines minimal left approximations
and relative cosyzygies. Ordinary exactness follows because M is both a
generator and a cogenerator.

In the exact structure defined by Hom(M,-)-exact short sequences, the
relative projectives are add(M), while the relative injectives include
Lambda and tau U=U. Dually, Lambda and tau^-1 U=U are relative
projectives for the Hom(-,M)-exact structure. Here is a direct reason for
the assertion about U. Auslander--Reiten duality pairs
Ext^1(X,tau U) with stable Hom(U,X). If every U->X lifts along E->X,
then every pullback of the extension 0->K->E->X->0 along U->X is
zero. After any pushout K->tau U, all these pullbacks are still zero,
so the perfect pairing makes the pushout split. Thus every map K->U
extends to E; this is relative injectivity. The dual argument gives the
other assertion.

Therefore a positive minimal right relative syzygy has no Lambda- or
U-summand. An inclusion of such a summand splits relatively, hence
ordinarily, putting a nonzero summand of the approximation source inside
its kernel and violating right minimality. Dually, positive minimal left
cosyzygies have no Lambda- or U-summand.

We will also use this elementary form of minimality: if a kernel has a
simple summand S and its inclusion into the approximation source has an
invertible component to an S-summand there, then the inclusion of S splits,
again contradicting right minimality. Hence such components are zero,
since End(S)=k. The dual statement applies to a final epimorphism.

## 3. The two forbidden terminal simples

Every radical map S2->M' with M' in add(M) factors through j:S2->U.
Indeed, its components to S1 and S2 are zero; its U-components are
multiples of j; and a map to a Lambda-projective extends along j because
that projective is injective. The class alpha in (3) is nonzero and is
killed by pushout along j.

If a positive minimal right relative syzygy K had an S2-summand, its
inclusion in M0 would therefore kill the corresponding nonzero element
of Ext^1(S1,K). But Hom(M,-)-exactness gives an injection

```text
Ext^1(S1,K) -> Ext^1(S1,M0),                             (4)
```

a contradiction. Thus a positive minimal right relative syzygy has no
S2-summand. Together with Section 2, this means that a nonzero terminal
kernel in add(M) must be S1^a with a>0.

Dually, every radical map M'->S1 factors through p:U->S1. Components
from S1 and S2 vanish, components from U are multiples of p, and maps
from projectives lift along p. Pullback along p kills alpha. The dual
Ext injection therefore excludes S1 from every positive minimal left
relative cosyzygy. A nonzero terminal left cosyzygy in add(M) must be
S2^a with a>0.

## 4. A uniform Ext gate excludes length at least two

We have

```text
Ext^1(S2,M)=0,       Ext^1(M,S1)=0.                     (5)
```

For the simple pairs this follows from the quiver, which has arrows
only 1->2->3->1. The projective/injective terms cause no Ext.
Applying Ext^1(S2,-) and Ext^1(-,S1) to (3), the vanishing of
Ext^1(S2,S2), Ext^1(S2,S1) and Ext^1(S1,S1) gives both groups
involving U. These proofs are independent of field and parameter order.

For every positive right relative syzygy K, the long exact sequence and
Hom(M,-)-exactness give

```text
Ext^1(S2,K) injects into Ext^1(S2,M0)=0.                (6)
```

Similarly every positive left relative cosyzygy L satisfies

```text
Ext^1(L,S1)=0.                                         (7)
```

Suppose a finite minimal right relative resolution has length d>=2.
Its nonzero last kernel is S1^a by Section 3. The inclusion S1^a->M_(d-1)
can land only in socles of P1-copies: Hom(S1,U)=Hom(S1,S2)=0;
Hom(S1,Pj)=0 for j!=1; and components to S1-copies are zero by
minimality. Write M_(d-1)=P1^b direct-sum Q, where Q has no P1-summand.
The inclusion is a rank-a scalar matrix on the socles. A block-diagonal
GL_b(k) automorphism of P1^b, together with a basis change of S1^a,
makes it the standard inclusion into the first a socles. Crossmaps to Q
are absent, and cross-automorphisms are not needed. Consequently

```text
K_(d-1) = X0^a direct-sum P1^(b-a) direct-sum Q.         (8)
```

But the injectivity of P1 and (1) give

```text
Ext^1(S2,X0) = Ext^2(S2,S1) = k^2.                     (9)
```

The last equality is read from the degree-two projective term P1^2 in
the minimal resolution of S2; applying Hom(-,S1) has zero differentials.
As d-1>=1, (8)--(9) contradict (6). Thus every finite right relative
resolution has length at most one.

For the dual proof, a finite left relative coresolution of length d>=2
ends in S2^a. The final radical epimorphism M_(d-1)->S2^a can only use
top maps from P2-copies: Hom(U,S2)=Hom(S1,S2)=0, components from
S2-copies vanish by minimality, and other projectives have no map to S2.
Normalize the scalar matrix as above. Its kernel, the preceding positive
cosyzygy, contains Y0^a. Dimension shifting gives

```text
Ext^1(Y0,S1) = Ext^2(S2,S1) = k^2,                     (10)
```

contradicting (7). Thus every finite left relative coresolution also has
length at most one.

## 5. Exact finite relative classes

For a right resolution of length exactly one, the normalization leading
to (8) shows that its target belongs to add(M direct-sum X0).
Conversely, P1->X0 is a right M-approximation with kernel S1.
Indeed soc(X0)=S3^2 by (2), so Hom(S1,X0)=Hom(S2,X0)=0.
Every map U->X0 kills soc(U)=S2 and then factors through S1, hence is
zero. Maps from projectives lift along this epimorphism. X0 is an
indecomposable nonprojective of dimension 11, so it is not in add(M)
(whose indecomposable summands have dimensions 12,2,1). Its relative
dimension is therefore exactly one. This proves the first classification.

Dually, top(Y0)=S3^2, so all maps Y0->U,S1,S2 are zero. The injective
envelope Y0->P2 is a left M-approximation with cokernel S2. It gives
relative coresolution dimension exactly one and the second classification.
Indecomposability of X0 and Y0 also follows by applying the stable
syzygy equivalence to simples, and then noting that these minimal
(co)syzygies have no projective summands.

## 6. Both self-injective dimensions are infinite

Set T_i=tau Si=Omega^2 Si. For T2, (2) gives soc(T2)=S3^2, so
Hom(S1,T2)=Hom(S2,T2)=Hom(U,T2)=0, the last by the same top-to-socle
argument as in Section 5. Thus its minimal right M-approximation is
its ordinary projective cover

```text
P1^2 -> T2,
```

whose kernel is Omega^3 S2, an indecomposable module of dimension 11.
This kernel is not in add(M). Hence T2 has relative resolution dimension
greater than one, and Section 4 proves that its dimension is infinite.

For T1, top(T1)=S3^2 makes every map T1->U,S1,S2 zero. Its minimal
left M-approximation is therefore its injective envelope

```text
T1 -> P2^2,
```

whose cokernel is Omega S1, again indecomposable of dimension 11 and
outside add(M). Its relative coresolution dimension is likewise infinite.

For clarity, the endomorphism-algebra implication needs no finiteness
assumption or appeal to low-dimensional symmetry. Let H=Hom(M,-).
Dualizing a projective presentation of any summand V of M gives the
canonical exact sequence of right Gamma-modules

```text
0 -> H(tau V) -> H(nu P1(V)) -> H(nu P0(V))
  -> D Hom(V,M) -> 0.                                  (11)
```

The two middle terms are Gamma-projective. Furthermore
pd_Gamma H(X)=M-resdim(X), with infinity allowed: the functor H is
fully faithful since M is a generator, and its projective resolutions
are exactly the images of right M-resolutions. Taking V=S2 in (11)
therefore gives a right Gamma-injective of infinite projective dimension.
It is a summand of D Gamma, so id(_Gamma Gamma)=infinity.

The dual injective-copresentation sequence begins with
Hom(tau^-1 V,M) and resolves the left Gamma-injective D Hom(M,V).
Its projective dimension is controlled by the left M-coresolution
dimension. Taking V=S1 and tau^-1 S1=T1 gives
id(Gamma_Gamma)=infinity.

## 7. Both little finitistic dimensions are exactly three

Let Z be a finite right Gamma-module of finite projective dimension.
Take its first two projective terms as H(M1)->H(M0), and use full
faithfulness on add(M) to write the differential H(f). Then

```text
Omega_Gamma^2 Z = ker H(f) = H(ker f).
```

If pd Z>=2, its second syzygy has finite projective dimension equal to
M-resdim(ker f), which is at most one. If pd Z<2 there is nothing to
check. Thus findim(mod-Gamma)<=3.

For the lower bound, pd H(X0)=1 by Section 5. Choose an injective
copresentation of X0 as a Lambda-module,
0->X0->I0->I1, and apply H. It gives

```text
0 -> H(X0) -> H(I0) -> H(I1) -> Z0 -> 0,                (12)
```

where Z0 is the displayed cokernel and H(I0),H(I1) are projective,
since Lambda is self-injective and Lambda lies in add(M). Dimension
shifting in (12) gives pd Z0=3: pd H(X0)=1 implies there is a finite
Gamma-module W with Ext^1(H(X0),W)!=0, and then
Ext^3(Z0,W)=Ext^1(H(X0),W)!=0. The upper bound proves equality.

For left modules use Hom(-,M), Y0, and an ordinary Lambda-projective
presentation P1->P0->Y0->0. Its dual-Hom image is

```text
0 -> Hom(Y0,M) -> Hom(P0,M) -> Hom(P1,M) -> Z1 -> 0.
```

The same argument gives pd Z1=3 and findim(Gamma-mod)=3.
Explicit choices from (1) give the following projective resolutions:

```text
0 -> H(S1) -> H(P1) -> H(P3^2) -> H(P2^2) -> Z0 -> 0,
0 -> Hom(S2,M) -> Hom(P2,M) -> Hom(P3^2,M)
  -> Hom(P1^2,M) -> Z1 -> 0.
```

All adjacent terms come from distinct indecomposable types, so these
resolutions are minimal. No bounded numerical calculation is needed for
either value.

## Scope

This theorem rules out asymmetric self-injective dimensions in this
specific family, even though its endomorphism algebra is not self-opposite
for q!=1. It gives no proof of general Gorenstein symmetry. The finite
QPA prefixes that suggested the argument remain discovery diagnostics;
they are not dependencies of the all-degree conclusion.

## Canonical implications

Claim 90 records both infinite self-injective dimensions, both little
finitistic dimensions, and the exact finite relative classes for this
family. Its previous self-oppositeness classification remains valid:
Gamma is self-opposite exactly when q=1. The construction is therefore
excluded for every permitted parameter, including the nonsymmetric cases.
The general Gorenstein symmetry conjecture remains open.

The discovery computation used the Rust QPA Python binding 0.1.0 over Q,
q=2, lambda=1. Three four-step diagnostic walks completed, and the fourth
was stopped after three steps once the symbolic proof closed the family.
These fifteen completed steps are not a certificate of infinity and do
not enter the proof. They remain disposable scratch, with no new data/
artifact or computational claim. No GAP/QPA run was used.
