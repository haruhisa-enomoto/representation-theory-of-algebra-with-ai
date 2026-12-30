# Logical complexity and forcing for homological conjectures

Date: 2026-09-25T23:50:43+09:00
Agent: /root
Status: proved/agent for the algebraic coding and descent arguments;
standard logical inputs are checked in the linked source record.
No independent audit or formalization has been performed.

The results below concern logical form and absoluteness. They establish
neither the truth nor the independence of the homological conjectures.

## Scope and definitions

A is an associative unital finite-dimensional algebra over a field k.
Modules are finitely generated left modules, except for the explicitly
right-sided regular module in Gorenstein symmetry. Write pd and id for
projective and injective dimension, allowing infinity. Put
D(A)=Hom_k(A,k).

- ARC(A): every M with Ext_A^i(M,M ⊕ A)=0 for all i>0 is projective.
- FDC(A): findim(A)=sup{pd_A M : M finitely generated, pd_A M<∞}
  is finite. This is the little finitistic dimension assertion.
- GSC(A): id(_A A)<∞ if and only if id(A_A)<∞.
- CDC(A): finite global dimension implies det C(A)=1, where C(A)
  records composition multiplicities of indecomposable projectives, with
  the same ordering of their corresponding simple modules.

These match the relevant finite-dimensional portions of the
[homological implications ledger](../../homological-implications/LEDGER.md),
[Gorenstein symmetry ledger](../../gorenstein-symmetry-proof/LEDGER.md),
and [Cartan determinant ledger](../../cartan-determinant-proof/LEDGER.md).
There is no claim here for arbitrary Artin coefficient rings, unrestricted
Noetherian rings, or the big finitistic dimension conjecture.

An arithmetic statement quantifies only over natural numbers after its
finite data have been encoded. With a computable predicate as the final
test, Π⁰₁ denotes a form ∀x R(x), Π⁰₂ a form ∀x ∃y R(x,y),
and Π⁰₃ a form ∀x ∃y ∀z R(x,y,z). Several variables in one block
can be encoded by a single number. These are upper bounds on logical
complexity, not completeness results or lower bounds.

## Finite algebraic tests

Fix a field with an effective presentation: its elements can be encoded
by natural numbers and equality and field operations are computable.
A finite field is the elementary example. Encode an algebra by dimension,
multiplication constants and a unit, and a module by dimension and action
matrices. The algebra and module axioms are finite tests.

The natural map A ⊗_k M → M is a surjection from a finite free A-module.
M is projective precisely when this map admits an A-linear section.
A-linearity and the section condition form a finite system of linear
equations in the entries of the section. Thus projectivity is decidable.

Iterate this construction on its kernel to build a free resolution to any
specified finite degree. For each specified i, Ext_A^i(M,N) is the
cohomology of a finite portion of the resulting Hom complex; its dimension
is a finite rank calculation. Likewise pd_A M≤t is decidable by testing
projectivity of the t-th kernel, with the zeroth test being projectivity
of M itself. Neither a decision procedure for pd_A M=∞ nor a minimal
resolution is required.

Finite linear algebra also gives D(A) and its actions. The equalities
id(_A A)=pd(D(A)_A) and id(A_A)=pd(_A D(A)) make each specified bound on
regular injective dimension decidable.

For the Cartan calculation below restrict to a finite field F_q. Then A
is a finite ring, so one can in principle enumerate submodules of its
finite regular module, find composition series and projective summands,
identify simple isomorphism classes, and compute C(A). All of this is
finite. Global dimension at most d is equivalent to pd S≤d for the
finitely many simple modules S. This proves decidability of that bounded
test without asserting a practical algorithm.

These are mathematical computability arguments. No algebra engine was
implemented and no numerical experiment was run.

## Four quantifier calculations over a fixed finite field

All quantifiers below range over finite codes or natural numbers.
Invalid algebra and module codes can be included by giving the final
predicate a vacuous true value for them.

**Auslander–Reiten.** The universal assertion is equivalent to

    ∀ A,M  ∃ i≥1 :
        M is projective OR Ext_A^i(M,M ⊕ A)≠0.

