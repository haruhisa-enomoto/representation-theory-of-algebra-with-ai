# Projective-presentation lifts do not preserve the required rigidity

Date: 2026-09-12T01:10:27+09:00
Agent: /root
Status: proved/agent; obstruction to a proposed reduction

Let A be a finite-dimensional algebra over any field k. Use right
modules and let Π(A) be the category of maps between finite projective
A-modules, with its degreewise exact structure. It is extension-closed
in the module category of the upper triangular matrix algebra
T=[[A,A],[0,A]], whose right modules are arrows X→Y of A-modules.

Replacing a module by a projective presentation gives an object of
projective dimension at most one over T. This suggests a reduction
of AUS-036 to classical tilting theory. The following obstruction
shows why this replacement does not carry the needed rigidity, even
after allowing arbitrary nonminimal presentations.

**Proposition.** If a rigid additive subcategory L⊆Π(A) contains
an object with cokernel A, every object of L is projective as a
T-module. In particular, every cokernel of an object of L is an
ordinary projective A-module.

Thus a subcategory of mod A containing A and any nonprojective
module has no choice of projective presentations forming a rigid
family in Π(A). This statement requires neither functorial finiteness
nor extension closure of the original subcategory.

## The extension calculation

Write D(P)=(P ─1→ P) and Z(P)=(0→P). These are projective
T-modules for projective P. An object X=(P₁ ─d→ P₀) has a
projective resolution

```
0 → Z(P₁) → D(P₁)⊕Z(P₀) → X → 0.                      (1)
```

At the source vertex the final map is 1_(P₁). At the target
vertex it is (d,1):P₁⊕P₀→P₀, with kernel inclusion
(1,−d):P₁→P₁⊕P₀. This verifies exactness and projective
dimension at most one without assuming that d is monic.

For Y=(Q₁ ─e→ Q₀), applying Hom_T(−,Y) to (1) gives

```
Ext¹_T(X,Y) = Hom_A(P₁,Q₀) /
              {ea−bd : a:P₁→Q₁, b:P₀→Q₀}.              (2)
```

In particular,

```
Ext¹_T(X,Z(A)) = coker[Hom_A(P₀,A) ─d*→ Hom_A(P₁,A)].    (3)
```

If (3) is zero, d* is an epimorphism between projective left
A-modules, hence splits. The duality Hom_A(−,A) on finite
projectives then makes d a split monomorphism. Therefore
X≅D(P₁)⊕Z(coker d) is projective over T. Conversely, any such
projective X has (3) zero.

Now suppose X_A=(Q₁→Q₀) has cokernel A. Since A is projective,
the epimorphism Q₀→A splits, and im(Q₁→Q₀) is projective.
Splitting the epimorphism from Q₁ onto this image gives a
decomposition

```
X_A ≅ D(K) ⊕ Z(A) ⊕ (L→0)
```

for finite projectives K,L. Consequently Z(A) is a direct
summand of X_A. Rigidity of L implies Ext¹_T(X,Z(A))=0 for
every X∈L, and (3) proves the proposition. The argument does
not depend on any choice of minimal presentation. ∎

## The defect relative to ambient Ext¹

Let X_M=(P₁→P₀) and X_N=(Q₁→Q₀) be projective
presentations with cokernels M,N. Write Ω²M=ker(P₁→P₀),
using these presentations. Projectivity of P₁ and P₀ identifies
(2) with

```
coker[Hom_A(P₀,N) → Hom_A(P₁,N)].
```

Restriction to Ω²M gives an exact sequence

```
0 → Ext¹_A(M,N) → Ext¹_T(X_M,X_N)
  → Hom_A(Ω²M,N) → Ext²_A(M,N) → 0.                     (4)
```

Indeed, maps P₁→N which vanish on Ω²M are precisely maps
from ΩM=im(P₁→P₀). Their quotient by restrictions from P₀
is Ext¹_A(M,N). The cokernel of restriction to Ω²M is
Ext¹_A(ΩM,N)=Ext²_A(M,N), since P₁ is projective.

Thus ambient rigidity only kills the first term of (4). It does
not kill the middle term. If A is self-injective and N=A,
the surrounding Ext groups vanish and (4) becomes

