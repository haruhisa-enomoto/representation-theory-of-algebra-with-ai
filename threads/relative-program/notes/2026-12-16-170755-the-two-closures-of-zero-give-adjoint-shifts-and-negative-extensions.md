# The two closures of zero give adjoint shifts and negative extensions

Date: 2026-12-16T17:07:55+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. From a counting problem to long exact sequences

Use the [equidistribution hypotheses](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md). Thus C is idempotent
complete and extriangulated, of finite type, and its additive
category is linear and Hom-finite over a commutative Artinian ring.
Let P,I be its projectives and injectives. In this note require

    the minimal sinks at P are monic.                                  (1)

Equivalently the minimal sources at I are epic. This is automatic
after the first boundary removal in the counting recursion
by [rejectivity](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md). Put

    Q₀ = Q(0) = {Y : C(P,Y) = 0},    S₀ = S(0) = {X : C(X,I) = 0}.

These are the **smallest** subcategories closed for deflations
and inflations respectively. Let r be right adjoint to the
inclusion of Q₀, l left adjoint to that of S₀. They exist and
have monic counit rY → Y and epic unit X → lX by the same
theorem. Between S₀ and Q₀ use the equivalence Σ with inverse Ω,

    a → 0 → Σa   by η_a in E(Σa,a)             (a in S₀).

Here E denotes the extriangulated extension bifunctor. See
[the intrinsic partial shift](../../extriangulated-triangulated-embedding/notes/2026-09-16-034231-internal-shifts-and-triangulated-core.md)
§1 (Codex, proved/agent) and [the first sign change](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md).
Inclusions are implicit in the following endofunctors of C.

**Theorem.** Put

    λ = Σ l,               ρ = Ω r.                                   (2)

Then λ is left adjoint to ρ. There is a bivariant δ-functor
with the usual nonnegative extensions and

    N^{−n}(X,Y) = C(λ^n X,Y) ≅ C(X,ρ^n Y)          for n ≥ 1.          (3)

