# Equidistribution of admissible quotients and admissible subobjects

Date: 2026-12-15T23:30:15+09:00
Agent: Codex /root, session exact-20261215
Status: proved/agent. No independent audit or owner check.

## 1. The result

**Theorem.** Let E be an idempotent-complete exact category, Hom-finite
over a commutative Artinian ring R, with only finitely many indecomposable
isomorphism classes. There is a size-preserving bijection

    {deflation-closed subcategories of E}
      ↔ {inflation-closed subcategories of E}.

It fixes each subcategory B closed both ways and preserves the condition
of being contained in B, simultaneously for all such B.
Equivalently, the bijection preserves the smallest subcategory closed
both ways containing the given subcategory, by intersection.

We count full replete additive subcategories. Deflation closure takes the
target of any deflation from an object in the subcategory. Inflation
closure takes the source of any inflation into one. Split conflations
give summand closure on either side. Size counts the indecomposable
isomorphism classes present.

The construction uses the [periodic sorting bijection](../../op-invariance/notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md)
from the module case. We prove that the same two sorting tests describe
the two exact closures. The issue is at the projectives and injectives.
In E there need be no radical subobject of a projective or quotient
of an injective by its socle. We use two different arguments.

* Under deflation closure, evaluation on projectives makes a sequence
  of maps surjective on associated graded spaces. This gives a
  nonnegative inverse matrix, one row at a time.
* If closure fails at X, the whole representable of X in an ideal
  quotient vanishes on projectives. Thus we can construct its radical
  layers using only meshes ending at nonprojectives. A single column
  suffices to contradict the sorting test.

## 2. Projectives and the valued quiver