```
Ext¹_T(X_M,Z(A)) ≅ Hom_A(Ω²M,A).                        (5)
```

For a nonprojective M with its minimal presentation this is
nonzero: finite projective dimension over a self-injective
algebra forces projectivity, so Ω²M≠0, and A is a cogenerator.
The general proposition already proves nonvanishing without
assuming self-injectivity.

The dual argument applies to injective copresentations. A rigid
family of such copresentations which includes one with kernel DA
can only have ordinary injectives as its kernels.

## An existing rigid example detects the defect

Use A=k(1 ─a→ 2 ─b→ 3)/(ab), of dimension five, with paths
written in their order of traversal. Put P_i=e_iA. The
[existing example](2026-09-11-212236-relative-projective-finiteness-and-two-layer-rigidity.md#an-explicit-failure-of-the-finite-cover-shortcut)
has the rigid functorially finite subcategory R=add(A⊕S₁).

The minimal presentation of S₁ is P₂→P₁→S₁→0, where the
first map sends e₂ to a and has kernel kb≅P₃. Let X be its
presentation object. Then

```
Hom_A(P₁,A) = Ae₁ = k e₁,
Hom_A(P₂,A) = Ae₂ = k e₂ ⊕ k a,
d*(e₁) = a.
```

Formula (3) gives Ext¹_T(X,Z(A))≅k. Hence the presentation
family fails rigidity although Ext¹_A(R,R)=0. The proposition
shows that changing the presentations cannot repair it.
This is an analytic calculation over every field, not a new
counterexample to AUS-036.

## Application to the two-approximation construction

Apply the [two-approximation construction](2026-09-11-222819-relative-projective-two-approximation-construction.md)
to a rigid functorially finite R. It gives finite P∈R and a
fully faithful F=Hom_A(P,−) into mod Γ, Γ=End_A(P), with
F(P)=Γ. If one could choose projective presentations of all
objects of F(R) that together were rigid in Π(Γ), the proposition
would force every F(X) to be Γ-projective. Full faithfulness
would then give X∈add P for every X∈R. Conversely, when
R=add P, the presentations Z(FX) are projective and do form a
rigid family. Thus this lifting requirement is exactly the
already missing assertion that this particular P exhausts R.
It is not supplied by the construction.

Combining the projective and injective two-approximation modules
does not fix this in the self-injective reduction. There R contains
all ordinary projectives and A is self-injective. The minimal left
approximation of A is its identity and the next cokernel is zero;
the minimal right approximation of DA is likewise its identity
and the next kernel is zero. The two finite modules are therefore
P=A and J=DA, with add(P⊕J)=proj A. Any additional nonprojective
member of R remains outside their additive closure. Claim 33
already transports the five-dimensional rigid example to such
a self-injective setting, so this is not an empty boundary case.

This excludes the proposed method of passing from the available
finite presentations to a rigid family of modules of projective
dimension at most one while retaining their cokernels. It does
not exclude other constructions whose extra hypotheses are proved
independently.

## Literature comparison and canonical implications

The local source catalog led to Rasool Hafezi, Alireza Nasr-Isfahani
and Jiaqun Wei, *rICE-closed subcategories induced by the morphism
category of projective modules*, arXiv:2410.17965v2. The lemma
labelled `rigid-tau-rigid`, in `rICE-closed-Final.tex` lines
1730–1749, states that the cokernel of a rigid object of Π(A)
is τ-rigid, and that a minimal projective presentation of a
τ-rigid module is rigid in Π(A). These exact statements were
checked in the versioned TeX. They match the obstruction above:
the lifting theory requires τ-rigidity, which is stronger than
the ambient Ext¹-rigidity available for AUS-036.

The more recent Berggren–Serhiyenko preprint *Classical tilting and
τ-tilting theory via duplicated algebras*, arXiv:2512.13893v1,
`tilting.tex` lines 150–170, likewise begins with support τ-tilting
modules. Its duplicated-algebra construction supplies no conversion
of the arbitrary rigid subcategories considered here. Neither paper
is used as a settlement of AUS-036.

The direct proof and exact defect above close this presentation-lift
attempt. They are retained as a route obstruction, without adding a
new catalog claim or changing the target's status. AUS-036 remains
unresolved and the goal active. No computation, new source download,
or new `data/` output was produced.
