# Strict mesh inequalities force a unique periodic Hecke state

Date: 2026-12-16T12:00:46+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Answer to the fixed-state question

In the [marked Hecke proof, §1](2026-12-16-000230-marked-hecke-trace-for-extriangulated-equidistribution.md)
it was left open whether a valid mask in a finite extriangulated
category has just one legal unmarked fixed state. **It does.** Even
a longer legal periodic orbit must be the least orbit obtained by
starting at the identity. Thus one can use the degree-zero pairing
alone in that proof. This resolves the question despite the failure
of the nilpotence step of the sibling algebra proof
for general exact categories.

Here is a more general form. Read the degree lift of any
[graded mesh](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md) in increasing height with a fixed order for ties.
Use its natural Coxeter representation as in
[the reflection comparison, §2](2026-12-16-104941-what-the-reflections-remember-about-restriction.md#2-local-data-for-reflections).
Periodic masks can have any integral number of heights as period.
At a cut keep the parabolic factor of the past on letters in the
future. Start with any state in the subgroup on the common letters.
A prescribed mask is legal if every letter, including a skip, is a
right ascent when tested, and only the selected letters are multiplied
on the right. Project to the next future and relabel periodically.

**Theorem.** A right sorted periodic mask has exactly one legal periodic
state trajectory, up to the prescribed identification of cuts.
Other masks have none. The dual assertion holds in reverse.

The decisive mesh input is just strict subadditivity at 1. The proof
also uses the local arrow rotation and the finite parabolic on
letters of finite orbit. An extra state would produce a positive root
moving forever, invisible at every test. We will exchange skipped
and selected positions, keeping the product and lowering that root
at all intervening cuts. Strict subadditivity forces a positive
density of such exchanges. A single exchange might require a longer
period, so the uniform decrease in §6 is important.

## 2. Least states and the extra edge

Work in the group on the entire lift, without applying the relabellings
to the notation. Use blocks of a period. At cut i write P_i,F_i
for the sets of letters in the past and future, J_i = P_i ∩ F_i.
Here these are sets of colours, not sets of AR boundary objects.
Each J_i is finite. Write e_ij for the ordered product of the positions
selected in blocks [i,j), and e_i for e_{i,i+1}. Use ρ for the right
parabolic factor.

We use the elementary root and parabolic facts in
[descent cancellation, §§2–4](../../op-invariance/notes/2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md).
In particular, suffix order means the weak order given by length-additive
suffixes. Projection preserves this order and does not increase distances
between comparable elements, measured by the difference in lengths.
A surviving downward edge labelled by left multiplication by t becomes
one labelled by t′ precisely by transporting the simple root through
the discarded prefix p, so p α_{t′} = α_t. Right ascent of a product
implies right ascent of every suffix.

If some legal periodic trajectory exists, iteration from 1 is legal
and the mask is right sorted by comparison. Conversely for a right
sorted mask the parabolic suffixes ρ_{F_i}(e_{hi}) stabilize for
h sufficiently far in the past. Write x_i for this value. Indeed
they increase in suffix order and their lengths are bounded: they
are reduced subwords in the past using only letters of J_i. There
are finitely many available occurrences of infinite-orbit letters
there, and the remaining intervening words have length bounded by
the longest element of a finite parabolic. This argument only needs
local reducedness of the selected expression. The resulting trajectory
is periodic and

    x_i e_i = a_i x_{i+1},        a_i right-minimal for F_{i+1}.       (1)

Comparison from arbitrarily early cuts makes x_i a suffix of every
legal periodic trajectory. All these products are length additive.

Suppose there is a larger trajectory. After grouping periods there
is one of the form

    u_i = t_i x_i,       t_i a left ascent of x_i,
    a_i α_{t_{i+1}} = α_{t_i},                                      (2)

with simple t_i in J_i. Indeed take a saturated chain from the least
to the larger state and follow the first edge above the least state.
All edges survive, since distances cannot increase and the total
distance returns unchanged. A periodic edge can be taken after an
initial segment by finiteness of J_i. The projection rule gives (2):
the discarded prefix of the upper state also occurs for the lower
one when their edge survives.

Put β_i = x_i⁻¹ α_{t_i}. By (1)–(2) these are positive roots on J_i
with

    e_i⁻¹ β_i = β_{i+1}.                                             (3)

They are periodic after relabelling. In particular the roots obtained
by applying the selected reflections chronologically to β_i remain
positive throughout a block. In a reduced expression a positive root
once made negative remains negative through the rest of the expression,
by inclusion of the inversion sets of prefixes.

## 3. Simplicity seen from the other end

We need an endpoint at the right with the same property as
x_i β_i = α_{t_i}. Let y_i be the least backward state of the
*selected expression*, without any ascent requirements at skips.
That is, y_i is the eventual right parabolic factor of e_{ij}⁻¹
on P_i for j far in the future. This exists by local reducedness.
We have

    e_i y_{i+1}⁻¹ = y_i⁻¹ b_i,       b_i left-minimal for P_i.
    c_i = x_i y_i⁻¹,                 a_i c_{i+1} = c_i b_i.           (4)

These factorizations are length additive by taking a long past and
future, whose concatenation is reduced. The following argument adapts
the support transport in
[descent cancellation, §5](../../op-invariance/notes/2026-12-15-222135-periodic-coxeter-sorting-by-descent-cancellation.md#5-matching-the-demazure-terms-under-reversal).

Claim that

    γ_i = y_i β_i = c_i⁻¹ α_{t_i}    is a simple root.                (5)

First it is positive: the inverse of a long future product sends
β_i to a positive root by (3), and the discarded factor after y_i
preserves signs on the P_i subsystem. Also γ_i is supported in J_i.
By (4) we have γ_{i+1} = b_i⁻¹ γ_i. Each simple root of P_i goes
under b_i⁻¹ to a positive root and thus has image with coordinate
sum at least one. This follows from norm one and nonpositive
off-diagonal inner products, with equality only for a simple root.
Coordinate sums of the γ_i are nondecreasing, hence constant by
periodicity. Thus b_i⁻¹ bijects their supports by simple roots.

For any s_i in this support follow its simple-root trajectory, so
b_i α_{s_{i+1}} = α_{s_i}. It is periodic after grouping periods.
The sign of c_i α_{s_i} is constant by (4) and right minimality of
a_i. Suppose it is negative. For h sufficiently far in the past,
write e_{hi} = p x_i with p right-minimal for F_i. Then

    p c_i = e_{hi} y_i⁻¹ = y_h⁻¹ b_h ⋯ b_{i−1}.

Since p preserves the sign of c_i α_{s_i}, it follows that
y_h⁻¹ α_{s_h} is negative. Periodicity gives this at all cuts.
Thus the s_i are left descents of y_i which survive every backward
transition. Their lower endpoints s_i y_i form a smaller periodic
trajectory: the simple-root identities move the descents through the
discarded factors. These states pass every selected ascent test by
suffix order. This contradicts leastness of y_i for those tests,
proved exactly as in §2 with skips ignored. Hence c_i sends every
simple in the support of γ_i to a positive root. Their positive
combination is the simple α_{t_i}. Independence and norm one force
(5).

## 4. Changing the mask while keeping the root hidden

Keep the original right sorted mask for comparison. We may replace
its selected expression on an integral number of periods by any
reduced subword of the same product in that interval, then repeat
the replacement periodically. Call the new period boundaries anchors.
Later we may group more periods and repeat this procedure, retaining
anchors among the old ones. In particular all products between anchors
are the original products. We impose no sorting requirement on the
new mask.

Propagate β from each anchor by the new selections. This agrees with
the prescribed β at the next anchor. The new expression is locally
reduced by enlarging to anchors. The moving root is positive at every
cut, and supported on the common letters there. Indeed it comes from
the past using (3) at the left anchor and also from the future using
(3) at the right anchor.

**At no position can the root just before its test be the simple
root of the letter.** At a selection this follows from positivity
afterwards. Suppose it happens at a skip in the interval between
anchors h,k. Inserting this letter gives the product s_{β_h} e_{hk}
by conjugation. But

    u_h e_{hk} = x_h s_{β_h} e_{hk}

has length ℓ(x_h)+1+ℓ(e_{hk}) by legality of the original upper
trajectory. Hence this is a length-additive expression with a suffix
of length 1+ℓ(e_{hk}) available inside the interval. Right greedy
removal on the entire interval from u_h e_{hk} must leave a
remainder of length at most ℓ(x_h), by
[greedy minimality in Bruhat order](../../op-invariance/notes/2026-12-15-225827-middle-of-a-long-word-sorting-bijection.md#2-two-finite-observations).
Yet by the original legality it follows exactly the original mask
and leaves u_h. This proves the assertion. In making this comparison
we use the *same ambient positions* throughout.

## 5. A strictly decreasing exchange

At a skipped position of colour s let β be the root just before it.
Suppose

    q = 2(β,α_s) > 0.

Write the selected product between distant anchors h,k as p r, with
p before the skip and r after. Then p α_s or r⁻¹ α_s must be negative
for some sufficiently long such interval.

Indeed suppose both stay positive as we enlarge the interval in both
directions. Then x_h p α_s and y_k r⁻¹ α_s are positive too. To see
the first assertion prepend enough whole periods before h to realize
the stable past suffix x_h. The preceding right-minimal factor preserves
the sign in F_h. Appending periods proves the second assertion.
The product

    (x_h p)(y_k r⁻¹)⁻¹ = x_h e_{hk} y_k⁻¹

is length additive, so x_h p and y_k r⁻¹ have no common right
inversion. But both send β to a simple root by (2),(3),(5).
The root sβ = β − q α_s is positive by §4. Each of these two
elements makes it negative: subtracting q times a distinct positive
root from a simple root gives a negative root whenever the result
is a root. This is the desired contradiction.

If r⁻¹ α_s is negative, follow α_s forward to the first selection
which reverses its sign. Just before that selection its transported
value is the simple root of the selected letter. Insert the skip
and omit that selection. The product is unchanged by conjugation.
If p α_s is negative do the same thing backwards. In either case
the new root at each cut strictly between the two positions is

    β_cut − q γ_cut,                                                 (6)

where γ_cut is the positive transport of α_s from the skip to the
cut in the indicated direction. Indeed the changed reflection acts
on β at the skip and conjugates along the intervening subword.
Outside those cuts nothing changes. The new roots are positive
by §4. Thus the sum of the coordinates drops by at least q at
*every* intervening cut. We may do any collection of these exchanges
on disjoint intervals strictly inside a common larger period and
repeat it. This gives another allowed replacement in §4.

## 6. Why the exchanges cannot continue

At each occurrence z let v_z be the coefficient of its colour in
the root just before that position. It is zero at a first occurrence
and after a last occurrence the coefficient is zero, by the support
property of §4. Between successive occurrences it is constant. Let
σz mean the next paired occurrence, using v_{σz} = 0 when absent.
Put

    g_z = v_z + v_{σz} − Σ_{z→u} b_zu v_u

using the arrows of the lifted mesh with their positive weights.
For a selection g_z = 0, and for a skip g_z = 2(β,α_z). Indeed
the current nonzero neighboring coordinates occur on chains whose
previous and next occurrences straddle z. Their next occurrences
are exactly the contributing arrow targets by mesh rotation, with
the indicated weights. The reflection formula gives the assertion.
This also explains why a term at a projective target never contributes.

Sum over the current period with N positions. Write v̄_x for the
sum of v_z over copies of vertex x. Since v̄ is supported on matched
columns, the strict inequality at 1 supplies f > 0 and ε > 0,
independent of the mask, such that

    Σ_z f_z g_z = fᵗ K(1) v̄ ≥ ε Σ_z v_z.

Here f_z repeats the weight of its vertex, and only matched columns
are evaluated. If no column is matched the common letters are empty
and there was no extra state to begin with. Let M bound the number
of positions between successive occurrences of any colour including
the later endpoint. Such a bound exists by the finite list of pair
degrees. Summing the coordinate sums of the moving root over all
cuts of the period counts each v_z at most M times. Each sum is at
least one, so

    Σ_z f_z g_z ≥ ε N/M.                                             (7)

On the other hand the coordinate sum at every cut is bounded by
the original maximum H, since we only make decreasing exchanges.
At a skip, g_z ≤ 2H. It follows from (7) that there are constants
δ,η > 0, independent of the current period, with at least ηN skips
satisfying g_z ≥ δ. For instance take δ = ε/(2M max f) and
η = δ/(2H).

Choose an exchange for each such skip in one period, translated
periodically. They have bounded length for this particular mask.
In a sufficiently large multiple of the period take the intervals
strictly inside, still accounting for at least η/2 times the number
of positions in this larger period. Select disjoint intervals by
taking a longest available one and discarding all that meet it.
Each chosen interval of length d positions covers by this discarding
rule at most 3d possible starting skips, since each discarded interval
has length at most d and intersects the chosen one. Thus the chosen
intervals have combined length at least η/6 times the larger period.
Each has d−1 ≥ d/2 intervening cuts. By (6) simultaneous exchange
reduces the **average** coordinate sum by at least δη/12. Repeating
is impossible since the average is bounded below by one. This
contradiction proves the theorem.

## 7. Consequences for the two-level transfer

For the ordinary mesh the two-level group and the projection σρ
in [the Hecke proof, §2](2026-12-16-000230-marked-hecke-trace-for-extriangulated-equidistribution.md#2-from-the-categorical-tests-to-two-levels)
keep all possible common letters at the cut. A periodic state in
that larger group also belongs to the common-letter subgroup. In the
two-level notation, after one step there is no r at a projective,
and after a second step there is no l at a projective either.
Indeed the new l's come only from the previous r's by the subword
property of projection. The stated common-letter conclusion thus
holds after two steps. Conversely the least trajectory lies in
this subgroup. The theorem gives uniqueness for the original transfer
and its reverse, also for masks repeating after several heights.

At a = −q in the deformation used in the Hecke proof one may
therefore take the ordinary trace in degree zero. Each legal loop
counts once. The degree-zero Gram pairing and finite-rank argument
of §§4–5 there prove the equality. A nilpotent recurrence for all
the unmarked coordinates is unnecessary. The restriction on meshes
is real: the argument applies strict subadditivity precisely in (7).

## Canonical implications

This resolves the fixed-state question in the marked proof. For finite
extriangulated categories the unmarked trace works, including at all
periods. The uniqueness assertion also holds on the graded meshes
of [claim 40](../CLAIMS.md#40-restriction-and-boundary-recursion-for-graded-meshes).
