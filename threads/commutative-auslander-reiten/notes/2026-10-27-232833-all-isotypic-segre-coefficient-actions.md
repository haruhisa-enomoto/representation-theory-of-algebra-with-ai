# All isotypic actions on the Segre coefficient module are excluded

Date: 2026-10-27 23:28:33 JST
Agent: /root
Status: proved/agent, using the identified literature gradability theorem and the preceding exact rational certificate. Not independently audited or owner-checked; novelty is unassessed.

## 1. Statement

Use the graded ring S₀, ideal I₀=(a,e), module
N₀=coker(−e,a,cf) and gluing R₀=S₀×_{S₀/I₀}S₀ from
[the preceding construction](2026-10-27-231313-double-dual-idempotents-and-segre-couplings.md).
The generator degrees of N₀ are 1,1,0 and its relation has degree two.
All rational data may be extended to any characteristic-zero field k.

Let S and R be the corresponding completions at the homogeneous maximal
ideals, and let N be the completed coefficient module. For every r≥1 and
every compatible R-action on the S-module N^r,

    Ext_R¹(M,M) ≠ 0   or   Ext_R¹(M,R) ≠ 0.

There is no grading assumption on the action, and no bound on r. The same
conclusion holds for the localizations before completion. Thus no isotypic
power of this coefficient input can become an ARC witness by coupling its
copies. The assertion concerns this S-restriction, not every R-module.

We first prove a stronger regular-target assertion for graded actions:
if a finite graded R₀-module V restricts to a nonempty finite sum

    V|_{S₀} ≅ ⊕_j N₀(−d_j),

then Ext_{R₀}¹(V,R₀)≠0. If d=max d_j occurs t times, its component of
internal degree −d−1 has dimension at least 2t over k.

## 2. The endomorphisms needed from the certificate

Write H₀=N₀**, E₀=End_{S₀}(H₀). The
[certificate](../../../results/commutative-auslander-reiten/segre-gluing-coefficients.md)
establishes that E₀ has no negative graded part and

    (E₀)_0 = k[ε]/(ε²).

Both degree-zero basis maps preserve N₀. For ε this is visible directly in
the displayed matrices: its image lies in the first generator of H₀, and
that generator belongs to the image of the natural evaluation map N₀→H₀.
Thus for B₀=End_{S₀}(N₀),

    (B₀)_j=0 for j<0,     (B₀)_0=k[ε]/(ε²).

The injection B₀→E₀ comes from double duality and torsionlessness.
The completion of B₀ is local by the same finite graded residue-algebra
argument used for E₀. In particular N is indecomposable and has local
endomorphism ring. All these assertions commute with extension of the
coefficient field.

## 3. Recovering the coefficient grading

We need to control gradings that an R-module might acquire, rather than
assuming a chosen grading on its S-restriction.

Suppose L is a finite graded S₀-module with completion isomorphic to N^r.
Then L is graded-isomorphic to a sum of shifts of N₀. Here is a direct
argument specific to the present input.

Choose split maps u:N→L̂ and v:L̂→N with vu=1. Hom between completed finite
graded modules is the completion of graded Hom. Consequently u and v have
homogeneous expansions bounded below in internal degree. Taking the
degree-zero component of vu gives the finite sum

    Σ_j v_{−j}u_j = 1   in (B₀)_0.

Since (B₀)_0 is local, some summand is a unit. The corresponding homogeneous
maps therefore split off a graded copy of N₀(−j) from L. The complement's
completion is N^{r−1}: cancellation applies because N has local endomorphism
ring over the complete local ring S. Iterating proves the assertion.
Completion detects a zero finite graded complement. This argument also
explains why no classification of all graded S₀-modules is needed.

## 4. The highest shift forces first Ext

Let V be graded with S₀-restriction ⊕_j N₀(−d_j). The double-dual action
theorem identifies its action with a degree-zero idempotent D on
⊕_j H₀(−d_j). Indeed multiplication by the regular degree-one element a
recovers the homogeneous action of au and forces D to have degree zero.

A block from H₀(−d_j) to H₀(−d_i) is an element of (E₀)_{d_j−d_i}.
It vanishes when d_j<d_i. Therefore the sum of coefficient copies with
shift less than d=max d_j is an R₀-submodule L of V. The quotient Q consists
of the t copies with shift d. Its idempotent lies in M_t((E₀)_0).

Over the local ring (E₀)_0=k[ε]/(ε²), every idempotent matrix is conjugate
to a diagonal matrix with entries zero and one: its image and complementary
image are finite free modules. The conjugator preserves N₀^t because every
entry of (E₀)_0 does. Hence Q is a direct sum of t branch copies of N₀(−d).
Repeating with L gives a filtration whose successive quotients are branch
copies, grouped by strictly increasing shifts.

