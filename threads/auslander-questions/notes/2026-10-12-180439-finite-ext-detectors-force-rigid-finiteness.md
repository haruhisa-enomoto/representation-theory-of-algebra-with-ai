# Finite Ext detectors force rigid finiteness

Date: 2026-10-12T18:04:39+09:00
Agent: pi / gpt-6-astra; session 01a12f12-a14d-73e9-9bc6-7c33f657ec56
Status: proved/agent; conditional positive result, not a resolution of AUS-036

## Target and outcome

Serves: the owner's October 12 request to attack AUS-036 positively.
The target remains finiteness of both relative families for every
extension-closed functorially finite subcategory over the chosen field,
not merely for a selected algebra class.

Use finite right modules over a finite-dimensional algebra A over any
field k. Subcategories are full, additive, summand-closed and closed
under isomorphism. All perpendiculars in this note concern **Ext¹ only**.

The existing [rigid reduction](2026-09-12-002624-relative-families-are-functorially-finite.md)
reduces the target to finite type of every functorially finite rigid
subcategory R. The [symmetric reduction](2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md)
allows one to assume that A is symmetric and that R contains proj A,
hence also inj A.

This attack proves an explicit finite-generator theorem if the
filtered-colimit closure of R is cut out by Ext¹ against one finite
module. It also proves that a finite coherent axiomatization of that
closure suffices in the symmetric reduction. Neither extra hypothesis
is proved automatic. The general question remains open.

The point is a finite-filtration argument, not an interchange of Ext¹
with filtered colimits in its first variable.

## 1. The finite-detector theorem

Let R be covariantly finite and rigid, so Ext¹_A(R,R)=0, and put

```text
C = lim R = Def R.
```

The equality is the general covariant-finiteness consequence proved in
the rigid-reduction note. Here lim denotes filtered-colimit closure in
Mod A, including modules of arbitrary cardinality.

**Theorem.** Suppose there is a finite right A-module W such that

```text
C = W^⊥¹ = {M in Mod A : Ext¹_A(W,M)=0}.                 (1)
```

Choose left R-approximations A→J_A and W→J_W. Then

```text
R = add(J_A ⊕ J_W).                                     (2)
```

In particular R has finite type. Contravariant finiteness is not
required for this theorem. Equality (1) is required on **all modules**,
not merely on mod A. A finite list of Ext¹ detectors is equivalent to
one by taking their direct sum.

First note two consequences used throughout. A finite module in lim R
is a summand of an object of R: its identity factors through a finite
stage of a colimit presentation. Thus C∩mod A=R. Also, for X∈R,

```text
Ext¹_A(X,C)=0,                                          (3)
```

because X has a projective resolution with finite terms and Ext¹_A(X,−)
commutes with filtered colimits. In particular, every finite injective
belongs to R under (1).

Put

```text
L = ^⊥¹C = {N in Mod A : Ext¹_A(N,C)=0}.
```

This class is extension-closed and summand-closed. It contains A, W,
and R, the last by (3).

### A finite-filtration lemma

**Lemma.** Every finite N∈L is a direct summand of a finite module F
having a finite filtration with factors A or W.

**Proof.** Start with a finite free epimorphism F₀→N with kernel K₀.
Suppose 0→K_n→F_n→N→0 is constructed with finite terms. Let
m_n=dim_k Ext¹_A(W,K_n). Choose an extension

```text
0 → K_n → K_(n+1) → W^(m_n) → 0
```

whose components represent a k-basis of Ext¹_A(W,K_n). The connecting
map Hom_A(W,W^(m_n))→Ext¹_A(W,K_n) is onto, so the induced map

```text
Ext¹_A(W,K_n) → Ext¹_A(W,K_(n+1))
```

is zero. If m_n=0, use K_(n+1)=K_n. Push out K_n→F_n along
K_n→K_(n+1). The resulting F_(n+1) fits into exact sequences

