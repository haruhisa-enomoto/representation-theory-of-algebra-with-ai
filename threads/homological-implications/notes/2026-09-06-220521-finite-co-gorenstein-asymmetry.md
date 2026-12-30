# Finite-module Co-Gorenstein symmetry fails

Date: 2026-09-06T22:05:21+09:00
Agent: codex
Status: literature-covered refutation with an explicit agent proof

## Scope and source correction

The map's CoGSym node uses the finitely generated module convention of
Kvamme--Marczinzik: right Co-Gorenstein means

    Ω∞(mod-A) = Gproj(A),

where Ω∞ consists of modules admitting an infinite coresolution by
finitely generated projectives. It does not mean the intersection of
the additive closures of all finite syzygy categories.

This property is not left-right symmetric, even for a six-dimensional
radical-square-zero algebra over any field. The example below is also
an immediate application of the truncated-path-algebra classification
of Barrios--Mata, arXiv:1911.02325v2, and so is a literature correction
to target selection, not a new union-campaign resolution.

Beligiannis's original Definition 6.13 and the questions following it
use Mod, the category of arbitrary modules. That question must not be
identified with the finite-module CoGSym node. The present example
fails the arbitrary-module property on both sides and does not refute
that original symmetry question. Likewise, the three-dimensional
commutative example in Claim 59 refutes the finite-module converse,
not Beligiannis's original arbitrary-module converse.

## The algebra and the failing side

Let Q have vertices 1,2, loops x,y at 1, a loop z at 2, and an arrow
c:1→2. Set A=kQ/J². Thus dim_k A=6. Paths multiply in traversal order.

For right modules, write P_i=e_iA and S_i=top P_i. Then

    rad P_1 = S_1² ⊕ S_2,       rad P_2 = S_2.

Consequently Ω_R S_2=S_2 and S_2 admits a periodic projective
coresolution. But Ext¹_A(S_2,P_1)=k: Hom(S_2,P_1) is the line spanned
by the arrow c, while every map P_2→P_1 restricts to zero on rad P_2,
because cz=0. Dimension shifting gives Ext^n_A(S_2,P_1)=k for all n≥1.
Thus S_2 is not Gorenstein projective and A is not right Co-Gorenstein.

## The other side

For left modules the simple syzygies are

    Ω_L S_1 = S_1²,       Ω_L S_2 = S_1 ⊕ S_2.

Suppose M_0 admits an infinite projective coresolution, with successive
cokernels M_i. Each M_i is a direct sum of a semisimple module T_i and
a projective: compare the surjection from the corresponding projective
coresolution term with the minimal projective cover of M_(i+1).
All simple modules are nonprojective. Krull--Schmidt therefore gives

    T_i ≅ Ω_L T_(i+1).

Write T_i=S_1^(a_i)⊕S_2^(b_i). Then

    a_i = 2a_(i+1)+b_(i+1),       b_i=b_(i+1).

For every r≥1,

    a_0 = 2^r a_r + (2^r−1)b_0.

Nonnegativity forces b_0=0, and divisibility by every 2^r then forces
a_0=0. Hence M_0 is projective. Thus Ω∞(A-mod)=proj(A), and A is left
Co-Gorenstein.

Every nonzero semisimple module on either side has infinite projective
dimension, since each vertex has a loop. Minimal first syzygies are
semisimple, so every nonprojective finite module has infinite projective
dimension. In particular findim_L A=findim_R A=0. This refutes either
proposed arrow FDC_L/R(A)⇒CoGSym(A).

The arbitrary-module boundary is visible in the proof. On the left,
S_1^(ℵ₀) is periodic because twice a countable multiplicity is still
countable. It is not Gorenstein projective: its direct summand S_1 has
Ext¹(S_1,Ae_1) of dimension 3. On the right S_2 already fails. Thus
both arbitrary-module Co-Gorenstein properties fail.

## Matching the literature

Barrios--Mata, *On algebras of Ω^n-finite and Ω∞-infinite
representation type*, arXiv:1911.02325v2, source TeX:
lines 179–196 specify finite right modules and the quiver conventions;
lines 367–370 define Ω∞; lines 513–594 state and prove the
truncated-path-algebra criterion. A connected truncated path algebra
is right Co-Gorenstein exactly when its quiver is acyclic, is an
oriented cycle, or its infinite-path subquiver has no terminal strongly
connected component which is a simple oriented cycle.

Here Q∞=Q. Its terminal component is the single loop at 2, so the
right property fails. The opposite quiver has the two-loop component
as its terminal component, so the right property for A^op holds.
The explicit proof above avoids reliance on other assertions in that
paper and works over every field.

Kvamme--Marczinzik, *Co-Gorenstein algebras*, arXiv:1805.00274v2,
`Co-Gorenstein_algebras.tex`, lines 474–476 and 542–600, gives the
finite-module characterization and explicitly distinguishes Mod from
mod in its commutative local example.

Beligiannis, *The homological theory of contravariantly finite
subcategories: Auslander–Buchweitz contexts, Gorenstein categories and
(co-)stabilization*, Communications in Algebra 28 (2000), 4547–4596,
Definition 6.13, p. 4589 (reusable derivative lines 2202–2206), asks
the original Mod question. This exact category restriction is essential.

## Correction of the side convention in Claim 52

The existing proof of CoGSym⇒GSC had reversed the sides of the
self-injective-dimension statements. The correct finite-module facts are

    id(A_A)<∞ ⇒ right-CoGor(A),
    id(_A A)<∞ ⇒ left-CoGor(A),
    [left-CoGor(A) and id(A_A)<∞] ⇒ A is Iwanaga–Gorenstein,
    [right-CoGor(A) and id(_A A)<∞] ⇒ A is Iwanaga–Gorenstein.

The first two are the dimension-shifting argument of
Kvamme--Marczinzik, lines 670–689. The last two are Beligiannis's
Proposition 6.20, with the subscripts verified against the preserved
image `references/derived/pages/beligiannis-homological-theory-2000/paper_p45.png`.
Lemma 6.19(2) on that page has a conflicting printed subscript;
its proof uses id(A_A), agreeing with the modern source.

For completeness, the converse argument works for finite modules:
left-CoGor(A) implies every right semi-Gorenstein-projective M is
Gorenstein projective. Dualizing a projective resolution of M shows
that Tr M admits an infinite left projective coresolution, so Tr M
is Gorenstein projective, and transposing back gives the assertion.
If id(A_A)=d<∞, every d-th right syzygy is semi-Gorenstein projective,
hence Gorenstein projective. Apply this to D(A): its d-th syzygy has
finite injective dimension, since D(A) is injective and the projective
resolution terms have finite injective dimension. A Gorenstein
projective of finite injective dimension is projective (dimension-shift
along its projective coresolution to split the first inclusion).
Thus pd D(A)<∞, giving finite left self-injective dimension as well.

The fixed implication CoGSym⇒GSC survives with these corrected sides.
The finite-module universal antecedent CoGSym_all is nevertheless false.

## Canonical implications

- Mark finite-module CoGSym_all refuted and attach the six-dimensional
  witness to Claim 59, alongside the existing finite-module converse
  refutation.
- Make the finite-module scope explicit in Claims 52 and 59; preserve
  the original Mod questions as distinct unresolved source questions.
- Correct the side convention while retaining CoGSym⇒GSC.
- Record the literature-covered closure without increasing the union
  campaign's resolution count.
