# Equidistribution with two choices beyond the objects forced by zero

Date: 2026-12-27T19:06:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the AR hypotheses and conventions.
In this note k is algebraically closed. Put Z=Q(0), Z′=S(0),
and suppose their common size r finite.

**Theorem.** If a deflation-closed T of size r+2 has a hull
which is not functorially finite, there are at least |k| distinct
indecomposables Xᵢ outside Z′ such that

    add(Z′ ∪ {Xᵢ : i ∈ J})

is inflation-closed for every subset J of the indices. There is a
dual assertion. Thus if the common count at size r+1 is at most |k|,
the two total counts agree also at size r+2. This cardinality condition
holds, for example, if the whole category has at most |k| indecomposables.
It holds in an exact category with a projective generator or an
injective cogenerator.

We first explain the lift from complexes, including a sufficient
condition in arbitrary rank.

## 1. Lifting a family from the homotopy category

Let T be finite and deflation-closed, B=S(T) its hull. Use
R=T/[Z], choose p projective deflating onto a generator of T, and
write W=D C(p,−)|T, a sincere module over R. View R as the
projectives over a basic finite-dimensional algebra. By
[the lifting test](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md)
a map in T is a deflation precisely when its image f in R satisfies
injectivity of Hom(f,W). This includes every lift of a map satisfying
that condition.

Suppose we have an infinite set of pairwise nonisomorphic
indecomposable two-term complexes fᵢ in R with that property, such
that every triangle of complexes with the property and middle in
their additive closure splits. We construct an equally
large family of distinct indecomposables Xᵢ outside Z′ with the
inflation-closure property in the theorem. In this step neither
algebraic closedness nor field coefficients are needed.

**Minimal lifts.** Write aᵢ,bᵢ for the lifts without Z-summands of
the two terms of the minimal complex. Take a lift dᵢ:aᵢ→bᵢ and
adjoin uᵢ:aᵢ→zᵢ in order that every map from aᵢ to Z factor
through the column (dᵢ,uᵢ). Take as few Z-components as necessary.
Complete this deflation to a conflation

    Lᵢ ─iᵢ→ aᵢ → bᵢ ⊕ zᵢ,              last map (dᵢ,uᵢ).

Here and below the first term is determined up to isomorphism
by the deflation, and dually for a given inflation, by the
completion and isomorphism properties of conflations. The
column is left minimal, meaning that no zero target summand
can be split off. Indeed any such summand must be in Z, by
sincerity and injectivity on W. A redundant Z-summand can be
removed while retaining the factorization property. To see
minimality independently of the lift, observe that for two
columns with the same source, this property and isomorphic
reductions make them factor through one another, after the
specified change of basis on the source. Lift the target
isomorphism modulo Z and correct the difference, which factors
through Z and hence through the column. Do this also in the
reverse direction. Thus one can first take a full left
Z-approximation and then split off all zero target summands,
allowing the chosen lift dᵢ to change. This yields the stated
minimal choice across all lifts.

The resulting minimal parts are unique by mutual factorization
and add under direct sums. For example their induced maps of
covariant representables on T are projective covers of their
images. The usual minimality criterion applies by Fitting
decomposition. Every other choice only adds zero target summands
in Z.

Isomorphisms between objects without Z-summands lift from R
since the omitted ideal on them is radical. Cancelling invertible
entries downstairs leaves a radical representative, and homotopy
equivalences of radical complexes are chain isomorphisms by
reduction modulo the radical. It follows that if g:a→w in T is a
deflation with no Z-summand in a, all maps from a to Z factor
through g, and its two-term complex in R is a sum of the fᵢ,
then, up to isomorphism of maps, g is a sum of the stipulated
minimal columns with precisely those multiplicities, identity
maps, and maps 0→z with z in Z. Indeed lift the changes of basis
and apply the preceding argument after separating the Z-summands
of w. An identity part requires no extra generators. The first
term of the conflation of g is therefore the corresponding sum
of Lᵢ with possible extra summands in Z′. For the latter use
the partial suspension Z′≃Z.

**Subobjects.** The map iᵢ is nonzero and left minimal. Indeed
a projection of aᵢ vanishing on it would factor through the
radical deflation, which is impossible for a projection onto a
nonzero summand. The source projective aᵢ is nonzero by sincerity.
Take any inflation Y→L into a sum of the Lᵢ. Write L→a→b⊕z for
the sum of the chosen conflations. The composition axiom gives
conflations

    Y → a → w,           L/Y → w → b⊕z,

where L/Y denotes the third term of the given inflation and the
last maps g,h compose to the original deflation a→b⊕z. In particular
w lies in T, and all maps a→Z factor through g. Reducing modulo Z,
the ordinary triangle of cones of two composable maps is

    ḡ → (h g)̄ → h̄ → ḡ[1]

with the maps viewed as two-term complexes. It splits by hypothesis.
Thus ḡ is a sum of a submultiset of the selected complexes up to
identity summands. The lifting argument proves that Y is a sum of
the corresponding Lᵢ and objects of Z′. This proves inflation
closure upon including Z′, since summands from Z′ can be mapped
to zero by inflations.

Take L=Lᵢ and choose an indecomposable summand Y on which iᵢ is
nonzero. Then ḡ cannot be zero in the homotopy category. Otherwise
g is an identity plus zero target components and Y→a is zero.
So ḡ is fᵢ and Y contains Lᵢ as a summand. This proves Lᵢ is
indecomposable, even before excluding Z′.