```text
0 → K_(n+1) → F_(n+1) → N → 0,
0 → F_n → F_(n+1) → W^(m_n) → 0.
```

All these modules remain finite. The inclusions define unions K_∞ and
F_∞. Exactness of filtered colimits gives

```text
0 → K_∞ → F_∞ → N → 0.
```

Commutation of Ext¹_A(W,−) with filtered colimits, together with the
zero transition maps, gives Ext¹_A(W,K_∞)=0. By (1), K_∞∈C.
Since N∈L, the last sequence splits. Its section N→F_∞ factors
through some F_n because N is finitely presented. Thus N is already
a summand of F_n. The latter is filtered by A and W, refining finite
sums into individual factors. ∎

This construction explains precisely why finite tests of finite modules
alone would not suffice: the kernel K_∞ must belong to C in order to
split the sequence. It is not assumed finite.

### Two approximations provide a finite injective supply

Let S be either A or W, and take a left R-approximation a_S:S→J_S.
It is monic: an embedding S→I into a finite injective factors through
a_S, since I∈R. Write Z_S=coker a_S. For Y∈R, the approximation
property and rigidity give

```text
Hom_A(J_S,Y) → Hom_A(S,Y) → Ext¹_A(Z_S,Y)
                              → Ext¹_A(J_S,Y)=0,
```

with the first map onto. Hence Ext¹_A(Z_S,R)=0. Since Z_S is finite,
commutation with filtered colimits gives Z_S∈L. We have obtained

```text
0 → S → J_S → Z_S → 0,
J_S∈R⊆L∩C,       Z_S∈L.                                (4)
```

Set J=J_A⊕J_W. Every finite module F filtered by A and W has a
monomorphism F→J^r whose cokernel is in L. Prove this by induction
on a filtration. For a step 0→F'→F→S→0, push out a previously
constructed embedding F'→J^r. The new middle module E is an
extension of S by J^r. It splits because S∈L and J^r∈C, so
E≅J^r⊕S. Embed its S summand into J_S using (4). The cokernel
of the composite F→E→J^r⊕J_S is an extension of the two previous
cokernels, and therefore belongs to L.

Now let X∈R. By the lemma, X is a summand of a finite filtered F.
Compose X→F with the preceding embedding F→J^r. Since F∈L,
its summand F/X belongs to L, and the composite cokernel also lies
in L. Consequently this embedding of X splits, since X∈C and
Ext¹_A(L,C)=0. Thus X∈add J. The reverse inclusion follows from
J∈R. This proves (2). ∎

## 2. A finite coherent axiomatization suffices

A finite coherent axiomatization here means finitely many conditions
of the form

```text
Hom_A(V_i,M) → Hom_A(U_i,M) is onto,                     (5)
```

where U_i,V_i are finite modules and the map is induced by a fixed
morphism U_i→V_i. Equivalently, finitely many coherent functors
coker(Hom_A(V_i,−)→Hom_A(U_i,−)) vanish. These are finite matrix
lifting conditions, or pp implications, in the language of A-modules.
The defining conditions must characterize C inside all of Mod A.

**Corollary.** Let R be covariantly finite and rigid and contain all
finite injectives. If C=lim R has a finite coherent axiomatization,
then R has finite type.

**Proof.** For every finite U choose a left R-approximation

```text
a_U: U → R_U.
```

It is monic because R contains the finite injectives. The existing
factorization characterization of lim R says

```text
M∈C  iff  Hom_A(R_U,M) → Hom_A(U,M) is onto
           for every finite U.                         (6)
```

If C has a finite coherent axiomatization, first-order compactness
implies that finitely many of the conditions in (6) suffice. Explicitly,
the entire set (6) entails each of the finitely many defining pp
implications; a finite subset entails their conjunction. The converse
implication holds because every member of C satisfies all of (6).
This use of compactness does **not** assert that (6) itself has a finite
subfamily without the extra finite-axiomatization hypothesis.

Let a_i:U_i→R_i be the resulting finite collection and put
T_i=coker a_i. Define the finite module

