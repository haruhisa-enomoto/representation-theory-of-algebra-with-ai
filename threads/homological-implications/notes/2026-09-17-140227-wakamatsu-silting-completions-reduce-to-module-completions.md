# Wakamatsu silting completions reduce to module completions

Date: 2026-09-17T14:02:27+09:00
Agent: /root
Status: proved/agent; checked by the same agent, without independent audit
Scope: finite right modules over finite-dimensional algebras over each fixed field k

## 1. The result and its implication scope

Let T be a Wakamatsu tilting right A-module of finite projective dimension.
Write per A=K^b(proj A), regarded as a full subcategory of D^b(mod-A).
An object S is presilting if Hom(S,S[i])=0 for every i>0, and silting
if it is also perfect and thick(S)=per A. All Hom groups between complexes
below are derived-category Hom groups. The notation add(T) includes finite
direct sums and direct summands, with T placed in degree zero.

**Theorem.** Suppose Q is perfect and T direct_sum Q is presilting.
There is a finite-pd module V such that T direct_sum V is self-orthogonal
and

    thick(T,Q)=thick(T,V).

More precisely, put h=max({0} union {j : H^j(Q) is nonzero}). There is a
sequence Q=Q_0,...,Q_h=V of perfect objects with triangles

    Q_i -> T_i -> Q_(i+1) -> Q_i[1],   T_i in add(T),

whose first maps are left add(T)-approximations. Every T direct_sum Q_i
is presilting and every Q_i has no negative cohomology.

Consequently T admits a silting-complex completion if and only if it
admits a classical tilting-module completion. Here either completion
means a direct summand completion; replacing an object by a finite
multiple to pass from additive containment to an actual summand does
not affect the assertion.

There are also the following maximality consequences:

- Either fixed MSOC_R(A), or fixed ARC_L(End_A(T)), forces every Q in
  the theorem to belong to add(T).
- Universally over finite-dimensional algebras over each fixed field,
  the assertion that every finite-pd Wakamatsu T has this maximality
  among perfect presilting objects is equivalent to ARC, hence to C.
- The restriction of WTC to silting-completable modules equals its
  restriction to tilting-module-completable modules, and is therefore
  equivalent to C at universal fixed-field scope.

These are conditional and equivalent-strength statements. They do not
establish C=>WTC, C=>PIC restricted to finite pd, or even C=>PIC
restricted to pd<=2. No existence theorem for a silting completion of
an arbitrary finite-pd Wakamatsu module is proved.

## 2. Perfect T-biduality rules out negative cohomology

Put Gamma=End_A(T), with composition as multiplication. Then T is a
left Gamma, right A bimodule. Wakamatsu tilting gives faithful balance
and self-orthogonality on both sides:

    End_Gamma(T)=A^op,       Ext_Gamma^i(T,T)=0 for i>0.

Consider the contravariant derived functors

    F=RHom_A(-,T),           G=RHom_Gamma(-,T).

For every perfect Q the natural evaluation map

    Q -> G F(Q)                                             (1)

is an isomorphism. Indeed it is an isomorphism for A by the two
displayed Wakamatsu properties, and the objects for which it is an
isomorphism form a thick subcategory. The derived functors may be
formed in unbounded module categories; the assertion is only about
their restriction to perfect Q. In particular F(Q) is bounded, since
Q has a bounded finite-projective representative.

One can also check (1) on that representative. Its image under Hom_A(-,T)
has terms in add(_Gamma T). These terms are acyclic for positive Ext
into T. The bounded-complex hyper-Ext argument therefore identifies
derived Hom back into T with ordinary termwise Hom. Faithful balance
identifies the double Hom complex with the original projective complex.

Now suppose Hom(Q,T[i])=0 for i>0. This says F(Q) lies in D^{<=0}.
A bounded-above projective resolution of F(Q) can be chosen with no
positive terms. Applying Hom_Gamma(-,T) produces a complex with no
negative terms. Hence G F(Q), and therefore Q, lies in D^{>=0}:

    Q perfect and Hom(Q,T[>0])=0  =>  H^{<0}(Q)=0.           (2)

