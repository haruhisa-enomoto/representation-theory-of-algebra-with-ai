# The outfork does admit an SBD respecting the quotient partition

Date: 2026-09-26T13:53:30+09:00
Agent: codex
Status: proved/agent; correction of an inherited computational interpretation

The archived report
`archive/2026-07-11-structural-reset/agents/codex/2026-07-09-0400-sbd-transfer-recon.md`
claimed that the outfork refuted a decomposition into a quotient part and
a new part, each with its own symmetric Boolean decomposition. The
specified witness does not refute that assertion for the natural
quotient embedding. An explicit SBD below respects that partition.

The report and its associated program remain archived unchanged. This
note corrects their canonical interpretation. It does not settle a
general quotient-layer transfer theorem or reopen the excluded
Exchange-Rule campaign route.

## 1. Two different partitions

For an ideal `I`, quotient lifting is

    wide(A/I) -> wide(A),       V |-> Filt_A S(V).

Its induced image consists of wides whose **simple objects** are
annihilated by `I`; the categorical proof is in
[`2026-09-26-132006-projective-injective-rejection.md`](2026-09-26-132006-projective-injective-rejection.md),
Section 1. Its wides need not consist entirely of modules annihilated
by `I`. For example, when `I subset rad A`, the image contains
`mod A`, whose ambient simples are all annihilated by `I`.

The archived program
`archive/2026-07-11-structural-reset/scripts/python/sbd_transfer_recon.py`
uses a different partition. Lines 37--48 load `L.W` as sets of
indecomposable **members** of wides, and lines 180--186 mark a wide
old exactly when its member set contains no new brick. Thus even
`mod A` is excluded from its old part when a brick is affected.
That part is not the quotient's induced wide subposet.

There is a second verification mismatch. Lines 74--111 enumerate
only Boolean **full intervals** of the wide lattice. The project's
SBD convention permits Boolean subposets. In a non-Boolean bounded
wide lattice, a full-interval-only search cannot cover rank zero
by a symmetric block: its only possible upper endpoint is the top,
and that whole interval is not Boolean. The stated script therefore
does not certify the broader SBD conclusions claimed in the report.

No new run of the archived applet script is used here. These are
direct source inspections, and the witness below is checked
mathematically.

## 2. The outfork and its semibricks

Over any field let

    1 --alpha--> 2 --beta--> 3,
                   --gamma-> 4,       alpha beta=alpha gamma=0.

The eight indecomposables are

    S_1,S_2,S_3,S_4, a=12, b=23, c=24, f=234,

all thin with identity arrows inside their supports. They are bricks.
The all-field decomposition proof is recorded in
[`2026-09-26-121200-filtered-newton-restrictions.md`](2026-09-26-121200-filtered-newton-restrictions.md),
Section 3. In brief, the relation separates the incoming image at
vertex 2 from its outgoing part; the remaining outward two-arm
fork is classified by elementary kernel and image decompositions.

Among the nonsimple modules, the nonempty semibricks are exactly

    {a}, {b}, {c}, {f}, {b,c}.

Their ambient-simple partners are respectively

    {S_3,S_4}, {S_1,S_4}, {S_1,S_3}, {S_1}, {S_1}.

These Hom calculations use only zero or identity arrows and are
valid over every field. They classify all 32 semibricks, hence
all wides.

Take `I=(gamma)`. The affected bricks are exactly `c,f`.
The quotient part is therefore given by semibricks using only
`S_1,...,S_4,a,b`. Write every wide below by its simple semibrick.

## 3. Five explicit symmetric Boolean blocks

First take the 16-member Boolean block consisting of all subsets
of `{S_1,S_2,S_3,S_4}`. Two further four-member blocks in the
quotient part are

    {a}, {a,S_3}, {a,S_4}, {a,S_3,S_4};
    {b}, {b,S_1}, {b,S_4}, {b,S_1,S_4}.

Both are Boolean diamonds under simple-set inclusion. These three
blocks partition the 24-member quotient part.

The eight new members split into two more diamonds:

    {f}, {f,S_1}, {c,S_3}, {c,S_1,S_3};                 (A)
    {c}, {c,S_1}, {b,c}, {b,c,S_1}.                     (B)

In each displayed diamond the first element is the bottom, the
middle two have rank two, and the last is the top. Diamond (B)
uses simple-set inclusion throughout. For (A), the additional
containment follows from the short exact sequence

    0 -> S_3 -> f -> c -> 0.

Thus `Filt(f) subset Filt(c,S_3)` and adjoining `S_1` gives
the other needed containment. The two distinct middle elements
have equal rank, so they are incomparable. Each four-member
subposet is therefore an induced Boolean diamond of ranks
1,2,3, symmetric about global rank two.

The semibrick list in Section 2 proves that these five blocks
are disjoint and exhaustive. Hence this is an all-field SBD

    wide(A) = B_4 disjoint-union 4 B_2

which preserves the natural old/new quotient partition. In
particular, both parts in that partition have their own SBD.

The positive statement that simple-set adjunction alone is
insufficient still holds. The brick `f` has only `S_1` as a
brick partner, so no semibrick of size three contains it. It
cannot lie in the rank-zero Boolean face block, whose top is
the ambient-simple set, nor start a face interval from rank
one to rank three. Thus no SBD consisting solely of intervals
in the semibrick face poset exists. Diamond (A) supplies the
necessary extension containment, while staying in the new part.

## 4. Canonical implications

Remove the advertised outfork refutation of quotient-partition
SBD transfer from canonical state. Preserve the positive
outfork SBD and the obstruction to simple-set-only blocks at
the all-field scope proved here. The broader fork census in
the archived report is not being certified by its incompatible
full-interval search.

The general covering and one-brick quotient theorem in
[`2026-09-26-134233-one-brick-quotient-transfer.md`](2026-09-26-134233-one-brick-quotient-transfer.md)
is unaffected. In particular, the general assertion that a
new wide lies below a new coatom subsumes the former catalog
entry about long new bricks at three-simple string arrow steps.
Remove that strictly narrower entry rather than retain it as
a separate prerequisite. No three-simple attack is resumed.

The correction is specific to the advertised outfork witness and
the SBD search used to support it. It does not reverse the separate
pure layer-Hall failures recorded in current claim 14. In those
calculations, the new coatoms are correctly selected by their simple
pairs, not their entire module-member sets; the source inspection
of `archive/2026-07-11-structural-reset/scripts/python/theft_anatomy.py`
confirms this distinction. Those failures obstruct a universal
partition-preserving matching, and hence also a universal SBD
respecting that partition. No rerun or renewed three-simple route is
being undertaken here.

A strong-Sperner transfer for arbitrary radical quotients, permitting
cross-part containments, remains unproved. Correcting the outfork
does not prove that transfer or the main wide-Sperner conjecture.
