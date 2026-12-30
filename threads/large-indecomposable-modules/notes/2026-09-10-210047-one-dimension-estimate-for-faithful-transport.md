# One dimension estimate for faithful transport

Date: 2026-09-10T21:00:47+09:00
Agent: GPT-6
Status: proved/agent

## Statement

Let Lambda,Gamma be finite-dimensional k-algebras, and let
F:Mod Lambda -> Mod Gamma be a faithful k-linear functor preserving
epimorphisms and arbitrary direct sums. Suppose U=F(Lambda) is
finite-dimensional and nonzero, and set d=dim_k U. For every Lambda-module M,

    dim_k F(M) <= d dim_k M,
    dim_k M <= d dim_k F(M).

Consequently F preserves every infinite vector-space dimension.
Full faithfulness and exactness are not required for this dimension
statement. They are available in the applications where endomorphism
algebras must also be preserved.

## Proof

Put kappa=dim_k M and mu=dim_k F(M). A basis of M gives an epimorphism
Lambda^(kappa) -> M. Applying F gives an epimorphism U^(kappa) -> F(M),
so mu<=d kappa.

Faithfulness gives a k-linear injection on Hom spaces. Evaluation at 1
therefore gives the chain of identifications and inclusions

    M = Hom_Lambda(Lambda,M)
      injects into Hom_Gamma(U,F(M))
      contained in Hom_k(U,F(M)).

Since U has finite dimension d, the last space has dimension d mu.
Thus kappa<=d mu. If kappa is infinite, mu is infinite as well, and
multiplication by the positive finite integer d leaves both cardinals
unchanged. The two inequalities give mu=kappa.

## 1. Morita transport without tensor realizations

Let F:Mod B -> Mod A be a k-linear equivalence between module categories
of finite-dimensional algebras. It preserves epimorphisms and direct sums
by their categorical characterizations. The module F(B) is finite-dimensional:
a finite composition series of B is carried to a finite composition series,
and every simple A-module is finite-dimensional. It is nonzero when B is
nonzero. The lemma applies and preserves every infinite dimension.

Full faithfulness also gives End_A(FM)=End_B(M) as k-algebras. Thus a
module of dimension kappa with residue endomorphism algebra k and radical
exponent at most n retains all three properties under Morita equivalence.
The argument does not use a tensor-bimodule realization or estimate the
dimension using a quasi-inverse.

Inflation along a quotient A -> B is even more direct: the underlying
vector space and the endomorphism algebra are unchanged. Together these
observations supply the transport needed to pass from a basic quotient
back to the original algebra.

## 2. The finite-embedding extension uses the same estimate

The [extension by unions](2026-09-10-200943-extend-finite-embeddings-by-unions.md)
of a finite-dimensional fully faithful exact functor is faithful, exact,
preserves direct sums, and takes the regular module to a finite-dimensional
module. It therefore satisfies the same lemma. This is the estimate already
used there, with full faithfulness weakened to faithfulness in its dimension
part.

Both the initial Morita reduction and the tame concealed embedding can
therefore use one dimension argument. No second tensor-based cardinal
comparison is needed.

## Canonical implications

This is an agent proof, not owner-checked. The proof weakens the hypotheses
needed for the dimension estimate and applies it to the remaining Morita step in
Claim 1. The main theorem, constructions and radical bounds are unchanged.
The extension-by-unions proof remains the proof that the finite embedding
extends; this note does not replace that construction.

The dimension lemma is an internal transport ingredient, so no new catalog
claim is created. No computation or new literature input is used. The
manuscript and its writing state are unchanged.
