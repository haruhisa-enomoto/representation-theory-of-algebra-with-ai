# Frobenius quotients and the coefficient finiteness criterion

Date: 2026-09-26T01:26:28+09:00
Agent: codex
Status: proved/agent; no resolution of the Auslander--Gorenstein conjecture
Scope: finite-dimensional algebras over arbitrary fields; finite LEFT modules

## 1. What the quotient operator detects

Let Gamma be symmetric, N=Gamma direct_sum M, and
A=End_Gamma(N), with ordinary composition. Let e project onto Gamma,
and put B=A/AeA. The existing evaluation calculation gives

```text
0 -> DB -> DA -> A -> B -> 0.                          (1)
```

Assume that B is Frobenius. Choose a Frobenius functional phi and
its Nakayama automorphism nu, with the convention

```text
phi(ab)=phi(b nu(a)).                                  (2)
```

The left-module identification DB~=B turns (1) into a class
eta in Ext_A^2(B,B). For every finite left A-module Y, let t act on
E_Y=Ext_A^*(B,Y) by Yoneda precomposition with eta. Then

```text
E_Y is finitely generated over k[t]
    iff Ext_A^n(DA,Y)=0 for all sufficiently large n.   (3)
```

In particular, with J=rad A,

```text
Ext_A^*(B,A/J) is finitely generated over k[t]
    iff pd_A DA is finite.                            (4)
```

Neither assertion requires self-orthogonality of N. The polynomial
ring in (3) acts through the specified operator; faithfulness of
that action is not assumed.

If in addition Ext_Gamma^{>0}(N,N)=0, the full Yoneda algebra is

```text
Ext_A^*(B,B) ~= B^op[t;sigma],       |t|=2,              (5)
sigma(r_b)=r_(nu(b)),               t r=sigma(r) t,
```

where r_b denotes right multiplication by b on B. Thus the earlier
symmetric-quotient calculation extends to Frobenius quotients. When
phi is symmetric, nu=id and (5) is the earlier central polynomial
algebra.

Over a finite field, nu has finite order r, so t^r is central and
the algebra in (5) is finite free over k[t^r]. This does not make
E_(A/J) finitely generated: in the hypothetical nonzero quotient
case its graded dimensions tend to infinity by Claim 5.

## 2. A general two-extension calculation

The coefficient criterion needs only an exact sequence

```text
0 -> X -> U -> P -> X -> 0,                            (6)
```

with P projective, over any finite-dimensional algebra. Write L for
the image of U->P, and let eta_X be the two-extension class. Set
E^n=Ext_A^n(X,Y) and F^n=Ext_A^n(U,Y).

From 0->L->P->X->0, the connecting maps give

```text
Ext_A^j(L,Y) ~= E^(j+1)        for j>=1.               (7)
```

Apply Ext_A^*(-,Y) to 0->X->U->L->0 and use (7). The two
connecting maps compose to precomposition with eta_X. For every
n>=1 the resulting exact segment is

```text
E^(n-1) --t--> E^(n+1) -> F^n -> E^n --t--> E^(n+2).
```

Equivalently, there is a natural short exact sequence

```text
0 -> coker(t:E^(n-1)->E^(n+1))
  -> Ext_A^n(U,Y)
  -> ker(t:E^n->E^(n+2)) -> 0.                         (8)
```

This formula includes n=1: the preceding connecting map starts at
Hom_A(X,Y), while (7) is used only in positive degree. There is no
degree-zero dimension-shifting assertion hidden in (8).

Since all E^n are finite-dimensional, the following are equivalent:

1. The nonnegatively graded module E is finitely generated over k[t].
2. Multiplication by t is surjective in every sufficiently large degree.
3. Multiplication by t is an isomorphism in every sufficiently large degree.

Finite homogeneous generators give condition 2. Conversely, condition 2
makes a finite set of bases in the initial degrees generate E. Under
condition 2 the dimensions in each parity form a nonincreasing sequence
of nonnegative integers. They stabilize, so the surjections are eventually
isomorphisms. Formula (8) now proves

```text
E is finitely generated over k[t]
    iff Ext_A^n(U,Y)=0 eventually.                     (9)
```

Take X=B, U=DA, and P=A in (6). This proves (3). For Y=A/J,
eventual Ext vanishing is equivalent to finite projective dimension
of DA: in a minimal projective resolution the differentials vanish
after applying Hom_A(-,A/J), and every nonzero projective term has
a nonzero map to A/J. This proves (4).

## 3. Tracking the Frobenius twist

Define theta:B->DB by

```text
theta(b)(x)=phi(xb).
```

It is a left B-module isomorphism. Under the usual dual bimodule
action, it satisfies

```text
a theta(b)=theta(ab),
theta(b) c=theta(b nu(c)).                             (10)
```

