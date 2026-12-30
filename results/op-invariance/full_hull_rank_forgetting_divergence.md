# Rank-forgetting full-hull divergence/common-core audit

Date: 2026-07-15T12:42:30+09:00

Command: `uv run python experiments/op-invariance/full_hull_rank_forgetting_divergence.py`

Conventions: A is a basic finite-dimensional representation-finite k-algebra and all modules are right modules; n=|ind A|. A subset C is quotient-closed when ind Fac(add C)=C, using quotients of direct sums, not merely of individual members; submodule closure is dual. R_Q(A;q)=sum_(C in L_Q)q^|C| and R_S(A)=R_Q(A^op). Here k=GF(2), indices and masks are zero-based, Omega=ind B-Inj B, c(R)=Fac(Inj B union R) intersect Omega, and d(R)=tau(Sub(Proj B union tau^-R) minus Proj B).

Scope: The five long-approximation control records and seven active-defect control records over GF(2). A3 fork/zigzag, lollipop, and commutative diamond/square occur in both source pipelines, so the twelve records represent nine algebra configurations. This is a fixed mechanism battery, not a census.

## Outcome

The full-hull quotient has an exact signed-divergence formula.  If
`H(R)=(cR,dR)`, its contribution is

```text
delta(H) = 1[cR subset dR] - 1[dR subset cR].
```

Summing `delta(H)` over realized rank-free hulls is exactly the Q-boundary
count minus the S-boundary count.  Alternating the two closure operators gives
the least common fixed point `j(R)=(c join d)(R)`.  Thus the weak defect splits
canonically into common-core fibers.  For a common fixed point `K`, let

```text
a_Q(K) = #{R: cR=R and jR=K},
a_S(K) = #{R: dR=R and jR=K}.
```

Then the defect is `sum_K(a_Q(K)-a_S(K))`.  Equivalently, with
`N_Q(K)=#{R: cR=R, R subset K}` and the analogous `N_S`, zeta/Mobius
inversion on the poset of common fixed points gives

```text
N_epsilon(K) = sum_(L subset K) a_epsilon(L).
```

So fiberwise common-core balance is equivalent to the cumulative identities
`N_Q(K)=N_S(K)` for every common core.  This family is a sufficient refinement
of weak OP, not a consequence of the unrefined equality: at the maximal core
`K=Omega` its member is exactly the weak boundary identity, while the smaller
cores impose additional local identities.

The cumulative terms have a concrete categorical interpretation.  Put
`I_K=Inj B union K` and `P_K=Proj B union tau^-K`.  The matrix-image lemma
gives

```text
N_Q(K) = |[Fac(Inj B), I_K] in ImCl(B)|,
N_S(K) = |[Sub(Proj B), P_K] in ImCl(B)|.
```

Because `K` is common fixed, both top walls are image-closed and the relative
exact structure `E_K` is hereditary.  Its classical one-tilting bridge
`Hom_B(P_K,I_K)` therefore links the two tops.  This interval/tilting form is
the live tool-bearing statement: prove equality of the two truncated
image-closed intervals, rather than construct a raw boundary-state bijection.

