# Local coefficient algebras preserve finite-pd self-orthogonal modules

Date: 2026-09-09T01:24:29+09:00
Agent: /root/gsc_n2; general coefficient-ring extension proposed by /root,
noncommutative Ext-filtration proof supplied and independently audited by
/root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently audited by /root.

## 1. Every finite-pd self-orthogonal lift is constant

Let A be any finite-dimensional algebra over a field k. Let R be any
finite-dimensional local k-algebra whose residue k-algebra
is k, and put J=rad R and A_R=A⊗_kR. All modules are finite right
modules. Neither commutativity nor self-injectivity nor a Frobenius
assumption on R is needed in this section.

**Proposition.** Extension S↦S⊗R and reduction X↦X/XJ give inverse
bijections on isomorphism classes of finite-projective-dimension
self-orthogonal modules over A and A_R. They preserve projective
dimension and the number of nonisomorphic indecomposable summands.

**Proof.** Let X be a finite-pd self-orthogonal A_R-module. Restricting a
finite A_R-projective resolution shows that X_R has finite projective
dimension. Every finite-pd right module over the Artinian local ring R
is free. Here is the elementary argument: if a minimal finite
free resolution had positive length, its last nonzero differential
would be injective and have all entries in J. A vector with one nonzero
entry s satisfying Js=0 would lie in its kernel, a contradiction.
Such a nonzero s exists in the left socle of R. The side matters:
a right-linear differential has entries a_ij acting on a coefficient
s as a_ij s, and every a_ij lies in J.

Thus X_R is free. Starting from X, each short exact piece of the
restricted projective resolution splits over R, so every syzygy is
R-projective. Reducing a finite projective resolution P modulo J
therefore gives an exact A-projective resolution of S=X/XJ, proving
pd_A S<∞.

View S as an A_R-module annihilated by J. The projective resolution
comparison gives, in every degree,

```text
Ext_(A_R)^n(X,S) ≅ Ext_A^n(S,S).
```

Since X_R is free, multiplication gives natural A-module isomorphisms

```text
XJ^i/XJ^(i+1) ≅ S⊗_k(J^i/J^(i+1)).
```

Each layer is a finite direct sum of copies of S even as an A_R-module:
J acts by zero, R/J=k, and the two tensor factors A and R commute.
No centrality of R within A_R is being asserted.

If S had any positive self-Ext, choose its highest nonzero degree d>0;
this exists because pd_A S is finite. The comparison gives
Ext_(A_R)^(d+1)(X,S)=0. The finite J-adic filtration consequently gives
Ext_(A_R)^(d+1)(X,XJ)=0. The long exact sequence of
0→XJ→X→S→0 then makes

```text
Ext_(A_R)^d(X,X) → Ext_(A_R)^d(X,S)
```

surjective. Its source is zero by self-orthogonality and its target is
Ext_A^d(S,S)≠0, a contradiction. Thus S is self-orthogonal.

Devissage through the same layers gives Ext_A¹(S,XJ)=0.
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
The argument does not classify arbitrary infinite-pd self-orthogonal
modules. The finite-pd hypothesis supplies both R-freeness and a highest
possible positive self-Ext degree of S.

There is a sharper statement when R-freeness is assumed separately.
For an R-free self-orthogonal X, even of infinite projective dimension,
the comparison and filtration remain valid. If Ext_A^(n+1)(S,S)=0,
then Ext_(A_R)^(n+1)(X,XJ)=0 and the displayed surjection gives
Ext_A^n(S,S)=0. Thus any one vanishing positive self-Ext of S forces
Ext_A¹(S,S)=0. The A-linear section above then gives X≅S⊗R, whose
self-orthogonality forces all positive self-Ext of S to vanish. Therefore
a genuinely nonconstant R-free self-orthogonal module can exist only
when Ext_A^n(S,S)≠0 for every n≥1. No example of this escape is asserted.

The original commutative proof split Hom_(A_R)(P,X) as a bounded
complex of R-projectives. That argument does not extend directly:
its differentials need not be R-linear when R is noncommutative.
The Ext-filtration proof above resolves this proof obstruction.

This is a descent statement for a constant nilpotent thickening. It is
different from Boundedness claim 75's lifting of a rigid special fiber
through a varying formal algebra deformation, and does not contradict
the failure of generic-to-special transport in that claim.

## Canonical implications

Claim 87 now permits arbitrary local coefficient algebras with residue k,
without commutativity. Finite-pd Boundedness is equivalent for A and A⊗R.
The dual-number case has a stronger all-rigid theorem in
[the separate note](2026-09-09-012429-rigid-modules-over-dual-number-extensions.md). No unrestricted classical conjecture is
resolved by either correspondence.
