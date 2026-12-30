# Removing the socle at one positive simple by a tensor extension

Date: 2026-12-15T22:46:46+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work in the setting of the
[change of heart](2026-12-15-224401-vanishing-of-projectively-trivial-maps-out-of-an-object-and-a-change-of-heart.md)
with B basic, B∈f and DB∈t. Fix a positive simple P of B such
that V=fτP is nonzero. After the tilt in that note any positive
simple works. Write π:τP→V. We use the full quotient V, which
need not be a relative simple.

## Result

There is a unital finite-dimensional algebra extension B⊂C with

    C/B ≅ P⊗ₖD V

as B-bimodules. The modules P and V lift, as do all sufficiently
long labels. The rank is unchanged and the map on projective
K₀ is an isomorphism. This construction uses neither an embedding
into F nor any faithfulness hypothesis on the labels.

For every sufficiently late lower tilting generator M=M_g,

    C⊗_B M = M / soc_P M,      soc_P M ≅ P^{−g[V]},                 (1)

as B-modules via the unit, and the projective resolution stays
a resolution. Here soc_P denotes the sum of the submodules
isomorphic to P. In particular D(C_C)∈t on restriction. If P has
no loop then the translate of P over C restricts into t.
If B itself is a stage in the
[simple target construction](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md),
C embeds there over B and is a stage. Without this last assumption
we do not use C∈f.

## The bimodule extension

Write Z=P⊗ₖD V. Since Hom_B(P,B)=0 we have

    Ext¹_{Bᵉ}(Z,B) ≅ Hom_{Bᵒᵖ}(D V,Ext¹_B(P,B)).

Indeed tensor projective resolutions of P and D V over k and take
cohomology first in the P variable. The zeroth row after this
operation vanishes. The isomorphism takes an extension to the
family of its pullbacks indexed by D V.

By the minimal projective presentation the dual of the first Ext
on the right is a quotient of τP by an image from an injective.
As DB belongs to t the map π factors through this quotient. Use
Dπ, viewed as an injection into Ext¹_B(P,B), to form the extension

    0 → B → C → Z → 0.                                             (2)

Let us give both connecting maps explicitly. The other
identification, using Hom_{Bᵒᵖ}(D V,B)=0, assigns to (2) a map
P→Ext¹_{Bᵒᵖ}(D V,B)⊆τ⁻V, up to the common choice of sign.
In the stable category it is the transpose of Dπ. To check this
take minimal projective resolutions L of P and Q of D V, and
write a star for the projective dual. A cocycle in total degree
one consists of

    r:Q₀→L₁*,            s:Q₁→L₀*,

with r d_Q = d_L* s after fixing the sign and with both maps
zero on the corresponding next boundaries. The first map
induces Dπ into Tr P and s* induces the indicated map
η:P→Tr(D V)=τ⁻V. This is the defining transpose construction.

For a left module X the boundary

    Tor₁^B(Z,X) = P⊗ₖ Tor₁^B(D V,X) → X

sends p⊗[a] to aη(p), with a:τ⁻V→X taken modulo projectives.
Indeed the cycles of Q₁⊗_B X identify with maps from Tr(D V)
to X. The boundaries are the maps through projectives since
Q₂ surjects onto the kernel of Q₁→Q₀, which is the projective
dual of Tr(D V). Evaluation of the cocycle s gives the formula.
The opposite boundary uses Dπ in the same way. These calculations
also identify the two descriptions with the translation
equivalence on stable and costable maps.

## The product

The two natural maps

    C⊗_B P ← P,             D V → D V⊗_B C

are isomorphisms. They are onto by Hom(P,V)=0. For the first,
every composite P→τ⁻V→P is zero. Otherwise P would be a direct
summand of τ⁻V and τP a summand of V, whereas tτP≠0 by the
preceding note. For the second we must check that πa=0 for
every a:V→τP. Indeed aπ is zero modulo injectives. The costable
endomorphism ring of τP is k by translation, and aπ is not
invertible since π has nonzero kernel. Equivalently, the ideal
of maps through injectives is proper in the local endomorphism
ring, so an invertible class must lift to a unit. Now π kills
all images from injectives. Hence πaπ=0 and πa=0.

