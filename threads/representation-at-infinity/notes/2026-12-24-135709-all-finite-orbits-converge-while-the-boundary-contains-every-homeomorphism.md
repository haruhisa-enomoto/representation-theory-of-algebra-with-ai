# Every individual orbit can converge while the boundary contains every homeomorphism

Date: 2026-12-24T13:57:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a distinction between following one finite module
and first taking a limit of finite modules. It occurs on
symmetric algebras. It also distinguishes exact counterexamples
from asymptotic vanishing on the very same construction.

For projective-free modules M write h_M for the outgoing
profile Y↦dim Hom(M,Y)/|M| where |−| denotes dimension.
Take the pointwise closed cone of their nonnegative multiples.
We use the [two continuous linear functionals a,b and residual
face ℱ](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md#1-statement) for the operation of
adding loops. In this note use B for a block size and λ>B
for the size factor at the expanding fixed point.

## 1. The phenomenon

Over each field there is a connected symmetric algebra R with
the following properties.

* **Every** nonprojective has h_{ΩⁿM}→h₊ as n→+∞ and
  h_{Ω^{−n}M}→h₋, with the same two limits independent of
  M. Every pair of nonprojectives has

      λ^{−i} dim Ext^i_R(M,N) → a(M)b(N)/a(T) > 0

  for a marked simple T. In particular there is no
  nonprojective with eventually zero self-Ext.
* In the boundary obtained using escaping **indecomposables**,
  normalized syzygy on ℱ nevertheless contains a copy of every
  compact metric homeomorphism. No nonzero profile of a finite
  projective-free module is in ℱ. Thus no one finite module's
  sequence has those dynamics as its limit set.
* More precisely one can use absolutely indecomposable modules
  M_n with |M_n|/B^n tending to a positive constant, and
  surjections M_{n+1}→Ω M_n whose kernel dimensions divided
  by |M_{n+1}| tend to zero exponentially. At suitable times
  n_j and every fixed integer offset p,

      h_{M_{n_j+p}} → Φ(τ^p μ),

  with Φ an affine embedding of the probability measures on
  the binary array space {0,1}^{ℤ²}, and τ the horizontal
  shift on measures. This holds for every μ with its own
  choice of n_j. The normalized dimension vectors converge
  along the entire sequence.
* For each i≥0 and **every** m≥0,

      dim Extⁱ_R(M_n,M_m) / (|M_n| |M_m|) ≤ C_i θ^n,                    (1)

  where i=0 means stable Hom, and 0<θ<1. The constants may
  depend on the construction and on i, not on m,n. Thus this
  sequence can approximate the homological vanishings on
  any finite range at once, even with mixed terms.

In fact we construct **one family** with either this behavior
or an exact orbit as in the [single-orbit theorem](2026-12-24-135038-one-orbit-with-universal-forward-limits-and-a-unique-backward-limit.md).
It is undecidable on the family which occurs. In both cases
the same residual-face conclusion holds. In the exact case
M_n=ΩⁿU for one simple U and its orbit gives all
indecomposable nonprojective counterexamples to Tachikawa II.
The size estimates and (1) still hold. Thus even these
strong numerical features alone do not force an exact
counterexample.

## 2. Let the program print each label at most once

Use [the fixed resolution for an enumerable list](2026-12-24-132039-a-fixed-resolution-with-any-enumerable-list-of-tensor-obstructions.md)
and [the finite initial tuple with universal limits](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md)
together. In the former algorithm retain a list of the labels
already printed and never print a duplicate. Use a finite
program interleaving these two tasks. For example between
successive finite rounds of the universal construction run
another finite stage simulating the first s machines for s
steps. Print their newly witnessed halts and resume the
universal construction, letting each print take its own
finite preparation time. One can use any other enumeration
by simulating a finite number of steps at a time. Keep the
print output register x₁ zero except for the indicated
single steps and in particular at times 0 and 1.

The two procedures use the same polynomial rule on a larger
finite set of registers. The binary cells used to prepare
a print are cleared before the universal scan, leaving only
identity factors on the old spaces. The additional counters
and records on the tape are outside the growing blank interval
and the isolated marker in [§§4–5 of the universal
construction](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md#4-the-selected-times).
That proof allows arbitrary tape contents there. The extra
control states and the print outputs are zero on the scans.
Hence the simultaneous limiting assertion for **all** fixed
matrix tests still holds.

Use the resulting H with three simple modules, its first
simple N and right test Y(L) for an invertible parameter
matrix L. Its chosen block size B may be multiplied by any
integer as in the implementation. The fixed matrix L has
only finitely many eigenvalues and so matches only finitely
many of the distinct printed labels, by the choice of labels
over the prime field. Thus

    Y(L) ⊗ᴸ_H N has finite total cohomology                             (2)

in **both** cases. It is zero exactly in the nonmatching
case. Notice that detection of the **first** nonzero tensor
is unchanged by suppression of duplicates. For a single
example under the first two bullets one may just print one
specified label and use its matching parameter.

## 3. The algebra and the almost exact resolution

We give the notation explicitly to distinguish the three
extensions. Take K with one-dimensional injective simple S
of infinite grade as in the [one-sink construction](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#2-three-rows-testing-finite-projective-dimension).
Use B large enough that for some 1<ρ<B the dimensions of
the minimal projectives of S and their regular duals are
O(ρ^n) and B>dim K. Set

    A₀=K⊗H,        U=S⊠N,       Z_n=Ωⁿ_{A₀} U.

Write P_n for the minimal resolution of U over A₀. Use the
sink, ideal extension and symmetric trivial extension of
[the decision family](2026-12-24-133417-undecidability-of-both-tachikawa-conditions-and-of-nakayama.md#1-the-algebras-and-their-tests),
with one final loop operation:

    A=(A₀,0; V,k)          with old idempotent e and sink c,
    p the vertex of U,     q=1−p,
    F=(Aq ⊗ₖ qA)^l,      E=A ⋉ F,        Γ=E ⋉ DE,
    R=Γ with r loops added at c by the trace-dual product.

Here D denotes k-duality, V is exactly the row from §2
of the one-sink construction including its two extra
summands, l≥100000 (dim A)^10, and r≥100 (dim Γ)² may be
increased so that λ>B. The loop hypothesis holds by the
same c-to-c classes in F used in
[§3 of the single-orbit theorem](2026-12-24-135038-one-orbit-with-universal-forward-limits-and-a-unique-backward-limit.md#3-a-last-modification-at-the-sink-label).
The letter T denotes the simple at c. Only the finite
parameter L is needed to determine all the tables, with
the fixed data hardwired.

Set

    Q_n=Re ⊗_{A₀} P_n,              M_n=Re ⊗_{A₀} Z_n.

Thus M_n=coker(Q_{n+1}→Q_n). These are projectives Q_n
with radical differentials. They have the original labels
and in particular no Rc. As a right A₀-module Re is Γe
since the new loops are supported on c. We claim

    |H_n(Q)| = O(ρ^n)            for n≥1.                              (3)

To see this, the A-part Ae gives the unchanged old resolution
and the tensor by V. Among the summands in V only
K₀ ⊠ Y(L) can have nonzero tensor cohomology with U,
where K₀=K/rad K. By (2) its contribution is O(ρ^n)
using the resolution over K. Also Fe consists of copies
of qAe, so contributes at most the same order. On the
remaining summands DAe and (DF)e the tensors are acyclic.
Indeed the dual of each right A₀-module used there is
projective on the left: eA=A₀ and eAq=A₀(e−p). Now use
the full regular vanishing of U over A₀. This proves (3).
In the nonmatching case the homology is zero at all
positive degrees and M_n is precisely Ωⁿ_R U.

The projective cover Q_n→M_n gives exact sequences

    0 → H_{n+1}(Q) → M_{n+1} → Ω_R M_n → 0.                           (4)

As in [the calculation of the single-orbit sizes](2026-12-24-135038-one-orbit-with-universal-forward-limits-and-a-unique-backward-limit.md#5-why-the-forward-limits-are-still-universal),
the classes of Q_n divided by B^n in the split projective
group tend to a positive nonzero limit. This uses the two
tensor resolutions of S,N and ρ<B, exactly as for the
original forward orbit. In the contraction formula for
[M_{n+1}]/B^{n+1} there is just one extra term now,
[H_{n+1}(Q)]/B^{n+1}→0 by (3). This proves convergence of
the normalized dimensions and the asserted positive size
limit. The dimensions of the kernels in (4) have the
required exponentially small ratio.

## 4. Indecomposability and what the profiles recover

Each Z_n is absolutely indecomposable, by the stable-map
argument for syzygies of an injective simple of infinite
grade over A₀. To see this persists for M_n, the algebra
eRe has a split quotient onto A₀ with nilpotent kernel.
Indeed eRe=eΓe and one removes successively the dual ideal
and the first square-zero ideal. Adjunction gives

    End_R(M_n) ≃ Hom_{A₀}(Z_n, eRe ⊗_{A₀} Z_n)

as vector spaces, with multiplication by substitution using
multiplication in eRe. Projecting to A₀ gives a split ring
surjection to End_{A₀}(Z_n). Its kernel is nilpotent by
the multiplication rule: composing j such maps puts their
coefficients in the j-th ideal power. This works unchanged
under every field extension. Consequently M_n is absolutely
indecomposable. It is nonprojective for n≥1: reduction to
A₀ at the top of this adjunction recovers Z_n, and the
algebra projection R→A₀ takes projectives to projectives.
In fact the same argument works for n=0. The projection
kills the new loops, since the trace-dual element at c
lies in the dual ideal.

For any target J,

    Hom_R(M_n,J) ≃ Hom_{A₀}(Z_n,eJ).

Every original target occurs by the projection R→A₀.
The proof of [simultaneous normalized limits for the tensor
product](2026-12-24-122801-one-injective-simple-and-all-the-tilting-complements-on-the-other-side.md#5-reading-all-tests-with-a-controlled-error)
therefore transfers to this family, since the ratio of
module sizes now has a fixed positive limit by §3. We
obtain the asserted affine embedding Φ and simultaneous
convergence. The additive error between H_{Ω M_n} and
H_{M_{n+1}} divided by |M_n| tends to zero uniformly on
targets of size one in the Hom norm, by (4) and the bound
by a constant times kernel size times target size on the
Hom difference. Thus one normalized syzygy acts by τ
on this embedded copy and has size factor B. As the tops
of M_n have no T, every point and every translate has
zero value at T. By [the residual face formula](2026-12-24-135505-two-fixed-points-and-every-orbit-avoiding-one-vertex.md#5-the-closed-cone)
the whole copy belongs to ℱ. The sizes tend to infinity
and the modules are indecomposable, so these are boundary
points in the escaping sense. The embedding of any given
compact metric homeomorphism follows from the [separating
functions on a compact space](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md#3-from-the-shift-to-every-compact-metric-system).

## 5. All actual orbits in the matching case

If the parameter matches, (167–169) give exponential growth
of the c-multiplicity at both ends for every nonprojective
over Γ. In particular no nonprojective can eventually avoid
that label at either end. This remains true after adding
the loops to get R. Indeed a tail of projectives without
Rc restricts to exactly the same minimal tail over Γ. If
it terminates, the original module is projective. This
works on the right as well. Apply the [common-limit and
product formula](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#1-operation-and-theorem)
to prove the first bullet. There are no nonzero finite
projective-free modules in ℱ since both a and b are
strictly positive on them.

Without a match all the hypotheses of the [one-orbit
theorem](2026-12-24-135038-one-orbit-with-universal-forward-limits-and-a-unique-backward-limit.md) hold, by isolation and
the unchanged forward construction. The difference between
the two cases on this family is undecidable, since a
halting list can be used in §2.

## 6. Mixed Ext estimates

We prove (1). For i≥1 and arbitrary target J the cochain
calculation by Q starting at Q_n gives

    dim Ext^i_R(M_n,J)
       ≤ dim Ext^i_{A₀}(Z_n,eJ) + C_i ρ^n |J|.                         (5)

Indeed the tail Q_{n+•} in nonnegative homological degrees
maps to M_n. Its fibre has homology only at positive
indices j, of size O(ρ^{n+j}). In the long exact sequence
the extra term for this bound is the cohomology of maps
from that fibre in degree i−1. Only the terms with j≤i−1
can contribute, by truncation, with Ext degrees i−1−j.
Free covers bound them by the asserted error. The maps
from the projective tail itself give the first term in
(5) by adjunction.

For J=M_m, use the A₀-bimodule decomposition of eRe. Its
A₀ and DA₀ terms contribute together at most one. Indeed
over the trivial extension A₀ ⋉ DA₀ the simple U is its
own derived induction, with no positive self-Ext. The
induced Z_j are its syzygies. By adjunction the contributions
of those two terms together are exactly the corresponding
Ext between syzygies over this symmetric algebra, hence
of size at most one by the complete-resolution simple
calculation in [§4 of the classification](2026-12-24-134214-a-symmetric-algebra-with-one-orbit-of-indecomposable-counterexamples.md#4-identifying-the-category-and-its-rigid-objects).

Write q₀=e−p. The other two bimodule terms are

    eFe ≃ ( A₀ q₀ ⊗ₖ (q₀ A₀ ⊕ V) )^l,            D(eFe).

The first contributes zero to positive Ext, since the
targets are projective and Z_n has zero positive regular
Ext. In the dual term the copies of D(q₀ A₀) are injective.
The remaining copies of DV have multiplicity at most a
constant times |Z_m|, and

    dim Ext^i_{A₀}(Z_n,DV) = dim Tor^{A₀}_{n+i}(V,U) = O_i(ρ^n)

by the argument of (3). Since |Z_m|≤|M_m|, (5) proves (1)
for i≥1, using θ=ρ/B after adjusting constants.

For i=0 and n≥1 use (4). The triangle on stable modules
bounds the stable Hom from M_n to M_m by the Ext¹ from
M_{n−1} to M_m plus |H_n(Q)| |M_m|, since Ω M_{n−1}
is the quotient in (4). This gives (1) also at zero,
including n=0 by enlarging the constant. The estimates
concern fixed Ext degrees and varying source modules.
They are consistent with the large-degree product formula
for each fixed pair.
