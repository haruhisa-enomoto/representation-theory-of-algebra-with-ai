# Undecidability on symmetric algebras and on endomorphism algebras of generators

Date: 2026-12-24T13:34:17+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use [the algebras selected by a program](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md)
and write A for the algebra at a parameter L, U for its
one-dimensional injective simple at p, q=1−p, and D for
k-duality. Retain the print time h, using h=∞ if no label
ever matches. In particular

    g=grade_A U=h+1,              2≤h≤∞.

All positive self-extensions of U over A vanish by injectivity.
Our purpose is to have that same vanishing over a **symmetric**
algebra exactly when h=∞, and to control all other modules
when h<∞.

## 1. The algebras and their tests

For r≥100000 (dim A)^10 use

    E=A ⋉ (Aq ⊗ₖ qA)^r,        Γ=E ⋉ DE,        B=End_{Γᵒᵖ}(Γ_Γ ⊕ DU).

Thus Γ is symmetric and B is gendo-symmetric, the endomorphism
algebra of a generator over a symmetric algebra. In Γ we use
the same letter U for inflation. It is still simple, of
dimension one. These are connected algebras with the number
of simples fixed, that of A for Γ and one greater for B.

The exact first degrees, with the empty case valued ∞, are

| Quantity | Value |
| --- | --- |
| First positive self-Ext degree of U over Γ | h+2 |
| Dominant dimension of B | h+3 |
| First positive Ext degree from DB to the regular B | h+2 |

The algebra B is never self-injective. More importantly, the
following **global** dichotomy holds.

* When h=∞, U is nonprojective with all positive self-Ext
  zero. B is a nonselfinjective algebra of infinite dominant
  dimension and Ext^{>0}_B(DB,B)=0.
* When h<∞, Extⁱ_Γ(M,N) grows at least exponentially for
  every pair of nonprojectives M,N and for all sufficiently
  large i. The two obstructions on B are both finite.

Consequently the following are each undecidable on finite
multiplication tables over each fixed prime field, also when
asking for the answers after extension to any fixed field.

1. For a symmetric algebra, must a module with zero positive
   self-Ext be projective (Tachikawa II)? This is ARC in
   this class. One can equally ask the implication for
   eventual vanishing.
2. For a gendo-symmetric algebra, does infinite dominant
   dimension imply self-injectivity (Nakayama)?
3. For a gendo-symmetric algebra, does Ext^{>0}(DB,B)=0
   imply self-injectivity (Tachikawa I)?

The decision problems concern truth on the given algebra.
In the first one there is even a supplied simple for testing,
and its answer suffices under the promise above. Conversely,
the nonvanishing in the second case of the dichotomy concerns
**all finite modules**, without any grading assumptions.

As in the input, the number of simple types and Loewy length
are bounded. In characteristic zero there are single affine
lines of algebras of constant dimension whose truth set on
the positive integers in any one of the three problems is
an arbitrary prescribed computably enumerable set. Over
finite fields the given construction uses a variable matrix
size. Even on the finite values, no computable function of
the input table bounds any one of the three numbers above.

## 2. Computing the first self-extension

Since the first extension ideal in E is right projective
and kills U by tensor, E ⊗ᴸ_A U=U by inflation. Also pE=k p
so U is injective over E. By derived adjunction,

    Ext^i_E(U,E) = Ext^i_A(U,A) ⊕ (Ext^i_A(U,Aq) ⊗ₖ qA)^r               (1)