The final predicate is decidable, so this is Π⁰₂. Holding A fixed gives
the same upper bound. Its negation has form ∃A,M ∀i and is Σ⁰₂.
The finite description of A and M does not remove the all-degree
condition from the negation.

**Little finitistic dimension.** The universal assertion is equivalent to

    ∀ A  ∃ b  ∀ M,t :
        [pd_A M≤t  ⇒  pd_A M≤b].

This is Π⁰₃. For fixed A it is Σ⁰₂. If pd M is infinite, the antecedent
is false for each finite t, as required. Conversely, every finite-pd
module has some t to which the implication applies. This avoids treating
finiteness of projective dimension as a decidable predicate.

**Gorenstein symmetry.** One direction has the form

    ∀ A,r  ∃ s :
        [id(_A A)>r  OR  id(A_A)≤s].

Here id(_A A)>r means the negation of the decidable bounded test, and
allows infinity. Include the reverse direction by a finite side flag in
the universal block. The result is Π⁰₂.

**Cartan determinant.** The universal assertion has the form

    ∀ A,d :
        [global dimension A≤d  ⇒  det C(A)=1].

This is Π⁰₁. A failure over F_q has a finite certificate: one algebra,
a finite upper bound on global dimension, and a determinant different
from one. In the standard natural numbers, any actual such failure is
therefore refutable in ZFC by a finite verification. Consequently, if
this precisely scoped sentence were independent of ZFC, it would be
true in the standard natural numbers.

This last observation is specific to the displayed Π⁰₁ formulation.
It does not establish independence or truth of CDC, and it does not
apply by the same reasoning to the Π⁰₂ ARC formulation. Also, fixing
both A and d makes the displayed test decidable, whereas an unbounded
universal family of such tests need not be decidable.

The first three calculations also work for a fixed computable field,
for example Q. No comparable Cartan algorithm for all computable fields
is being claimed here.

## Arithmetic absoluteness is not completeness

A forcing extension has the same natural numbers and arithmetic
operations as its ground model. It therefore has the same finite codes
and satisfies the same arithmetic sentences. The four fixed-finite-field
sentences above cannot change truth in such an extension.

This is much weaker than saying that every model of ZFC gives the same
answer. Arbitrary models can have nonstandard natural numbers. Even
transitive models need not be available under a bare consistency
hypothesis, and their agreement is not a completeness theorem for ZFC.

Gödel–Rosser incompleteness supplies arithmetic sentences independent
of ZFC, assuming consistency. Thus arithmetic absoluteness provides no
contradiction to independence. For illustration, “there is no finite ZFC
proof of a contradiction” is an arithmetic sentence, and the second
incompleteness theorem prevents a consistent ZFC from proving its own
consistency. The latter observation alone is a one-sided unprovability
result; consistency alone should not silently be strengthened to
arithmetic soundness.

Nor does algorithmic undecidability of a family of module-theoretic
questions identify any one named conjecture as independent.

## Descent of failures over arbitrary fields

Let k_0⊆k be fields and let A_0,M_0,N_0 be finite-dimensional data over
k_0, with scalar extensions A,M,N. Finite free resolutions and finite
linear algebra give, for each finite i,

    k ⊗_(k_0) Ext^i_(A_0)(M_0,N_0) ≅ Ext^i_A(M,N).

Moreover,

    M_0 is projective ⇔ M is projective,
    pd_(A_0) M_0≤t ⇔ pd_A M≤t  for every finite t.

For projectivity, use the finite section equations from above:
consistency of a linear system over k_0 is unchanged by a field extension.
Apply the same observation to a free-resolution kernel for the second
equivalence. Thus projective dimension, including infinity, is preserved.
This argument avoids any assumption of separability or of a split algebra.

An ARC counterexample A,M over any k is defined by finitely many
multiplication and action coefficients. The subfield generated by those
coefficients over the prime field is countable. The resulting A_0,M_0
are still a counterexample by the displayed equivalences in every degree.