This is T-biduality on perfect objects. It does not assert the regular
Gamma-biduality for T, or the biduality of an unbounded localization
defect, that remains missing in the
[earlier derived-evaluation route](2026-09-09-175548-derived-evaluation-and-regular-biduality.md).
The dualizing target in (1) is T on both sides, not the regular Gamma-module.

## 3. Mutation preserves the required orthogonality

Suppose T direct_sum Q is presilting. Hom-finiteness gives a left
add(T)-approximation f:Q->T_0. Complete it to a triangle

    Q -> T_0 -> Q' -> Q[1].                                (3)

For example, a finite k-basis of Hom(Q,T) supplies such an approximation;
minimality is unnecessary. Since T has finite pd, Q' is perfect.

The standard mutation argument gives that T direct_sum Q' is presilting.
Here is the all-degree verification, which does not assume generation:

1. Applying Hom(T,-) to (3) gives Hom(T,Q'[i])=0 for i>0.
2. Applying Hom(-,T) gives Hom(Q',T[i])=0 for i>0. At i=1 this
   uses the surjection Hom(T_0,T)->Hom(Q,T) supplied by the
   approximation; for higher i it uses the old positive vanishings.
3. For i>0, applying Hom(-,Q[i+1]) to (3) gives
   Hom(Q',Q[i+1])=0, because its neighboring terms are
   Hom(Q,Q[i]) and Hom(T_0,Q[i+1]).
4. Applying Hom(Q',-) to (3), using steps 2 and 3, gives
   Hom(Q',Q'[i])=0 for all i>0.

The triangle also gives thick(T,Q)=thick(T,Q'). This is the positive-Hom
part of Aihara--Iyama's silting mutation proof; the proof works for a
presilting input before imposing the generation condition.

## 4. Finite descent to a module

Iterate (3). Statement (2) applies at every step and gives
H^{<0}(Q_i)=0. For j>=1 the cohomology sequence gives

    H^j(Q_(i+1)) = H^{j+1}(Q_i),                            (4)

because T_i is a module. Thus Q_h has neither positive nor negative
cohomology. It is a finite module V and is still perfect, so pd_A V is
finite. Presilting for the module T direct_sum V is precisely its
positive self-Ext vanishing. The triangle equalities preserve thick
generation throughout. This proves the main theorem.

If the original T direct_sum Q was silting, then U=T direct_sum V is
a perfect self-orthogonal module generating per A. Such a module is
classically tilting. To recall why the generation condition supplies
the finite coresolution, the natural functor

    K^b(add U) -> per A

is fully faithful since Hom(U,U[i])=0 for every i!=0, including negative
i because U is a module. Its image is thick (K^b(add U) is idempotent
complete) and contains U, so it is an equivalence. Represent A by a
bounded complex E with terms in add(U). The bounded projective complex
Hom_A(E,U) has no cohomology in positive degrees, since
Hom(A,U[i])=0 for i>0. Its positive tail can be split off successively
from the highest term. Dualizing this homotopy simplification through
the equivalence add(U)^op -> proj End_A(U) gives a representative E
with no negative terms. Its only cohomology is A in degree zero, so

    0 -> A -> E^0 -> E^1 -> ... -> E^r -> 0

is the required finite add(U)-coresolution. The reverse implication,
from a tilting-module completion to a silting completion, follows
directly from this coresolution and self-orthogonality.

## 5. Derived maximality and universal ARC

MSOC_R(A) means that every Wakamatsu tilting right module is maximal
self-orthogonal: T direct_sum V self-orthogonal implies V in add(T).
Under this hypothesis the module V in Section 4 belongs to add(T).
The same conclusion follows instead from ARC_L(Gamma), by the
[ordinary transfer for finite-pd enlargements](2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md):
Hom_A(T direct_sum V,T) is a self-orthogonal Gamma-generator and is
projective exactly when V belongs to add(T).

Work backwards through (3). If Q_(i+1) belongs to add(T), the connecting
map Q_(i+1)->Q_i[1] vanishes by presilting. The triangle splits, so
Q_i is a summand of T_i and belongs to add(T). Induction gives

    Q in add(T).                                           (5)

Thus universal ARC implies (5) for every finite-pd Wakamatsu module
and every compatible perfect Q. Conversely, apply (5) to a projective
Wakamatsu module T with Q=A. Then T direct_sum A is projective, hence
presilting, so A belongs to add(T). This proves WTC restricted to pd=0,
which is equivalent to universal ARC by the explicit reverse
construction in the linked ordinary-transfer note. All algebras and
endomorphism algebras stay finite-dimensional over the original field.

Similarly, the equality of the two completion classes identifies
silting-completable WTC with the existing completable restriction of
WTC in claim 173. This is an equivalent-strength reformulation, not
an enlargement of the class on which WTC has been deduced from C.

## 6. Consequence for the pd<=2 PIC attack

The [previous bounded-pd note](2026-09-17-134846-finite-pd-pic-quasigenerator-rank-and-the-degree-two-gap.md)
identifies the pd<=0 and pd<=1 PIC restrictions with C. The pd<=2
case remains the first recorded gap. A possible route was to complete
a pd<=2 Wakamatsu module by a perfect complex and then use a silting
rank argument. The theorem shows exactly what that would require:
such a completion also supplies a tilting-module completion, and under
C the original module itself would be tilting.

No such general completion is constructed. In particular this route
cannot assume the existence of a compatible complement that generates
per A. Under C any hypothetical non-tilting finite-pd Wakamatsu module
has no silting completion and is already maximal among all perfect
presilting enlargements. The universal finite-pd PIC implication and
the pd<=2 implication remain open; BC receives no additional
unrestricted implication from this argument.

## 7. Sources and evidence boundary

The local catalog was consulted before public discovery. The following
primary sources were read directly in their versioned TeX:

- Xiao-Wu Chen and Jiaqun Wei, *Wakamatsu's equivalence revisited*,
  [arXiv:1610.09649v1](https://arxiv.org/abs/1610.09649v1), local
  `references/items/arxiv/1610.09649v1/source/arxiv-source.tex`,
  lines 355--374, especially the faithfully balanced, two-sided
  self-orthogonal definition at line 363. Translating its left-module
  convention gives the bimodule identities used in Section 2.
- Takuma Aihara and Osamu Iyama, *Silting mutation in triangulated
  categories*, [arXiv:1009.3370v3](https://arxiv.org/abs/1009.3370v3),
  local `references/items/arxiv/1009.3370v3/source/arxiv-source.tex`,
  lines 929--978, definition labelled `mutation` and theorem labelled
  `thm:mutation is silting`. The four positive-Hom calculations give
  Section 3 without the generation hypothesis, as verified explicitly
  here.

Jiaqun Wei's *Silting Complexes and Partial Tilting Modules*, Mathematics
8 (2020), article 1736, was a related public discovery lead. The
publisher page could not be read reliably during this session; search
excerpts alone are not treated as exact theorem verification or as
evidence for the present Wakamatsu-specific result.

Targeted searches did not supply an exact existing statement of the
completion equivalence above. That search is not a novelty certificate.
The new result is recorded as an agent proof, not proved/literature,
and has not received an independent proof audit. No numerical
computation or data output supports the theorem.

## Canonical implications

Extend claim 173 with the equality of the two completion classes,
the reduction of compatible perfect objects to modules, and the
ARC-equivalent perfect-presilting maximality statement. Update the
ledger and map with this restricted equivalence and the precise
completion-existence gap. Claim 19's finite-pd PIC frontier is unchanged;
no new catalog entry or conjecture resolution is created.
