# Reduction to one brick over a hereditary algebra

Date: 2026-11-01T18:48:48+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited or
owner-checked. Classical extension-category input is identified in §8.
No new computation or novelty claim.

The full recognition problem reduces to one-point extensions of hereditary
algebras by bricks. This strengthens the preceding construction, which used
several source vertices. The new construction retains global dimension at
most two, radical fifth power zero, the five-map localization, and the
cubic Ext description. It is smaller when the input has more than one simple.

The source brick's entire category of iterated self-extensions, its derived
endomorphism algebra, and its dimension vector do not detect the answer.
They depend only on the input's corner dimensions. Recognition must retain
how that category is embedded in the hereditary module category. Neither
this reduction nor this obstruction is a complete characterization.

## 1. Construction of the hereditary algebra and its brick

Let A be a nonzero split basic finite-dimensional algebra over any field k.
Choose primitive orthogonal identities e₁,…,eₙ and write

    S=⊕ᵢkeᵢ,     J=rad A,     A=S⊕J,
    d=dim A,     r=d−n,
    Jᵢⱼ=eᵢJeⱼ,  rᵢⱼ=dim Jᵢⱼ,
    cⱼ=dim Aeⱼ=1+Σᵢrᵢⱼ.

Define a hereditary algebra H as the path algebra, with arrow spaces, of

    w→2ᵢ→3ᵢ→4ᵢ,
    Jᵢⱼ additional arrows 2ᵢ→4ⱼ,
    one arrow qⱼ:z→4ⱼ.

Thus w,z and the 3n indexed vertices are distinct. An arrow space Jᵢⱼ
means the corresponding S-bimodule in a tensor-algebra presentation;
choosing a vector-space basis gives an ordinary quiver. No basis is part
of the construction's data.

Define a right H-module N=N(A) by

    N_w=k,       N_z=J,
    N₂ᵢ=N₃ᵢ=N₄ᵢ=Aeᵢ.

The arrows w→2ᵢ send 1 to eᵢ. The arrows 2ᵢ→3ᵢ→4ᵢ act by identities.
The arrow indexed by b∈Jᵢⱼ acts by right multiplication a↦ab.
Finally qⱼ acts on J by b↦beⱼ. Since H is a path algebra, these
maps define a module without any further compatibility conditions.

Set

    C(A) = [ k  N ]
           [ 0  H ],

using the one-point-extension convention in which the new vertex 0 is
a source and e₀C(1−e₀)=N. The construction is invariant up to isomorphism
under conjugation or permutation of the primitive identities. Through
the basic representative, it is a construction from the k-linear module
category over an algebraically closed field.

The dimensions are

    dim H=2d+8n+2,
    dim N=4d−n+1,
    dim C=6d+7n+4.

For H, the numbers of paths of lengths zero, one, two, three are
3n+2, d+3n, d+n, n respectively. There are no longer paths.
The formula for N follows by adding 1+3d+r. The algebra C has
3n+3 simple modules and is directed. Its longest possible nonzero
radical path has length four:

    0→w→2ᵢ→3ᵢ→4ᵢ.

This path is nonzero, so C has Loewy length five. Removing its sole
source leaves H. Since H is hereditary, every old simple has projective
dimension at most one, and the source simple has projective dimension
at most two. Hence gl.dim C≤2.

## 2. The module N is a brick

Evaluation at 1 gives isomorphisms

    H(w,4ⱼ) → N₄ⱼ=Aeⱼ.

Indeed the three-edge identity path gives eⱼ, while the paths through
an additional arrow b∈Jᵢⱼ give b. Together these are all of Aeⱼ.

Let f be an endomorphism of N. At w it is multiplication by some λ∈k.
The displayed evaluation isomorphisms force f₄ⱼ=λ id. The identity
maps 2ᵢ→3ᵢ→4ᵢ force f₂ᵢ=f₃ᵢ=λ id. The maps qⱼ jointly identify
J with its direct sum of endpoint components, so f_z=λ id as well.
Thus

    End_H(N)=k.                                             (2.1)

In particular N is indecomposable. This conclusion uses no restriction
on A's representation type or radical length.

There is a stronger coordinate observation. Fix the S-bimodule J, hence
fix H and all vector spaces of N. For two radical multiplications μ,ν,
a morphism N_μ→N_ν must again be λ times the identity on every component.
Commutation with the additional arrows gives λμ=λν. Therefore

    Hom_H(N_μ,N_ν)=0 if μ≠ν, and equals k if μ=ν.             (2.2)

This uses the fixed arrow-space identification; it does not say that
isomorphic input algebras give inequivalent pairs (H,N). A change of
coordinates of J also changes H by an automorphism.

