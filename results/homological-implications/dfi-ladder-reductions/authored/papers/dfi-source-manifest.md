# DFI Conjecture 4.7: source and interface manifest

Assembled by `/root/paper_candidates`, 2026-09-27, from existing repository
acquisitions and author-supplied interfaces. This is source/notation assembly,
not an independent audit of the constructing mathematical arguments. No new
external target discovery, network source acquisition, or provider query was
performed for this manifest.

## Pre-existing target and exact selected scope

The target was already recorded in

`.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`,

at zero-based list entry **5** (the sixth entry), lines90--98, id
`1508.06287v2`. The entry names *Computing global dimension of endomorphism
rings via ladders*, points to the existing local TeX, and preserves the
formal Conjecture beginning at source line947. Thus selection satisfies the
owner's repository-recorded-target restriction; no external discovery was
needed. The twentieth-campaign eligibility note records targeted internal
searches finding no prior closure or separate allocation; root maintains
current canonical ownership and exclusions.

The recorded conjecture is Doherty--Faber--Ingalls, **Conjecture 4.7**:
for a curve singularity R of type D_n, n>=14, its global spectrum is
{1,2,3,4,5}. Here the global spectrum consists of the finite global dimensions
of End_R(M) for nonzero finitely generated maximal Cohen--Macaulay modules M.
The selected field/ring scope is

    R=C[[x,y]]/(y(x^2+y^(n-2))),  n>=14.

This is a substantive complete-local noetherian representation-theory
specialization. The task is the full equality on this scope, not merely an
implication or a finite range of n.

## Versioned primary source and corrected induction bases

Authors: Brandon Doherty, Eleonore Faber, Colin Ingalls.
Title: *Computing global dimension of endomorphism rings via ladders*.
Published DOI: `10.1016/j.jalgebra.2016.03.020`.

Versioned original archive:
`references/items/arxiv/1508.06287v2/original/source.tex.gz`.
Prepared TeX:
`references/items/arxiv/1508.06287v2/source/arxiv-source.tex`.

The same-day twentieth-campaign official-page screen recorded v2 dated
2015-10-02 as the latest arXiv version. Its comment explicitly records a
Sage-code correction and changed computational results. This manifest
reuses that check; it does not claim a second live version query.

| Source item | Exact local locator | Relevant content |
|---|---|---|
| Theorem4.6, label `Thm:globalspecsimple` | TeX932--945 | corrected small ADE spectra and inclusion {1,...,5} for every D_n, n>=14 |
| Conjecture4.7 | TeX947--949 | global-spectrum equality for all D_n, n>=14 |
| Program description | TeX951ff; initialization/negative and selected terms971--984 | unit source, translation, formal zero, ladder kernel bookkeeping |
| Ladder theorem, Theorem3.9 | label `Thm:ladder`, TeX597--626 | approximation/almost-split construction under stated termination conditions |
| Overring lemma, Lemma5.2 | label `Lem:gsOverring`, TeX1332--1337 | CM overring modules have the same endomorphism ring; spectrum inclusion |
| Odd D_n overring example | label `Ex:Dnodd`, TeX1442--1500 | indecomposable ranks, X_i ring types, and exact module lists |
| Even D_n overring example | label `Ex:Dneven`, TeX1507--1585 | corresponding even lists and terminal modules |

The corrected bases must be stated accurately:

- D_4 and D_5 have global spectrum **{1,2,3,4}**.
- D_n for **6<=n<=13** have global spectrum **{1,2,3,4,5}**.
- Consequently every D_n with 4<=n<=13 has finite-global-dimension upper
  bound5, while an induction stepping n to n-2 can use D_12 and D_13 as
  its two starting cases.
- Theorem4.6 already gives **{1,...,5} subset gs(D_n)** for n>=14. The new
  constructing work is the uniform upper bound.

The small-rank equalities are literature inputs from the source authors'
corrected exhaustive Sage calculation. They are not a new certificate or an
independently repeated computation by this strand. The superseded v1 code
results are not used as bases.

## Accepted manuscript comparison and access limits

The twentieth-campaign strand acquired the White Rose accepted manuscript,
dated **2016-03-04** and marked **Accepted Version**, from

`https://eprints.whiterose.ac.uk/132503/7/DoFI-revision-2-no-colors.pdf`.

