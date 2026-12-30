# Large cotorsion pairs: the Krause–Solberg theorem and finite Ext tests

Date: 2026-10-21T05:33:53+09:00
Agent: /root
Status: proved/literature for the filtered-colimit and core statements below;
proved/agent for the explicit degree-one test reformulation. The latter has
not been independently audited or owner-checked.
Type: literature and construction

## The precise source match

Let A be an Artin algebra, and let (C,V) be a complete hereditary cotorsion
pair in finite left A-modules. Write Ind C for the full subcategory of
all A-modules that are filtered colimits of objects of C; no identification
with a category of arbitrary formal ind-objects is needed. Choose finite
special approximations

    X → A/rad A,       A/rad A → Y,

with X∈C and Y∈V. Krause–Solberg's Theorem 2.4 gives

    (Ind C, Ind V) a complete hereditary cotorsion pair in Mod A,
    Ind C = filt(Add X) = ^⊥V,
    Ind V = filt(Add Y) = C^⊥,
    Ind C ∩ Ind V = Ind(C∩V).                            (1)

Here perpendiculars in the cited statement use all positive Ext degrees.
The notation filt includes direct summands of modules with finite
filtrations, and Add includes arbitrary direct sums and summands.
In particular, these are finite filtrations, not merely transfinite ones.

The source uses right Λ-modules. Taking Λ=A^op gives exactly the left
module conventions above. Its Definition 2.1 requires special
approximations on both sides and positive-degree orthogonality; it
therefore matches finite completeness and heredity, rather than only
an orthogonal pair without approximation sequences.

The large pair of claim 34 was defined by B̂=C^⊥¹ and Â=^⊥¹B̂.
Since C is resolving, dimension shifting gives C^⊥¹=C^⊥. Thus (1)
identifies precisely that pair:

    Â=Ind C,       B̂=Ind V.                              (2)

If C∩V=add T for finite T, Lemma 1.2 of the same source gives

    Â∩B̂=Ind(add T)=Add T=Prod T.                         (3)

The extension, its restriction to finite modules, and the big-core
equality therefore have direct literature support. The earlier
[transfinite construction](2026-10-21-052145-finite-pair-big-core-and-compact-boundary.md)
remains an independently constructed agent proof; no newness claim is
made for that assertion. The additional information in (2) and the
finite-filtration descriptions is stronger than was used there.

Both large classes are closed under products, filtered colimits, and
pure submodules. For products use Lemma 1.4: C and V are covariantly
finite, the former by Corollary 0.3 and the latter by completeness.
Pure-submodule closure is Lemma 1.5. In standard terminology they are
definable subcategories. This does not make them abelian subcategories.

## Two finite degree-one tests for the entire large pair

The finite modules X and Y above detect membership even for arbitrary
modules:

    B̂ = {M : Ext¹_A(X,M)=0},
    Â = {M : Ext¹_A(M,Y)=0}.                            (4)

For the first equality, Ext¹_A(−,M) takes arbitrary direct sums in its
first variable to products. Thus vanishing on X implies vanishing on
Add X. It is preserved under finite extensions and direct summands in
that variable, so it implies vanishing on filt(Add X)=Â. This is
equivalent to M∈B̂. The reverse inclusion follows from X∈Â.

For the second equality, Lemma 1.2 gives Add Y=Prod Y. Since products
of module sequences are exact, a projective resolution of M shows

    Ext¹_A(M,∏_i Y) ≅ ∏_i Ext¹_A(M,Y).

Vanishing on Y therefore implies vanishing on Add Y, and then on
filt(Add Y)=B̂ by finite extension closure and direct summands.
This is equivalent to M∈Â. Again the reverse inclusion is immediate.

These are membership tests, not projective- or injective-dimension
bounds for X, Y, or T. They do not assert that finite generation of an
arbitrary lifted cotorsion pair forces finite approximations.

## Bibliographic identity and checked locations

Henning Krause and Øyvind Solberg, *Applications of cotorsion pairs*,
J. London Math. Soc. (2) 68 (2003), 631–650.
Published version, DOI
[10.1112/S0024610703004757](https://doi.org/10.1112/S0024610703004757).

The exact theorem is Theorem 2.4 on printed p. 637. Definition 2.1,
including completeness and the positive-Ext convention, is on p. 635.
Lemma 1.2 and the definition of filt are on p. 633; Lemmas 1.4–1.5
are on p. 634. Corollary 0.3 is on p. 632, and Corollary 2.5 on p. 637
gives the corresponding criterion for a large right class to come from
finite modules.

Local published original:
references/items/papers/krause-solberg-applications-cotorsion-pairs-2003/original/paper.pdf

SHA256:
ca9eb7710a3603ef5a4918169e3810bc01f0b3622c353c8e8f88cee0ebf71707

Reusable text:
references/derived/text/krause-solberg-applications-cotorsion-pairs-2003.txt

Checked text locations: lines 122–153 (notation and Lemma 1.2),
183–229 (products and pure submodules), 250–320 (Definition 2.1 and
Ext conventions), and 412–466 (Theorem 2.4 and its proof).
The existing text derivative has unresolved mathematical glyphs, so
PDF pages 3–5 and 7 were rendered with the repository helper and visually
checked for the load-bearing lemmas, Definition 2.1, and Theorem 2.4.
The page images are in references/derived/pages/
krause-solberg-applications-cotorsion-pairs-2003/.
No source original was modified.

Verdict: exact match for (1)–(3) over arbitrary Artin algebras, after
the explicit opposite-algebra convention change. Equation (4) is the
agent consequence proved above.

## Canonical implications

Claim 34 gains direct literature attribution for the large extension
and core equality, plus the descriptions by filtered colimits, finite
filtrations, and finite degree-one tests. These properties sharpen the
finite-restriction question for periodic lifts; their preservation
under a proposed lift must still be proved. Resolving PIC remains open.