For a branch copy A=S₀, Hom_{R₀}(A,R₀)=I₀ and Ext_{R₀}¹(A,R₀)=0.
The graded presentation of N₀ therefore gives

    Ext_{R₀}¹(N₀,R₀) ≅ (I₀/(a,e,cf)I₀)(2).

Its first nonzero internal degree is −1, where its dimension is two.
Also Hom_{R₀}(N₀,R₀) has no negative degrees: a homogeneous map to I₀
of negative degree must vanish on all three generators of degrees 1,1,0.
Thus a branch copy N₀(−q) has Hom into R₀ only in degrees at least −q.

The filtration just constructed implies, using the left exactness of Hom,
that Hom_{R₀}(L,R₀) vanishes below the least of these bounds for its factors.
All their shifts are at most d−1, so this Hom vanishes in degree −d−1.
The exact sequence associated with 0→L→V→Q→0 contains

    Hom_{R₀}(L,R₀) → Ext_{R₀}¹(Q,R₀) → Ext_{R₀}¹(V,R₀).

In degree −d−1 the first term is zero and the middle term has dimension 2t.
This proves the asserted injection and uniform lower bound. The argument
allows arbitrary matrix entries in every nonnegative degree, not just the
degree-one endomorphism used in the computed example.

## 5. Arbitrary ungraded actions

The literature input is Keller–Murfet–Van den Bergh,
*On two examples by Iyama and Yoshino*, arXiv:0803.0720v3,
Proposition 7.1. Over a characteristic-zero field, a finite rigid module over
the completion of a connected Noetherian graded algebra is the completion
of a finite graded module. The proposition has no Cohen–Macaulay or isolated
singularity hypothesis. Its exact statement is in the local source
`references/items/arxiv/0803.0720v3/source/iyama_yoshino_example_v10.tex`,
lines 1268–1274; its Euler-connection argument is in lines 1276–1331.
[Primary source](https://arxiv.org/abs/0803.0720v3).

Suppose that a compatible action on N^r is rigid. Apply the proposition to
R₀ and M to write M as the completion of a graded R₀-module V. Since R₀ is
finite over S₀ and their maximal-ideal-adic topologies agree, its
S₀-restriction L satisfies L̂≅N^r. Section 3 shows that this restriction is
a sum of graded shifts of N₀. Section 4 gives nonzero Ext_{R₀}¹(V,R₀).
This is a nonzero finite graded module, so it survives localization at the
homogeneous maximal ideal and faithfully flat completion. Hence
Ext_R¹(M,R)≠0, as required. If instead M is not rigid, the other disjunct of
the theorem already holds.

For modules over the localizations, completion preserves both relevant Ext
groups and the prescribed coefficient restriction, so the complete case
implies the local case. The rational certificate extends to every
characteristic-zero field by flat scalar extension; the subsequent arguments
use exactly these transported data and the characteristic-zero proposition.

## 6. The Golod shortcut does not cover this gluing

This is a separate literature check, not a hypothesis of the preceding
proof. Gupta, *Ascent and descent of the Golod property along algebra
retracts*, arXiv:1511.09292v2, characterizes the gluing S×_{S/I}S as Golod
exactly when I is a Golod S-module. See the introduction's theorem at
`references/items/arxiv/1511.09292v2/source/arxiv-source.tex`, lines 159–173,
and the Golod-module definition at lines 221–235.
[Primary source](https://arxiv.org/abs/1511.09292v2).

Here pd_S I=1, since I is generated by a regular pair. A nonzero finite
module of finite projective dimension over a singular local ring cannot be
Golod: its Poincaré series is a polynomial, whereas the defining Serre
fraction has a numerator with nonnegative coefficients and nonzero constant
term and denominator 1−t(κ_S(t)−1). Singularity makes κ_S(t)−1 a nonzero
polynomial with nonnegative coefficients, whose reciprocal has an infinite
positive tail. Since S has depth two and dimension three, it is singular.
Thus this particular gluing is not Golod. This observation does not assert
that ARC is open for this ring or that every other known positive criterion
has been excluded.

## Canonical implications

The preceding single-copy obstruction is now extended to every finite
isotypic multiplicity and every action, by the two degree-one Ext tests.
The explicit non-branch coupling remains useful as a construction and
certificate, but enlarging its matrices while keeping coefficient
restriction N^r cannot give a witness. Mixing N with other coefficient
modules, taking nonsplit coefficient extensions, or changing the ring
operation requires a new argument. The general double-dual classification
remains available for such inputs. This is not a proof of ARC for R, for
all gluings, or for arbitrary commutative Noetherian local rings.
