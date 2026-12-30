# A Hecke trace proof for exact and extriangulated categories

Date: 2026-12-16T00:02:30+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Owner direction, 2026-12-15, following the audit of the sibling proof

> Does sibling proof extend to exact or extriangulated?

## 1. Answer

Yes, with an alternating trace. Assume E is idempotent-complete and
extriangulated, Hom-finite and linear over a commutative Artinian ring
on its underlying additive category, with finitely many indecomposables.
This includes the exact case. For each i the numbers of deflation-closed
and inflation-closed full replete additive subcategories with i
indecomposable isomorphism classes agree.

We extend the sibling algebra proof,
especially lines 850–1148, using the descent marks of the
[periodic sorting argument](../../op-invariance/notes/2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md),
§§2–4. The new step is the pairing on marked states in §§3–4 below.
It makes opposite transfers adjoint in each degree. We use neither the
periodic reversal theorem nor its bijection.

**Why change the proof?** Take the split exact category of finitely
generated projectives over k[ε]/(ε²). Its only indecomposable X has
a radical loop, rad² = 0, and no translation. For D = {X} the sibling's
recurrence gives p_n(X) = 1 for every n starting at X. Thus its linear
operator B need not be nilpotent even under inflation closure. This
refutes that step alone. The proof below leaves open whether every
admissible omission set has a unique unmarked legal fixed point in
this generality. The least one will contribute exactly one.

## 2. From the categorical tests to two levels

We use the [extriangulated closure argument](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md),
§§1–4, with [the common calculations](2026-12-15-233015-equidistribution-in-finite-exact-categories.md),
§§2–6. Here are the precise inputs, all before reversal.

* Put V = ind E and N = |V|. In the integer lift, (X,h) has letter
  its translation orbit, arrows rise one level and translation lowers
  two. Distinct letters at the same height commute. Letters one level
  apart have Coxeter order 2,3,4,6,∞ according as the product of
  valuations is 0,1,2,3,≥4. Mesh rotation makes this independent of
  the adjacent occurrences chosen.
* Select the omitted vertices D at every height. The complement
  generates an inflation-closed subcategory precisely when, reading
  forward in every finite interval, each next letter is a right ascent
  of the selected product so far, including at skips. For deflation
  closure reverse the reading direction. This includes zero middles.
* Letters from translation cycles generate a finite parabolic. The
  strict subadditivity of length_R E(G,−) for an additive generator G
  supplies this even without nonzero projectives.

Take W on the letters at consecutive heights h,h+1 labelled l_X,r_X.
They are all distinct there. The subgroup on both copies of the cycle
vertices is exactly the finite parabolic above. Work with the standard
symmetric Coxeter representation, so all simple roots have norm one.
No equality of residue lengths across a zero middle is needed.

Write J₋ for all labels except l_X at injectives, J₊ for all except
r_Y at projectives. Moving the cut one step gives the isomorphism

    σ : J₋ → J₊,     r_Y ↦ l_Y,     l_X ↦ r_{τ⁻¹X}.

Indeed these are the common letters of the two windows. A state w is
legal if it has right ascents at every l_X. Use the sibling transition

    w ↦ σ(ρ_{J₋}(w s_D)),        s_D = product of l_X for X in D,

where ρ_T is the right parabolic factor. Products within one level
commute and do not affect the other ascent tests on that level.

Starting at 1 this checks the forward test exactly. In the full lifted
group retain just the right parabolic factor on letters in the future.
At a cut every letter appearing both earlier and in the future occurs
at h or h+1, since occurrences are consecutive with step two. A
parabolic factor uses only letters of the original expression, by the
subword property. On advancing, the discarded prefix stays minimal
for the smaller future parabolic and has no effect on its tests.
The only old labels leaving the future are precisely those omitted
from J₋. This gives the displayed transition. Starting at block
boundaries suffices since a right ascent of a reduced word is a right
ascent of every suffix. Relabelling gives all starting heights.

## 3. Marked Hecke modules

Write L(w) for the left descents of w. Mark a subset I of L(w) and
orient it by a chosen order of the simple generators. Permutations of
marks carry their exterior sign. The degree is |I|. Recall that W_I
is finite for such I and w = w_I x with w_I its longest element and
x left I-minimal. Here w_I denotes the longest element only, never
parabolic projection. Indeed the left parabolic factor has every
I-descent, so takes all positive subsystem roots to negative roots
under its inverse. Its inversion set is finite. Conversely every
such pair I,x gives a marked state.

