# Relative syzygies over one fixed algebra realize ordinary syzygies over every algebra

Date: 2027-01-01T09:05:51+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be any one of the three fixed algebras in
[the prescribed-generator theorem](2027-01-01-090351-finite-relative-projective-dimension-of-one-fixed-module-is-undecidable.md).
In particular one may use the hereditary three-arrow Kronecker
algebra or the commutative symmetric algebra of dimension five.
The generator-cogenerator in that theorem can be chosen once
and for all for a different, simultaneous collection of results.

**Realization.** For every finite-dimensional k-algebra B
there is a finite generator-cogenerator G over A and an
exact functor F from mod B into mod A preserving indecomposability
and reflecting isomorphisms, for which

    Ωⁿ_{add G} FZ ≅ F(Ωⁿ_B Z),
    pd_{add G} FZ = pd_B Z,
    Extⁱ_{add G}(FZ,FY) ≅ Extⁱ_B(Z,Y)                     (i>0).     (1)

Here resolutions use minimal right add G approximations
and the relative exact structure requires Hom_A(G,−) to
preserve exactness. This functor is fully faithful for
the Kronecker algebra. It is fully faithful modulo maps
through the simple in the two local cases. In all cases it
induces a fully faithful functor modulo maps through
projectives on the B side and through add G on the A side.
For E=End_A(G) we obtain a triangle equivalence

    D_sg(B) ≃ D_sg(E),              Z ↦ Hom_A(G,FZ).               (2)

These are ordinary singularity categories. In particular
**every** singularity category of a finite-dimensional algebra
occurs for a generator endomorphism algebra over a fixed
five-dimensional commutative symmetric algebra.

**Undecidability with G fixed.** Over every field, for
each of these three algebras A one can fix **one** such G so
that deciding

    pd_{add G} X < ∞         with X as the only input

is Σ⁰₁-complete on prime-field matrices. The hard sequence
can be taken absolutely indecomposable with Ext¹_{add G}(X,X)=0,
and in the hereditary case the sequence consists of mutually
Hom-orthogonal bricks. With this fixed choice of G, the
maximum of the finite relative projective dimensions on
modules of dimension ≤d is finite for d large, yet eventually
exceeds every computable function of d. This is a single
exact structure of infinite relative finitistic dimension
for [AUS-032](../../auslander-questions/status/AUS-032.md).

## The functor and minimal resolutions

Use the preceding theorem's construction with the given B
in place of its program-dependent algebra. No splitness is
needed. Keep its notation V, Cᵢ, M, P, I and T, so that
B acts on the left of M by the common diagonal action on
its two V spaces. We take right modules and write

    FZ=Z ⊗_B M,             H=Hom_A(G,−),             b=label of M.

The Kronecker diagram of FZ has both spaces Z⊗_B V and the
three induced arrows. In the two local cases use that same
diagram in the radical construction. This functor is exact
and multiplies dimensions by a fixed positive integer because
the two V spaces are free on the left.

The matrix-pair calculation works also with different source
and target. A map of the two diagrams for Z,Y must commute
with the forward shifts, hence is lower triangular with
constant block diagonals. Again the strict lower diagonals
are zero by the square-zero tests. On the diagonal the two
matrix units force identical maps Z→Y on both copies, and
the other tests require them to commute with multiplication
on the right by every basis element of B. This gives precisely
Hom_B(Z,Y). In the local cases the additional maps from
top to radical factor through S, the simple, and form a
square-zero ideal on these modules. This proves the stated
claims on Hom, indecomposability and isomorphisms, also
after any scalar extension.

There is a natural identification

    H FZ ≅ Z ⊗_B bE,            bE=Hom_A(G,M).                    (3)

Moreover bE is finite free on the left over B. To verify
both assertions take each summand in the construction of
G separately. In the diagram category the Hom spaces into M
from M and P are B and V respectively, and from I the
space is zero. The remaining two simples in the hereditary
case contribute V at the sink and zero at the source. All
these formulas are unchanged on tensoring on the left by
Z, in the sense of computing Hom into FZ. In the two local
cases the top-to-radical maps add copies of V, one for each
basis vector of the source module's top. Maps from S give V,
and the additional regular summand in the symmetric case gives
M itself. This verifies the assertion via the canonical map
of (3), so it respects the E-action.

The right E-module bE is projective. Its left B-action sends
rad B into rad(bEb)=b(rad E)b, since bEb is either B or a
split extension by the square-zero ideal just described.
Consequently a minimal projective B-resolution tensors to
a **minimal** projective E-resolution via (3). For example,
represent each projective by an idempotent in a finite free
module. Differentials between the corresponding free modules
have entries in rad B and hence give radical maps between
copies of bE. No nonzero projective term disappears since
bE contains the regular left B-module. Therefore F applied
to the minimal resolution gives a minimal proper resolution
over A. This proves the first two assertions of (1).

