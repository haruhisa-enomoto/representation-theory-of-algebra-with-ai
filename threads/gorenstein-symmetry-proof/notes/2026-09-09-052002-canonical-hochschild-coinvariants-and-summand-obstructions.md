# Canonical Hochschild coinvariants and the remaining summand obstruction

Date: 2026-09-09T05:20:02+09:00
Agent: /root/gsc_n2; canonical integration by /root
Status: proved/agent
Provenance: /root/gsc_n2 developed the cyclic-trace argument and hereditary
realization. /root/gsc_n2/tau_orbit_transport_audit independently checked
both, including the two actions and degree-one spectral sequence. /root
checked the complete written proof and the explicit examples.

## 1. Setup and a new vanishing

Use the current GSC claim 91 and its canonical note
[canonical action note](2026-09-09-045428-canonical-ext-actions-diagonal-corners-and-target-grade.md).
Thus A is finite-dimensional, T=D(A) is a RIGHT module of projective
dimension two, W is the kernel of the minimal right add(T)-approximation
onto the second right cosyzygy of A, and

```text
R=End_right-A(T)=A,
Delta=Ext_right-A^2(T,A),
L=Delta tensor_R T=Ext_right-A^1(W,W),
S=End_right-A(W),   Sbar=S/(maps through injectives).
```

Delta has the TARGET left A-action and SOURCE right R-action. L is an
A-bimodule using these actions, identified with restriction of its full
Sbar-bimodule structure along the canonical map alpha:A->Sbar. In
particular this is not a replacement of the source action by the target
action. The existing target-grade theorem says

```text
Hom_left-A(Delta,A)=Ext_left-A^1(Delta,A)=0.
```

For a bimodule B write HH_0(A,B)=B/[A,B], where [A,B] is the k-span
of all ab-ba. There is a cyclic isomorphism

```text
HH_0(A,Delta tensor_A T)
     = HH_0(A,T tensor_A Delta).                         (1)
```

Explicitly [delta tensor t] is sent to [t tensor delta]. Balancing on one
side becomes the commutator relation on the other, and conversely; the
inverse reverses the two tensor factors again. The canonical R=A
identification is the one used in the setup.

Finite-dimensional tensor-Hom duality gives

```text
D(T tensor_A Delta)=Hom_left-A(Delta,DT)
                   =Hom_left-A(Delta,A)=0.
```

Consequently

```text
HH_0(A,L)=0,
HH_0(Sbar,Ext^1(W,W))=0.                                (2)
```

The second assertion follows because the Sbar commutator space contains
the commutators coming from alpha(A). Thus its coinvariant space is a
quotient of the first, already zero, space. This uses no surjectivity of
alpha.

The cyclic argument uses
the actual evaluated source module Delta, and cyclically places its
TARGET left action next to T.

## 2. A checked degree-one refinement, with its precise scope

The same source-target rotation also proves

```text
HH_1(A,L)=0.                                             (3)
```

Here is the homological-degree convention and spectral-sequence proof.
Derived tensors of modules are taken in nonnegative homological degrees.
Derived cyclicity of Hochschild trace identifies

```text
HH_*(A,Delta tensor_A^L T)
       = HH_*(A,T tensor_A^L Delta).                     (4)
```

One can obtain (4) by the two-sided bar construction: resolve the two
balanced joins between Delta and T independently, take the cyclic
quotient, and exchange the joins by rotating the cyclic word. Both
iterated bar totalizations compute the displayed derived Hochschild
traces. The construction uses ordinary tensor signs and works over any
field.

The coefficient complex on the right of (4) has homology only in degree
two, since

```text
D Tor_i^A(T,Delta)=Ext_left-A^i(Delta,A),
pd_right T=2.
```

Its total Hochschild homology therefore vanishes in degrees zero and
one. On the left the first-quadrant hyperhomology spectral sequence is

```text
E^2_(p,q)=HH_p(A,Tor_q^A(Delta,T))
           => HH_(p+q)(A,Delta tensor_A^L T).
```