## 3. Preservation and reflection of normed bases

**Theorem.** A has a normed multiplicative basis if and only if C(A) does.

For the forward implication choose a normed basis of A adapted to its
primitive identities. Use its radical vectors as bases of the arrow
spaces Jᵢⱼ of H, and take the resulting path basis of H. Use the
original basis vectors in Aeᵢ at all three copies in N, the radical
basis in N_z, and 1 in N_w. Every arrow of H sends a chosen module
basis vector to zero or another chosen vector: this follows from
multiplicativity for the additional arrows and from the explicit
identity, endpoint, and unit maps for the others. All paths have the
same property. These bases and the source identity give a multiplicative
basis of C. The whole off-diagonal part is rad C, so this basis is
adapted to the radical and hence to all its powers.

For the converse, fix a normed basis of C and conjugate its primitive
identities to the displayed ones. Write

    Xᵢ = its basis in C(0,2ᵢ)=Aeᵢ,
    Zᵢ = its basis in C(0,4ᵢ)=Aeᵢ,
    Yᵢⱼ = its basis in H(2ᵢ,4ⱼ)=Aᵢⱼ.

Here H(2ᵢ,4ⱼ) is identified with Aᵢⱼ using its identity path and
additional arrow space Jᵢⱼ.

The one-dimensional corners 0→w→2ᵢ force a basis vector αᵢeᵢ∈Xᵢ,
where αᵢ≠0. The one-dimensional path 2ᵢ→3ᵢ→4ᵢ forces a basis
vector βᵢeᵢ∈Yᵢᵢ, where βᵢ≠0. Its action on Aeᵢ is an isomorphism,
so multiplicativity and equal dimensions give

    Zᵢ=βᵢXᵢ.                                               (3.1)

Multiplying αᵢeᵢ by Yᵢⱼ puts αᵢYᵢⱼ inside Zⱼ. For fixed j these
subsets are disjoint and independent because they lie in the direct
summands Aᵢⱼ of Aeⱼ. Their total cardinality is dim Aeⱼ. Hence

    Zⱼ = disjoint union over i of αᵢYᵢⱼ.                    (3.2)

Let a∈Yₕᵢ and b∈Yᵢⱼ. By (3.1)–(3.2), (αₕ/βᵢ)a belongs to Xᵢ.
Its product with b is zero or belongs to Zⱼ. Since ab has left
endpoint h, equation (3.2) forces

    YₕᵢYᵢⱼ ⊆ {0} ∪ βᵢYₕⱼ.

The sets Bₕᵢ=βₕ⁻¹Yₕᵢ therefore give a multiplicative basis of A.
They contain all eᵢ.

Finally, the image of composition

    C(0,z)⊗H(z,4ⱼ) → C(0,4ⱼ)

is Jeⱼ. It is spanned by a subset of Zⱼ because both input spaces
have bases from the chosen multiplicative basis. Decomposing (3.2)
by left endpoints shows that each Jᵢⱼ is coordinate in Yᵢⱼ and hence
in Bᵢⱼ. Thus the recovered basis is adapted to J and all its powers.
This proves normedness, not just unfiltered multiplicativity.

The theorem uses one source and one brick for every input algebra.
For n=1 this construction is exactly the preceding D(A). For n>1
its dimension is smaller by 3(n−1) and it has 2(n−1) fewer vertices.
The earlier construction and proofs remain valid.

## 4. The five-map localization still recovers A

There are six aggregate idempotents: 0,w,2,3,4,z. Embed C into M₆(A):
put its three middle diagonal copies of S in levels 2,3,4, its three
scalar diagonal copies of k1 in 0,w,z, and its off-diagonal A, S or J
spaces in the corresponding matrix entries. The path evaluations and
module actions are precisely multiplication in A, so this is an
injective algebra map.

Invert the five projective maps corresponding to

    0→w,       w→⊕ᵢ2ᵢ,       ⊕ᵢ2ᵢ→⊕ᵢ3ᵢ,
    ⊕ᵢ3ᵢ→⊕ᵢ4ᵢ,       z→⊕ᵢ4ᵢ,                            (4.1)

where each aggregate arrow is the sum of its identity or endpoint arrows.
Each goes to a matrix unit with coefficient 1_A.

For completeness, let p₂ be the composite 0→w→2 and let p₄ be its
continuation through 3 to 4 in the localized algebra. The corners
C(0,2), C(2,4), C(0,4) are copies of the whole vector space A, with
composition equal to its multiplication. Set

    ρ(a)=a₀₂p₂⁻¹.

