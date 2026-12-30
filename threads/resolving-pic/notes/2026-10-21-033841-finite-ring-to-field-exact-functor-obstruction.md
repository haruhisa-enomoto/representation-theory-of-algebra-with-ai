# A fixed finite-ring pair has no nonzero exact functor to field-linear data

Date: 2026-10-21T03:38:41+09:00
Agent: `/root/tensor_goodness` (construction); `/root` (canonical integration).
Status: proved/agent, not independently audited or owner-checked.
No novelty claim.

This is a bounded obstruction to a natural finite-ring-to-field reduction.
It does not obstruct changing the complete pair or reconstructing a
different finite certificate without a functor from the original category.

## The exact-functor obstruction

Let p be a prime, R=Z/p^2, and S=R/pR. There is a short exact sequence

```text
0 -> S --i--> R --q--> S -> 0,

i(a mod p)=pa mod p^2,     q(r)=r mod p,
iq=p·1_R.                                               (1)
```

**Proposition.** Let E be an exact category linear over any field.
Every exact additive functor

```text
F:mod R -> E
```

is zero.

**Proof.** If the field has characteristic different from p, including
characteristic zero, then multiplication by p^2 is invertible on every
Hom space of E. For every M∈mod R, additivity gives

```text
p^2·1_(F(M))=F(p^2·1_M)=0.
```

Thus 1_(F(M))=0 and F(M) is zero.

Suppose the field has characteristic p. Applying F to (1), additivity
and preservation of composition give

```text
F(i)F(q)=F(p·1_R)=p·1_(F(R))=0.                         (2)
```

Exactness makes F(i) an inflation and F(q) a deflation. In an exact
category inflations are monomorphisms and deflations are epimorphisms.
Equation (2) and monicity imply F(q)=0; a zero epimorphism has zero
target, so F(S)=0. The image conflation then gives F(R)=0.

Every finite R-module has a finite composition series with factors S.
Exactness therefore gives F(M)=0 for every M. Equivalently, the elementary
divisor decomposition expresses every M as a sum of copies of R and S.
This proves the proposition. □

The obstruction is already finite: it needs just the conflation in (1),
its two maps, and the identity iq=p·1_R. It is stronger than merely
observing that tensoring (1) with F_p loses injectivity.

## This is a genuine finite complete-pair example

The ring R is self-injective. The category C=mod R of finite modules is resolving
and contravariantly finite, with injective cogenerator T=R. Its two
indecomposables are S and R, so it is a finite-type Frobenius category.
Both projective and injective counts are one.

One can take G=S in the [finite-certificate theorem](2026-10-21-031616-finite-completeness-certificates.md):

* R and S are in Filt(S).
* The projective presentation of S and its inflation into T are both (1).
* Ext_R^1(S,R)=0 because R is injective.
* The sole ambient simple has its identity approximation S→S, with
  zero kernel.

Thus a uniform construction that sends this given exact category
additively and exactly into field-linear data cannot retain a nonzero
projective generator or injective cogenerator. This limitation occurs
where PIC itself holds.

## Consequence for the most direct associated-graded construction

Suppose one assigns finite, separated, exhaustive filtrations to the
objects, compatible with p in the sense

```text
p F^a M ⊆ F^{a+1}M,
```

and attempts to use associated graded as an exact additive functor, with
all maps of degree zero. Its target is F_p-linear, so the proposition
shows that it cannot preserve (1) nontrivially, even after the grading
is forgotten.

There is also a direct Hilbert-series check. The module S has one
nonzero graded piece, in some degree a. Strict exactness of (1) would
give

```text
Hilb(gr R)=2 z^a.
```

Then R would be concentrated in one filtration degree. Compatibility
with p would force pR=0, contrary to R=Z/p^2.

Allowing separate filtration shifts for different occurrences of S,
taking leading maps of different degrees, or changing the relations
when constructing a new algebra can evade this particular argument.
Such procedures are not the exact additive functor ruled out above:
in particular the leading symbol of multiplication by p can become a
nonzero new variable, whereas an additive functor to characteristic p
must send p·1_R to zero.

Changing the complete pair also remains possible. The same core R is
realized by proj R with its split exact structure, and reduction modulo
p is exact on that split category. Hence the proposition is a
fixed-pair functorial obstruction, not a counterexample to a
goodness-preserving reduction after changing its realization.

No reduction of finite-ring PIC to finite-field PIC is proved here.

## Canonical implications

The finite-ring reduction in claim 30 cannot be followed by a uniform
exact additive functor from the given resolving category to a field-linear
exact category that retains its generators. This restriction applies
already to a finite-type Frobenius category satisfying PIC. A different
complete-pair realization or a nonfunctorial certificate construction
remains possible.