Over ℚ(q,a) set z = a(a+q). Use the sibling Hecke algebra with basis
H_w, anti-involution H_w* = H_{w⁻¹}, and

    H_w H_s = H_{ws}                   on right ascent,
              z H_{ws} − q H_w         on right descent.

See the [audit, §5](../../op-invariance/notes/2026-12-15-235032-fixed-points-and-hecke-pairing-for-equidistribution.md).
In degree k take the direct sum over spherical I of size k (meaning
W_I finite) of cyclic right modules induced from the character
H_s ↦ a on I. Indeed H_v ↦ a^ℓ(v) for v in W_I respects right
multiplication by each generator in I since a² = z − qa. Write m_I for its generator. The vectors

    m_I H_x,     x left I-minimal,

are a basis by parabolic factorization and correspond to (w_I x,I).
Right multiplication by H_s + q, written T_s, has the following rule
on the marked state w.

* An ascent gives q times the state plus the state ws with the same marks.
* A descent gives z times ws with the same marks if xs is left I-minimal.
* Otherwise xs = t x for t in I and the result is (a+q) times the state.
  This last case is always a descent at w_I x.

Indeed x⁻¹ takes the simple roots in I positive and s can turn only
its own simple root negative. Thus failure of minimality gives the
stated t. At a = −q the operator kills every descent. On ascents it
implements exactly the legal skip and selection rule with marks retained.

## 4. A pairing with the required adjunction

For I,J of the same degree define Φ_{I,J}(H_g) as follows. Write
g = k d length additively with k in W_I and d left I-minimal.
Give the value zero unless d carries the simple roots of J bijectively
onto those of I. In that case give the value

    a^ℓ(k) sign(d : J → I).

Define on cyclic vectors with arbitrary Hecke factors h,b

    ⟨m_I h, m_J b⟩ = Φ_{I,J}(h b*).                                  (1)

This recovers the sibling's functional sending every H_g to one in
degree zero. Left character compatibility follows by the free left
parabolic decomposition of the algebra. Also Φ_{I,J}(H_g) =
Φ_{J,I}(H_{g⁻¹}). Indeed in the nonzero case d is right J-minimal
and g⁻¹ = (d⁻¹ k⁻¹ d) d⁻¹ has the corresponding decomposition with
the same parabolic length and inverse permutation. The converse follows
by inversion. Thus (1) is well defined and symmetric, and all T_s
are self-adjoint. The construction respects inclusions of parabolics
and relabellings with the orientation signs.

**Nondegeneracy.** Between basis indices (I,x),(J,y) the degree in a
is at most 2 min(ℓ(x),ℓ(y)). To see the bound 2ℓ(y), apply H_{y⁻¹}
on the first module vector, then pair with m_J. Every simple step
has degree at most two, and pairing a basis vector with m_J gives
0 or ±1. Use symmetry for the other bound. When both lengths are d,
degree 2d requires d strict descents of the minimal representative,
each choosing the z term. Thus x = y, the remainder is m_I and the
coefficient is δ_{I,J}. The matching diagonal term occurs with
coefficient one. As in the sibling proof any finite principal Gram
determinant therefore has leading coefficient one.

**Projection.** For w = p v with p right T-minimal and v = ρ_T(w),
project (w,I) to (v,p⁻¹I) with the orientation sign if p⁻¹ sends
every marked simple root to a simple root of T, and to zero otherwise.
A surviving mark is a left descent of v. This is precisely the
transport of downward edges in §2 of the periodic sorting argument.

We prove this projection P_T is adjoint to inclusion. Put w = w_I x.
Test against m_J b inside the T-module. If the pairing is nonzero,
some H_g occurring in H_x b* has g = k d as in (1) with d taking
the J-simple roots onto the I-simple roots. All such terms lie in
x W_T, so p⁻¹ w_I g belongs to W_T. Since w_I k preserves the I-root
system, w_I g takes the J-root system onto the I-root system.
Thus p⁻¹α_i for i in I belongs to the T-root system.
Right minimality makes it positive. Its image α_i is simple, so it
is simple itself since p takes all T-simple roots positive and they
are independent unit roots. Thus a lost mark gives zero pairing.

