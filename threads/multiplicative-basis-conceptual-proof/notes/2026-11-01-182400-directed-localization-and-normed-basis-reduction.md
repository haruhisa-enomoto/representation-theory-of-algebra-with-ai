# A directed localization preserving normed-basis existence

Date: 2026-11-01T18:24:00+09:00
Agent: Codex
Status: proved/agent; constructing-agent proof, not independently audited or
owner-checked. No novelty claim.

This note gives a reduction of the entire recognition problem, rather than
recognition of another special class. Every split basic finite-dimensional
algebra A determines a directed algebra D(A), with global dimension at most
two and radical fifth power zero, such that A has a normed multiplicative
basis if and only if D(A) does. Moreover, a universal localization of D(A)
at five specified projective maps is M₆(A). Deleting the source vertices
from D(A) leaves a hereditary algebra.

The localization mechanism has a close classical precedent in
Neeman–Ranicki–Schofield. The additional argument here preserves and reflects
normed-basis existence, including radical compatibility. The reduction does
not recognize which of the resulting directed algebras are normed, and does
not complete the program's intrinsic-characterization goal.

## 1. Conventions and statement

Let A be a nonzero split basic finite-dimensional algebra over any field k.
Choose a complete primitive orthogonal idempotent set e₁,…,eₙ, and put

    S=⊕ᵢkeᵢ,       J=rad A,       d=dimₖ A,
    Aᵢⱼ=eᵢAeⱼ,    dᵢⱼ=dimₖ Aᵢⱼ.

Use right modules and multiply paths from left to right. A normed
multiplicative basis contains the chosen primitive identities, after
conjugation if necessary, has products in the basis or zero, and restricts
to a basis of every radical power. Once the radical itself is coordinate,
multiplicativity implies the last condition for all powers.

**Theorem.** There is an explicitly constructed split basic directed algebra
D=D(A) and a set Σ of five maps between finitely generated projective right
D-modules with the following properties.

1. D has 5n+1 simple modules, dimension 6d+10n+1, radical fifth power zero,
   and global dimension at most two.
2. Deleting its n designated source vertices leaves a hereditary algebra H.
   Thus D is an extension of H by n mutually nonadjacent source vertices.
3. A has a normed multiplicative basis if and only if D has one.
4. The natural injective map D→M₆(A) is the universal localization at Σ.
   The Σ-local finite-dimensional right D-modules form a full exact
   extension-closed subcategory equivalent to mod A. This equivalence
   preserves Hom and Yoneda Ext¹.
5. The isomorphism type of the construction, with the displayed localization
   maps and source idempotents, is independent of the primitive idempotent
   choice. Over an algebraically closed field, applying it to the basic
   representative makes it an invariant construction from mod A.

Items 1–4 will be proved directly. For the last assertion, primitive complete
sets in a split basic algebra are conjugate up to permutation; conjugation
also carries J and every operation in the construction to their counterparts.
For an arbitrary algebra over an algebraically closed field, normed-basis
existence is Morita invariant by the matrix enlargement and full-corner
argument in the existing reconstruction record, §6. We do not claim that D
is Morita equivalent to A before localization.

## 2. The algebra

First form the following subalgebra of upper triangular 5×5 matrices over A:

          S  S  A  A  A
          0  S  S  S  A
    E =   0  0  S  S  A .
          0  0  0  S  S
          0  0  0  0  S

Number its levels 0,1,2,3,4. Its multiplication is ordinary matrix
multiplication, with the displayed inclusions S⊆A. It is closed under
multiplication: an off-diagonal output restricted to S can only be reached
by products of S entries. Write aᵣₛ for the copy of a in an A entry and
sᵣₛ for a copy in an S entry. Let Eᵣ be the sum of primitive idempotents
at level r.

Adjoin one vertex z, with endomorphism ring k. The only new nonidentity
corners are

    eᵢ⁰ D e_z = eᵢJ,
    e_z D eⱼ⁴ = k qⱼ.

Here eᵢ⁰ and eⱼ⁴ denote the indicated primitive vertices in levels 0 and 4.
For b∈eᵢJ define

    b₀z qⱼ = (beⱼ)₀₄.