Its degree −1 gives a negative first extension in the sense of
[Adachi–Enomoto–Tsukamoto](https://arxiv.org/abs/2103.09549v1),
lines 194–215.
Use biadditive functors, or bilinear ones if the extriangulated
structure is linear. This construction is **initial** among
bivariant δ-functors with the specified nonnegative part. There
is a unique comparison from (3) to any other, fixing that part.
Use the commuting mixed squares of the published definition of
[Gorsky–Nakaoka–Palu, Definition 4.1(3)](https://doi.org/10.1007/s00209-026-04051-2),
including the [mixed square](https://media.springernature.com/lw685/springer-static/image/art%3A10.1007%2Fs00209-026-04051-2/MediaObjects/209_2026_4051_Equ147_HTML.png).
The arXiv v1 definition
lines 1575–1590
omits that square. It matters for the comparison.

The direction of the arrow is important. The universality
in Question 5.40 of the published paper asks for a **terminal**
object. We do not deduce that property for (3). See §6 for a
case with a terminal object where the two answers differ.

The matrix of ρ is exactly the discarded part of
[the radical-layer recurrence](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md) at z = 1. More
precisely let H(z) count ordinary radical layers of C, and
K(z) = 1 − zM + z²τ the full mesh matrix, keeping empty pairs.
Use multiplicity coordinates with column y counting the summands
of the sink source and layer lengths divided by the residue
length at the row. For a in Q₀ let n_a = 1 + LL C(−,a).
Let R(z) have column Y the multiplicities in rY, placing each
summand in the degree of the strict approximation of
[the filtered adjunction](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#4-computing-the-actual-filtration).
Use identity columns of degree zero on Q₀. Then

    T(z) = K(z) H(z) − 1 = Σ_{a in Q₀} z^{n_a} e_{Ωa} R(z)_{a,−}.    (4)

In particular **the entire discarded part is determined by
the first sign changes and the approximation onto the smallest
closed subcategory**. The dual formula gives λ. For a finite
window (3) recovers the actual negative Hom in every degree.

## 2. Factoring maps through the smallest closed categories

First we give a statement on all morphisms. For a Q-closed T,
let [T] denote its ideal of factorizations. Then

    f belongs to [T]  ⇔  f C(P,−) belongs to [T].                     (5)

On the right test every composite with a map from a projective
into the source of f. This extends the projective test on the
identity maps used in equidistribution.

Indeed pass to C′ = C/[T]. The images of the sinks ending at
surviving nonprojective labels of C are epic by
[the ladder argument](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#3-why-4-holds), including
when the start was deleted. For a nonzero f in C′ take a
longest radical path h with fh ≠ 0, allowing the empty path.
One can work on indecomposable entries. Then fh kills every
incoming radical at the source of h. That source cannot be
a nonprojective label, by the epimorphisms just noted. This
proves faithfulness of C′(P,−) and (5).

Taking T = Q₀ and using the dual argument gives

    ker C(P,−) = [Q₀],                 ker C(−,I) = [S₀].            (6)

Equivalently, a map killed on precomposition by some deflation
factors through Q₀, and every map through Q₀ is so killed.
Use projective lifting in one direction and a projective
deflation onto the source in the other. Dually, the maps killed
on postcomposition by an inflation are precisely [S₀].

## 3. Constructing the negative part

The proof from here through §4 just needs the stated adjoints
with monic and epic structure maps and the factorization property
following (6). No finite-type hypothesis enters those arguments.

The adjunction λ ⊣ ρ follows at once from

    C(ΣlX,Y) ≅ C(ΣlX,rY) ≅ C(lX,ΩrY) ≅ C(X,ΩrY).

Denote this bifunctor by V. It is generated by formal inverses
of the zero-middle extensions. Concretely the coend

    ∫^{a in S₀} C(X,a) ⊗ C(Σa,Y) ≅ V(X,Y)                            (7)

is given by composition through lX and the additive Yoneda
lemma. Use tensors over ℤ or over the linear base when applicable.
Represent a generator in traversal order by

    X → a   |   Σa → Y,

where the bar stands for the inverse of η_a. Balance across it
using the action of Σ. The n-fold tensor product of V over C
is (3) by Yoneda. Thus it consists of sums of strings with n
bars, balanced at every bar. Take degree zero to be C. For
positive degrees use the usual Yoneda powers of E with their
connecting maps, see [Gorsky–Nakaoka–Palu](https://arxiv.org/abs/2103.12482v1),
§3, lines 961–979, 1214–1361 and 1452–1469.

Contraction with an extension on the right of a string removes
its last bar. Pull the extension back along the last map and
use E(Σa,A) ≅ C(a,A) from η_a. On the left, push forward along
the first map and use E(C,a) ≅ C(C,Σa) to remove the first bar.
These maps are natural in extensions and in the remaining
arguments, by the two representing properties, so are well
defined on (7). They commute on distinct bars. On a single bar,
after absorbing the outer maps into the two extensions, write
them as h*η_a and g_*η_a. The two orders give the same extension
g_* h*η_a. In degree zero and above the square commutes by
functoriality and associativity of Yoneda products. This also
explains why no sign convention on rotations of triangles is
needed.

Now fix a conflation A → B → Z by δ and a test object X. At
degree −1 the end of the covariant sequence reads

    C(ΣlX,B) → C(ΣlX,Z) → C(X,A) → C(X,B).

Its middle connecting map is the ordinary one

    C(ΣlX,Z) → E(ΣlX,A) ≅ C(lX,A)

followed by precomposition with X → lX. The latter is injective
on Hom since the unit is epic, proving exactness at C(ΣlX,Z).
An element of the kernel in C(X,A) is killed by an inflation,
so factors through lX by (6). Its factor still belongs to the
kernel by epicity. The preceding ordinary exact sequence then
lifts it. Exactness at the middle object of each row is ordinary
Hom exactness. The same argument with X replaced by λ^{n−1}X
proves exactness in every negative degree. The dual proof uses
ρ and the monic counit. This proves the bivariant assertion.

## 4. The initial comparison

Let F be any bivariant δ-functor as in §1. For every a in S₀
the two connecting maps for η_a are isomorphisms in all degrees,
by exactness and the zero middle. For a string of n bars use
the first one to define its image recursively. A string

    X ─u→ a   |   Σa ─w→ Y

with w a string of n−1 bars, has image

    u* ( (η_a)^{sharp} )⁻¹ ( image of w ),

using the isomorphism F^{−n}(a,Y) → F^{1−n}(Σa,Y).
Naturality for the morphism of extensions defined by a map
a → a′ proves precisely the balancing in (7). Start with
ordinary maps for zero bars. This definition is forced by the
first-variable connecting maps, and commutes with all of them.
Indeed push forward any first extension along u. The resulting
extension with second endpoint a is h*η_a for a unique h, and
the connecting map is therefore obtained from that for η_a
by precomposition with h.

The identical recursion from the right using the last bar gives
the same answer. For one bar with identity outer maps, its
two proposed images must map to the identities of Σa and a
by the two connecting maps, respectively. These conditions are
equivalent by the commuting square into E(Σa,a), since both
identities give η_a and the other two maps in the square are
also isomorphisms. For two or more bars apply induction to the
interior, using commutation of the inverse connecting maps for
the outer bars and naturality on ordinary outer maps. Hence the
comparison respects both families of connecting maps. It is
natural and unique. In particular it is an isomorphism on the
degree −1 entries with source in S₀ or target in Q₀.

## 5. Computing degrees

Set D = ind C ∖ Q₀ for this paragraph, G = K_{DD}⁻¹, and
let ι_D denote coordinate inclusion. By
[the strict approximation formulas](2026-12-16-122807-closure-rejective-subcategories-and-the-degrees-of-approximations.md#4-computing-the-actual-filtration)
in multiplicity coordinates,

    R_{−,D} = −K_{Q₀,D} G,        H_{−,D} = H_{−,Q₀} R_{−,D} + ι_D G.

The second equality splits the layer counts into maps through
Q₀ and maps modulo them. Multiply by K on the left. The term
from the quotient contributes −R_{−,D} in rows Q₀ and the
identity in rows D. For a in Q₀ the [first sign change](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md#3-what-a-zero-middle-extriangle-does-to-hom-layers)
gives

    K H e_a = e_a + z^{n_a} e_{Ωa}.

The e_a terms cancel the negative block, proving (4). Thus
T(1)^n counts summands in ρ^n. Using c_x for the length of the
residue division ring at x, the ordinary negative Hom counts are

    length N^{−n}(x,y) / c_x = (H(1) T(1)^n)_{xy}.                    (8)

This uses the contravariant argument for lengths. For the
opposite calculation take the other module action if the
extriangulated structure was only additive.

In the window of a proper nonpositive dg algebra with cohomology
in [1−d,0] we have

    rY = τ^{≤−1}Y,          lX = τ^{≥2−d}X,
    ρ^n Y = (τ^{≤−n}Y)[−n],    λ^n X = (τ^{≥1−d+n}X)[n].

Indeed projectives evaluate degree zero and injectives dually
evaluate degree 1−d. These are just the t-structure adjunctions.
The zero-middle shifts are actual shifts where defined. In
particular (3) is canonically Hom(X,Y[−n]) in the derived
category, by the same adjunction. The formulas in this paragraph
work without finite type.

There is also an intrinsic comparison with [the cone test](2026-12-16-165629-which-negative-hom-spaces-are-forced-by-an-extriangulated-mesh.md).
Under its hypotheses and (1) of **that test**, the actual negative
Hom bifunctors agree with (3) in every degree. Indeed the right
representatives of actual degree −1 Hom over C are the objects
ωY of [the truncated shift calculation](2026-12-16-163238-finite-singularities-from-the-two-radical-layer-recurrences.md#2-the-second-recurrence-is-a-functor).
By (4) every summand is in S₀. Thus restricting the representing
property to X in S₀ identifies ωY with ΩrY naturally by Yoneda
there, since X[1] ≅ ΣX. The tensor powers give all negative
degrees. Explicitly composition gives

    H⁰ω^n Q_y ≅ H^{−n}Q_y

on the dg representables by successive connective truncations.
Choosing a projective decomposition of ωQ_y identifies the
first composition map with the top cohomology of the shifted
decomposition after truncation. Iteration proves the tensor
description, as in the projective shift proof, §2
(Codex, proved/agent).

## 6. Initial and terminal are different

Over a field take the free dg algebra k[t] with t in degree −1
and zero differential, and the full additive subcategory on
p = k[t], q = p[1] in its perfect category. Besides identities
the only ordinary basis map is f : q → p given by t. The
only nonzero first extension entry is E(q,p) with generator

    p → 0 → q   by η.

All extensions are sums of this conflation and split ones by
matrix reduction, so this category is extension closed. The
projective is p, the injective q and the sink f at p is monic.
We have Q₀ = add q, S₀ = add p, ρ sends both labels to p and
λ sends both to q. Thus **all four** entries in (3) have
dimension one for every n ≥ 1. This is also the actual negative
Hom here. The positive global dimension is one, by the displayed
conflation.

A terminal system has the following smaller answer. Quotient
(3) by the entries listed here:

* at degree −1, kill the entry (q,p),
* at degree −2, kill all except (p,q),
* at lower degrees, kill everything.

These entries form a subfunctor stable under both connecting
maps. Indeed the only radical arrow q → p moves the first
argument from p to q and the second from q to p on outputs of
the bifunctors. Contractions with η have those same directions.
In the quotient both connecting maps for η are still isomorphisms
on the corresponding entries, since exactly the same entries
have been removed on each side of each isomorphism. Hence we
still have a bivariant δ-functor by the description of conflations.

To see terminality, for any other system the remaining entries
are canonically determined by η from degree zero. At degree −1
these are (p,−) and (−,q), at degree −2 just (p,q). The two
identifications agree wherever they overlap by mixed commutation,
as in §4. Use the inverse of the initial comparison there and
zero elsewhere in negative degrees. This gives a morphism of
systems since no killed entry can map into a retained one, and
on retained entries naturality follows from §4. The connecting
isomorphisms force uniqueness. Compare the motivating example
for the bound twice the positive dimension in
[Gorsky–Nakaoka–Palu, §5.5](https://doi.org/10.1007/s00209-026-04051-2),
preprint lines 3395–3407.
This example also shows that nilpotence of the **partial**
shift need not imply nilpotence of its adjoint extension ρ.

## Canonical implications

The closures and their adjunctions produce a canonical initial
bivariant continuation of ordinary extensions. Its matrix is the
discarded part of the layer recurrence, and its powers recover
the negative Hom in finite windows. The terminal continuation
can be strictly smaller.
