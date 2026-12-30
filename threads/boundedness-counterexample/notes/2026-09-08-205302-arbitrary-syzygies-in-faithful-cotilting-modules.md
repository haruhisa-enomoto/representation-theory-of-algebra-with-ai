# Arbitrary syzygies inside faithful cotilting modules

Date: 2026-09-08T20:53:02+09:00
Agent: /root/phantom_presilting; audited by /root/boundedness_construction and /root
Status: proved/agent; independent audit passes.

The terminal self-Ext quotient used by the monomial proof has a universal
minimal-resolution version. Its routine dimension-shifting identity is not
a new Boundedness reduction. The substantive obstruction below is that the
projective-cover-target strengthening required by the syzygy tau-rigidity
route fails even for faithful, full-rank cotilting modules. Moreover their
syzygies can contain any module over an arbitrary finite-global-dimension
algebra.

## General construction

Let A be a finite-dimensional split basic C-algebra of finite global
dimension, let R be a nonzero finite right A-module, and form the one-point
extension

```text
         [ C  R ]
    B =  [ 0  A ].
```

Write e* for the new vertex, P*=e*B, and S* for its simple top. An old
A-module is regarded as a B-module with zero new-vertex component. The old
projectives remain projective over B. There is an exact sequence

```text
0 -> R -> P* -> S* -> 0.                                    (1)
```

It is the projective-cover sequence of S*. The new vertex is a source,
so S* is also injective: the left ideal Be* is one-dimensional and
D(Be*)=S*. Consequently S* is self-orthogonal, despite its minimal
projective resolution having the entire minimal A-resolution of R as
its tail. Specifically Omega_B S*=R, and
pd_B S*=pd_A R+1. Since all the old simples retain their projective
dimensions, B has finite global dimension

```text
gldim B = max(gldim A, pd_A R+1).
```

Take the basic injective cogenerator U=D(_B B). It is faithful, sincere,
has precisely n(B)=n(A)+1 indecomposable types, and is self-orthogonal.
It is a classical cotilting module of injective dimension zero. Finite
global dimension also makes it a classical tilting module: its projective
dimension is finite, and an injective coresolution of B is a finite
coresolution by objects in add U.
Because S* is a direct summand of U, minimal projective covers give

```text
Omega_B U = R direct-sum W
```

for some W, and P* is a direct summand of the minimal projective cover
P(U). Old projective resolutions show that Ext_B between old modules is
the same as Ext_A. Hence for every m>=1,

```text
Ext^m_A(R,R) is a direct summand of
Ext^m_B(Omega_B U,Omega_B U).                                (2)
```

There is a second exact consequence. In positive degrees, applying
Hom_B(-,P*) to (1) gives

```text
Ext^(m+1)_B(S*,P*) = Ext^m_B(R,P*) = Ext^m_A(R,R),  m>=1.    (3)
```

For the second equality, use the old projective resolution of R and
the fact that P* restricts to R on the old algebra. The two summand
inclusions S*|U and P*|P(U) now imply

```text
Ext^m_A(R,R) is a direct summand of
Ext^(m+1)_B(U,P(U)),  m>=1.                                 (4)
```

Thus nonrigidity, and indeed every positive self-Ext group of the arbitrary
old module R, survives in the first syzygy of a faithful self-orthogonal
module and in its higher Ext groups into its projective cover. There is
no cancellation in (2) or (4): Ext is additive in both finite direct-sum
variables.

## Explicit projective-dimension-two witness

Let A be the Kronecker algebra with arrows a,b:1->2. Let R have
one-dimensional vector spaces at both vertices, with Ra=1 and Rb=0.
Its minimal projective resolution is

```text
0 -> P2 --b--> P1 -> R -> 0.
```

Applying Hom_A(-,R) gives the zero map C --Rb--> C. Therefore

```text
pd_A R=1,   End_A(R)=C,   Ext^1_A(R,R)=C.
```

The one-point extension is the explicit three-vertex monomial algebra

```text
0 --c--> 1 ==a,b==> 2,       relation cb=0
```

with traversal-order products. Its basis is e0,e1,e2,c,a,b,ca, and
gldim B=2. The new simple S0 has resolution

```text
0 -> P2 --b--> P1 --c--> P0 -> S0 -> 0,
```

and is injective. For U=D(_B B), the preceding general construction gives

```text
U faithful and basic,  |U|=3=n(B),
id_B U=0,  pd_B U=2,  Ext_B^{>0}(U,U)=0,
Ext^1_B(Omega U,Omega U) contains C,
Ext^2_B(U,P(U)) contains C.
```

The last inclusion can also be checked directly on its two specified
summands: Hom_B(P1,P0)=C -> Hom_B(P2,P0)=C is multiplication by the
zero b-map of rad P0=R, so Ext^2_B(S0,P0)=C. No computational algebra
calculation is used.

In particular Omega U is not tau-rigid: a tau-rigid module is rigid,
whereas its first self-Ext is already nonzero. This directly refutes
the universal claim that a finite-pd self-orthogonal U has a tau-rigid
first syzygy, and also directly refutes the proposed projective-cover
vanishing Ext^2(U,P(U))=0. The faithful and full-rank assumptions do not
repair either assertion.

## What the terminal quotient does and does not supply

For a minimal finite projective resolution with pd M=d>0 and any target N,
the terminal Ext group is the cokernel of

```text
Hom(P_(d-1),N) -> Hom(P_d,N).
```

For N=M, the boundaries have image in rad M, since the resolution
differential is radical. Thus vanishing of this Ext group forces
Hom(P_d,top M)=0; when d>=2, the penultimate self-Ext vanishing similarly
forces every cycle P_(d-1)->M to have radical image. These are the general
minimal-resolution counterparts of the top gates already recorded in
claim 60 and used more strongly in the monomial class.

To replace the target M by its projective cover is an additional assertion,
not a consequence of this quotient. Even when every P_d->M factors through
P_d->P_(d-1), a map P_d->P(M) need not admit such a factorization with
target P(M). The explicit cotilting example proves that this failure
survives all positive self-Ext vanishing, finite global dimension, faithfulness,
and full indecomposable rank.

Claim 62 correctly uses tau-rigidity of Omega M, equivalently the indicated
projective-cover Ext vanishing in the projective-dimension-two setting,
as a sufficient completion condition. The present example shows that this
condition cannot be promoted to a necessary universal step in a proof of
Boundedness; it already excludes cotilting modules whose bound and completion
are established. No Boundedness counterexample is obtained here.

## Canonical implications

The first syzygy of a self-orthogonal module need not be rigid, even for a
faithful full-rank tilting and cotilting module of projective dimension two.
The projective-cover vanishing in claim 62 remains a sufficient condition;
it is not a universal consequence of self-orthogonality. A general proof
must accommodate the arbitrary finite-global-dimension module R in this
construction. No classical conjecture or new algebra-class bound is proved.