The identities a₀₂1₂₄=a₀₄=p₂a₂₄ and
a₀₂b₂₄=(ab)₀₄ prove ρ(a)ρ(b)=ρ(ab) exactly as in the earlier
localization proof. The five inverted maps identify all six aggregate
idempotents and give matrix units. Transporting every original corner
to the 00 corner gives an element of ρ(A); for the radical corner use
b₀zq=b₀₄. Consequently the localization is generated by ρ(A) and
the matrix units. Its map to M₆(A) is injective on ρ(A), proving

    C(A)_Σ ≅ M₆(A).

Thus mod A is again the full exact extension-closed subcategory where
these five projective evaluation maps are invertible. No preservation of
higher Ext by this embedding is asserted.

## 5. The fixed graded and cubic Ext conclusions persist

The complete relation calculation also survives merging the sources.
Let J^j=Jeⱼ and define

    T_j=⊕ₗ (Jeₗ)⊗Jₗⱼ,       U=J,
    μ_j:T_j→J^j,             π_j:U→J^j.

The quiver of C adds to that of H a source arrow 0→w, the arrow
spaces x(J^j):0→2ⱼ, and p(J):0→z. All its relations go from 0
to a sink 4ⱼ. Length-two paths identify with T_j⊕U; length-three
paths identify with J^j⊕J^j; the unique length-four identity path
has value eⱼ outside J^j. The relation space is therefore

    R_j={(a,b,c,d): μ_j(a)+π_j(b)+c+d=0},
    R_j≅T_j⊕U⊕J^j via
         (a,b,c)↦(a,b,c,−μ_j(a)−π_j(b)−c).                 (5.1)

There are no relations in other corners, and no relation can be
multiplied by a nonidentity path. The proof from the preceding cubic
Ext note now applies with these spaces:

- the radical associated graded algebra kills all length-two paths
  0→4ⱼ and identifies the two corresponding cubic copies of J^j;
  its path classes form a normed multiplicative basis;
- the quadratic projection R_j→T_j⊕U is the standard surjection,
  so the ordinary Yoneda algebra depends only on (rᵢⱼ);
- the dual cubic map is
  (a,b,c)↦(c,−μ_j(a)−π_j(b)−c), so it retains all multiplication;
- the differential graded resolution with degree-zero arrows and
  degree-minus-one relation generators is injective in degree minus one.
  Its dual minimal Ext model has only m₂ and m₃.

These are the same proofs, with the left source index summed. They
require no new lifting or associativity assertion. In particular the
35-dimensional local pair from the preceding note remains unchanged.

## 6. Self-extensions and the exact scope of rigidity

The Euler form of the hereditary quiver gives

    ℓ := dim Ext¹_H(N,N)
       = d+n(d−n)−Σᵢcᵢ²+Σᵢⱼrᵢⱼcᵢcⱼ.                  (6.1)

Indeed the sum of vertex-square dimensions is
1+3Σcᵢ²+(d−n)². The sums for the arrows are, respectively,

    d,       Σcᵢ²,       Σcᵢ²,
    Σᵢⱼrᵢⱼcᵢcⱼ,        (d−n)d.

Subtracting and using dim End(N)=1 gives (6.1).
Since cᵢ≥1 and Σᵢrᵢⱼ=cⱼ−1,

    Σᵢⱼrᵢⱼcᵢcⱼ ≥ Σⱼ(cⱼ−1)cⱼ = Σⱼcⱼ²−d.

It follows that ℓ≥n(d−n). Consequently N is rigid exactly when
J=0. In that case N is the projective at w. If J≠0, N has positive
self-extensions and is not projective; the source simple of C then has
projective dimension exactly two.

Thus requiring the attaching brick to be exceptional would restrict
this full-scope construction to semisimple input algebras. Normed input
algebras with nonzero radical also produce nonrigid bricks.

For a local input, c₁=d, so

    ℓ=(d−1)(d²−d+1).

In the four-dimensional local family used before, N has dimension vector

    (1,4,4,4,3) at (w,2,3,4,z),

total dimension 16, and ℓ=39. The ambient H is the same
18-dimensional hereditary algebra for every parameter.

## 7. The entire extension category is independent of multiplication

We use a general classical mechanism, spelling out its effect here.
If N is a brick with End(N)=k over a hereditary algebra, its derived
endomorphism algebra has cohomology

    k in degree zero,       W=Ext¹(N,N) in degree one,
    zero in all other degrees.

Choose a strictly unital minimal A∞ model. This is possible by choosing
the transfer contraction to fix the identity cycle and to have homotopy
zero on it. Strict unitality kills every higher operation containing a
degree-zero input. On positive-degree inputs an operation m_s has
output degree s+(2−s)=2, where cohomology is zero. Thus all higher
operations vanish, and the derived endomorphism algebra is formal, with
minimal model k⊕W[degree one], W²=0.