The entries (0,0) and (1,0) have no incoming or outgoing differential
on any page r>=2. As Tor_0(Delta,T)=L, they give (2) and (3).
This argument does NOT transfer HH_1 vanishing to Sbar along alpha;
only the degree-zero quotient argument made that transfer.

## 3. The isotypic obstruction and semisimple extraction

Now assume k is algebraically closed. More generally the argument works
when the semisimple quotient of Sbar is split over k.

Let E=Ext^1(W,W), and let J=rad(Sbar). If E is nonzero, its quotient

```text
Etop=E/(JE+EJ)
```

is nonzero: the ideal J tensor Sbar^op + Sbar tensor J^op in the
enveloping algebra is nilpotent, so this is Nakayama's lemma for a
finite bimodule. The map E->Etop induces a surjection on HH_0.

If Sbar/J has just one simple block, it is a full matrix algebra over
k. Every nonzero bimodule over that matrix algebra is a sum of copies
of the ordinary matrix bimodule, whose HH_0 is k. This contradicts (2).
Thus a nonzero E requires at least two simple blocks of Sbar/J.

The minimal canonical W has no injective summands. For any noninjective
indecomposable C, an endomorphism of C factoring through an injective is
not invertible, since otherwise C would split from that injective.
The injective-factor ideal is therefore contained in rad End(W), and
Sbar/J has one block for each nonisomorphic indecomposable summand of W.
The existing minimal-kernel equivalences give E=0 iff W=0. Hence:

> Over an algebraically closed field, the minimal canonical W is zero
> or contains at least two nonisomorphic indecomposable summands.

In particular a nonzero isotypic canonical kernel is impossible, even
when its stable endomorphism algebra has a nonzero radical. This improves
the former stable-division-only discussion, but is not GSC in general.

If Sbar itself is semisimple, Morita decomposition gives

```text
HH_0(Sbar,E)=direct-sum_i p_i E p_i
```

for one primitive matrix idempotent p_i in each simple block. Thus every
indecomposable C of W satisfies Ext^1(C,C)=0. Its higher positive
self-Ext already vanishes, since Ext^i(W,W)=0 for i>=2. If W is
nonzero, any such C is noninjective, has projective dimension at most
two, and lies in T^{perp>0}; therefore T direct-sum C is the established
finite-projective-dimension self-orthogonal Boundedness witness, and
DC is the established left Auslander--Reiten witness. This is a
conditional construction, not the assertion that Sbar is semisimple
or that a nonzero canonical W exists.

Without semisimplicity, (2) still says that Etop has no diagonal simple
bimodule block. A diagonal class in E may survive deeper in JE+EJ,
generated by noninvertible morphisms between distinct summands.

## 4. The trace criterion alone cannot choose a rigid summand

There is an actual hereditary-module counterexample to that extrapolation.
Let A'=kQ for the acyclic quiver with two arrows 1->2 and two arrows
2->3. For arbitrary lambda,mu in k take

```text
X=(k,k,0),    first pair of arrows (1,lambda),
Y=(0,k,k),    second pair of arrows (1,mu),
U=X direct-sum Y.
```

Then End(X)=End(Y)=k, Hom(X,Y)=0 and Hom(Y,X)=kf, where f is identity
at vertex 2. Moreover

```text
Ext^1(X,X)=k,  Ext^1(Y,Y)=k,
Ext^1(Y,X)=0,
Ext^1(X,Y)=k^4/k((1,lambda),-(1,mu)).                    (5)
```

Formula (5) is the two-term arrow complex for representations of an
acyclic quiver: its vertex-Hom term is k and its arrow-Hom term is
k^2 direct-sum k^2. The unique vertex scalar produces the displayed
one-dimensional differential image.

Pushout along f projects (5) onto k^2/k(1,lambda), the self-Ext of X;
pullback along f projects it onto k^2/k(1,mu), the self-Ext of Y.
The combined map to those two quotients is surjective. Idempotent
commutators remove the off-diagonal Ext block, and the commutators with
f remove both diagonal blocks. Thus

```text
HH_0(End(U),Ext^1(U,U))=0,
pd U=1,          Ext^{>=2}(U,U)=0,
Ext^1(X,X) and Ext^1(Y,Y) are both nonzero.               (6)
```