as right A-modules. In particular its first degree is g.
For g finite, Ext^g_A(U,Aq)≠0 by the sink calculation in
[§3 of the input](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#3-what-happens-at-the-sink):
the sink projective is a summand of Aq. Also qAp≠0, since
otherwise Ap would be U and g would be zero. Thus (1) has
nonzero **p-component** in degree g when g is finite.

For clarity, the general bar calculation for inflations to
the trivial extension by DE, with I=DE ⊗ᴸ_E −, gives

    RHom_Γ(U,U) ≃ ∏_{j≥0} RHom_E(I^j U,U)[−j].                        (2)

Use cohomological degrees for this formula. Take a nonpositive
projective bimodule resolution of DE and a nonpositive resolution
of U. Replacing the ideal by its bimodule resolution in the
square-zero algebra gives a quasi-isomorphic algebra. The relative
bar resolution has induced terms Γ ⊗ᴸ_E I^j U shifted by [j].
They resolve by the bar contraction. They compute derived maps
by the filtration by length with induced projective cells, or
by the bounded-above total projective construction. On mapping
to the inflation U every length-changing map is zero since
the ideal acts trivially. This gives (2). Only finitely many
lengths affect any given degree by connectivity.

The first power IU is dual to RHom_E(U,E). Thus it is
zero when g=∞, and otherwise has highest cohomology in
degree −g, with nonzero p-part. Further powers stay supported
in degrees ≤−g by ordinary derived tensor. Since U=D(pE),
RHom_E(−,U) reads precisely the dual of the p-part. The
length-zero term gives just k, length one first contributes
in degree g+1 when finite, and the later lengths start
strictly higher. This proves the first line of the table.
U is nonprojective over Γ in either case, since Γp has
nonzero positive-ideal part and is indecomposable.

## 3. Excluding every other exception

For finite h the [two-sided test](2026-12-24-133114-detecting-both-regular-duals-when-the-tensor-is-nonzero.md)
gives the assertion that bounded regular Ext forces finite
pd on both sides of A. The summand Aq detects g as just
proved. The hypotheses of the [symmetric nonvanishing
theorem](2026-12-24-133236-a-symmetric-algebra-where-every-pair-of-nonprojectives-has-large-high-ext.md#1-the-result)
are therefore satisfied, and that theorem gives the assertion
on all pairs of nonprojectives. This is independent of (2)'s
computation for the simple.

## 4. The two numbers on B

We include the endomorphism calculation. It is the symmetric
case of the [finite endomorphism comparison](../../homological-implications/notes/2026-09-18-214115-finite-tachikawa-transfer-and-doubled-first-obstruction.md#3-the-finite-endomorphism-comparison)
in the homological implications thread, at proved/agent level.
In that comparison the general target is νV. Here ν is the
identity, which is why the number is the **same** as the first
self-Ext. Write V=Γ_Γ ⊕ DU, and a for the idempotent of B
selecting Γ. Products of endomorphisms are by composition.

The functor G=Hom_{Γᵒᵖ}(V,−) on right modules takes add V
fully faithfully to the right B-projectives by evaluation
on V and summands. It takes add Γ to projective-injectives,
since G(Γ)=G(DΓ)=DV=D(Ba). If G(DU) were injective, applying
G to an embedding of DU into a projective-injective would
give a splitting and full faithfulness would make DU
projective, which is impossible. This proves that B is not
self-injective and describes all projective-injectives.

Let t be the first positive self-Ext degree of V. It equals
that of U by duality and symmetry. Take a minimal injective
resolution V→I⁰→I¹→… and apply G. Starting at B=G(V)
this gives the projective-injective terms of a minimal
injective resolution of B through degree t when t is finite,
and forever otherwise. Indeed the complex is exact up to
the first obstruction by definition of t. Each image is
essential in the following term through this range:
multiplication by a recovers the original resolution,
and the socle of each G(I^j) is supported on the a-vertices.
Its simple submodules are generated by their nonzero a-parts,
which lie in the preceding image by essentiality at I^j.
For finite t the next cokernel contains Ext^t_{Γᵒᵖ}(V,V),
nonzero and killed by a on the right. Its injective envelope
cannot be projective. This gives dominant dimension t+1.
The same argument on the opposite side uses Γ on the left
and DV≃Γ⊕U, giving the same number there.

Finally write C=RHom_{Γᵒᵖ}(V,V), viewed as a right B-complex.
It has H⁰=B and first positive cohomology at t, if any.
Every positive cohomology group is killed by a. The
injective resolution above computes C by G(I^j), and

    RHom_{Bᵒᵖ}(DB,C) ≃ RHom_{Γᵒᵖ}(DB ⊗_B V,V) ≃ C,

since V=Ba and DBa=D(aB)=D Hom_{Γᵒᵖ}(V,Γ)≃V as right
Γ-modules by symmetry. In the triangle B→C→C_+ with C_+
the positive truncation, applying maps from DB contributes
nothing from C_+ in degrees ≤t. Indeed the first possible
cohomology is in degree t and Hom_{Bᵒᵖ}(DB,H^t C)=0:
the right top of DB is supported at a since the left socle
of B is supported there by the opposite-side argument.
Equivalently use the first-quadrant Ext calculation. When
t=∞ we have C_+=0. This proves the third line of the
table, on the right, hence also on the left by duality.

## 5. Size and decidability

Square-zero extensions preserve the simple labels and
connectedness of the base by reduction of central idempotents.
They at most double the Loewy length since a power of the
radical lies in the ideal. In B the original Γ corner remains,
and DU contributes a single new vertex. In the two crossings
the spaces are each one-dimensional, Hom(Γ,DU) and Hom(DU,Γ).
Their nonzero composition through DU has image in the socle
of Γ and is radical. The composition through Γ is zero by
nonprojectivity of DU. Multiplication with rad Γ on the
relevant sides is zero by simplicity and symmetry. These
facts give connectedness and a uniform Loewy bound for B.

All these tables are effective with the fixed data of
[the program construction](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#4-constancy-and-effectivity).
In that construction p,q act by fixed projections and the
augmentation to k at p is fixed. Thus the bases of Aq and
qA can be fixed across each matrix size. The left and right
actions on their external tensor use only one multiplication
at a time, so the affine dependence persists for E and Γ.
For B take the isomorphism Γ≃DΓ given by the trace in (1)
of the symmetric nonvanishing theorem. The trace pairing
in the two complementary summands E and DE is the fixed
evaluation pairing. Therefore the socle inclusion of DU
in Γ is represented by the fixed functional of the augmentation
under this pairing. This proves affine dependence also for B.

Choose r by the same formula throughout each fixed size,
in particular on an entire scalar line. All required inputs
over a prime field and their behavior on extension fields
are as in the program construction. A decider in any of
the three classes would decide a halting list. A computable
upper bound on finite obstruction degrees or finite dominant
dimensions would also decide the list by testing through
the bound. This proves the remaining assertions.
