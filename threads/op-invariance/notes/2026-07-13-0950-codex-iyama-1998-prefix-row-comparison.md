Date: 2026-07-13 09:50 JST
Agent: codex
Type: handoff

# Iyama 1998 versus prefix rows: local rejection dynamics, principal compression, and the missing fiber condition

## 0. Source, reliability, and outcome

I read the full OCR text, without rendering the PDF, of

> Osamu Iyama, *A generalization of Rejection Lemma of
> Drozd--Kirichenko*, J. Math. Soc. Japan **50** (1998), no. 3,
> 697--718.

The checkable local source is

```text
references/derived/text/iyama-generalization-rejection-lemma.ocr.txt
references/derived/text/iyama-generalization-rejection-lemma.ocr.metadata.json.
```

The metadata says that all 22 pages were OCRed and extracted.  The direct
text extraction from the Benson scan is only 584 bytes, whereas the OCR text
has 1,203 numbered lines, so the OCR is the only useful searchable version.
It is reliable for prose, section structure, and theorem dependencies, but
Greek letters, inequality signs, superscripts, and quiver diagrams are often
garbled.  I therefore use conceptual notation for formulas and do not claim
to recover any small displayed quiver from OCR alone.

The main comparison with
`2026-07-13-0930-codex-rejective-row-multiplier-and-chain-counterexample.md`
is this:

1. Iyama's 1998 rejection process is an **objectwise AR-mesh compression**
   for a two-sided rejectable packet.  For a finite rejectable packet its
   terminal object is canonical and the surviving AR quiver can be rebuilt.
2. The prefix-row theorem is a **subcategorywise product decomposition**.
   It requires the deleted packet itself to be factor-closed, to have a chain
   of factor-closed subsets, and to be factor-orthogonal to its complement.
3. The first mechanism does not imply the second.  In particular, Iyama's
   coordinate orthogonality in the proof of the deformation lemma means
   “no common indecomposable direct summand,” not Hom-orthogonality and not
   the mixed-generator factor orthogonality of the prefix-row theorem.

There is nevertheless a precise positive overlap.  A composition-exclusive
simple-top row is the two-sided rejectable support packet for the idempotent
factor `A/AeA`; the row theorem identifies the extra hypotheses under which
that rejectable packet contributes a uniform q-integer factor.  Iyama's
Section 5.5 then supplies the correct AR update for the residual factor
algebra.  This gives a coherent rejection-plus-prefix induction template,
but not a general OP proof.

## 1. Scope and the order/Artin-algebra translation

Iyama starts with a complete discrete valuation ring `R`, quotient field
`K`, and an `R`-order `Lambda` in a semisimple `K`-algebra.  For an overorder
`Gamma`, restriction puts `ind Gamma` inside `ind Lambda`.  A set `S` is
rejectable when

```text
S = ind Lambda minus ind Gamma.
```

The inverse construction intersects the left multiplier orders of all
surviving lattices.  “Cofaithful” means that this intersection is again an
order, “trivial” means that it is `Lambda`, and “bounded” refers to bounded
rational length.  See OCR lines 8--32.  The ambient semisimplicity and the
boundedness used in the main results are stated at lines 50--60.

This is not the one-sided notion “right rejective = factor-closed” from
Iyama's 2003 paper.  The 1998 packet is the complement of an entire
overorder category and is therefore intrinsically two-sided.  Iyama says
explicitly that the method and proofs pass to Artin algebras after replacing
an overorder by a factor algebra `A/I`; cofaithfulness and rational exactness
become unnecessary in the Artinian proof (OCR lines 164--170).  Thus the
Artin-algebra packet is

```text
S_I = ind A minus ind(A/I).                              (1.1)
```

The surviving category `mod(A/I)` is closed under both factors and
submodules.  The deleted block `add S_I` need not be closed under either.
That last distinction is exactly where a bare rejection step fails to be a
prefix factor.

The classical one-point theorem says that a singleton can be rejected only
at a projective-injective lattice, with an additional radical condition;
the OCR loses the relation sign in this condition, so lines 31--35 should
not be used to quote its exact symbolic wording.  More generally, the paper
emphasizes minimal rejectable packets with several points and even mentions
a characteristic four-point phenomenon for local finite-type orders (lines
38--46).

## 2. The AR-mesh deformation mechanism

Iyama works in the free group `Z(ind Lambda)` rather than only in the lattice
category.  If

