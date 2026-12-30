# GP reconstruction from 2-regular cycles

Date: 2026-09-14T07:30:43+09:00
Agent: /root
Status: proved/agent for the minimum and syzygy consequences; underlying classification proved/literature

## Scope and the owner's correction

The requested analogue must reconstruct an algebra with the same GP or
syzygy category. Repeating marked copresentation reconstruction, the Sub
case, or recovery of a reflexive minimum does not answer that request.
There is a positive answer for GP-finite Iwanaga-Gorenstein algebras,
obtained from the owner's classification of exact structures. The
additional homological data are 2-regular simples and their Ext² cycles.

All algebras below are finite-dimensional over a field k, and modules
are right modules. Start with a basic algebra Γ of finite global
dimension. Equivalently, the target additive category is E=proj Γ.
If E=GP A for a GP-finite Iwanaga-Gorenstein A, one obtains Γ as the
endomorphism algebra of an additive generator of GP A.

## Exact source check

Haruhisa Enomoto, *Classifications of exact structures and
Cohen-Macaulay-finite algebras*, Advances in Mathematics 335 (2018),
838–877, [arXiv:1705.02163v4](https://arxiv.org/abs/1705.02163v4).
Checked local source:
`references/items/arxiv/1705.02163v4/source/arxiv-source.tex`.

- Lines 272–280, definition `2regdef`: a simple right Γ-module S is
  2-regular when pd S=2, Ext⁰(S,Γ)=Ext¹(S,Γ)=0, and Ext²(S,Γ)
  is a simple left Γ-module.
- Lines 283–294, theorem `theorema`: GP-finite Iwanaga-Gorenstein
  algebras correspond to pairs (Γ,V), with gl.dim Γ finite, V basic
  semisimple with 2-regular summands, and DV≅Ext²_Γ(V,Γ). Equivalently
  one selects unions of stable translation orbits. The algebra is the
  endomorphism ring of the sum of projectives outside those orbits.
- Lines 1102–1118, definition `const`: the translation sends the
  projective cover of S to the label corresponding to Ext²_Γ(S,Γ).
- Lines 1498–1513, corollary `main2`: the bounded form has gl.dim Γ≤n
  and self-injective dimension of the recovered algebra at most n,
  for n≥2. Over k the finite-length quotient condition is automatic.
- Lines 1435–1458, proposition `eno`: finite global dimension of Γ,
  together with projective generators and injective cogenerators of
  the exact category (proj Γ,F), yields the stated cotilting realization
  using their actual endomorphism algebra. Lines 1417–1433 identify
  regular cotilting modules with Iwanaga-Gorenstein algebras.

These statements match the finite-dimensional scope and the module-side
convention used here. The canonical minimum below is an explicit
consequence of this checked classification, not a novelty claim.

## A homological corner recipe

For each 2-regular simple S define the simple right module

    σ(S)=D Ext²_Γ(S,Γ).

This is a partially defined injective map on simple labels; its target
need not itself be 2-regular. Injectivity follows from the Ext² duality
on modules of grade and projective dimension two. Its directed cycles
are exactly the stable translation orbits in the checked theorem.

Let C be the union of all simple labels on these cycles, and put

    e_* = Σ_{S_i not in C} e_i,       B_*=e_*Γe_*.

**Theorem.** B_* is Iwanaga-Gorenstein and GP(B_*)≃proj Γ. It is
the unique basic algebra with the least number of simples among all
finite-dimensional B such that GP(B)≃proj Γ. Every such basic B is
isomorphic to a corner e_TΓe_T, where T is a union of some of the
σ-cycles and e_T retains the complementary vertices. In particular
B_* is a corner of each representative in this description.

**Proof.** Any finite union T of the cycles determines a basic
semisimple module V_T. Each summand is 2-regular, and the permutation
condition on T gives DV_T≅Ext²(V_T,Γ). The checked theorem constructs
B_T=e_TΓe_T with GP(B_T)≃proj Γ. Conversely, for Iwanaga-Gorenstein
realizations, the theorem gives exactly such subsets T, modulo the
automorphisms of Γ that are part of equivalence of the classified pairs.

Take all cycles. This choice is invariant under automorphisms and
retains the smallest vertex set. Every proper subset of cycles retains
strictly more vertices. Thus B_* is the unique basic representative
with the least number of simples, and e_*≤e_T gives the corner assertion.

There are no additional non-Iwanaga-Gorenstein realizations in this
particular class. Indeed, if GP(B)≃proj Γ additively, transfer the
inherited Frobenius exact structure from GP(B) to proj Γ. It has
projective generator and injective cogenerator both given by the image
of B. Proposition `eno`, with n=max(2,gl.dim Γ), makes their actual
endomorphism algebra B a regular cotilting realization. Proposition
`gorencotilt` therefore makes B Iwanaga-Gorenstein. This brings B
under the preceding classification and completes the proof.

The equivalences can also be made compatible with the displayed
corners. If P_T=e_TΓ and P_*=e_*Γ, the two realizations of an
object X∈proj Γ are Hom_Γ(P_T,X) and Hom_Γ(P_*,X). Restricting
the former to e_* yields the latter. Thus B_T→B_* naturally preserves
the GP category. The Frobenius exact structures on the common additive
category change as T grows; no exact equivalence between these
different inherited structures is asserted.

## Relation to the I⁰,I¹ recipe

The first condition still reads

    Hom_Γ(S,Γ)=Ext¹_Γ(S,Γ)=0.

It says that the injective with socle S is absent from the first two
terms of the minimal injective resolution of Γ. GP reconstruction
adds pd S=2, simplicity of Ext²(S,Γ), and cycle compatibility of
the Ext² correspondence. This is more than a longer support cutoff:
it uses the module structure and pairing of the degree-two defects.

Selecting all cycles yields the largest Frobenius exact structure on
proj Γ, hence the smallest projective generator and its minimum
endomorphism algebra. Arbitrary 2-regular simples need not form cycles;
selecting all of them gives the largest exact structure, which need
not be Frobenius. This distinction is essential.

If the starting algebra A itself has finite global dimension, then
GP A=proj A and one may take Γ=A. In that case the recipe operates
directly on its simple modules. In the general GP-finite
Iwanaga-Gorenstein case it operates on the endomorphism algebra of
an additive generator of GP A. Nothing here supplies that finite
generator for GP-infinite categories.

## Higher syzygies in a bounded Gorenstein class

Fix n≥2. Suppose A is GP-finite Iwanaga-Gorenstein with self-injective
dimension at most n. Then

    Ωⁿ(mod A)=GP A,

using the additive syzygy category with projectives included. For an
nth syzygy, dimension shifting gives Ext^{>0}(X,A)=0, hence GP by
the Iwanaga-Gorenstein characterization. Conversely a complete
projective resolution makes every GP module an nth syzygy.

The GP-Auslander algebra Γ has gl.dim Γ≤n by corollary `main2`.
Its canonical B_* above has self-injective dimension at most n by
the same corollary. Consequently

    Ωⁿ(mod B_*)=GP(B_*)≃GP(A)=Ωⁿ(mod A).

Thus the recipe also gives the unique minimum for nth-syzygy
equivalence within this bounded Gorenstein class. No assertion is
made about additional syzygy-equivalent algebras outside that class,
or about ordinary higher syzygies over unrestricted algebras.

## Canonical implications

A genuine GP-preserving homological reconstruction and minimum theorem
is available in finite additive type with finite-global-dimension
endomorphism algebra. This corrects the earlier blanket statement that
no GP minimum theorem had been established in the thread: the unrestricted
problem remains unresolved here, but this substantial case follows from
the owner's existing classification. It also supplies a corresponding
bounded-Gorenstein syzygy result. The governing data are 2-regular
Ext² cycles, not degree-0,1 support alone.