All other products involving these new off-diagonal corners, except
identity actions, are zero. There are no arrows into level 0, no arrows
out of level 4, and no other corners incident with z. Consequently no
threefold off-diagonal product involves z; associativity of the added
multiplication follows immediately. Equivalently D embeds in M₆(A) by
sending b₀z to the corresponding matrix entry b, qⱼ to eⱼ in entry z4,
and the identity of z to 1_A in entry zz. This also proves associativity
and injectivity at once.

There are five diagonal S entries, five off-diagonal S entries, and five
off-diagonal A entries in E. The new vertex and its incident spaces have
total dimension

    1+dim J+n = d+1.

Therefore dim D=10n+5d+d+1. The ordering

    level 0 < level 1 < level 2 < level 3 < level 4,
    level 0 < z < level 4

shows that D is directed. Its radical is exactly the sum of all
off-diagonal corners, and any product of five radical elements is zero.
The diagonal quotient is k^(5n+1).

The choice of J in the extra incoming corner is deliberate. It records
radical compatibility in the original algebra. Without this marking, the
argument below would recover a multiplicative basis containing primitive
identities but would not establish that it respects rad A.

## 3. Why the global dimension is at most two

Let H be the full corner obtained by deleting all level-0 vertices.
It is hereditary. To see this explicitly, choose vector-space complements

    Aᵢⱼ = (δᵢⱼkeᵢ) ⊕ Vᵢⱼ.

These temporary choices are used only to identify H with a path algebra;
they are not inputs to D. The quiver of H has vertices

    1ᵢ, 2ᵢ, 3ᵢ, 4ᵢ  (1≤i≤n), and z,

and arrows

    1ᵢ→2ᵢ→3ᵢ→4ᵢ,
    dim Vᵢⱼ arrows 2ᵢ→4ⱼ,
    one arrow z→4ⱼ for every j.

Map the additional arrows to a vector-space basis of Vᵢⱼ in entry 24.
The ordinary three-edge chain accounts for the S component of entries
24 and 14; the additional arrows account for their V components.
The path 1ᵢ→2ᵢ→3ᵢ accounts for entry 13. In each corner the resulting
paths give exactly the displayed vector-space basis of H, so there are
no relations. This proves H is the path algebra of this acyclic quiver.

Now consider a simple right D-module. If it is supported outside level 0,
its projectives and their resolutions are the corresponding H-projectives:
there are no maps from these vertices to level 0. Its projective dimension
is at most one. If it is the simple at 0ᵢ, the radical of eᵢ⁰D is supported
on H, and is therefore an H-module of projective dimension at most one.
Its H-projective resolution is also D-projective. The sequence

    0 → rad(eᵢ⁰D) → eᵢ⁰D → S₀ᵢ → 0

gives projective dimension at most two. Taking the maximum over simples
proves gl.dim D≤2.

In particular this is a reduction to source extensions of hereditary
algebras. Heredity of the remaining corner does not remove the difficulty:
the source modules still contain the original multiplication.

## 4. Normed bases pass from A to D

Suppose B is a normed multiplicative basis of A adapted to the eᵢ. In
each A entry of E take its copy of B; in each S entry take the eᵢ.
Adjoin e_z, all qⱼ, and the copies of B∩eᵢJ in the 0ᵢz corners.

These vectors form a basis of D. Products inside E are zero or a copied
basis vector. A new product b₀z qⱼ is either zero or the copy b₀₄,
because a basis vector b has one right endpoint. All other new products
are zero or identity actions. Thus the basis is multiplicative and contains
the primitive identities. All its nonidentity elements lie in rad D and
span it. Products of radical basis elements show that every radical power
is coordinate. The basis is normed.

This implication requires no new normalization or scalar equation.

## 5. Normed bases pass back to A

Suppose D has a normed multiplicative basis. Conjugate its primitive
identities to the displayed ones and restrict the basis to each corner.

The four consecutive S corners are one-dimensional at every i. Multiplying
their basis vectors in pairs therefore forces nonzero basis vectors

    uᵢ = aᵢ(eᵢ)₀₂,       vᵢ = bᵢ(eᵢ)₂₄,
    aᵢ,bᵢ∈k×.

Write Bᵢⱼ for the basis of the Aᵢⱼ copy in entry 02, B'ᵢⱼ for that in
entry 24, and Cᵢⱼ for that in entry 04, identifying these vector spaces
with Aᵢⱼ only to write the following identities.