For Ext use the same resolution and adjunction to get

    Extⁱ_E(H FZ,H FY) = Extⁱ_B(Z,Y ⊗_B bEb).

In the local cases the extra B-bimodule summand of bEb is
Homₖ(V,V)=V⊗ₖ DV. Thus the extra summand in the second
argument on the right is injective since V is left free.
In positive degrees this gives precisely Extⁱ_B(Z,Y). The
left side computes relative Ext by (3) and the identification
of projectives with add G, proving (1).

Modulo maps through add G the extra maps in the local cases
are already zero. A diagram map between FZ and FY factoring
through the fixed P, I or the additional Kronecker simples
is zero by the directional vanishings in the preceding theorem.
A composite through the extra regular in the symmetric case
factors through S, since its first arrow lands in the radical
and the second carries the radical into the socle of FY.
The remaining composites are through M, hence correspond
exactly to maps through B. This proves the stable assertion.

## The whole singularity category

We include the density argument for (2). The exact tensor
functor (3) takes projectives to projectives, so induces a
triangle functor on the quotients. It is fully faithful by
the stable-map assertion and preservation of syzygies.
Indeed Hom between modules in the singularity category is
the direct limit of stable Hom between simultaneous syzygies,
and every object is a shifted module. For shifts of different
orders one first replaces the modules by suitable syzygies.
See the
[stabilization formula](../../corner-global-dimension/notes/2026-12-31-194848-what-the-singularity-category-detects-at-corner-dimension-two.md#exactly-when-hom-spaces-are-finite)
with its source there. Full faithfulness of H follows already
by evaluation at the regular summand, so passing to the
stable Hom groups for E kills exactly maps through add G.

For the hereditary case the endomorphism algebra is triangular
with B as middle block and singleton scalar blocks on the two
sides. For Λ=End(T) in the diagram category the same is true.
In either algebra the induction from B at b has dense image
on singularity categories. To see this, order the blocks
so the matrix is upper triangular with B in the middle.
All modules strictly to the right have finite projective
dimension by directedness. A module at and to the right of
B receives a map from its induced restriction which is an
isomorphism at B, so has perfect cone. For a scalar label to
the left use the exact sequence from its projective cover,
whose radical has support strictly farther right. Descending
induction gives all the simples in the triangulated image,
then composition series give every module. In this argument
the image is closed under cones by full faithfulness. For
Λ itself this follows from the identical proof by stable
maps, now without the simple labels and without the local
square-zero ideal of extra maps.

In the local cases use E' from the preceding proof. Derived
tensor with E' gives an equivalence on singularity categories,
with inverse inflation. Indeed the ideal at S is Ea⊗ₖ aE,
where a is the label of S. Thus the cone of a bounded
complex's map to its derived tensor with E' is perfect,
by tensoring with this ideal and splitting complexes over k.
The reverse composite is the identity by the same ideal
resolution, and E' is perfect on both sides. In the symmetric
case restriction from E' to Λ at f is likewise an equivalence.
Its inverse is induction, exact and preserving projectives.
The comparison map from the induced restriction of a module
has kernel and cokernel of projective dimension at most one,
and restriction preserves projectives. These are precisely
the idempotent calculations in the preceding proof.

Under these equivalences (3) becomes induction at b from
B to Λ. Indeed start with the resolution tensored with bE,
pass to bE' and restrict at f to obtain bΛ. This last term
is free on the left over B, so the resulting complex is the
ordinary induced module. Density for Λ therefore proves (2).

## Choosing B once

Use the opposite of the fixed three-simple algebra in
[one counter instruction per syzygy](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md),
proved/agent by /root. That result uses left modules, giving
the required right B-modules Zⱼ. They are absolutely
indecomposable, Hom-orthogonal bricks with vanishing first
self-extension. Their finite-pd test is Σ⁰₁-complete and
their finite projective dimensions have the stated eventual
domination by §6 there. Now apply (1) with Xⱼ=FZⱼ. The size
is multiplied by a fixed constant c>0. For any computable
function h use the computable maximum of h on arguments up
to c(n+1) with n=⌊d/c⌋ to pass the eventual domination to Xⱼ.

The finiteness of the maximum for bounded dimension follows
from the same noetherian argument as in §6 of that proof,
applied to E-modules H X. Their dimensions are bounded by
dim G times dim X. The test is enumerable by repeatedly
computing finite right add G approximations and their kernels,
stopping on a kernel in add G. These are finite linear
computations over the prime field and preserve their result
under field extension, for instance by lifting through the
epimorphism given by a basis of the Hom space. This proves
the claimed completeness.