As in the [two-copy construction](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#the-bimodule-extension-is-an-algebra),
Z⊗_B Z=0, so C⊗_B C is spanned by 1⊗C and C⊗1, where
1 denotes the image of the unit. Projection to C⊗_B Z identifies
1⊗C modulo B with Z by the first unit isomorphism. The projection
on the other side has the dual property. We need injectivity on B
without assuming any algebra containing C. The kernel of
C→C⊗_B C, c↦1⊗c, is contained in B by the first projection. It
is an image of Tor₁^B(Z,C), a sum of copies of P, and is zero
since B∈f. The two maps agree on B. Thus the two copies embed
and intersect in precisely B.

Identifying each copy with C gives a unital B-bilinear product.
Its associator vanishes on any input from B, so factors through
the zero triple tensor of Z. This proves associativity.
The two unit isomorphisms yield the stated actions on P and V.

When B is a stage in F, the
[tensor map calculation](2026-12-12-215101-elementary-extensions-and-the-loss-of-labels-in-the-simple-target.md#obtaining-a-tensor-at-any-stage)
realizes the class (2) by pullback from F/B. The map
Z→F/B is injective. Indeed its kernel as a left module is
a sum of copies of P, and a nonzero kernel would contain a slice
P⊗λ since End(P)=k. That slice has nonzero connecting class by
the injectivity of Dπ. The resulting injection C→F is multiplicative
by the two-copy description.

## The cut and the rank

Every sufficiently long label W satisfies Hom(P,W)=0=Hom(W,V).
The map Hom_B(C,W)→Hom_B(B,W) is an isomorphism. Injectivity
is immediate. For surjectivity push (2) out by a map B→W
and check each copy of P indexed by λ∈D V. Its class pairs with
a:W→τP by λ(πa(w)) where w is the value of B→W on 1, by the
presentation pairing used for (2). This is zero. The isomorphism
gives the C-action by coinduction. These arguments for maps and
units also show that the B-torsion radical of any C-module is a
C-submodule, by (C/B)⊗_B t=0, and the same holds dually for
f-quotients. In particular the cut restricts.

Extension of a sufficiently late full lower silting complex L
is silting and gives a surjection of endomorphism algebras by
the [rank argument](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md#the-rank-argument).
Indeed Z⊗_B L is a sum of copies of P shifted by one and P
belongs to the chamber torsion class eventually. Thus the rank
cannot increase. Restriction on composition lattices is onto
by the long labels and their integral generation. Both ranks
therefore agree, and restriction and extension on the two
lattices are isomorphisms by duality.

## The effect on tilting modules

Write N=τM for the lower choice M in (1). Via translation,
composition with η identifies

    Tor₁^B(D V,M) → Hom_B(P,M)

with precomposition by π from Hom_B(V,N) to Hom_B(τP,N).
The stable maps on the P side are ordinary since Hom(P,B)=0.
On the N side we have Hom(DB,N)=0. Thus no injective factors
are lost there either. All maps τP→N kill tτP for a sufficiently
late choice, so this is an isomorphism. By the boundary formula
the connecting map for (2) is exactly evaluation of all maps
from P into M, up to sign. It is monic by simplicity of P.
Its multiplicity is −g[V] by (4) of the preceding note.
Right exactness and (C/B)⊗_B M=0 give (1), and
Tor₁^B(C,M)=0 proves the assertion on the resolution.

The same computation of the boundary for a full chamber
generator gives D(C_C)∈Fac M. Indeed dualizing the tensor of
the resolution with C gives Ext¹_B(M,D(C_C))=0, and M is classical
tilting. This implies the asserted sign.

Finally suppose Ext¹_B(P,P)=0. Apply the two-term presentation
of P to (2) by Hom. Its degree-zero Hom into P is k and its
degree-one Hom into P vanishes since the projective presentation
is minimal and there is no loop. The resulting connecting map
is Dπ into Tr P. Thus the degree-one Hom into C has dual tτP.
By adjunction this is the restriction of degree −1 cohomology
of the Nakayama image of the induced presentation over C. Since
C⊗_B P=P, the translate τ_C P is a direct summand of this
cohomology. This proves the last assertion.

## Canonical implications

The full quotient fτP can be used in a single enlargement at a
positive simple, with the exact socle formula even before one
knows any label faithfulness. If B is a stage, a loopless P
satisfies its stopping test after this step. This gives no
termination argument when the base is subsequently changed
by tilting.
