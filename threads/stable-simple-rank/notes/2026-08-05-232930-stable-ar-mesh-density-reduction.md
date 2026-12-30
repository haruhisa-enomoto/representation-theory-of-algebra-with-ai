# Stable AR combinatorics and the representation-finite count

Date: 2026-08-05T23:29:30+09:00
Agent: codex

## Question

Can the representation-finite case of the Auslander--Reiten conjecture be
proved conceptually from the finite stable Auslander--Reiten quiver, without
using Riedtmann's structure theorem for representation-finite selfinjective
algebras?

Throughout, the base field is algebraically closed.  This assumption is
load-bearing below: the residue division algebra of each indecomposable is
`k`, and arrow multiplicities and the translation determine the dimensions of
all radical layers.

## 1. What the stable AR quiver determines

Let `D` be a Hom-finite Krull--Schmidt stable category of finite
representation type, and write `J_D` for its categorical radical.  Put

`L(D) = min {m >= 1 | J_D^m = 0}`.

Iyama--Nakaoka--Palu prove that the stable quotient of an appropriate
extriangulated category is a tau-category and that its AR data are obtained
from the original AR data
(`references/items/arxiv/1805.03776v3/source/arxiv-source.tex:3525-3532`).
Their Radical Layers Theorem and AR-combinatorics formula identify
`J_D^i(Y,X)/J_D^(i+1)(Y,X)` with the multiplicity computed by the theta
recursion, and, when `J_D^infinity=0`, recover the Hom length by summing these
layers (same source, lines 3680--3710 and 3716--3755).  In finite type the
infinite radical vanishes.  Consequently the stable translation quiver with
arrow multiplicities determines:

- the number `N(D)=# ind(D)` of indecomposable objects;
- every stable Hom dimension; and
- the nilpotency index `L(D)`, equivalently the first common vanishing point
  of the theta recursion.

This is an additive statement.  It does not make an arbitrary stable
equivalence exact or triangulated, and it does not identify which stable
vertices were simple modules before projectives were killed.

## 2. A compressed intrinsic formula

Let `A` be a connected, nonsemisimple, representation-finite selfinjective
finite-dimensional `k`-algebra and let `D=underline(mod A)`.  Then

`# simple A-modules = N(D) / L(D)`.                                      `(1)`

For a product of such blocks, the simple count is the sum of the right-hand
side over stable blocks.  A radical-square-zero block has semisimple stable
category, so `L=1` and the same formula is immediate.

Here is the presently certified proof of (1).  Riedtmann's structure theorem
writes the connected stable AR quiver as

`Z Delta / <sigma tau^(-r)>`.

Let `m_Delta` be the smallest integer such that every path of length
`m_Delta` vanishes in the mesh category of `Z Delta`.  The quotient has

`N(D)=|Delta_0| r`

vertices.  The mesh nilpotency definition and the radical-layers theorem give
`L(D)=m_Delta`.  In the usual type notation the frequency is
`f=r/m_Delta`, and the number of simples is `|Delta_0|f`; this is stated in
`references/items/arxiv/2006.14289v1/source/arxiv-source.tex:260-262`.
Thus

`#simples(A)=|Delta_0|r/m_Delta=N(D)/L(D)`.

Martinez--Villa's proof records the same ingredients explicitly: the values
of `m_Delta`, the periodicity and density of configurations, and the resulting
simple count appear on printed pages 1014--1016 / derivative lines
1127--1253 of
`references/derived/text/martinez-villa-stable-equivalence-finite-representation-type.txt`.

Formula (1) makes the final stable-invariance argument one line: an additive
stable equivalence preserves `N` and `L`.  However, the proof of (1) just
given is a compression of the forbidden structure theorem, not a
classification-free proof.

## 3. The exact classification-free lemma still needed

The desired proof reduces to the following statement.

> **Mesh-density lemma.** Let `D` be a finite connected stable tau-category
> arising as the stable quotient of `mod A` for a connected nonsemisimple
> representation-finite selfinjective algebra `A`.  If `C` is the boundary
> configuration formed by the radicals of the indecomposable projectives,
> then
> `|C| L(D)=# ind(D)`.

Equivalently, every admissible projective-boundary completion of the same
finite stable translation quiver has `N(D)/L(D)` projective vertices.  This
form is entirely internal to finite AR combinatorics and does not mention a
Dynkin diagram, frequency, or orbit-algebra classification.

It is also the precise point at which the audited tau-category literature
stops:

- Iyama's factor theorem says that quotienting by an additive subcategory
  again gives a tau-category and deletes the corresponding AR vertices
  (`references/derived/text/iyama-tau-categories-II.txt`, Section 1.4).
- Iyama's realization paper characterizes artinian/strict translation
  quivers by the theta recursion and describes Nakayama pairs and additive
  functions
  (`references/items/arxiv/math0307392v1/source/TAU4new.tex:388-445`,
  `:830-896`).
- Igusa--Todorov's Main Theorem 2.1 gives numerical conditions A--D that
  recognize a *full* finite AR quiver once its projective and injective
  vertices are already specified (printed pages 185--186 / derivative lines
  662--847 of
  `references/derived/text/igusa-todorov-numerical-characterization-finite-ar-quivers.txt`).

None of these results, as stated, proves that two completions of the same
boundary-free stable quiver have equally many boundary vertices.  Condition C
of Igusa--Todorov detects the simple socle belonging to each already given
injective; it does not recover the number of injectives from the stable
quiver.

## 4. Why two tempting shortcuts do not finish the proof

First, merely counting stable indecomposables is insufficient.  For example,
`k[x]/(x^7)` has six nonprojective indecomposables and one simple, whereas a
cyclic selfinjective Nakayama algebra with two simples and Loewy length four
also has six nonprojective indecomposables.  The extra invariant `L`
distinguishes them.

Second, the modern simple-minded-system proof is conceptually attractive but
not classification-free at present.  A simple-minded system which lifts to a
simple-minded collection in a derived category has the correct cardinality by
the rank of `K_0`.  Chan--Koenig--Liu prove the required lifting in finite
selfinjective type, but explicitly use Riedtmann covering/configuration theory
and Asashiba's classification
(`references/items/arxiv/1305.2576v1/source/arxiv-source.tex:238-285`,
`:925-995`, and `:1179-1201`).  Thus this route relocates rather than removes
the structure theorem.

Individual simple vertices also cannot be expected to be intrinsic.  For
`k[x]/(x^ell)`, syzygy sends the simple module to the nonsimple module of
length `ell-1`.  What can be intrinsic is the cardinality of an admissible
configuration, not a preferred configuration itself.

## 5. Assessment

The representation-finite theorem has a very short **classification-compressed**
proof via (1).  No classification-free proof was found in the audited
Iyama, Igusa--Todorov, extriangulated-AR, or simple-minded-system sources.
The most promising genuinely new proof target is the mesh-density lemma.  It
is sharper and more concrete than trying to recognize simple vertices: prove
that the finite theta recursion forces the number of admissible boundary
defects to be `N/L`.

## Canonical implications

- In the algebraically closed representation-finite selfinjective case, the
  simple count is an explicit numerical invariant `N/L` of the stable AR
  quiver (`proved/agent`, using the classified finite-type structure).
- A classification-free proof of the representation-finite case is reduced
  to the mesh-density lemma above; the cited tau-category recognition
  theorems do not already contain that lemma.
- The stable AR quiver determines stable Hom dimensions and radical
  nilpotency, but this fact alone neither identifies simple vertices nor
  supplies exact/triangulated compatibility for an arbitrary stable
  equivalence.