Neither indecomposable direct summand is rigid. This shows that adding
finite pd<=2 and vanishing second self-Ext to (2) still does not force
the desired extraction. Here HH_1(End(U),Ext^1(U,U))=k; no vanishing of
that group was claimed for the canonical stable endomorphism algebra.

The example is NOT canonical and is not in the full required
T-perpendicular category. For example Ext^1(S1,X)=k and S1 is an
injective A'-module. It does not realize a hypothetical GSC defect.
The action calculation (5)–(6) was checked independently using the
explicit two-term arrow complex.

Even the stronger abstract assertion with HH_0=HH_1=0 would fail:
take S'=k(1 --a-> 2), a bimodule E' with

```text
e1 E' e1=kd1,   e2 E' e2=kd2,
e2 E' e1=ku direct-sum kv,   e1 E' e2=0,
a u=d1, u a=0, a v=0, v a=d2,
```

and all remaining radical actions zero. These commuting actions give a
bimodule. The hereditary Hochschild differential
e2E'e1 -> e1E'e1 direct-sum e2E'e2 is an isomorphism, sending u and v
to the two diagonal basis vectors, with the usual sign on the latter.
Thus both HH_0 and HH_1 vanish, but both primitive diagonal corners are
nonzero. No actual End/Ext realization of this last abstract pair is
asserted or needed.

## 5. Canonical implications

The actual new canonical constraint is (2), with the target-A refinement
(3). It excludes an isotypic nonzero W and produces a rigid proper
summand under split semisimplicity of Sbar. The general radical case
remains open. The hereditary example identifies why pd<=2 and Ext^2=0
do not supply the missing step by themselves.

GSC claim 93 records the cyclic constraints and their summand consequences.
Claim 91 retains the evaluated-defect and action identifications on which
they depend. No new classical conjecture has been resolved.

## 6. Why the separate tensor constraints are insufficient

For completeness there is also a concrete countermodel to an argument
using only target grade, right injective generation and low Tor. Let H
be the path algebra of the outward fork 1→2, 1→3, and set A=H⊗H.
Then dim A=25 and gldim A=pd(D(A)_A)=2. The upper bound follows by
tensoring hereditary resolutions; the injective I_2 has resolution
0→P_3→P_1→I_2→0 and nonzero Ext¹(I_2,H), so I_2⊗I_2 gives the
lower bound two. Direct commutativity of arrow
maps gives Hom_H(DH,H)=0: a map from either length-two injective into
the branching projective is killed by the branch missing in its source;
all remaining injective-to-projective maps vanish as well. Consequently
Hom_A(D(A),A)=0 and the injective trace ideal is zero.

Let U be the left simple H-module at vertex 2. Its projective resolution
is 0→H e_1→H e_2→U→0, with first map right multiplication by the
arrow 1→2. Its dual has injective differential e_2H→e_1H, with
cokernel of dimension two. Thus M=U⊗U is a one-dimensional left
A-module satisfying Ext_left^i(M,A)=0 for i≠2 and
Ext_left²(M,A)≅k⁴. Put T=D(A) and B=M⊗_k T with its outer A-actions.
Then B is a nonzero right injective in T^{perp>0}∩Fac(T), its target-left
grade is two, and both trace-ideal annihilations hold. Nevertheless
for v=(2,2) its diagonal e_v B e_v has dimension one.

Duality gives T⊗_A^L M≅k⁴[2]. Hence, in cohomological notation,

    B⊗_A^L B≅B⁴[2],
    B⊗_A^L ... ⊗_A^L B≅B^(4^(r−1))[2(r−1)].

In particular B⊗_A B=Tor_1^A(B,B)=0, while the derived powers have
unbounded cohomological degrees as r increases. This does not contradict
gldim A=2: subsequent factors are shifted complexes. These statements
were independently checked from the fork resolutions. The actual
canonical evaluated defect for this finite-global-dimension algebra is
zero; B is explicitly a different bimodule. The example does not supply
a nonzero canonical W.
