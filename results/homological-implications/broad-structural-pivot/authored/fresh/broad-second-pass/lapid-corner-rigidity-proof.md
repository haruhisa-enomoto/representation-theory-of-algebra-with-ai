# Corner rigidity by an idempotent deformation

Status: proved/agent. Constructing author: `/root/fresh_candidates`.
Construction frozen: 2026-09-27T22:17:14+09:00.
The proof was developed in the twenty-first September 27 campaign. It has
not been independently audited or owner-checked.

## The exact recorded target

Erez Lapid, *A greedy open-orbit criterion for solvable algebraic group
actions, with applications to Lusztig's nilpotent varieties*,
arXiv:2608.14413v1, Conjecture 4.15, asserts:

> Suppose that Δ is rigid and Δ′ is a secluded submatrix. Then Δ′ is also
> rigid.

The existing repository record is
`threads/paper-conjecture-resolutions/LEDGER.md`, lines 377–420, together with
`notes/2026-08-20-083233-lapid-secluded-submatrix-defect-obstruction.md` in
that thread. The exact formal excerpt is also entry 169 of
`.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`.
The prior route was released unresolved. The settled index and relevant
ledger/claim searches contain no closure or current competing allocation.

The source's standing field is algebraically closed, of arbitrary
characteristic. A secluded submatrix has row set I′ and column set J′ such
that every one in a selected row also lies in a selected column, and every
one in a selected column also lies in a selected row. The proof below covers
this full field and matrix scope. It also proves a stronger structural
statement for arbitrary finite-dimensional algebras.

## General corner-defect theorem

Let A be a finite-dimensional unital algebra over an algebraically closed
field k, and let J be a nilpotent two-sided ideal of A. For x in J, put

    ad_x : A → J,       a ↦ ax − xa.

Define the generic conjugation defect

    d(A,J) = dim_k J − max_{x∈J} rank_k(ad_x).

Let e be an idempotent whose image in A/J is central, and put f = 1−e.
Then

    d(A,J) ≥ d(eAe,eJe) + d(fAf,fJf).                 (1)

In particular, if the unit group A× has a dense conjugacy orbit on J, the
unit groups (eAe)× and (fAf)× have dense conjugacy orbits on eJe and fJf,
respectively. The corner algebras have identities e and f; the zero corner
is harmless and has defect zero.

### Proof of (1)

Choose x in J at which the rank defining d(A,J) is maximal, and write
r = rank(ad_x). Centrality of e modulo J gives

    [A,e] ⊆ J.

Hence, for each scalar λ, the map

    ad_{x+λe} : A → J

is well-defined. In fixed vector-space bases its entries are polynomials in
λ. A nonzero r-by-r minor at λ=0 remains nonzero away from the finitely
many roots of its determinant. Thus we may choose λ≠0 such that, for
y=x+λe,

    rank(ad_y) ≥ r.                                  (2)

When r=0 the inequality holds for every λ, so any nonzero choice suffices.

We next replace y by a conjugate commuting with e. Choose N with J^N=0.
Since y modulo J is λe, the element y(y−λ·1) belongs to J. Therefore

    y^N(y−λ·1)^N = 0.

The polynomials t^N and (t−λ)^N are coprime. By the Chinese remainder
theorem there exists a polynomial p(t) with

    p(t) ≡ 0 modulo t^N,
    p(t) ≡ 1 modulo (t−λ)^N.

Set e′=p(y). The congruences imply that p²−p is divisible by
t^N(t−λ)^N, so e′ is an idempotent. It commutes with y, being a polynomial
in y. Moreover

    e′ modulo J = p(λe) = e.

This idempotent can be conjugated to e explicitly. Put

    u = e′e + (1−e′)(1−e).

We have u≡1 modulo J, so u is a unit because J is nilpotent. Direct
multiplication gives e′u=ue. Consequently

    z = u⁻¹yu

commutes with e. Conjugation by u preserves J and the rank of the
commutator map. Since u≡1 modulo J, we also have z≡λe modulo J. Thus

    z = λe + z_e + z_f,
    z_e ∈ eJe,       z_f ∈ fJf.                       (3)

Consider the Peirce vector-space decompositions

    A = eAe ⊕ eAf ⊕ fAe ⊕ fAf,
    J = eJe ⊕ eJf ⊕ fJe ⊕ fJf.

Since z commutes with e, its commutator map preserves the four Peirce
positions. On eAe its value is ad_{z_e}; the scalar term λe commutes with
eAe. On fAf its value is ad_{z_f}. The two cross-position images have
dimension at most dim(eJf)+dim(fJe). It follows that

    dim J − rank(ad_z)
      ≥ [dim eJe − rank(ad_{z_e}:eAe→eJe)]
        + [dim fJf − rank(ad_{z_f}:fAf→fJf)]
      ≥ d(eAe,eJe) + d(fAf,fJf).                    (4)