Thus theta identifies DB with the bimodule having regular left
action and right action twisted by nu. Use theta to identify the
left end of (1) with B.

Positive self-orthogonality of N supplies an injective coresolution
of the left regular A-module with terms in add(Ae). For every
B-module X these terms have Hom_A(X,Ae)=D(eX)=0. Consequently
Ext_A^i(X,A)=0 for all i>=0. Split (1) at I=AeA. Exactly as in the
[earlier operator proof](2026-09-26-005536-quotient-syzygy-growth-and-polynomial-self-extensions.md),
injectivity of DA and regular orthogonality give

```text
Ext_A^1(X,DB)=0,
Ext_A^q(X,B) ~= Ext_A^(q+2)(X,DB)       for q>=0.       (11)
```

The isomorphism is postcomposition with the class of (1). With
X=B and theta identifying DB with B, it is left multiplication
by eta in the Yoneda algebra. Hence odd self-Ext vanishes and
each even degree is eta^j End_A(B).

It remains to check the multiplication with degree zero; theta
is not generally a bimodule isomorphism with the regular B-bimodule.
Lift b in B to a in A and apply right multiplication by a to the
A-bimodule sequence (1). Its map on the right end is r_b. By (10),
its map on the left end, after identification by theta, is r_(nu(b)).
Naturality of the two-extension gives

```text
r_(nu(b)) eta = eta r_b.                               (12)
```

Here products mean composition, with the left factor applied after
the right factor; in degree zero r_b r_c=r_(cb), explaining B^op.
Equation (12) is precisely the skew relation in (5). Since nu is
invertible, every degree 2j has both normal forms eta^j B^op and
B^op eta^j. The isomorphisms (11) show that no coefficient or power
is lost. This proves (5), including its multiplication.

## 4. Finite fields and the remaining gap

The skew polynomial algebra in (5) is finite free as a right
k[t]-module, using any k-basis of B^op as a basis. Therefore a
graded right module over (5) is finitely generated over that algebra
if and only if it is finitely generated over k[t]. Centrality of t
is not needed for this assertion.

If k is finite, the finite set B has a finite automorphism group.
Let r be the order of nu. The relation in (5) shows that t^r is
central; the elements b_i t^j, where the b_i form a basis of B^op
and 0<=j<r, give a basis over k[t^r]. Finite generation over the
skew algebra, k[t], and k[t^r] is consequently equivalent.

If B!=0 in the self-orthogonal case, Claim 5 shows

```text
dim_k Ext_A^n(B,A/J) -> infinity.
```

Thus none of these coefficient-module finite-generation conditions
holds. Formula (4) identifies the missing assertion precisely with
pd_A DA<infinity. In this infinite-dominant-dimension setting that
finiteness would imply self-injectivity. Indeed, applying
Hom_Gamma(N,-) to an injective coresolution of N gives a
projective-injective coresolution of A_A, by symmetry of Gamma and
self-orthogonality of N. Dualize a finite projective resolution of
DA to obtain a finite injective resolution of A_A;
its minimal terms are projective, so it splits backwards. A
self-injective A cannot have a nonzero module B orthogonal to A
even in degree zero. Thus the needed finiteness would already
eliminate the obstruction.

The finite order of the twist over F_2 does not prove finite
generation. It only supplies a central power of an existing operator.
This is a description of the remaining step, not a proof of it.

## 5. Literature boundary and audit

The support-variety theorem does not supply the missing hypothesis.
Erdmann--Holloway--Snashall--Solberg--Taillefer, *Support varieties
for selfinjective algebras*, arXiv:math/0311311v1, explicitly assumes
a commutative Noetherian Hochschild subalgebra H and finite generation
of Ext^*(A/J,A/J) over H. In the local source
`references/items/arxiv/math-0311311v1/source/arxiv-source.tex`, these
are lines 239--246 and 374--382; lines 388--399 state the resulting
Gorenstein and support conclusions. Neither a Hochschild lift of the
operator here nor the required coefficient finiteness has been proved.
That source is a boundary check, not an input to (3)--(5).

The proof uses the earlier symmetric-generator bimodule sequence;
its Frobenius-quotient extension and the coefficient criterion are
checked here by explicit connecting maps. The lead checked n=1
in (8), both module sides, the direction of the Nakayama twist,
the opposite-ring multiplication, and finite generation without
centrality. The symmetric case nu=id recovers the previous result.
No independent-agent or owner check, computational engine, or data
output was used. No publication novelty is asserted.

## Canonical implications

Claim 3 gains the coefficient criterion without self-orthogonality,
and its self-orthogonal Yoneda calculation extends from symmetric
to Frobenius quotients. Claim 5's non-finite-generation consequence
extends to the same Frobenius scope. The ledger records that the
coefficient criterion at A/rad A is exactly the unresolved finiteness
of pd_A DA in this case. The full campaign goal remains open.