```text
X -> theta^- X -> tau^- X
```

is a source sequence, its mesh/Euler operator is

```text
phi^- = 1 - theta^- + tau^-.                            (2.1)
```

The source/sink notation, the free-group construction, and the two mesh
operators occur at OCR lines 186--220.  Restriction to a candidate packet
`S` is made by inclusion followed by coordinate projection; consequently
the restricted operator is read from the full valued translation subquiver
on `S` (lines 245--263).

The deformation lemma starts with a complex having a summand `T` in one
term, whose outgoing differential is radical.  It replaces that summand by
the source middle `theta^- T`.  On Euler vectors the change is

```text
V |-> V - phi^- T.                                      (2.2)
```

The construction and its homology control are at lines 438--557; its
minimal/universal “source map in the category of complexes” interpretation
is at lines 561--572.  Duality exchanges source and sink data, projectives
and injectives, at lines 573--589.

The numerical process is asynchronous.  A legal `S`-sequence repeatedly
chooses a nonzero effective vector supported on `S`, bounded by the current
positive coordinate part, and applies `(2.2)`.  The state definition and
terminal-sign condition are at lines 689--740.  The legality test uses only
the projected initial vector and the full marked translation subquiver
(lines 712--721).  This is the precise reason behind the introduction's
claim that bounded rejectability depends only on

```text
the full valued translation quiver on S,
S intersect proj Lambda,
S intersect inj Lambda;                                 (2.3)
```

see lines 61--72.

The termination proof is not a formal consequence of positivity.  It uses
Harada--Sai/Maranda control of sufficiently long radical composites,
factorization through the complement, and cofaithfulness to force eventual
stabilization (lines 777--896).  Section 4.6 then characterizes
cofaithfulness by termination, and it is enough to test the sums of the
marked projectives or marked injectives (lines 897--907).  Theorem 5.3 adds
the terminal wall-sign test for triviality and its dual (lines 1004--1052).

For a minimal nontrivial bounded packet, there is exactly one marked
projective and exactly one marked injective; see lines 1053--1062.  The
small examples and arbitrary rectangular packets in the introduction show
why rejection should be viewed as a simultaneous mesh packet rather than a
sequence of detachable one-point factors (lines 73--143).  The OCR does not
preserve those diagrams well enough to certify their shapes.  Moreover, the
small `<=4` list is phrased as shapes which “should” occur and whose
occurrence is deferred, so it is not an exact proved classification in this
source.

## 3. What the terminal theorem and AR reconstruction really give

If `S` is finite rejectable and `Gamma=Lambda(S)`, Theorem 5.4 says that the
set of maximal terminal states from a lattice `V` is a singleton.  Its member
is the minimum `Gamma`-overlattice `Gamma V`; the dual is the maximum
`Gamma`-sublattice.  See OCR lines 1063--1111.

This is strong **objectwise confluence**: different legal mesh rejections
compute the same principal compression.  In the right-module Artin
translation, the corresponding left-adjoint factor-algebra compression is
`V -> V/VI`.  This Artin formula is a translation of Iyama's order result,
not a formula printed in the OCR source.

Section 5.5 then reconstructs the surviving AR quiver, not merely the set of
surviving vertices.  For `M in ind Gamma`, principally compress the ambient
source middle and inverse translate, then cancel their common summands:

```text
(theta^-_Lambda M)^Gamma - (tau^-_Lambda M)^Gamma = U-V,
<U,V>=0.                                                 (3.1)
```

Here `<U,V>=0` is Krull--Schmidt coordinate disjointness.  The resulting
source data have three cases (OCR lines 1112--1181):

```text
V nonzero:
    V is indecomposable and 0 -> M -> U -> V -> 0 is the
    new almost-split sequence;

V=0 and M Gamma-injective:
    0 -> M -> U -> 0 -> 0 is the new source complex;

V=0 and M not Gamma-injective:
    0 -> M -> U direct-sum M -> M -> 0 is the new
    almost-split sequence.                               (3.2)
```

Thus quotient iteration is not induced vertex deletion.  Common summands
must be canceled after compression, and the last case creates an
irreducible self-map.  This is useful in an OP induction: after removing a
two-sided packet, the residual AR mesh can be updated locally before looking
for the next packet.

