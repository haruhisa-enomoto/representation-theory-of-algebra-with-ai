# The second Tor of a gendo-symmetric quotient

Date: 2026-09-25T23:43:47+09:00
Agent: codex
Status: proved/agent; no resolution of the Auslander--Gorenstein conjecture
Scope: finite-dimensional algebras over an arbitrary field

## Statement and conventions

Let Gamma be a finite-dimensional symmetric k-algebra and let
N=Gamma direct_sum M be a finite LEFT Gamma-module. Set

```text
A=End_Gamma(N),        e=projection onto Gamma,
C=eAe=Gamma^op,        I=AeA,        B=A/I.
```

The multiplication of A is ordinary composition, not opposite composition.
The right A-module Hom_Gamma(N,X) has action by precomposition. Write
D=Hom_k(-,k). Then, as B-bimodules,

```text
Tor_1^A(B,B)=0,        Tor_2^A(B,B) ~= DB.                 (1)
```

The first Tor argument is a right A-module and the second a left A-module.
In particular, if B is nonzero, A->B is not a homological epimorphism and
AeA is not a stratifying ideal. Moreover B=0 if and only if N is projective
over Gamma. Neither self-orthogonality of N nor an Auslander condition on A
is required for (1).

The proof below also gives an exact sequence of A-bimodules

```text
0 -> DB -> DA --sigma--> A -> B -> 0.                    (2)
```

The isomorphism in (1) and the map sigma use a choice of symmetrizing trace
on Gamma. No separability or characteristic assumption is needed.

## An idempotent calculation

First let A be any finite-dimensional algebra and e any idempotent. With
I=AeA, C=eAe and B=A/I, put

```text
L=Ae tensor_C eA,       mu:L->I,       K=ker(mu),
```

where mu is multiplication. Applying e on either side of mu gives an
isomorphism. Hence eK=0=Ke, and K is a B-bimodule. Since I^2=I and IK=0,
one has I tensor_A K=0: write each element i of I as a sum of products
u v in I and use (u v) tensor z=u tensor (v z).

Tensoring K->L->I->0 on the left by I therefore gives an isomorphism

```text
I tensor_A L -> I tensor_A I.
```

Also I tensor_A Ae=Ie=Ae, so the source is naturally L. Under these
identifications, the multiplication I tensor_A I->I is mu. The two Tor
long exact sequences for 0->I->A->B->0 consequently give

```text
Tor_1^A(B,B)=I/I^2=0,
Tor_2^A(B,B)=Tor_1^A(I,B)
             =ker(I tensor_A I -> I)
             =ker(Ae tensor_C eA -> I).                  (3)
```

All maps retain the two outside actions, so the last isomorphism is one
of B-bimodules. This elementary identification is not a vanishing
assertion about positive Tor over the corner C.

## The symmetric evaluation map

Return to Gamma and N in the statement. Choose a symmetrizing trace
t:Gamma->k. Thus t(a b)=t(b a), and the pairing (a,b)|->t(a b) is
nondegenerate. Put N*=Hom_Gamma(N,Gamma). The identifications

```text
Ae=N,                  eA=N*,
L=N tensor_(Gamma^op) N*
```

use the right Gamma^op-action x gamma^op=gamma x on N and the left
Gamma^op-action gamma^op f=f(-) gamma on N*. Define

```text
Psi:L->DA,       Psi(x tensor f)(h)=t(f(h(x))),  h in A.  (4)
```

This is an isomorphism. Indeed, t identifies N* with DN; switching the
two tensor factors identifies L with DN tensor_Gamma N. Finite
tensor--Hom duality identifies its dual with
Hom_Gamma(N,DDN)=End_Gamma(N), with precisely the pairing in (4).
This argument does not assume that N is projective.

It is an A-bimodule isomorphism. The left action sends x to a(x), and
the right action sends f to f composed with b. These agree with

```text
(a phi b)(h)=phi(b h a)
```

on DA. Under these identifications, mu(x tensor f) is the endomorphism
of N sending y to f(y)x. For u=x tensor f and v=y tensor g,

```text
Psi(u)(mu(v))=t(g(x)f(y))=t(f(y)g(x))=Psi(v)(mu(u)).      (5)
```

Let sigma=mu Psi^(-1):DA->A. Equation (5) says that sigma is
self-adjoint for the evaluation pairing: phi(sigma(psi)) equals
psi(sigma(phi)) for all phi,psi in DA. Therefore

```text
ker(sigma)=(im(sigma))^perp=I^perp=DB.
```

For clarity, phi lies in the kernel exactly when
psi(sigma(phi))=0 for every psi; by (5) this is equivalent to phi
annihilating im(sigma)=I. The inclusion DB->DA is the dual of A->B
and retains both A actions. This proves (2), and (3) now proves (1).

The ideal I consists exactly of endomorphisms of N that factor through
finite projective Gamma-modules. Consequently B is the stable
endomorphism algebra of N. If B=0, its identity factors through a
projective, making N a projective direct summand. The converse is
immediate. Thus (1) detects every nonprojective N in degree two.