Original retained at
`references/items/papers/doherty-faber-ingalls-ladders-accepted/original/accepted.pdf`.
Repository-prepared text for PDF pages20--25:
`references/derived/text/doherty-faber-ingalls-ladders-accepted.txt`.

PDF page22 (printed page21) contains Theorem4.6 and Conjecture4.7;
the prepared text has the conjecture at line157. It retains the same
conjecture and the corrected D_4,D_5 / D_6--D_13 split above. This is an
accepted-author-manuscript comparison. Neither the earlier source screen
nor this manifest asserts access to the publisher-formatted final PDF.

The printed Sage URL `http://kappa.math.unb.ca/research/brandoncode.html`
was inaccessible in the twentieth-campaign screen: HTTP/HTTPS could not
route to the host, and a guessed math.unb.ca mirror had a certificate-host
mismatch. The original program was not acquired. No permission bypass or
substitution of a guessed program is asserted.

## Yoshino primary AR data and sign conventions

Primary dependency: Yoshino, *Cohen--Macaulay Modules over Cohen--Macaulay
Rings*, Chapter9, sections9.11--9.12, printed pages77--79 (PDF87--89).
Original local book:

`[local literature archive: y/yoshino/Cohen-Macaulay-modules-over-Cohen-Macaulay-rings.pdf]`.

Repository-prepared text:
`references/derived/text/yoshino-cohen-macaulay-1990-dn.txt`.
Existing rendered diagram pages:

- `.research-scratch/homological-implications/2026-09-27-twentieth-campaign/homological/yoshino-pages/Cohen-Macaulay-modules-over-Cohen-Macaulay-rings_p88.png`;
- the same directory's `Cohen-Macaulay-modules-over-Cohen-Macaulay-rings_p89.png`.

The twentieth-campaign source handoff records the following notation.
Theta is the middle term of the right AR sequence; tau is its first term.
Nonprojective pairs include A/B, M_j/N_j and X_j/Y_j. Boundary conventions
are M_0=B, N_0=A direct-sum R, and X_0=Y_0=R. The projective R uses the
fundamental sequence, theta R=Y_1 and tau R=0. DFI's augmented implementation
adds a formal zero O with tau O=R; O is always discarded, never a real
indecomposable source or summand.

For n=2m+3 odd, the terminal X_(m+1)=Y_(m+1) is tau-fixed. For n=2m+4
even, M_(m+1)=D_+ direct-sum D_- and N_(m+1)=C_+ direct-sum C_-.
Yoshino printed79 Figure9.12.1 and the displayed matrix factorizations
pair C_+ with D_+ and C_- with D_- in **Yoshino's signs**. The existing
page89 image was visually consulted for this notation assembly.

**Do not silently identify signs across the two sources.** DFI's literal
rank table at TeX1558--1561 gives C_+=(1,0,1), C_-=(1,1,0),
D_+=(0,0,1), D_-=(0,1,0). Fresh's constructing rank note explicitly
separates this rank-sign convention from actual tau arms: in those table
signs the complementary rank pairs are (C_+,D_-) and (C_-,D_+).
The generic fork proofs therefore use neutral arm labels (C_i,D_i) defined
by tau and their incidence, not an assumed equality of printed plus signs.
This distinction is already preserved in
`../fresh/even-fork-rank-patterns.md`; this manifest does not recheck its
lattice argument. Label-independent selected rank subsets remain the
appropriate input when translating that note.

The other literal rank types used there are

    A:(1,0,0), R/X_i/Y_i:(1,1,1),
    B/M_i:(0,1,1), N_i:(2,1,1).

These are source data, and the rank obstruction is only a necessary
condition under its separately stated support hypotheses.

## Reused same-day forward-citation screen

The completed screen belongs to
`.research-scratch/homological-implications/2026-09-27-twentieth-campaign/homological/eligibility.md`.
Raw provider response:
`.research-scratch/homological-implications/2026-09-27-twentieth-campaign/homological/dfi-citations.json`.

Original invocation:

    uv run python tools/reference_citations.py arxiv:1508.06287v2 --json

Provider identities match the paper's title/authors and arXiv/DOI:

| Provider | Resolved identity | Reported / retrieved | Pagination |
|---|---|---:|---|
| Semantic Scholar | 21ee81ed9cd38eb60b70f7e2612f1e5cb70bdde5 | 8 / 8 | complete, one page |
| OpenAlex | W1898557018 | 1 / 1 | complete, one page |