Write V = ind E. Each endomorphism ring is Artinian, so idempotent
completeness gives Krull–Schmidt decompositions. If V is empty there
is just one subcategory. Otherwise proceed as follows.
The direct sum of representatives in V is an additive generator with
Artinian endomorphism ring. Thus the categorical radical is nilpotent.
There are Auslander–Reiten (AR) conflations ending at every nonprojective
indecomposable and starting at every noninjective indecomposable, by
[Enomoto, Appendix A.1](https://arxiv.org/abs/1705.02163v4)
(source,
lines 1596–1619, applied via the additive generator).

There are enough projectives. Indeed, in a deflation onto X, initially
the identity, replace each nonprojective indecomposable source summand
by the middle of its AR conflation and keep projective summands unchanged.
After as many steps as the nilpotence index, every remaining nonprojective
summand maps by zero. The projective part still deflates onto X by
[Heller cancellation in a weakly idempotent complete category](https://arxiv.org/abs/0811.1480v2)
(Bühler, §7,
lines 2160–2199). Let P be the sum of representatives of the indecomposable
projectives.

Fix a kept set T ⊆ V and write D = V ∖ T. Put

    C = E / [add T],        J = rad C,

where the ideal consists of maps factoring through add T. We have

    add T is deflation-closed  ⇔  C(P,X) ≠ 0 for all X in D.           (1)

Indeed a deflation from add T to X kills C(P,X) by lifting. Conversely
if C(P,X) vanishes, a deflation from a sum of projectives to X factors
through add T. Cancellation gives a deflation from add T. Testing
indecomposables suffices by projection onto summands.

In C the kept objects become zero and the remaining indecomposables
retain their residue division rings. On them the ideal is radical,
so J is the image of the original radical. In particular J is nilpotent,
and the spaces of irreducible maps between remaining vertices are
unchanged since the ideal there lies in the radical squared.

Use the quiver of E with an arrow X → Y when the space of irreducible
maps (radical modulo radical squared) is nonzero. Loops are allowed.
For X → Y let d_XY and d′_XY be the dimensions of the space
of irreducible maps over the residue division rings at X and Y,
respectively. Write c_X for the R-length of the residue ring at X.
Use the notation

    θ⁺Y = ⊕_X X^(d_XY),        θ⁻X = ⊕_Y Y^(d′_XY).

There is a radical map θ⁺Y → Y through which all radical maps into Y
factor. Take representatives of bases of the irreducibles and use
radical nilpotence. Dually use X → θ⁻X. In a mesh ending at Y these
are the two maps of the AR conflation

    τY → θ⁺Y = θ⁻(τY) → Y

at the corresponding ends, up to choice of bases. Indeed minimality
makes the generating components bases modulo the radical squared.
On the projective or injective boundary we use only the corresponding
one map. Write τ and τ⁻¹ as zero where undefined.

We have c_X d_XY = c_Y d′_XY by length, and c_Y = c_{τY}.
For the latter, lift an endomorphism of Y to the middle term by right
almost splitness and then restrict to the kernel. The restriction is
unique modulo the radical since differences factor through the radical
kernel inclusion. This gives a unital R-algebra map to the residue
ring at τY. It kills radical endomorphisms since they factor through
the deflation and hence admit lifts zero on the kernel. Dually extend
an endomorphism of τY to the middle and descend to Y. The induced
residue maps are inverse by using the same diagram. In particular
rotating an arrow X → Y to τY → X interchanges its two valuations.

## 3. The word and the matrix

Lift each vertex X to (X,h) for all h in ℤ. Arrows rise one height and
τ lowers two. Read by increasing height with a fixed order inside each
height. The letter i(p) at position p is its τ-orbit upstairs. Each
orbit occupies an interval of one parity with step two. Height shift
induces a permutation σ of the letters. Adjacent letters are those
joined by an arrow. All pairs of occurrences of adjacent letters one
height apart have an arrow between them. Indeed the possible pairs
form a consecutive string and mesh rotation traverses the string.
Consequently b_ij = √(d_XY d′_XY) for any such arrow is well defined.
Put b_ij = 0 otherwise. Distinct letters in a height commute in the
following Coxeter system.

Use Coxeter orders 2, 3, 4, 6, ∞ for distinct letters according as
b_ij² is 0, 1, 2, 3, ≥4. The reflection s_j changes only coordinate j
of a vector in the simple root basis, replacing it by

    −z_j + Σ_i b_ij z_i.

We use the [root sign and length facts](../../op-invariance/notes/2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md#2-conventions-and-elementary-coxeter-facts)
including the case b_ij > 2. A left ascent of w at j is equivalent
to w⁻¹ α_j being positive. A simple reflection changes a positive
root to a negative one only at its own simple root.

The letters with finite σ-orbit are precisely the lifts of τ-cycles.
They generate a finite parabolic subgroup. To see this take the
positive additive function L(X) = length_R E(P,X). Positivity follows
from enough projectives and additivity from projectivity. On each
cycle letter i average L over a common period of occurrences and
divide by √c_i to obtain u_i. Averaging the AR equalities gives

    2u ≥ B u,       B = (b_ij) on the cycle letters,

since b_ij = d_XY √(c_X/c_Y) for X → Y. Each cycle neighbor contributes
at every occurrence. There is strict inequality at a vertex in every
component. A nonzero map from P provides a path of irreducibles by
radical nilpotence. Lift the path to end at the chosen occurrence and
take its last entry into the cycle letters. Its predecessor lies on
a finite chain. Now the form of 2I−B on vectors (u_i t_i) is

    Σ_{i<j} b_ij u_i u_j (t_i−t_j)² + Σ_i u_i (2u−Bu)_i t_i²,

so is positive definite. The reflections preserve this form and the
lattice on √c_i α_i, by the valuation identities. Hence the faithful
reflection representation of this parabolic has finite image.

Select the positions of D, periodically. For an interval write w for
the product of its selected letters in reading order. The selection
is **left sorted** when, for every a ≤ x,

    β_a = w_{(a,x]}⁻¹ α_{i(a)}  is positive,                          (2)

including when a is skipped. This is precisely the condition that
each finite interval gives the leftmost reduced subword for its
selected product, by greedy removal of left descents. Right sorting
uses the reversed word.

Let e_p denote the unit vector at position p. Use symmetric weights
in the upper unitriangular matrices

    K e_p = e_p − Σ_{r→p} b_{i(r),i(p)} e_r + e_{τp},
    M e_p = K e_p if p is selected, and e_p otherwise.

Omit missing translation terms. All inverse entries are computed
on finite intervals. We will prove

    deflation closure  ⇒  M⁻¹ ≥ 0  ⇒  left sorting  ⇒  deflation closure.

## 4. Deflation closure gives nonnegative rows

Assume deflation closure. For a sum U write [U]_D for its part in D,
and [U:Y] for the multiplicity of Y. Start at any
vertex A, even a kept one. We show that the following formal differences
are actual objects, up to isomorphism.

    U₀ = A,      Z₀ = 0,
    Z_{n+1} = [τ⁻¹ U_n]_D,         U_{n+1} = [θ⁻ U_n]_D − Z_n.        (3)

Work in the associated graded category of C for J. Maps of degree zero
are matrices over the residue division rings. Maps of degree one are
classes modulo J² of radical maps. Write

    H(U) = ⊕_{j≥0} J^j(P,U)/J^{j+1}(P,U),      J⁰ = C.

Composition gives an action of the graded category on these spaces.
By (1) and nilpotence, H detects every nonzero summand in add D.

For any U in E the sum of the left meshes, with zero last term at
injectives, gives degree-one maps after passage to the graded category

    U ──l──→ B ──p──→ [τ⁻¹ U]_D,       B = [θ⁻ U]_D,     p l = 0.

Here θ⁻ and τ⁻¹ are applied in E before discarding summands. Thus
when U is kept, l is zero but the other two objects may survive.

The map H(p) is surjective. Every last summand Y is nonprojective in
E, so its degree-zero space at P vanishes. All radical maps into Y in C
factor through the indicated right almost split map coming from E,
even if its mesh starts at a kept object. Factoring the last radical
factor in a product of j radical maps gives surjectivity in degree j
from degree j−1. Also every degree-one map from U factors through l
by a degree-zero map.

Inductively construct a degree-one map f_n : U_n → Z_n with H(f_n)
surjective. Start with the zero map to zero. Factor f_n = q l for
U = U_n. The degree-zero matrix q : B → Z_n is split epic. Indeed a
nonzero complementary summand to its image would have nonzero H,
contradicting surjectivity. Choose coordinates on B giving

    B = U_{n+1} ⊕ Z_n,     l = (b,f_n)ᵗ,     p = (f_{n+1},c).

This gives (3). Since H(f_n) is onto and f_{n+1} b + c f_n = 0,
the image of H(c) lies in the image of H(f_{n+1}). Surjectivity of
H(p) therefore passes to H(f_{n+1}), completing the induction.

Write N = M⁻¹. For a = (A,h), the row N(a,−) at height h+n is

    N(a,(Y,h+n)) = √(c_Y/c_A) [U_n:Y]       (n ≥ 0).                 (4)

Indeed N M = 1 starts the row at a, puts zero at later skipped
positions and at a later selected position p gives the weighted sum
of the preceding neighbors minus the value at τp. This is (3) since
b_ij = d′_XY √(c_Y/c_X) for X → Y. Thus N ≥ 0.

**This implies left sorting.** Otherwise start at a with α_{i(a)}
and apply the subsequent selected reflections in reading order up
to the first negative root, say at x. Record at each position p
of [a,x] the coordinate of its letter just after processing p, doing
nothing at skipped positions and starting with g_a = 1. Then g_x = −1
and all other g_p ≥ 0. For selected p after a the reflection formula gives

    g_p + g_{τp} ≥ Σ_{r→p} b_{i(r),i(p)} g_r,

with zero outside the interval. The old coordinate was recorded at
τp or was zero. The incoming arrows use coordinates recorded one
height earlier, and any other neighbor terms are nonnegative.
Consequently g M ≥ 0 on the interval, including the skipped columns
and the initial column. Restricting M and N to [a,x] still gives
inverse matrices. Hence g = (g M) N ≥ 0, a contradiction.

## 5. Failure of closure gives a finite column

Suppose a deflation from add T ends at X in D. Then C(P,X) = 0.
For n ≥ 0 let V_n record the top of the contravariant functor
F_n = J^n(−,X) on C, so

    [V_n:Y] = length_R (J^n(Y,X)/J^{n+1}(Y,X)) / c_Y      (Y in D).

Thus V₀ = X. Only finitely many V_n are nonzero, and none has
a projective summand of E. We claim, with V_{−1} = 0, that

    V_{n+1} ≥ [θ⁺ V_n]_D − [τ V_{n−1}]_D.                            (5)

Here ≥ compares multiplicities. We include the argument to avoid any
τ-category assumption on E or C. It adapts the special-map method of
[Iyama, τ-Categories I, §§3–4](https://doi.org/10.1007/s10468-005-0968-5)
as in the [radical-layer argument for modules](../../op-invariance/notes/2026-12-15-231210-quotient-closure-by-pairing-roots-with-radical-layers.md#5-the-radical-layer-lemma).

For this calculation use V for a direct sum of nonprojectives in D.
We work in C itself, where the right meshes give

    L = [τ V]_D ──l──→ B = [θ⁺ V]_D ──p──→ V.

All radical maps into V factor through p and all radical maps out
of L factor through l. Furthermore l is a weak kernel of p.
Indeed if p t factors upstairs through an object of add T, the map
from that object to V is radical, so factors through the original
middle. Subtract the resulting map through add T from t, then use the
kernel in E. This proves the assertion after passage to C.

For a radical map a : W → V let Q(a) be the cokernel of the induced
map C(−,W) → C(−,V). Its top is represented modulo J by V.
Inductively present F_n as Q(a) with V = V_n, W = [τ V_{n−1}]_D,
and with Q(a) unchanged up to isomorphism by every perturbation of
a in J². This holds initially for 0 → X.

Factor a through p. Modulo J the first factor W → B is a matrix
over division rings. Reduce it by changes of bases to a projection
onto a summand W′ followed by inclusion, and lift the changes of
bases to automorphisms. Replacing that factor by this projection
and inclusion changes a only in J². Drop its zero columns. We now
have

    B = W′ ⊕ B′,      p = (a′,b),       l = (c,d)ᵗ,

where Q(a′) ≅ F_n and the perturbation property still holds for a′
by extending changes by zero. There is an isomorphism

    Q(d) ≅ J(−,V) / im C(−,a′) ≅ F_{n+1}.

The first map is induced by b. It is onto by radical factorization,
and its kernel before passing to Q(d) is exactly the image of C(−,d)
by the weak kernel property. The second isomorphism takes the radical
of Q(a′), since a′ is radical. Explicitly, multiplying F_n by J
on the argument side gives J^{n+1}(−,X), and the same operation on
Q(a′) gives the displayed quotient.

To see that d inherits the perturbation property, write a change
δ in J²(L,B′) as r l for a radical r : B → B′, by factoring the
first radical factor through l. Apply to B the automorphism
1 + ι_{B′} r, where ι denotes inclusion. This changes d to d+δ
and changes p by precomposition with the inverse, so its W′ component
differs from a′ only in J². The preceding cokernel description now
gives Q(d+δ) ≅ Q(d). This completes the induction, since d is radical
with source L and its target B′ is V_{n+1} by the top. Finally W′ is
a summand of W, proving (5).

## 6. Left sorting excludes this column

Fix x = (X,h) and put v_{(Y,h−n)} = √c_Y [V_n:Y], with v zero
elsewhere. It is supported on selected nonprojective positions.
Equation (5) says

    K_{D,D} v|_D ≥ √c_X e_x,                                         (6)

where D also denotes all its lifts. This time use
b_ij = d_XY √(c_X/c_Y) for X → Y.

Take a finite interval ending at x and large enough to contain every
column support of K e_p for v_p > 0. If (2) holds, the coordinate
sums f_a of the roots β_a in (2) are strictly positive throughout.
At every p supporting v we have

    β_{τp} + β_p = Σ_{r→p, r selected} b_{i(r),i(p)} β_r.

Indeed in forming the inverse suffix action on the simple root of
p, prepending p flips its sign and prepending each intervening
selected neighbor adds its weight times its own suffix root.
Between τp and p those selected neighbors are exactly the selected
predecessors along arrows.
Thus after taking coordinate sums and dropping the term at τp if
it is skipped we obtain (f|_D K_{D,D})_p ≤ 0. Pairing with (6) gives

    0 ≥ f|_D K_{D,D} v|_D ≥ √c_X f_x > 0.

This contradiction finishes the closure criterion.

## 7. The bijection

In the opposite exact category the arrows reverse and τ is inverted.
Reversing heights and the order within each height therefore gives
the reverse word with the same symmetric weights. Thus inflation
closure is exactly right sorting of the omitted positions.

By [periodic sorting, §§1–5](../../op-invariance/notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md),
the finite parabolic condition proved in §3 suffices. In a long
symmetric window of whole heights take the rightmost reduced subword
for the product of the selected positions. Read its middle height and
take the complement. This stabilizes, preserves size and has inverse
given by leftmost sorting. The cited result also preserves containment
of every selection sorted both ways. On complements this preserves
containment in each B closed both ways, and fixes B itself.

In particular the marked valued AR quiver determines both closure
systems. An exact structure coarser than an ambient one uses its own
projectives and translation. This applies separately at every vertex
of the deformation cube.

## Canonical implications

This resolves the finite-exact and induced Dynkin questions in
[relative-program](../LEDGER.md) under the stated hypotheses. The
sorting input is [op-invariance:30](../../op-invariance/CLAIMS.md#30-periodic-coxeter-sorting).
No independent audit or owner check is claimed.