Right multiplication by vⱼ is a vector-space isomorphism from entry
02 at (i,j) to entry 04 at (i,j). It sends every basis vector to a
basis vector, so its image is the whole basis Cᵢⱼ. Left multiplication
by uᵢ has the analogous property from entry 24. Consequently

    Cᵢⱼ = bⱼ Bᵢⱼ = aᵢ B'ᵢⱼ.

The original multiplication of A occurs as entry 02 times entry 24.
Multiplicativity in D therefore implies

    Cᵢⱼ Cⱼₗ ⊆ {0} ∪ (aⱼbⱼ)Cᵢₗ.

Put

    Dᵢⱼ = (aᵢbᵢ)^(-1) Cᵢⱼ.

Then DᵢⱼDⱼₗ⊆{0}∪Dᵢₗ. Products with unmatched endpoints are zero.
Furthermore uᵢvᵢ=aᵢbᵢ(eᵢ)₀₄ is a basis vector, so eᵢ belongs to
Dᵢᵢ. The union of all Dᵢⱼ is a multiplicative basis of A containing
its primitive identities.

It remains to prove radical compatibility; this does not follow merely
from the preceding multiplication argument. In D the image of composition

    (eᵢ⁰De_z) ⊗ₖ (e_zDeⱼ⁴) → eᵢ⁰Deⱼ⁴

is exactly eᵢJeⱼ in the 04 copy: the formula is b⊗qⱼ↦beⱼ, and every
element of eᵢJeⱼ occurs. Since both input spaces have bases from the
normed basis of D, this image is spanned by a subset of Cᵢⱼ. Thus J
is coordinate for the recovered basis of A. Multiplicativity now makes
every J^r coordinate as well. This proves the reverse implication.

Notice the two different roles of the added pieces. The short identity
factorizations identify the three initially unrelated bases of A entries.
The vertex z makes the original radical a coordinate subspace. Neither
role is supplied just by the existence of a localization.

## 6. Universal localization and the module category

For r=0,1,2,3 put

    uᵣ=(1_A)ᵣ,ᵣ₊₁∈EᵣDEᵣ₊₁,
    q=Σⱼqⱼ∈e_zDE₄.

These define five right-projective maps

    Eᵣ₊₁D → EᵣD,   x↦uᵣx,
    E₄D → e_zD,    x↦qx.

Let Σ be their set. The displayed embedding D→M₆(A) inverts each map:
the six aggregate idempotents E₀,…,E₄,e_z become matrix diagonal
idempotents, and uᵣ and q become the corresponding matrix units.

Here is a direct proof of universality. In the universal localization K,
write uᵣ⁻¹ and q⁻¹ for the partial inverses between their respective
idempotents. Put

    p₀=E₀,
    pᵣ=u₀⋯uᵣ₋₁ for 1≤r≤4,
    p_z=p₄q⁻¹.

These identify all six aggregate idempotents with E₀ and give matrix
units pᵣ⁻¹pₛ. Define

    ρ:A→E₀KE₀,      ρ(a)=a₀₂p₂⁻¹.

The defining multiplication of D gives

    a₀₂u₂u₃=a₀₄=p₂a₂₄,
    a₀₂b₂₄=(ab)₀₄.

Hence ρ(a)=a₀₄p₄⁻¹=p₂a₂₄p₄⁻¹ and

    ρ(a)ρ(b)=a₀₂b₂₄p₄⁻¹=ρ(ab).

Also ρ(1)=E₀. Every A or S entry of E, transported to E₀KE₀ by
the pᵣ, belongs to ρ(A). For the additional entry b₀z use

    b₀z q=b₀₄.

Its transported element is again ρ(b); transported q and all the
inverted maps give identities. These observations show that K is generated
by ρ(A) and the matrix units and that E₀KE₀=ρ(A). The original
Σ-inverting embedding into M₆(A) takes ρ(a) to a in the 00 corner,
so ρ is injective. We obtain K≅M₆(A), compatibly with D.

The module description can also be checked without invoking reconstruction.
For a right A-module M, put

    F(M)ᵣ,ᵢ=Meᵢ at all five levels,
    F(M)_z=M.