```text
W = ⊕_i (R_i ⊕ T_i).
```

For M∈C, equation (3) gives Ext¹_A(R_i,M)=0, and (6) plus the
long exact sequence of 0→U_i→R_i→T_i→0 gives
Ext¹_A(T_i,M)=0. Conversely, Ext¹_A(W,M)=0 implies that each
Hom_A(R_i,M)→Hom_A(U_i,M) is onto. The selected conditions imply
M∈C. Thus C=W^⊥¹ on all modules, and the theorem applies. ∎

For the symmetric-algebra reduction, R contains A and a_A can be the
identity. The resulting finite generator is simply A⊕J_W. The
conditional argument holds over every field; there is no generic-point,
uncountability, separability, or characteristic assumption.

## 3. What remains missing in the positive attack

The next statement that would finish this route is:

> For a functorially finite rigid R containing the injectives, the
> defining approximation conditions (6) have a finite subfamily which
> still defines lim R on all modules.

This statement is not proved here. Nor is existence of a finite W in
(1). In particular:

- Covariant finiteness supplies a finite approximation **for each U**,
  not a finite list of U's that works for the entire category.
- First-order compactness proves consequences of a theory from finitely
  many axioms; it does not make an arbitrary defining theory finite.
- Noetherianity of one fixed-dimensional module variety does not give
  this uniform finite list over all dimensions or over arbitrary modules.
- The old bounded-length-test obstruction does not directly refute the
  desired statement. Here the finite list may depend on both A and R;
  no bound uniform in A, or prescribed independently of R, is asserted.
- Equality R=W^⊥¹∩mod A would need an additional argument to give
  (1). The proof above deliberately uses the large-module equality.

The direct finite-generator construction remains obstructed by kernels
outside R. The alternative attempt to split every pure extension in
lim R would require the unresolved Ext¹(Prod R,Add R) vanishing from
the [product criterion](2026-09-12-070920-products-detect-the-rigid-finiteness-gap-over-countable-fields.md).
Neither obstruction is silently removed by the present theorem. This
checkpoint isolates a finite-presentation route instead of asserting the
necessary finiteness input.

## 4. Literature and evidence limits

The local catalog was checked for the original paper, rigid subcategories,
and cotorsion-pair sources. A fresh DOI lookup for Auslander–Smalø,
*Almost split sequences in subcategories*, J. Algebra 69 (1981),
426–454, DOI 10.1016/0021-8693(81)90214-3, completed both citation
providers: Semantic Scholar returned 448 records and OpenAlex 405,
merged to 470 discovery records. Titles were screened for relevant
finiteness and rigidity results; these are not 470 verified theorem
comparisons and do not certify exhaustive current openness. Raw discovery
output is disposable scratch, not mathematical evidence.

The related local source Z. Fazelpour and A. Nasr-Isfahani,
*The rigidity of filtered colimits of n-cluster tilting subcategories*,
arXiv:2406.13244v1, `source/arxiv-source.tex` lines 473–482,
asserts equivalence between finite type, rigidity of the limit category,
and pure semisimplicity in its n-cluster-tilting scope. It does not
supply the finite detector (1) or a general finiteness theorem. That
comparison is a statement check, not an independent audit of the source.

The finite-filtration lemma is the elementary universal-extension
construction underlying finitely generated cotorsion pairs; it is written
out here so no unstated filtration theorem is needed. No publication
novelty is claimed for it or for the resulting criterion. The proofs in
this note are constructing-agent arguments, not independently audited or
owner-checked. No algebra computation, numerical census, or data artifact
is used.

## Canonical implications

Record the finite-detector theorem and finite-axiomatization corollary
as one reusable conditional mechanism. They do not subsume the existing
class theorems or resolve AUS-036. The missing finite list is the precise
handoff point of this positive attack. The owner's current directed target
is AUS-036; the preceding AUS-010 results remain available without being
parked or withdrawn.
