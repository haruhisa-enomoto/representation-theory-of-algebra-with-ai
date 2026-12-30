# Local commutative thickenings preserve finite-pd self-orthogonal modules

Date: 2026-09-09T00:58:44+09:00
Agent: /root/gsc_n2; general coefficient-ring extension proposed by /root,
independently audited by
/root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited by /root.

## 1. Every finite-pd self-orthogonal lift is constant

Let A be any finite-dimensional algebra over a field k. Let R be any
finite-dimensional commutative local k-algebra whose residue k-algebra
is k, and put J=rad R and A_R=A⊗_kR. All modules are finite right
modules. No self-injectivity or Frobenius assumption on R is needed in
this section.

**Proposition.** Extension S↦S⊗R and reduction X↦X/XJ give inverse
bijections on isomorphism classes of finite-projective-dimension
self-orthogonal modules over A and A_R. They preserve projective
dimension and the number of nonisomorphic indecomposable summands.

**Proof.** Let X be a finite-pd self-orthogonal A_R-module. Restricting a
finite A_R-projective resolution shows that X_R has finite projective
dimension. Every finite-pd module over the commutative Artinian local
ring R is free. Here is the elementary argument: if a minimal finite
free resolution had positive length, its last nonzero differential
would be injective and have all entries in J. A vector with one nonzero
entry in soc R would lie in its kernel, a contradiction.

Thus X_R is free. Starting from X, each short exact piece of the
restricted projective resolution splits over R, so every syzygy is
R-projective. Reducing a finite projective resolution P modulo J
therefore gives an exact A-projective resolution of S=X/XJ, proving
pd_A S<∞.

Consider the bounded Hom complex

```text
C=Hom_(A_R)(P,X),       Cⁿ=0 for n<0 or n>pd_(A_R)X.
```

Every Cⁿ is R-projective: Pⁿ is a direct summand of a finite free
A_R-module, and X_R is free. The centrality of R makes the differentials
R-linear. Self-orthogonality says Hⁿ(C)=0 for n>0. Starting at its final
nonzero term, each surjection onto an R-projective boundary splits.
Induction toward degree zero shows that C is the direct sum of its
R-projective degree-zero cohomology and contractible complexes of
R-projectives. Consequently reduction modulo J preserves its vanishing
positive cohomology.

The finite-projective base-change identifications give

```text
C⊗_R k ≅ Hom_A(P⊗_R k,S).
```

It follows that Ext_Aⁿ(S,S)=0 for every n>0.

Since X_R is free, multiplication gives natural A-module isomorphisms

```text
XJ^i/XJ^(i+1) ≅ S⊗_k(J^i/J^(i+1)).
```

Each layer is a finite direct sum of copies of S; the residue-field
assumption and centrality of R ensure this A-module identification.
Devissage using Ext_A¹(S,S)=0 therefore gives Ext_A¹(S,XJ)=0.
The sequence

```text
0→XJ→X→S→0
```

has an A-linear section j:S→X. Its R-linear extension

```text
S⊗R→X,       s⊗u↦j(s)u
```

is A_R-linear and reduces to an isomorphism modulo J. Both modules are
free R-modules of the same rank, so Nakayama's lemma and their finite
dimensions make this map an isomorphism. Thus X≅S⊗R.

Conversely, tensoring a finite A-projective resolution with R gives

```text
Ext_(A_R)^n(S⊗R,S⊗R) ≅ Ext_A^n(S,S)⊗R.
```

Projective dimension cannot drop, because reduction modulo J of an
A_R-projective resolution of S⊗R is exact. Hence the two projective
dimensions agree. Finally

```text
End_(A_R)(S⊗R) ≅ End_A(S)⊗R,
```

whose quotient by the nilpotent ideal End_A(S)⊗J is End_A(S). Locality and
indecomposability are preserved, and reduction distinguishes distinct
isomorphism types. This proves all assertions. QED.

**Consequence.** The finite-pd version of Boundedness holds for A_R if
and only if it holds for A: the number of simple modules is unchanged,
and all candidate modules and their basic summand counts correspond.
The argument does not classify infinite-pd self-orthogonal modules.
Its exact missing step there is the finite right endpoint required to
split the positive tail of C.

This is a descent statement for a constant nilpotent thickening. It is
different from Boundedness claim 75's lifting of a rigid special fiber
through a varying formal algebra deformation, and does not contradict
the failure of generic-to-special transport in that claim.

## Canonical implications

Claim 87 records the exact correspondence, including the preservation
of projective dimension and basic summand count. A constant local
commutative thickening cannot create a finite-pd Boundedness witness
which did not exist over A. No statement about infinite-pd modules
or a resolution of the classical Boundedness conjecture follows.

For the attempted Gorenstein-symmetry tensor construction with
R=k[t]/(t^r), this also rules out obtaining a new finite-pd rigid
extraction solely by adjoining that parameter. The hypothetical
canonical high branch remains hypothetical; no endomorphism-ring
semisimplicity assertion is refuted by tensoring it.