Combining (2), invariance under conjugation, and (4), we obtain

    d(A,J) = dim J − r
            ≥ dim J − rank(ad_y)
            = dim J − rank(ad_z)
            ≥ d(eAe,eJe) + d(fAf,fJf).

This proves (1). The argument uses no restriction on the characteristic.

### Passage between defect and dense orbits

The unit group A× is a nonempty Zariski-open subset of the affine space A,
and is therefore smooth and connected. For x in J its stabilizer is

    (A×)_x = {a∈A : ax=xa} ∩ A×.

It is a nonempty open subset of the linear centralizer subspace, hence
smooth in every characteristic. The dimension of the conjugation orbit is
therefore

    dim(A×·x) = dim A − dim ker(ad_x) = rank(ad_x).

Every orbit is locally closed. Since J is irreducible, an orbit has
dimension dim J exactly when it is dense (and then open) in J. Thus
d(A,J)=0 is equivalent to existence of a dense orbit. The same argument
applies to both corners. Their defects are nonnegative, so (1) proves the
claimed inheritance.

## Application to Lapid's incidence matrices

Let P be the set of ones of Δ. Write the coordinates of a one i as
(a_i,b_i). As in the source, define

    i ≤_w j  iff  a_i≤a_j and b_i≤b_j,
    i <_s j  iff  a_i<a_j and b_i<b_j.

Inside matrices indexed by P, define

    A_Δ = span_k{E_ij : i≤_w j},
    J_Δ = span_k{E_ij : i<_s j}.

The first space is an incidence algebra. The second is a two-sided ideal:
concatenating a weak coordinate comparison with a strict one is strict in
both coordinates. It is nilpotent because each of its matrix units strictly
increases both coordinates. Lapid identifies rigidity of Δ with existence
of a dense conjugation orbit of A_Δ× on J_Δ.

Let P′ be the ones lying in the secluded submatrix Δ′ and let

    e = Σ_{i∈P′} E_ii,       f = 1−e.

If i∈P′ and j∉P′, seclusion says that their row coordinates are distinct
and their column coordinates are distinct. Therefore any weak comparison
between them is strict in both coordinates. The same holds with the two
indices reversed. Hence

    eA_Δf = eJ_Δf,       fA_Δe = fJ_Δe.

Equivalently, e is central modulo J_Δ. The corner pair is precisely the
pair for the secluded submatrix, with inherited coordinate orders:

    (eA_Δe,eJ_Δe) ≅ (A_Δ′,J_Δ′).

If Δ is rigid, d(A_Δ,J_Δ)=0. Applying (1) shows
d(A_Δ′,J_Δ′)=0, so Δ′ is rigid. This proves the exact recorded
Conjecture 4.15 over every algebraically closed field.

In fact, the complementary union of row-column components is rigid too.
Iterating (1) over the row-column connected components gives the stronger
defect bound

    d(Δ) ≥ Σ_C d(Δ_C),

where Δ_C ranges over those components and d denotes the source's generic
commutator-rank defect.

## Source locators and provenance

The local versioned source is
`references/items/arxiv/2608.14413v1/source/Mygreedy140826final.tex`.

- Standing algebraically closed field, arbitrary characteristic: lines
  224–227.
- Weak and strict coordinate comparisons, incidence algebra, two-sided
  ideal, conjugation action, and dense-orbit rigidity equivalence: lines
  1055–1085.
- Commutator matrix and orbit dimension: lines 1115–1132.
- Seclusion and the formally labelled conjecture: lines 1419–1427.

The earlier repository note supplies the released route and the proposed
defect-sum inequality as provenance, not a proof dependency. Its direct
attempt to choose an idempotent commuting with the original x is not used.
The new step here is the deformation x+λe followed by a spectral idempotent
and explicit conjugation. The proof of the general inequality is complete
above and is independent of the prior finite screens.

Current-version and forward-citation eligibility screening is assigned to
`/root`; no publication-priority assertion is made by this mathematical note.
The mathematical theorem and exact source specialization are complete,
subject to that separate eligibility report.

After the proof above had been written and hashed, `/root` reported a
potential exact prior resolution in Lapid–Shusterman arXiv:2609.06601v1,
whose abstract mentions hereditary rigidity for multisegment decompositions
with disjoint extreme points. The constructing author has not inspected or
used that paper's proof. If the source match is confirmed, the selected
conjecture is ineligible as a new campaign resolution; the present argument
remains an independently obtained agent proof, with no novelty claim.

No numerical experiment or algebra/module computation was used. No QPA
certificate is required for this symbolic proof. This scratch note is the
only result artifact authored here; there are no data outputs, canonical
edits, commits, or manuscript edits.