## The self-orthogonal case and the actual campaign boundary

Suppose in addition that Ext_Gamma^i(N,N)=0 for every i>0. This is a
hypothesis, not a construction of such a nonprojective module.

Because Gamma is symmetric, its projectives are injective. Apply
Hom_Gamma(N,-) to an injective coresolution

```text
0 -> N -> J^0 -> J^1 -> ...
```

over Gamma. Self-orthogonality, with dimension shifting in the second
variable, makes the resulting sequence exact. Its terms
Hom_Gamma(N,J^q) belong to add(eA). These right A-modules are projective
because J^q lies in add(N), and injective because
eA=N* ~= DN ~= D(Ae). Hence A has a coresolution by
projective-injective modules, so its minimal coresolution has the same
property. It has infinite dominant dimension and satisfies the full
Auslander condition.

If N were nonprojective, this A could not have finite right
self-injective dimension. Otherwise a finite minimal coresolution by
projective-injectives splits backwards from its last term, making A
self-injective. The monomorphism
A->Hom_Gamma(N,J^0) would then split. Full faithfulness of
Hom_Gamma(N,-) on add(N) would make N a direct summand of J^0, a
contradiction. This is the familiar symmetric instance of the canonical
generator reduction, not a new resolution or a new equivalence.

Here eA contains every indecomposable projective-injective right
A-module, up to additive closure. To see this, write a projective as
Hom_Gamma(N,X) with X in add(N), and embed X into a Gamma-injective J.
If Hom_Gamma(N,X) is injective over A, its induced monomorphism into
Hom_Gamma(N,J) splits. Full faithfulness on add(N) makes X a summand
of J, hence X lies in add(Gamma). Conversely every summand of eA is
projective-injective. Each such summand occurs in the injective
envelope of A: its inclusion into A extends to the envelope, and
injectivity splits that inclusion. Thus AeA is precisely the support
ideal of the occurring injectives, with equivalent idempotent choices
understood when multiplicities occur.

In particular, the hypothetical unresolved symmetric case has a
canonical residual quotient B whose second self-Tor is DB, nonzero
whenever the case is nontrivial. Homologicality of this ordinary
quotient would already imply the desired vanishing of B. It cannot
serve as a weaker intermediate finiteness assertion in this case.

There is also a useful distinction at the derived corner. Define

```text
R=cone(Ae tensor_C^L eA -> A).
```

Finite tensor--Hom duality gives

```text
D Tor_i^C(Ae,eA) ~= Ext_Gamma^i(N,N),  i>0.
```

Thus self-orthogonality does kill all positive Tor over C. The derived
tensor is then the ordinary L=DA, and R is represented by the two-term
complex DA --sigma--> A in degrees -1 and zero. Its cohomology is

```text
H^(-1)R=DB,       H^0 R=B,       H^j R=0 otherwise.       (6)
```

Nevertheless Tor_2^A(B,B)=DB remains. Vanishing of positive corner Tor
does not make multiplication injective. No formality of R as a dg
algebra is claimed. The two-degree Tate description, including the
possible ternary operation, is already part of
homological-implications:91; (6) is its realization in the actual
idempotent triangle, consistent with homological-implications:128.

## Provenance and relation to existing evidence

The proof of (1)--(2) above is self-contained. No publication novelty
is claimed for the evaluation or idempotent identities. The standard
bimodule isomorphism DA ~= Ae tensor_(eAe) eA also appears in Rene
Marczinzik, *A bocs theoretic characterization of gendo-symmetric
algebras*, arXiv:1606.07272v1, local source
`references/items/arxiv/1606.07272v1/source/arxiv-source.tex`, lines
139--146 (the lemma labelled `anotherchara`). Its generator convention
is translated explicitly above.

The relevant existing repository results are:

- [The finite homological core and its two regular duals](../../homological-implications/notes/2026-09-10-152237-the-finite-homological-core-and-its-two-regular-duals.md),
  for the general canonical quotient and its regular orthogonality.
- [The mixed Tor is the negative canonical return](../../homological-implications/notes/2026-09-10-170058-mixed-tor-and-the-negative-canonical-quotient.md),
  for the actual evaluation kernel and derived quotient with both actions.
- [Two-degree Tate models and the missing stable realization obstruction](../../homological-implications/notes/2026-09-09-185059-two-degree-tate-models-and-the-stable-realization-obstruction.md),
  for the existing symmetric Tate model and its limitations.

The additional explicit calculation here is the identification with
ordinary Tor_2 over A and the consequent obstruction to a homological
ordinary quotient. It does not remove the unresolved nonprojective
self-orthogonal generator. The proof uses no computation or data output.

## Canonical implications

Claim 3 records (1)--(2) at the full generator scope. The ledger records
that, in the symmetric-corner case of the Auslander campaign, the
ordinary quotient has this forced degree-two obstruction. The campaign
remains active and the full conjecture remains open.
