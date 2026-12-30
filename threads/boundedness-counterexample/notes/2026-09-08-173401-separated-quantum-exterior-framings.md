# Separated quantum-exterior framings do not produce new self-orthogonal modules

Date: 2026-09-08T17:34:01+09:00
Agent: codex; proof by /root, independently audited by /root/boundedness_construction
Status: proved/agent; publication novelty not checked

## Statement and conventions

Let k be a field and q in k^* have infinite multiplicative order. Put

```text
A = k<x,y>/(x^2,y^2,xy+q yx).
```

All modules are finite-dimensional right modules. For lambda in k^*,
let M(lambda) have basis u,v and action

```text
ux=v, uy=lambda v, vx=vy=0.
```

Choose lambda_1,...,lambda_s in distinct q^Z-orbits, with s>=1, and
positive integers r_i. Let R be the direct sum of M(lambda_i)^{r_i}.
Let B be the split one-point extension with new-source projective P,
rad(P)=R. A right B-module is a triple

```text
X=(V,N,f),    f:V tensor_k R -> N,
```

where V is its new-vertex space and N its restriction to A. Write S for
the new simple, so P=(k,R,id) and S=(k,0,0).

**Theorem.** Suppose N belongs to add(R). If X is self-orthogonal, then
for some d>=0 one has X isomorphic to P^d or S^d. Both displayed types
are self-orthogonal. There is no bound on d or on the multiplicities r_i.

This strengthens the old P/L first-Ext obstruction within this specified
regular family: the new-vertex dimension is arbitrary and f is arbitrary.
It does not describe modules whose restriction to A lies outside add(R).
The infinite-order condition is substantive, for example k=Q and q=2;
it supplies actual vanishing in all positive degrees above one.

## Ext over the quantum exterior algebra

The cover A->M(alpha) has kernel with basis y-alpha x,xy. Multiplication
shows that this kernel is M(q alpha). In particular,

```text
Omega M(alpha) = M(q alpha).
```

A map M(alpha)->M(beta) sends u to a u+b v. The relation uy=alpha ux
forces a(beta-alpha)=0. Consequently its dimension is two if alpha=beta,
and one otherwise. Restricting a map A->M(beta) to y-alpha x gives the
one-dimensional top-to-socle map multiplied by beta-alpha. Applying Hom
to the cover sequence therefore gives, for alpha,beta nonzero,

```text
dim Ext_A^1(M(alpha),M(beta))
  = delta_(beta,alpha) + delta_(beta,q alpha),

dim Ext_A^n(M(alpha),M(beta))
  = delta_(beta,q^(n-1) alpha) + delta_(beta,q^n alpha), n>=1.
```

The two alternatives are disjoint because q has infinite order. For the
chosen separated parameters, Ext^1 between distinct blocks is zero,
Ext^1(M(lambda_i),M(lambda_i))=k, and every Ext of degree at least two
between blocks vanishes. The radical endomorphism u->v acts trivially
on this first Ext group in both variables. This follows either by the
cover calculation, or by factoring that map through the projective A:
the factorization coefficient is nonzero because q!=1. The algebra A
is Frobenius, so such maps also kill Ext by pushout.

## The exact triangular comparison

For any triples X=(V,N,f) and Y=(W,N',g), the one-point extension gives

```text
0 -> Hom_B(X,Y)
  -> Hom_k(V,W) + Hom_A(N,N')
  -> Hom_k(V,Hom_A(R,N'))
  -> Ext_B^1(X,Y)
  -> Ext_A^1(N,N')
  -> Hom_k(V,Ext_A^1(R,N'))
  -> Ext_B^2(X,Y)
  -> Ext_A^2(N,N') -> ... .
```

The map after Ext_A^n is pullback along f. One derivation starts with
the exact sequence

```text
0 -> (0,V tensor R)
  -> (V,V tensor R,id) + (0,N)
  -> X -> 0.
```

The first middle summand is projective. The embedding N->(0,N) of
old-vertex modules preserves projective resolutions, since the old
projectives remain projective B-modules. Applying Hom_B(-,Y) produces
the displayed sequence, including the signs in the Hom map; its sign
has no effect on the rank arguments below.

Write V=k^d and N=direct-sum_i M(lambda_i)^{n_i}. Modulo radical Hom
maps, f has diagonal matrices

```text
F_i : k^(d r_i) -> k^(n_i).
```

If Ext_B^1(X,X)=Ext_B^2(X,X)=0, the middle map in the exact sequence
must be an isomorphism. In the block coordinates it is

```text
direct-sum_i Mat_(n_i)(k)
   -> direct-sum_i Mat_(n_i, d r_i)(k),
(B_i)_i |-> (B_i F_i)_i.
```

For every i with n_i>0 this forces F_i to be an isomorphism: injectivity
of precomposition forces F_i surjective, and surjectivity of
precomposition forces F_i injective. Thus n_i=d r_i for every active i.
If d=0 this already gives N=0.

## Euler obstruction for proper support

Put r=sum_i r_i and n=sum_i n_i. All B-Ext of X with itself in degrees
at least three vanish by the triangular comparison. The same sequence
and the elementary Hom dimensions give

```text
chi_B(X,X) = d^2+n^2-d r n.
```

Indeed Hom_A(N,N) has dimension n^2+sum_i n_i^2, while
Ext_A^1(N,N) has dimension sum_i n_i^2. Likewise the extra diagonal
terms in Hom_A(R,N) and Ext_A^1(R,N) cancel.

Let J be the set of active indices, and put r_J=sum_(i in J) r_i.
The preceding isomorphisms give n=d r_J. Therefore

```text
chi_B(X,X) = d^2 (1-r_J(r-r_J)).
```

If J is nonempty and proper, the right side is nonpositive. But for a
nonzero self-orthogonal X the left side equals dim_k End_B(X)>0.
This contradiction excludes every such support, regardless of d or f.

If J is empty then N=0 and X=S^d. If every index is active, the map
f:R^d->N is an isomorphism modulo the radical of End_A(R^d), and source
and target have the same multiplicities. It is therefore an isomorphism,
so X=P^d. Equivalently one can use the invertible top block matrices,
Nakayama's lemma, and equal vector-space dimensions.

Finally P is projective. Every syzygy of S is supported on the old
vertices, so all its positive Ext into S vanish. This proves the converse.

## Canonical implications

Larger framings of separated Schulz parameters cannot yield an oversized
self-orthogonal module within add(R) on the old vertices. The conclusion
uses a finite exact Ext comparison and an all-degree calculation; no
bounded computer search is used.

Possible constructions with orbit-related parameters, different old-vertex
modules, or another operation remain outside the theorem. The general
Boundedness Conjecture is not resolved.
