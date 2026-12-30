# Two reduction boundaries for the Cherednik fusion construction

Date: 2026-10-19T19:29:28+09:00
Agent: /root

Status: `verified-computationally` for the 508 mutation Euler matrices and
the displayed polynomial equations over Q; `proved/agent` for their
consequences below. This is constructing-agent work, not an independent
audit or an owner check. No smaller little-FDC counterexample is established.

We use the 352-dimensional square-zero extension A=Gamma semidirect J from
the [ordinary fusion construction](2026-10-19-191051-ordinary-cherednik-fusion-bimodule.md).
Two proposed ways to reduce its dimension fail in the precise scopes below.
Neither result bounds the dimensions of all possible counterexamples.

## All simultaneous one-step mutations of A

Number the vertices 0,...,7 in the order
0+,0-,1+,1-,2+,2-,3+,3-. Let C be the traversal Cartan matrix of A.
For each nonempty proper subset S of these eight vertices, replace the
projectives indexed by S simultaneously by the cones of their minimal
left approximations by the remaining projectives. Also consider the
corresponding right approximations. This gives 2(2^8-2)=508 cases.

The approximation multiplicities are computed in the actual algebra,
not inferred from its Cartan matrix. For a left approximation, the
multiplicity of P_j in the approximation of P_i is

```text
dim e_j A e_i
  - dim sum_(k outside S) (e_j rad(A) e_k)(e_k A e_i),
```

where i lies in S and j lies outside S. For a right approximation the
corresponding quotient is

```text
e_i A e_j / sum_(k outside S) (e_i A e_k)(e_k rad(A) e_j).
```

These are the tops of the relevant modules over the endomorphism algebra
of the remaining projectives, so their dimensions give the minimal
approximation multiplicities. In the Grothendieck group, the new class
at i is minus [P_i] plus those multiplicities of the remaining classes.
Put these rows, and the unchanged rows, into a matrix M. The new Euler
matrix is M C M^tr, up to the harmless transpose between traversal and
Hom conventions.

If the resulting complex is tilting, its nonzero-shift self-Hom groups
vanish. Its Euler entries must then be dimensions of ordinary Hom spaces,
and its endomorphism algebra has dimension equal to the sum of those
entries. Thus a negative entry excludes a tilting complex; it is not an
endomorphism-algebra dimension that may be accepted anyway.

The complete calculation gives:

- 508 cases in total;
- 110 cases with a negative Euler entry;
- 16 cases with total Euler dimension below 336, all with a negative entry;
- minimum total dimension among entrywise nonnegative Euler matrices: 352.

The two cases attaining 352 are the right mutation at {0,1,2,3,4,5} and
the left mutation at {2,3,4,5,6,7}. No tilting claim for either is needed
or made here. In particular, no simultaneous one-step mutation produces a
smaller tilting endomorphism algebra. Longer mutation sequences and other
derived-equivalent generators remain unclassified.

The verifier uses the actual multiplication on Gamma plus J. Products
inside Gamma use QPA quotient multiplication; Gamma-J and J-Gamma products
use the stored left maps and right module actions; J-J products are zero.
QPA computes all product-space ranks used in the approximation quotients.

## A triangular two-copy dual action

Retain the algebra E and generators X,Y,C,H,sigma of the fusion construction.
Consider the following six-parameter substitute for its three-copy action:

```text
Phi(sigma)=diag(sigma,-sigma),
Phi(C)=diag(C,-C),

Phi(X) = [ X          0 ] ,
         [ a sigma C -X ]

Phi(Y) = [ Y     b sigma C ] ,
         [ 0         -Y    ]

Phi(H) = [ H+c sigma C       d X     ] .
         [ e Y          H+g sigma C ]
```

The parameters a,b,c,d,e,g range over Q. This is a specified ansatz, not
the general linear action on two copies. In particular it fixes Phi(C),
the diagonal X and Y entries, and the coefficient of H on the diagonal.

**Proposition.** This ansatz defines an algebra homomorphism only when
a=b=c=d=e=g=0.

Substituting into the defining relations of E gives, among the coefficient
equations,

```text
a=e,       b=d,
2c+de=0,   de-2g=0,
a+(c+g)e=0,
b+(c+g)d=0.
```

The middle pair gives c+g=0. The last pair therefore gives a=b=0;
the first pair then gives d=e=0, and the middle pair gives c=g=0.
Conversely the zero parameters give the diagonal action

```text
Phi=diag(id,tau),
tau(X)=-X, tau(Y)=-Y, tau(C)=-C,
tau(H)=H, tau(sigma)=-sigma.
```

The defining relations show directly that tau is an automorphism. The
checker also generates every relation coefficient using QPA multiplication
in E. The ideal of the resulting equations has reduced Groebner basis
(a,b,c,d,e,g), agreeing with the short argument above.

## All derivations for the surviving action

Let delta:E -> Mat_2(E) have degree minus one and satisfy

```text
delta(ab)=delta(a)Phi(b)+(-1)^deg(a) Phi(a)delta(b).
```

Necessarily delta(sigma)=0. The involution relations force delta(X) and
delta(Y) to be off-diagonal matrices with entries in Q+Q sigma, and
delta(C),delta(H) to be diagonal matrices with entries in that space.
These are all sixteen possible scalar parameters before imposing the
quadratic relations.

The relation XC+CX=0 forces the off-diagonal entries of delta(X) to
vanish: they are multiplied by 2C, and C and C sigma are linearly
independent. Similarly delta(Y)=0. The remaining terms of the XC and XH
relations force the sigma coefficients in delta(C) and delta(H) to vanish.
The resulting scalar diagonal entries satisfy every other relation. Thus
the full derivation space is

```text
delta(X)=delta(Y)=0,
delta(C)=diag(u,v),
delta(H)=diag(r,s),          u,v,r,s arbitrary in Q.
```

The checker solves the full sixteen-variable linear system and obtains
exactly this four-dimensional space.

At the coefficient level, the two diagonal actions are the original
V_m and its parity-and-central-character reversal. The degree-one matrix
dual to such a delta is diagonal and involves only c and h. On V_m,
where h=1 and c=m+1/2, its entries are scalars. Its kernel or cokernel
therefore has dimension 0, 2m+1, or 2(2m+1). It cannot have the dimension
2m-1 required for V_(m-1), for any m>=1. Thus this ansatz, including all
its compatible degree-minus-one derivations, cannot replace the current
strict coefficient lowering model by two copies.

This is not a classification of all two-copy actions, all finite bimodules,
or actions defined only up to homotopy. Changing the fixed diagonal part,
using other terms, or abandoning this presentation remains possible.

## Canonical implications

Two immediate reductions of the ordinary 352-dimensional construction are
now closed: its entire simultaneous one-step mutation neighborhood, and
the displayed triangular two-copy action with all compatible derivations.
The size target and the all-m finite-bimodule lowering proof remain open.

Separate disposable Casimir probes produced additional small candidates
but failed the Euler test on their natural module families. They are not
part of this certificate or a classification of those algebras.

The [manifest](../../../results/openai-homological-counterexample-audit/cherednik-fusion-reduction-boundaries.md)
records the finite computation and the symbolic coefficient checks. The
best established little-FDC counterexample dimension remains 336.