The paper contains no named **Nakayama-pair** theorem.  The only occurrence
of “Nakayama” in the OCR is Nakayama's lemma in the termination argument
(around lines 785--803).  Unique projective/injective boundary vertices,
source/sink duality, and rectangular translation-quiver packets are related
raw material for the later tau-category Nakayama-pair machinery, but a
Nakayama-pair recursion must not be attributed to this 1998 source.

## 4. Direct comparison with the factor-orthogonal row theorem

The prefix theorem partitions a finite factor-closed category as

```text
ind C = ind C' disjoint_union ind H                         (4.1)
```

with **both** blocks factor-closed, and requires

```text
Z in Fac(X direct-sum Y),  X in C', Y in H
 => Z in Fac(X) or Z in Fac(Y).                          (4.2)
```

If `L_Q(H)` is the chain of `m+1` prefixes, `(4.2)` is equivalent to

```text
L_Q(C) isomorphic to L_Q(C') x C_(m+1),
R_Q(C;q)=[m+1]_q R_Q(C';q).                             (4.3)
```

Iyama's deformation property at OCR lines 477--504 is superficially close:
under `<X,T>=0`, rejecting `T` preserves certain Hom-images into `X`.
But the bracket there is the orthonormal Krull--Schmidt inner product on
`Z(ind Lambda)` defined at lines 199--209.  Therefore

```text
<X,T>=0  means X and T have no common indecomposable summand. (4.4)
```

It does **not** mean `Hom(T,X)=0`, and it certainly does not imply the
mixed-epimorphism condition `(4.2)`.  This notational distinction is
load-bearing.  The 1998 confluence theorem computes one compression of one
object; `(4.3)` asserts the same `m+1` choices in every closed-subcategory
fiber.  Neither objectwise confluence nor local rejectability makes those
fibers uniform.

There is, however, an exact common special case.  Let `A` be basic and split,
let `E` correspond to a primitive idempotent `e`, and put

```text
H_E={X in ind A : [X:E] is nonzero}.
```

Then

```text
ind A minus H_E = ind(A/AeA),                            (4.5)
```

so `H_E` is an Iyama-rejectable two-sided support packet.  The
composition-exclusive simple-top theorem assumes in addition that

```text
every X in H_E is local with top E;
the indecomposable factors inside H_E form one total chain. (4.6)
```

Those extra conditions make `add H_E` factor-closed and rule out mixed
generation with the complement, proving `(4.3)`.  Thus Iyama identifies the
correct quotient-algebra packet and reconstructs its residual mesh, while
the row theorem supplies the missing enumerative independence.

This also explains the non-Nakayama fork example from the prefix-row note.
Its two-object `S_0` row is the support packet for `A/Ae_0A`; the killed
length-two paths force every module in that packet to have simple top
`S_0`, and the packet's factor order is a chain.  Its `[3]_q` factor is not a
formal consequence of rejectability; it comes from `(4.6)`.

Conversely, a general rejectable set `S_I` can have a deleted block which is
not factor-closed, and Iyama's minimal rectangular packets need not have a
chain of internal factor-closed subsets.  Such a packet may be compressed in
one step but contributes no reason for a q-integer multiplier.  The
`k[x]/x^2` and `kA_2` singleton counterexamples in the prefix-row note are
the smallest manifestations of this separation.

## 5. A usable combined induction template

The paper suggests the following rigorous use, weaker than general OP but
stronger than merely locating a rejective chain.

1. Detect a two-sided packet `S_I` from its marked valued translation
   subquiver, or recognize it directly as an idempotent support packet.
2. Test the genuinely additional prefix hypotheses on the Q side:
   the deleted block is factor-closed, its internal factor-closure lattice
   is a chain, and mixed factor orthogonality holds.  Apply the literal dual
   on the S side; the two coordinate packets need not coincide.
3. Cancel matched q-integer factors only after proving equal row lengths.
4. Reconstruct each residual quotient AR quiver by `(3.1)--(3.2)`, rather
   than by induced vertex deletion, and prove equality of the two residual
   profiles by an independent theorem or a smaller induction.

Iyama's monotonicity of legal rejection sequences (OCR lines 719--721) may
help organize the possible height states of a rectangular packet.  It does
not identify those height states with quotient-closed fibers.  A future
grid/height argument must prove that bridge separately; the `A_n` Euler row
transfer is an example where the bridge is supplied by factor orthogonality.

## Proposed ledger changes

None without owner instruction.  The literature mechanisms above refine the
interpretation of the proved/agent prefix-row theorem; they do not prove a
new OP class or a new multiplier from rejectability alone.