Deduplication gives six records. The same-day constructing source strand
screened their current primary versions and relevant contexts:

| Record | Screened version | Relevant scope recorded by source screener |
|---|---|---|
| Malter, conic modules/NCR | 2603.23945v1 | minimal approximation theory; no D_n spectrum closure |
| Flores, G-groups with cluster tilting objects | 1509.02978v5 | Morita reduction and CM classifications |
| Faber, trace ideals and normalization chains | 1901.04766v2 | cites Theorem4.6; dimensions1,2,3, no uniform D_n upper bound |
| Buchweitz--Faber--Ingalls, reflection-group McKay | 1709.04218v3 | center of endomorphism ring result |
| Buchweitz--Faber--Ingalls, discriminant resolutions | 1702.00791v2 | background citation, no matching spectrum theorem |
| Dao--Faber--Ingalls, prior global-spectrum paper | 1401.3000v3 | earlier Artin/surface work and anticipated follow-up |

All six versions were preserved in `references/items/arxiv/`. The earlier
focused public searches found the original/accepted paper but no matching
resolution. Provider completeness means pagination completeness for the
resolved records; it does not mean complete coverage of all mathematics.
This is a bounded current-progress/prior-resolution screen, not an exhaustive
priority certification. It is reused unchanged because it was performed on
the same date; no new provider request was made for this manifest.

## Authored algebraic interface supplied for final assembly

`dfi-left-overring-reduction.md`, SHA256
`82a84d2334d3fb028cb3b296807e3a2fdda0012857601fb026b83010274941ad`,
contains this strand's complete constructing proof, without independent audit:

1. If R and X_1 are absent from M, all maps M->X_1 land in rad(X_1), and
   rad(X_1) is A direct-sum M_1. Thus Hom(M,X_1) is Hom(M,A) direct-sum
   Hom(M,M_1), with the corresponding direct-sum identity for minimal
   relative approximation kernels when those exist.
2. If **R,B,X_1,Y_1,N_1** are absent from M, the exact source lists1498 and
   1573 with i=2 put every summand over X_2. Its ring type A_(n-5) wedge L
   is also the type of the first overring of D_(n-2). Restricting the
   transported module gives a CM module M' over D_(n-2) and a ring
   isomorphism End_D_n(M) ~= End_D_(n-2)(M'). Global dimension is preserved
   exactly. A and M_1 are allowed as summands in this reduction.

The proof supplies the CM restriction and endomorphism equality; it does
not assert a global bound for selections outside those exclusions. It
handles the physical-left all-free-two-columns case independently of the
opposite boundary and is suitable for n-to-n-2 induction using the corrected
small bases above.

The same author has supplied `dfi-cd-wall-interface.md`, SHA256
`e4197a31734e2b442b53aab10119cce9c1382711ee3f28eb120b5575d17c96a2`:
with a full selected ordinary wall, no selected intervening vertices, and
right fork C_1,D_2 selected, every original tail/free-fork source has zero
unselected kernel; physical selected kernel lies in add(C_1,D_2), and the
middle lies in add(the two wall vertices,C_1,D_2). Initial fork impulses
are included. This clarifies the already-authored CD transfer and does not
review the subsequent CN Hom-dimension proof.

## Frozen artifact fingerprints

| Artifact | SHA256 |
|---|---|
| ninth-campaign target JSON | 934fad75f30037e0a9a89a8bd8494e2a2eb94224c541cad2d345ef8a3665a3fb |
| arXiv v2 TeX | 5c5719697a631bc9adf7ff84a4282d3a785018476f122f9acc430d59f680bf12 |
| accepted PDF | 6b864bf8ec58d8d7247499bdaafbdff731301355de247ed552a900eeea86e15e |
| accepted prepared text | 3f85f7fb44b3ba0d69934b1cbc8e13d0425cf6ffd4660e1eb2597e141842ae81 |
| Yoshino prepared text | b2615dc15b1dd65f78cc99922aa0d3d20c0684118273b5ef34624852b4b570d1 |
| reused citation JSON | a73a0b59457dd8bdf54930d613ae10eaf4786d6466dfd1beed21bef9d1ce796b |
| reused eligibility note | bef51f863e674eebcd88b28273907f5eabe6441b2fcd5f19ad2e8c17c364189e |

No data/ artifact, canonical edit, mathematical audit, or new computational
certificate was produced by this source-manifest task.