When all marks survive put I′ = p⁻¹ I. Then v = w_{I′} x′ and x = p x′
length additively. For any u in W_T,

    Φ_{I,J}(H_{p u}) = sign(p : I′ → I) Φ_{I′,J}(H_u).

Indeed the left I′-factor of u moves across p by conjugation, preserving
length, and the remaining minimal factor stays left minimal after
prefixing p. Apply this to H_{x′} b* and use length additivity after p.
This proves the adjunction, including the sign. It also proves that
projection intertwines T_s for s in T, by self-adjointness and
nondegeneracy on the parabolic.

## 5. Opposite transfers and finite traces

Use ordinary operator composition, rightmost first. Let U be projection
to J₋, relabelling by σ, then inclusion from J₊. Its adjoint reverses
this process. Let T_L and T_R be the products for all l-labels and all
r-labels respectively. Thus

    U T_R = T_L U,          F = U T_L,          F† = T_L U† = U† T_R.

The first identity holds because all r-labels lie in J₋ and become the
corresponding l-labels. The last uses its adjoint. Swapping levels
identifies the opposite AR data with the same diagram, with σ inverted,
so F† is exactly the opposite transfer, including exterior signs.

The sibling finite-rank bound works degree by degree. For N > 0 take
h = 2N and let d₀ be the maximal length of the cycle parabolic.
Track a reduced expression along a path. A step keeps it, appends a
letter or deletes a letter by exchange. At projection one can keep
a reduced subword for the parabolic suffix. After h relabellings
any initial letters still present must be cycle labels, since σ is
a partial bijection on 2N labels. They form a reduced prefix. Hence
every endpoint after h steps has length at most d₀+hN, also in reverse.

Use the span of **all endpoints of paths** of length h, allowing
cancellation between paths. This space is finite, invariant by taking
the last h steps and contains every loop by repetition. This choice
avoids any positivity assumption about the matrix entries. Its trace
is the full diagonal sum and is polynomial in q,a. For either operator
the trace there equals the trace on its stabilized image, since the
quotient action is nilpotent. The stabilized images pair perfectly by
(1). Indeed the orthogonal complement of im (F†)^m is ker F^m and
conversely, and the restrictions are invertible for large m. Thus the
two traces agree in each degree. We may now put a = −q. The case N = 0
has only the zero subcategory.

## 6. Counting once by the alternating trace

We spell out the descent cancellation from §4 of the periodic sorting
argument for this transfer. At a = −q fix the selected set D. Every
legal state has a deterministic unmarked transition f of weight
q^(N−|D|). An illegal state contributes zero. At a fixed state w,
the mark map is a partial injection A_w of L(w), interpreted linearly
by sending lost labels to zero. Alternating over degrees gives the factor

    Σ_k (−1)^k tr(∧^k A_w) = det(1 − A_w).

It is one if there is no cycle and zero otherwise.

Order states by reduced suffix. Legality is downward closed. On its
domain the transition preserves this order and never increases the
length difference of comparable states. Indeed on a downward edge
w → t w given by a left descent, a common right ascent preserves the
edge. For projection w = p v the edge collapses when t is a left
descent of p. Otherwise p⁻¹α_t is positive and v⁻¹ makes it negative,
so it belongs to the T-subsystem. As in §4 it is simple there and
the edge survives with this new label. This is exactly the marked
rule. Relabelling preserves edges.

Any legal fixed state permits indefinite iteration from 1. Conversely
such iteration increases in suffix order and stabilizes by the length
bound of §5, giving a least fixed state x. In fact x is below every
legal periodic state by comparing along multiples of the period.
If a mark at x returned after some positive number of steps, the
downward edge it labels would have a lower endpoint periodic under
these same choices, contradicting leastness. Therefore x contributes one.

At another fixed state w take a saturated chain down to x. Its total
length difference returns unchanged under each iteration, so none of
its edges can collapse at any step. The top mark thus survives forever
in a finite set and yields a cycle. This proves cancellation of every
other fixed state. By §2 the alternating trace of F is therefore

    Σ_{D : add(V ∖ D) inflation-closed} q^(N−|D|).

For F† it is the deflation polynomial. Section 5 proves equality.

## Canonical implications

[Claim 38](../CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories)
has a second proof of the counting identity. It shares the categorical
closure tests and descent cancellation with the earlier route. The
Hecke adjunction replaces the comparison of the two sorting directions.
The original bijection still supplies the stronger preservation result.