| source | case | hereditary | hulls | Q | S | common | defect | core fails | rank fails | absorption Q/S | missing swaps | cross collisions Q/S |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| long_approximation_pivot_audit | asymmetric_nakayama | 11 | 10 | 6 | 6 | 3 | 0 | 0 | 0 | 0/0 | 7 | 3/3 |
| long_approximation_pivot_audit | commutative_diamond | 70 | 69 | 24 | 24 | 4 | 0 | 0 | 0 | 0/0 | 65 | 4/4 |
| long_approximation_pivot_audit | targeted_a3_line | 7 | 7 | 6 | 6 | 5 | 0 | 0 | 0 | 0/0 | 2 | 1/1 |
| long_approximation_pivot_audit | targeted_a3_fork | 8 | 8 | 8 | 8 | 8 | 0 | 0 | 0 | 0/0 | 0 | 0/0 |
| long_approximation_pivot_audit | targeted_lollipop | 16 | 12 | 6 | 6 | 2 | 0 | 0 | 0 | 0/0 | 10 | 2/2 |
| active_defect_corner_exchange_probe | A3_zigzag | 8 | 8 | 8 | 8 | 8 | 0 | 0 | 0 | 0/0 | 0 | 0/0 |
| active_defect_corner_exchange_probe | D4_hereditary | 162 | 162 | 104 | 104 | 77 | 0 | 0 | 0 | 0/0 | 85 | 13/13 |
| active_defect_corner_exchange_probe | lollipop_r3 | 16 | 12 | 6 | 6 | 2 | 0 | 0 | 0 | 0/0 | 10 | 2/2 |
| active_defect_corner_exchange_probe | comm_square | 70 | 69 | 24 | 24 | 4 | 0 | 0 | 0 | 0/0 | 65 | 4/4 |
| active_defect_corner_exchange_probe | crossing | 114 | 105 | 24 | 24 | 2 | 0 | 0 | 0 | 0/0 | 103 | 2/2 |
| active_defect_corner_exchange_probe | loop_two_exits | 133 | 90 | 52 | 52 | 25 | 0 | 0 | 0 | 0/0 | 65 | 21/21 |
| active_defect_corner_exchange_probe | star_tail | 254 | 228 | 104 | 104 | 41 | 0 | 0 | 0 | 0/0 | 187 | 41/41 |

In this exact fixed battery, common-core counts and even their rank profiles
balance in every record.  The rank refinement is only computational evidence
and is as strong as graded OP; the ungraded cumulative form is the useful weak
OP target.  One-step cross absorption also survives the battery.  Since every
closure fixed point is automatically hereditary, this verifies the stronger
coordinate closure commutation `cd=dc` on the whole Boolean coordinate ground
in each fixed control.  This is computational evidence for a reusable
module-theoretic commutation lemma, not yet a universal proof.  The individual
cross maps are nevertheless not bijections.

## Certified obstructions

- Hull-coordinate swap already fails in `asymmetric_nakayama`: the realized pair `(64,192)` has delta `1`, while its swapped pair `[192, 64]` is absent.
- Raw one-step cross closure is noninjective in `asymmetric_nakayama`: d on Q-fixed states sends the distinct states `[64, 192]` to `192`.
- The common coordinate core is not the ordinary annihilator/bi-closure core.  In `A3_zigzag`, coordinate core `1` has distinct walls `57` and `39`; the core and both walls fail ordinary bi-closure.

Consequently neither swapping `(cR,dR)` nor using the raw cross-closure map is
a valid general involution mechanism, even on these small controls.  Any proof
through common cores must compare whole predecessor fibers, for example via the
cumulative/Mobius identities, rather than pair individual hulls or boundary
states by those naive maps.

The coordinate common core also differs from ledger row 11's annihilator
core.  Row 11 applies ordinary Fac and Sub closure to the same subset of
`ind B`; here `c` adjoins the injective wall, whereas `d` first transports by
`tau^-` and adjoins the projective wall.  A common fixed coordinate state
therefore specifies a hereditary relative exact structure with two separately
closed walls, not generally a subcategory `mod(B/I)`.  Accordingly the
cumulative equality is not literally weak OP for a factor `B/I`; its possible
new tool is restriction to a bi-boundary exact structure and the associated
one-tilting bridge between its projective and injective walls.

## Source integrity

- `data/op-invariance/long_approximation_pivot_audit.json`: `38f883d16c3a578d3259d951514512a678dddb3db2ea93ae2d65e80fac55ffd0`
- `data/op-invariance/active_defect_corner_exchange_probe.json`: `b42150396d3568e56745a113eb36a9c8794205c5d196383464e5aa05a16c8f37`
- `data/op-invariance/full_hull_top_boundary_discriminator.json`: `56e24d3d791e7a4fb5aea50655a3bebdf0d45b2b4a12577259a8e0dc8afdfd2d`