For an FDC counterexample, choose for each n a finite-dimensional M_n
with n<pd M_n<∞. The field generated by the coefficients of A and all
M_n is countable. Every one of these projective dimensions is preserved
by descent, so the resulting algebra still has infinite little finitistic
dimension. It is essential here to use the entire countable family:
descent of A alone is not asserted to preserve its finitistic dimension.

For GSC, D(A_0) extends to D(A). Applying preservation of projective
dimension on each side preserves both regular injective dimensions.
A failure therefore descends with the finitely many coefficients of A.

If k is algebraically closed, replace the countable subfield just obtained
by its algebraic closure inside k. This is still countable; the same
equivalences preserve the failure. Characteristic is preserved throughout.

## Countable coding and analytic absoluteness

A countable field can be encoded by one subset x of N: include its domain,
the tables for its operations, and its distinguished zero and unit.
Being a field is an arithmetic condition on x. Being algebraically
closed is also arithmetic: every finite coefficient list for a
nonconstant polynomial must have a root in the coded domain.

Finite algebras and modules over this field have natural-number codes.
The previous linear algebra tests are computable relative to x; all
remaining quantifiers for ARC, FDC and GSC range over natural numbers.
Consequently each universal conjecture over countable fields has form

    ∀ x⊆N : arithmetic condition on x.

This is a Π¹₁ sentence. Equivalently, its failure is a Σ¹₁ sentence,
with a single existential quantifier over a subset of N followed by an
arithmetic condition. The superscript 1 records a quantifier over sets
of natural numbers; it is different from the superscript 0 used above.

By the descent argument, the same Π¹₁ upper bound applies to the
universal finite-dimensional versions of ARC, little FDC and GSC over
all fields. It also applies with any specified characteristic, or with
algebraically closed fields in those scopes.

Mostowski's analytic absoluteness theorem says that Σ¹₁ sentences,
and hence their negations, are absolute between nested transitive
models of sufficiently much ZFC containing the parameters. Its proof
uses trees: existence of the coded witness becomes existence of an
infinite branch through a tree on natural numbers. If the ground model
finds no branch, it has an ordinal rank function on the tree; that same
rank function prevents a forcing extension from adding a first branch.
The exact source is Miller, arXiv:math/9401202v1,
source/analytic.tex, lines 106–152. Shoenfield's more general theorem,
source/shoen.tex, lines 45–66, is also sufficient but unnecessary here.

It follows that set forcing cannot change any of these precisely scoped
universal statements. This addresses new algebras or modules whose
coefficients might appear in the extension, as well as old ones.

For C specifically, each failure descends to a countable algebraically
closed field of characteristic zero. Conversely, every countable
algebraically closed field of characteristic zero embeds into C: choose
an image of a transcendence basis and extend over the algebraic extension.
The three kinds of failure survive scalar extension, including all the
chosen finite-pd modules for FDC. Thus each universal statement over C
is equivalent to its version over countable algebraically closed fields
of characteristic zero, and the same absoluteness conclusion applies.

These are elementary applications of established logic to the algebraic
formulations, with no claim of publication novelty. They neither prove
ZFC completeness for the conjectures nor extend automatically to
statements about arbitrary large modules, functors, or subcategories.

## What this suggests for research

An independence investigation would need more than a long list of failed
algebraic attacks. A concrete prospect would be a formal reduction from
an established independent statement, or a proof-theoretic analysis of
the strength of the conjecture. No such reduction was found here.

Conversely, forcing could still be useful as a proof technique: one
could prove an absolute assertion in a convenient forcing extension and
transfer it back. What is excluded is showing its independence by
making the assertion true in a ground model and false in its forcing
extension, or vice versa.

The finite-field Π⁰₁/Π⁰₂/Π⁰₃ comparison explains different shapes of
counterexample certificates. It supplies no ranking of the conjectures'
difficulty and no probabilities of independence.

## Canonical implications

Create the zfc-independence thread and record the finite-field logical
forms and arbitrary-field forcing invariance at proved/agent status.
The literature examples have their own checked evidence. No status of
a conjecture in another thread changes.

[Source verification and search scope](2026-09-25-235043-source-checks.md)