Let Filt_H(N) consist of modules admitting a finite filtration with
factors N. Keller's twisted-object description identifies this category
with finite direct sums of N equipped with a strictly triangular
degree-one twisting map. Writing a basis η₁,…,η_ℓ of W, such a map is

    δ=Σₐ ηₐ⊗Tₐ

on a vector space V. The Maurer–Cartan equation is automatic because
all products of positive-degree elements vanish. Strict triangularity
means exactly that some common length kills every word in the Tₐ.
Morphisms in degree zero are the linear maps V→V' intertwining all
Tₐ; there are no degree-minus-one homotopies to quotient by.

Hence there is an exact k-linear equivalence

    Filt_H(N) ≅ finite-dimensional jointly nilpotent
                 representations of the quiver with one vertex
                 and ℓ loops.                              (7.1)

The equivalence takes N to the unique simple. This is a wide subcategory:
kernels and cokernels correspond to invariant kernels and quotient spaces
of loop representations, and the extension construction is exact.
Alternatively this is Ringel's classical wide-subcategory theorem for
semibricks. The triangular equivalence also identifies the thick
subcategory generated by N with the perfect category of the formal
endomorphism algebra, preserving the designated generator.

The category in (7.1) is hereditary. For example its ambient free-algebra
module category has the usual length-one quiver resolution; an ambient
lift which kills a Yoneda two-extension is an extension of nilpotent
objects and is again nilpotent. Thus the same two-extension vanishes
inside the nilpotent category. In particular the equivalence retains
all internal Hom and Ext groups. Its inclusion in mod H retains Hom
and Ext¹ as well, and both categories have zero higher Ext.

For our N(A), the number ℓ and the ambient dimension vector depend only
on (rᵢⱼ). Therefore all these full extension categories, with their
distinguished simple and all ambient vertex-dimension functions, are
equivalent at fixed corner dimensions. An object of length m in the
extension category has ambient dimension vector m dim N, which verifies
the statement about dimension functions. The derived endomorphism
algebras and the generated thick categories agree too.

Take the already established normed and non-normed four-dimensional local
inputs. Their source bricks over the same H both have the dimension
vector above, End=k, and formal derived endomorphism algebra
k⊕k³⁹[degree one]. Both extension categories are the nilpotent
39-loop representation category. Nevertheless their one-point extensions
are the normed/non-normed 35-dimensional pair.

This excludes recognition of the one-point extension from the abstract
extension category of its source brick, even together with its full
derived endomorphism structure, the ambient hereditary algebra, and
all dimension vectors. It does not identify the two embeddings of that
extension category into mod H. Those embeddings retain the missing
information; neither full mod C nor full mod A is identified.

## 8. Literature comparison and remaining task

The construction refines the full-scope reduction in the preceding two
notes. Its localization mechanism has the Neeman–Ranicki–Schofield
precedent documented there. No priority claim for the particular brick
construction is made.

For the extension-category mechanism, the precise source inspected is
Bernhard Keller, *Introduction to A-infinity algebras and modules*,
arXiv:math/9910179v2:
https://arxiv.org/abs/math/9910179v2 .

Local source:
references/items/arxiv/math-9910179v2/source/ainf.tex.

Lines 1725–1800 identify the triangulated and filtration categories
generated by modules through their derived endomorphism algebra.
Lines 2094–2143 give the equivalence with filtered twisted objects.
Our degree argument verifies the strictly unital formal model needed
for this application, and the description of δ proves the loop-quiver
form (7.1). These are uses of the classical theorem, not a new
extension-category reconstruction theorem.

The semibrick/wide-subcategory result is credited to Ringel in Sota
Asai, *Semibricks*, arXiv:1610.05860v5, introduction, local source
references/items/arxiv/1610.05860v5/source/arxiv-source.tex, lines 177–190.
It is not necessary to import a separate classification
of hereditary length categories for (7.1).

The full goal is still unresolved. Its source-extension entrance can
now be confined to one brick over a hereditary algebra, but the brick's
internal extension theory is constant on the relevant parameter
families. A substantive positive criterion must control its position
relative to the ambient projectives and their composition maps, or
supply another independent categorical mechanism. Requiring a pointed
basis of that representation would merely restate the original problem.

## Canonical implications

- Strengthen Claim 110 to the smaller one-point construction C(A),
  retaining the earlier constructions as proof records.
- Record the internal extension-category obstruction as an independent
  mechanism: even all iterated extensions of the attaching brick,
  its formal derived endomorphism algebra, and dimension data are
  insufficient without the embedding in the hereditary category.
- Keep the full characterization goal active and unresolved.
