# Right-brick socle ideals and Hom multiplicities

Date: 2026-10-26T08:05:23+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked

Keep the assumptions of Claim 163: A is basic over an algebraically
closed field of arbitrary characteristic, has at least two simple
classes, is E-finite, and every nonzero proper quotient is brick-finite.
Use finite left modules and D=Hom_k(-,k).

The ideal in the [simple socle reduction](2026-10-26-075451-simple-socle-ideals-and-rigid-quotient-lifts.md)
can be chosen to be a brick as a right module as well. More precisely,
there is a finite collection (K,S_j,Z,t,eta), with K a nonzero proper
two-sided ideal, S_j simple, Z a left brick quotient of DA,
1<=t<=dim A, and eta a primitive inward facet normal, such that

```text
K as a right module is isomorphic to DZ,
K as a left module is isotypic semisimple of type S_j,
dimvec Z=t eta,     dim Z<=dim A,                        (1)
```

and every faithful tau-rigid M admits one tuple with

```text
KM is isomorphic to S_j^(t eta(g(M))),
Tor_1^A(A/K,M)=0,
N=M/KM faithful tau-rigid over B=A/K, with pd_B N<=1.     (2)
```

For all i, KP_i is isomorphic to S_j^(t eta([P_i])). The collection of
possible indecomposable summands of N is finite. The square-zero or
simple-projective dichotomy and the finite rigid lifts in the preceding
note still apply.

If K is radical, it is square-zero and Z is a B-module. In that case

```text
Ext_B^1(N,Z)=0,
KM is isomorphic to S_j tensor_k D Hom_B(N,Z),            (3)
dim Hom_B(N,Z)=t eta(g(M))>0.
```

Thus the canonical sequence has kernel multiplicity measured by maps
to one fixed bounded brick over the proper quotient. No dimension
bound for N or M follows here.

## 1. Extracting a right brick while preserving the normal ray

Start with a tuple (I,W,eta) from the facet-annihilator construction
and one simple S_j occurring in soc W. The preceding note constructs
the ideal J given by the S_j-isotypic part of soc I. For some u>0,

```text
JP_i is isomorphic to S_j^(u eta([P_i])).                 (4)
```

In particular dimvec DJ=u eta, viewing DJ as a left module. The
inclusion of the right ideal J into A dualizes to a surjection DA -> DJ.
Choose a rational point theta in the relative interior of the facet
whose normal is eta. Then theta(DJ)=0, and every quotient of DJ has
nonnegative theta-value, since it is also a quotient of DA.

Choose a nonzero quotient Z of DJ of theta-value zero and minimal
dimension. It is a brick by the argument in
[the bounded brick-test note](2026-10-26-065741-bounded-brick-tests-and-the-orthogonality-obstruction.md):
the image and cokernel of a nonzero noninvertible endomorphism would
both be proper nonzero quotients of positive theta-value, contradicting
theta(Z)=0. Its dimension vector lies in the dual cone and annihilates
theta, so it lies on the normal ray. Therefore

```text
dimvec Z=t eta
```

for a positive integer t; integrality follows from primitivity of eta.
The surjection DA -> Z gives dim Z<=dim A, hence t<=dim A.

Dualize DJ -> Z to obtain a right submodule K=DZ of J. It is also
a left ideal. Indeed J is a sum of copies of the one-dimensional
simple S_j, so every a in A acts on the left of J as the scalar
given by its S_j-character. Every vector subspace of J, including K,
is invariant under that action. Thus K is a two-sided ideal and

```text
KP_i is isomorphic to S_j^(t eta([P_i])).                 (5)
```

It is nonzero and proper, and End_(A^op)(K)=k because Z is a brick.
Fix one choice of Z for each member of the finite original list and
each selected simple. This produces a finite list of K and Z.

## 2. A dimension squeeze preserves the exact reduction

For M assigned to the original tuple I, put s=eta(g(M))>0. Retain
the construction of the first note:

```text
0 -> P -> M^q -> V -> 0,
P containing A,  ann V=I,
eta(g(V))=0,  eta([P])=q s.                              (6)
```

Since K is contained in I, multiplication gives submodules

```text
KP contained in KM^q contained in P.
```

The first has dimension t eta([P])=q t s, by (5). On the other hand,
take a projective resolution 0 -> Q_1 -> Q_0 -> M -> 0. Restricting
its injective differential to KQ_1 gives an injection into KQ_0, and
KQ_0 maps onto KM. Consequently

```text
dim KM <= dim KQ_0-dim KQ_1=t eta(g(M))=t s.             (7)
```

Applied to M^q, this bounds the middle module in (6) by the dimension
of KP. Hence

```text
KM^q=KP,       dim KM=t s.                              (8)
```

The module KM is S_j-isotypic semisimple because K is, so (8) gives
the first assertion in (2). Equality in (7) also shows that
0 -> KQ_1 -> KQ_0 -> KM -> 0 is exact. Thus the resolution remains
injective modulo K, giving Tor_1^A(A/K,M)=0 and pd_B N<=1.
Tau-rigidity of N is the ideal-quotient theorem in Claim 59.

Finally (8) makes P/KP embed in N^q. The former contains A/K because
P contains A. Thus N is faithful over B, proving (2).

This argument does not assert that passing from I to an arbitrary
smaller ideal preserves the annihilator lemma. Both the proportional
dimension vectors in (5) and the projective sequence (6) are used.

## 3. Square-zero ideals and the brick Hom functor

The left semisimplicity of K gives rad A times K equal to zero. If
K is radical, K^2=0. If not, the argument in the preceding note
gives K=Ae_jA and P_j=S_j, and (2) is a maximal simple-projective
cut whose quotient is tau-rigid and of projective dimension at most
one over A itself.

Suppose K is radical. Since K^2=0, its dual Z is annihilated by K,
so Z is a B-module. The proof in Section 3 of the preceding note
applies to (2), giving

```text
Tor_1^B(K,N)=0,       K tensor_B N is isomorphic to KM.   (9)
```

Duality identifies the first group with D Ext_B^1(N,Z). For the
second, the right-module identification K=DZ and tensor--Hom duality
give

```text
DZ tensor_B N is isomorphic, as a vector space,
to D Hom_B(N,Z).
```

Its left A-action is the S_j-character, so this is exactly (3).
Each indecomposable summand H of N consequently satisfies
Ext_B^1(H,Z)=0 and has the unique tau-rigid lift with projective
dimension at most one and Tor_1^A(B,-)=0 described in the preceding
note. This again yields finitely many lifts, with their mutual
compatibility still unestablished.

If the associated brick of an indecomposable M is faithful, that note's
endomorphism identity now becomes

```text
dim End_A(M)
 =dim End_B(N)
  -dim Hom_B(N,Z) dim Ext_B^1(N,S_j).                    (10)
```

It holds in the radical case. The kernel and quotient multiplicities
can both grow with N, so the identity itself supplies no upper bound.

## Canonical implications

Strengthen the simple-socle portion of Claim 163 by choosing the ideal
to be a right brick and recording (3). This connects its canonical
kernel to a bounded brick Z from the facet test, without claiming that
Z is orthogonal to faithful bricks or supplies a semibrick replacement.
The general finite-size uniqueness target remains open. No computation,
data output, source download, subagent audit or manuscript edit is used.