An a in an A entry acts by m↦ma, each consecutive identity acts as the
identity on its vertex component, qⱼ acts by m↦meⱼ, and b in a 0ᵢz
corner acts by m↦mb. The relations defining D are satisfied.

For a D-module N, applying Hom_D(-,N) to the five projective maps asks
that the four aggregate consecutive maps and

    N_z → ⊕ⱼN₄,ⱼ,      m↦(mqⱼ)ⱼ

be isomorphisms. If they are, identify the five levels and N_z using
these maps. The relations involving the 02,24,04 entries then force
their actions to be a single unital A-action, by the same identities
used to prove multiplicativity of ρ. The 0z actions are forced by
b₀zq=b₀₄. Thus N≅F(M) for a unique A-module up to isomorphism.
Morphisms between such diagrams are exactly A-linear maps.

The functor F is exact and fully faithful. Its image is closed under
extensions: in a short exact sequence of D-modules, the five evaluation
maps give commutative diagrams of exact vector-space sequences, and the
middle map is invertible whenever both end maps are invertible. Kernels
and cokernels of maps between local modules are local for the same reason.
Yoneda extensions between local objects consequently have exactly their
usual equivalences inside mod A; Hom and Ext¹ are preserved.

No higher-Ext or derived equivalence is claimed. For example, if
A=k[t]/(t²), its simple has nonzero Ext^m with itself for all m≥0,
whereas D has no Ext above degree two. The exact localization description
must not be confused with a homological ring epimorphism.

## 7. Precise literature comparison

The local catalog already contains Amnon Neeman, Andrew Ranicki and Aidan
Schofield, *Representations of algebras as universal localizations*,
arXiv:math/0205034v2, revised 2 July 2002; published in Mathematical
Proceedings of the Cambridge Philosophical Society 136 (2004), 105–117,
DOI 10.1017/S030500410300700X.

Public version: https://arxiv.org/abs/math/0205034v2 .
Local TeX:
references/items/arxiv/math-0205034v2/source/arxiv-source.tex.

The exact portions inspected are:

- lines 430–449: realization of a finitely presented algebra up to a
  matrix enlargement by localization of a finite-dimensional algebra;
- lines 584–608, Proposition 1.2: global dimension at most two;
- lines 861–878, Definition 2.6: the triangular algebra with scalar
  diagonal and copies of the input algebra in off-diagonal entries;
- lines 1023–1061, Theorem 2.12: its localization is a matrix algebra,
  with the multiplication proof using three copies of the input;
- lines 1064–1085, Remark 2.13: the dual-number example and the
  failure of stable flatness.

These are direct precedents for the triangular realization, the
global-dimension-two strategy, and the warning about higher Ext.
They are not evidence for a general principle that universal localization
preserves normed bases. In the inspected source those results do not
assert the normed-basis equivalence proved in §§4–5. Our extra identity
factorizations and radical-marking vertex supply that argument for this
specific construction. The present proof is self-contained; no novelty
assessment or complete priority audit has been performed.

Focused public searches for multiplicative bases together with universal
localization did not locate an exact prior formulation of this preservation
and reflection statement. That negative search is not evidence of novelty.

## 8. Consequence for the recognition program

This reduction applies to all split basic finite-dimensional algebras,
without restrictions on representation type, radical length, local corner
rings, or characteristic. Thus a substantive intrinsic criterion for the
displayed source extensions of hereditary algebras would decide the full
original problem. It would be enough to recognize directed algebras of
global dimension at most two and radical fifth power zero.

This does not prove that the earlier incidence-extension criteria already
cover the reduction. The hereditary corner generally has parallel arrows
and multiple paths, and its normed bases can change the arrow coordinates.
The source modules encode unrestricted multiplication by the input algebra.
Replacing that remaining issue by an existential compatible-basis test
would merely return to the excluded reformulation.

The next structural question is therefore recognition for these regular
multiplication source modules, allowing the automorphisms of their
hereditary corner. The algebra and its radical are now represented by
ordinary composition and a specified image inside a bounded homological
setting, but their normedness is still unresolved.

## Canonical implications

- Add a full-scope reduction claim, retaining all previous recognition
  theorems in their exact classes.
- Record the source-extension/global-dimension-two reduction as a new
  entrance to the original problem, not as its completion.
- Credit Neeman–Ranicki–Schofield for the localization realization
  mechanism; do not claim that mechanism is new.
