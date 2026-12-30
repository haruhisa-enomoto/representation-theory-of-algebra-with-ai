# Tensor-Kronecker sharpness for the derived-return condition

Date: 2026-09-09T10:24:18+09:00
Agent: /root and /root/gsc_n2; independently audited by /root/gsc_n2/tau_orbit_transport_audit
Independent representation and Tor audit: /root/gsc_n2/tau_orbit_transport_audit
Origination: /root proposed the example and requested the bounded audit.
Status: proved/agent; independently audited. No canonical occurrence is asserted.

## 1. The example and conventions

Work over C. Let K be the path algebra of the two-arrow Kronecker
quiver 1 --a,b--> 2, with a,b in e_2 K e_1. Left modules are the
usual representations carrying maps from their vertex-1 space to
their vertex-2 space. Let

```text
sigma(e_i)=e_i, sigma(a)=a, sigma(b)=-b,
B=(D K)_sigma,
S=K tensor K, E=B tensor B,
R=(C --a=1,b=0--> C), X=R tensor R.
```

The subscript on B twists its RIGHT action: f*r=f sigma(r).
With tau=sigma tensor sigma, E=(D S)_tau. The following assertions
all hold:

```text
gl.dim S=2;
e E e=C for each of the four primitive vertex idempotents e;
HH_0(S,E)=HH_1(S,E)=0;
Tor_0^S(E,E)=Tor_1^S(E,E)=0;
E is injective as a right S-module;
Hom_S({}_S E,S)=Ext_S^1({}_S E,S)=0;
E tensor_S^L X ~= X[2], with X!=0.
```

Thus these conditions alone do not force a zero diagonal corner or
vanishing of the module in the derived return. The additional canonical
evaluation and A-dual identities are not realized by this construction.

## 2. Single-factor Hom and the global-dimension calculation

The indecomposable projective and injective left K-modules are

```text
P1: dimensions (1,2), arrows the two coordinate inclusions,
P2: dimensions (0,1),
I1: dimensions (1,0),
I2: dimensions (2,1), arrows the two coordinate projections.
```

Every map from I1 to P1 or P2 is zero: for P1, compatibility with
both arrows forces its vertex-1 component to vanish. A map I2->P2
must be zero because both projections onto its vertex-2 source are
surjective. For a map I2->P1, write its components as a row u and
a column v. Compatibility says

```text
v(1,0)=(1,0)^T u,
v(0,1)=(0,1)^T u.
```

These equations force u=v=0. Therefore

```text
Hom_K(D K,K)=0.                                      (1)
```

The tensor algebra S has global dimension at most two, using tensor
projective resolutions of its four simple modules. It has global
dimension exactly two because
Ext_S^2(S1 tensor S1,S2 tensor S2) has dimension four: each
single-factor Ext_K^1(S1,S2) has dimension two.

Each e_i B e_i is one-dimensional; the right twist fixes the
idempotents. Tensoring gives e E e=C at all four primitive vertices
of S. This asserts the four diagonal corners, not all sixteen corners.

## 3. Hochschild vanishing

Finite duality identifies the dual of HH_0(K,B) with the center of
the bimodule D B. Under the usual evaluation D(D K)=K,

```text
D B = {}_sigma K_1.
```

Consequently a central element z must satisfy sigma(r)z=zr for
every r in K. Commutation with the idempotents first forces
z=c1 e1+c2 e2. The two arrow equations give

```text
c1=c2 from a,
-c1=c2 from b.
```

Over C these force z=0. Thus HH_0(K,B)=0.

Tensoring projective bimodule resolutions over the field gives the
Hochschild Kunneth formula

```text
HH_n(S,E)=direct-sum_(u+v=n) HH_u(K,B) tensor HH_v(K,B).
```

Every summand in degrees zero and one contains HH_0(K,B). Hence
HH_0(S,E)=HH_1(S,E)=0. No vanishing of all Hochschild homology is
claimed.

## 4. Self-Tor, injectivity and target grade

As a left K-module B is D K. Its dual D B is a twist of the
regular projective left K-module. Therefore (1) and finite duality
give

```text
D(B tensor_K B)=Hom_leftK(B,D B)=0,
B tensor_K B=0.                                     (2)
```

The Tor Kunneth formula for E=B tensor B then gives Tor_0^S(E,E)=0.
Every summand contributing to Tor_1 contains the zero factor from
(2), so Tor_1^S(E,E)=0 as well.

The right S-module E is a twist of the injective cogenerator D S,
and is therefore injective. In particular it is injectively generated
and belongs to (D S)^{perp>0} on that side.

On the left, E is D K tensor D K. The Ext Kunneth formula and
(1) give

```text
Hom_S(E,S)=0,
Ext_S^1(E,S)
 =Ext_K^1(DK,K) tensor Hom_K(DK,K)
  direct-sum Hom_K(DK,K) tensor Ext_K^1(DK,K)=0.
```

Thus E has precisely the stated target-grade and injective-generation
properties in addition to its low self-Tor vanishing.

## 5. The actual derived return and its twist

The module R has projective resolution

```text
0 -> P2 --b--> P1 -> R -> 0.
```

The Nakayama functor nu_K=D K tensor_K^L - sends the map b to
I2->I1 whose vertex-1 component selects the b-coordinate. It is
surjective, with kernel having a=1,b=0, hence kernel R. The
complex I2->I1 lies in degrees -1,0. Therefore

```text
nu_K R ~= R[1].                                    (3)
```

For the right-twisted bimodule B,

```text
B tensor_K^L Z ~= D K tensor_K^L({}_{sigma^(-1)} Z).
```

The representation R is fixed by sigma and sigma^(-1): its b-map
is zero and its a-map is the identity. Thus (3) gives
B tensor_K^L R ~= R[1]. Tensoring the two complexes yields

```text
E tensor_S^L X ~= X[2], dim X=4.
```

This checks the source/target twist rather than silently replacing
the right twist by a left twist.

## 6. Why the canonical A-dual coupling is not present

The example does not specify a canonical algebra A, action alpha,
or kernel W with E=Ext_A^1(W,W). In particular setting A=S and
alpha=id does not complete those missing data.

Indeed D E is then a left twist of the regular S-module. Hence
the module prescribed by the canonical formula

```text
G*=Hom_S(D E,S)
```

has dimension dim S=16, whereas the displayed return module X
has dimension four. They are not isomorphic.

There is also a numerical failure of the full evaluation identity.
The dimension vectors of D K and K are (3,1) and (1,3). The
hereditary Euler form gives

```text
dim Hom_K(DK,K)-dim Ext_K^1(DK,K)
 =3*1+1*3-2*3*3=-12.
```

By (1), dim Ext_K^1(DK,K)=12. Thus the putative F=D S has

```text
dim Ext_S^2(F,S)=12^2=144,
dim Hom_S(D E,S)=16.
```

So Ext_A^2(F,A)=G* fails already in dimension for this attempted
choice A=S. The canonical right-S-equivariant evaluation identity
and the particular dual G*=Hom_A(D E,A) remain essential in the
unresolved GSC branch. This example is a sharpness guard for dropping
them; it is not a canonical realization or a conjecture counterexample.

## Canonical implications

The residual tensor return in [the canonical Serre-coupling theorem](2026-09-09-102017-canonical-serre-coupling-and-extraction-in-global-dimension-two.md)
cannot be replaced by existence of an arbitrary nonzero return module,
even with the stated grade, generation, low-Tor and Hochschild conditions.
The actual evaluation sequence and A-dual G* remain necessary. No algebra
computation or data output was used.
