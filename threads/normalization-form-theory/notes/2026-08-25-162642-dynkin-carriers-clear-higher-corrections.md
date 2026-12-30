# Dynkin carriers clear all higher corrections

Date: 2026-08-25T16:26:42+09:00
Agent: codex

## Purpose

The thin Dynkin theorem controls one associated-graded correction layer. This
note proves the first cross-layer lifting theorem. An indecomposable Dynkin
residue carrier is Schur. Its actual endomorphism ring therefore consists of
the scalar identity plus a nilpotent kernel, and that kernel acts on the next
radical-trivial layer purely by translations. Finite constrainedness forces
the translation map to be onto.

Thus no higher correction survives over one separated indecomposable Dynkin
carrier. A nonzero correction between distinct residue blocks may become a
new normalized edge joining them, but an internal deformation of the joined
block is removable. The genuinely different locus is isotypic repetition.

## Schur property of Dynkin carriers

Let `Γ` be a Dynkin quiver over the algebraically closed field `k`.
Bernstein–Gelfand–Ponomarev reflection functors reduce every indecomposable
representation of `Γ` to a vertex simple and are inverse equivalences on the
relevant nonexceptional indecomposable subcategories. Consequently they
preserve endomorphism rings along this reduction.

### Lemma 90.1

Every indecomposable representation `R` of a Dynkin quiver satisfies

`End_Γ(R)=k`.

**Status:** `proved/literature`.

**Locator.** In the page-delimited primary source
`references/derived/text/bernstein-gelfand-ponomarev-coxeter-gabriel.txt`,
Theorem 1.1 on published pages 21–22 gives the inverse reflection property,
and Corollary 3.1 plus the proof of Theorem 3.1 on published pages 29–30
reduces every indecomposable Dynkin representation to a vertex simple.

## Relative carrier setup

Consider one radical-trivial step of the constrained tower from claim 7,

`0→T→N→Q→0`,                                      `(90.1)`

with `rad 𝒞·T=0`. Let

`Z=(V,u,X)`

be an admissible injective `Q`-space, so every graph lift of `Z` belongs to
the finite constrained category. Choose a lift `s:V→N(X)` and put

`H_Z=Hom_k(V,T(X))`.

Assume that `Z` belongs to one of the separated matrix carriers of claim 8
and that passage to the semisimple residue matrices sends it to an
indecomposable representation `R` of one connected graded Dynkin quiver.
The residue construction of Proposition 89 gives a surjection

`π:End_Q(Z)→End_Γ(R)`                               `(90.2)`

whose kernel `J` is nilpotent. An element of `J` has zero action on the
multiplicity/domain spaces and has categorical-radical object component.

### Proposition 90 — Dynkin-carrier translation theorem

In the preceding setup, the extension translation map

`c_s:J→H_Z`,  `j=(0,a)↦N(a)s`,                     `(90.3)`

is surjective. Equivalently, every two graph lifts of `Z` through `(90.1)`
are isomorphic. Hence an indecomposable separated Dynkin carrier has no
nontrivial higher correction class.

**Status:** `proved/agent`.

### Proof

Lemma 90.1 and `(90.2)` give

`End_Q(Z)=k1_Z⊕J`

as vector spaces, with `J` nilpotent. Every `j∈J` has zero domain-space
component by the residue construction. Its object component is radical, so
it acts as zero on `T` by `(90.1)`. Thus `Z` is a translation carrier in the
sense of Proposition 64.

Proposition 64 identifies the graph-lift isomorphism set with the affine
quotient

`H_Z/c_s(J)`.                                      `(90.4)`

All graph lifts are indecomposable because their endomorphism rings map to
the local ring `k1_Z⊕J` and have nilpotent kernel. If `(90.4)` were nonzero,
the infinite field `k` would give infinitely many pairwise nonisomorphic
indecomposable admissible graph lifts. This contradicts finite
constrainedness. Therefore `(90.4)=0`, proving surjectivity and transitivity.
∎

## Filtered reduction consequence

At one grade, decompose the residue correction matrix into indecomposable
Dynkin representations.

- A higher correction internal to one indecomposable block clears by
  Proposition 90.
- A nonzero correction between distinct blocks is not required to clear: it
  may be normalized as the next one-dimensional graded edge and thereby join
  the blocks. Claim 8 says such edges occur in another Dynkin forest, so they
  introduce no same-grade holonomy.
- After blocks have been joined into a new indecomposable residue carrier,
  Proposition 90 applies again at the next lifting step.

This gives a depth-induction scheme for the separated problem. To turn the
scheme into a complete theorem, one must verify that every reduction step is
performed inside the correction bimodule quotient supplied by claim 8 and
that decompositions are transported compatibly when several isomorphic
Dynkin blocks occur.

The first verification is formal for pairwise nonisomorphic blocks: the
residue functor is full with nilpotent kernel at every quotient. The second is
the remaining new case. For an isotypic multiplicity `R^m`, the residue
endomorphism algebra is `M_m(k)`, not `k`, so the translation-carrier proof
does not apply verbatim. Ordinary row and column reduction handles a single
off-diagonal line, consistently with Proposition 81. A primitive survivor
must couple at least two uses of the same isotypic block. This is exactly the
location of the loop-square return computed in claim 10.

## Canonical implications

- Cross-layer corrections over a separated indecomposable Dynkin carrier are
  completely removable.
- The unresolved nonfolded assembly is reduced to bookkeeping of how distinct
  Dynkin blocks join across successive grades, not a new local orbit problem.
- Any genuinely new local stabilizer occurs on repeated isotypic blocks.
- Repeated one-line blocks still clear; the first candidate survivor is the
  two-use loop-square return.