**Repetitions.** Fix an isoclass L=Lᵢ=Lⱼ, with identifications.
Apply the argument to the diagonal L→Lᵢ⊕Lⱼ. Its composite to
aᵢ⊕aⱼ is nonzero. The new ḡ must be precisely one of fᵢ,fⱼ,
since its conflation starts with the indecomposable L. The minimal
part of the column (iᵢ,iⱼ) is therefore one of the two i's up to
automorphisms, by the lifting description. For a generator t of T
consider the subspaces of C(L,t)

    Dᵢ = im(C(aᵢ,t) → C(L,t)),       Dⱼ = im(C(aⱼ,t) → C(L,t)).

The length of Dᵢ+Dⱼ equals that of one of them. If their lengths
agree then Dᵢ=Dⱼ. Hence iᵢ,iⱼ factor through one another, and
left minimality gives an isomorphism of these inflations. Their
conflations then give fᵢ≅fⱼ. For a fixed L these lengths are
bounded by the length of C(L,t), so only finitely many indices
can give any single isoclass. Discard the finitely many in Z′ and
keep one per isoclass. This proves the lifting assertion.

## 2. Two surviving vertices

Now suppose T has size r+2 and B is not functorially finite.
The torsion class V={}^⊥W is not compact by [claim 117](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md).
The socle of W contains exactly one of the two ordinary simple types.
It is nonzero, and if both occurred then every nonzero module
would map nontrivially to W by way of a simple quotient. Label the
vertices a,b with Sₐ in the socle and Sᵦ absent. Use the same letters
for the corresponding objects of T.

The family T₀=add(Z,b) is deflation-closed. Indeed a map
from T₀ to a cannot be a deflation because the socle copy of Sₐ
gives a nonzero element of W(a) killed by it.

Use ordinary composition coordinates. Set

    s/t = max { dim L(b) / dim L(a) : 0 ≠ L ⊆ W },       gcd(s,t)=1.

The denominators are positive by the socle condition, and s>0 by
sincerity. Thus θ=(−s,t) spans an extreme ray of the cone of weights
nonpositive on submodules of W. Some nonzero submodule is tight.

Suppose θ lies in the two-term silting fan. For the strict positive
quotient class tθ the tilted heart H=(tθ^⊥)[1]∗tθ is length, and
tθ is functorially finite. These are the two-term completion
properties of a covered weight, as in
[the completion hearts](../../brick-semibrick-bicompact/notes/2026-11-28-190530-almost-split-sequences-and-the-two-bricks-of-a-silting-ray.md).
They use only field-independent silting theory. The heart has
two simples by its Grothendieck group. One is in degree zero since
tθ is nonzero and closed under heart subobjects. The shifted
semistables form a nonzero Serre subcategory, hence have just
the other simple S[1]. A nonzero tight submodule of W contains S
as an ordinary submodule by its semistable composition series.
Every nonzero object of tθ^⊥ shifts into H and has a simple heart
quotient. There are no maps from this shift to a degree-zero
module. That quotient is therefore S[1]. The underlying module
map to S need not be epic, but it is nonzero. Its image is a
submodule of W and the kernel is in tθ^⊥. Induction on ordinary
length gives tθ^⊥=FiltSub W, since W belongs to tθ^⊥. Consequently
V=tθ is functorially finite, which contradicts noncompactness.

Thus θ misses the fan. Apply [the splitting theorem](2026-12-27-190020-splitting-all-powers-at-a-missing-stability-weight.md)
at this extreme ray. The source of every minimal presentation is
a sum of the same number of copies of a, so §1 applies. This proves the family assertion.

## 3. Counting

Put λ equal to the common count for r+1, using claim 117. In
the presence of any one-sided hull at r+2 the theorem gives
λ≥|k|. If λ≤|k| this gives λ=|k|. There are then at most |k|
one-sided inputs on either side. Indeed in §2 there are at most λ
choices of b by T₀. There are at most λ choices for any one Xᵢ
by §1. The first term Lᵢ belongs to add(Xᵢ,Z′), and the third
term belongs to add(b,Z). For each such pair of terms at most
|k| middle terms occur by finite-dimensionality of the extension
group. The object a must be a summand of such a middle term.
Apply also the dual argument.

All functorially finite hulls match by claim 114.
Suppose, say, a one-sided deflation input occurs. Then the
inflation count is at least |k| by taking two-element subsets
from §1. If the common contribution from functorially finite hulls
is at least |k| it absorbs both additional counts. Otherwise
there must be a one-sided inflation input too, so both counts are
exactly |k| by the theorem and its dual. This proves total equality
when λ≤|k|.

Finally, in an exact category with a projective generator p₀ the
functor C(p₀,−) is fully faithful into finite modules over its
endomorphism algebra. Indeed use a projective presentation by
deflating onto an object and then onto the kernel, and use the
ordinary cokernel property of the deflation to lift morphisms
of modules. There are at most |k| isoclasses of such modules by
matrices of finite size. Dualize for the other assumption.

## Canonical implications

This supplies the first comparison of totals beyond the range
where the hulls themselves necessarily match, under the stated
field and cardinality hypotheses. The splitting and lifting mechanism
also works for more than two vertices when the indicated weight
is available.
