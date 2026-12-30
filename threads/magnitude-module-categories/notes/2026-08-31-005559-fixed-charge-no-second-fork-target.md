# Fixed-charge endpoint strips and the no-second-fork target

Date: 2026-08-31T00:55:59+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue the cover-free terminal route of Claims 57--60.  This note gives a
matching-independent formulation of the individual-colour absorption problem.
It proves the fixed-charge strip normal form and the conditional reduction,
and verifies the proposed endpoint polarity in the exact 749-state `GF(2)`
corpus.  The universal no-second-fork assertion remains open.

No covering, unfolding, pushdown, or finite-hammock theorem is used.

## 1. Fixed-charge components are two-mesh strips

Cut the fixed-cokernel monic occurrence graph at one- and three-middle meshes
and at the AR boundary, retaining only opposed bicartesian smoothings through
two-middle meshes.  Consider a component which does not start at its
one-middle anchor.  There are indecomposables

```text
X_0,X_1,...,X_(n+1)
```

such that its arrow occurrences, in their component order, are

```text
f_r: tau X_r -> X_(r+1),                 0<=r<=n,       (1)
```

all `f_r` are irreducible monomorphisms with one fixed cokernel `C`, the
occurrence `f_0` is an upper port of a three-middle mesh ending at `X_0`, and
`f_n` ends either at the projective boundary or as a lower port of a
three-middle mesh ending at `X_(n+1)`.  For `1<=r<=n`, the intervening
almost-split sequence has the form

```text
0 -> tau X_r -> tau X_(r-1) direct_sum X_(r+1) -> X_r -> 0.       (2)
```

The square using the two opposed components in `(2)` is bicartesian and
identifies the cokernels in `(1)`.  Conversely, following these opposed
components recovers the fixed-charge component.  This is just the translation
quiver form of the two-middle smoothing; it uses no global ancestry.

The dual statement describes a non-anchor fixed-kernel epic component.  It
starts at a lower port of a three-middle mesh and ends at an upper port of a
three-middle mesh or at the injective boundary.

The centre arrows in `(2)` give the sectional staircase

```text
X_(n+1) -> X_n -> ... -> X_1 -> X_0.                    (3)
```

Squarefreeness of finite-type almost-split middle terms excludes a same-index
turn at each two-mesh, as in Claim 59.

## 2. The no-second-fork assertions

For a three-middle mesh ending at `X`, continue to write `p_X` for the number
of monic upper components `tau X->B_i` and `q_X` for the number of monic lower
components `B_i->X`.  The matching-independent endpoint target is:

```text
(NF_m) A non-anchor fixed-cokernel monic component ends at the projective
       boundary or at a lower three-mesh endpoint X with p_X=0.

(NF_e) A non-anchor fixed-kernel epic component ends at the injective
       boundary or at an upper three-mesh endpoint X with q_X=3.
```

The terminology is literal.  At a finite endpoint in `(NF_m)` there is no
upper monic arm through which the monic trajectory could continue.  Dually,
at a finite endpoint in `(NF_e)` there is no lower epic arm.

These assertions imply the individual-path absorption needed after a
monochromatic mesh.  A selected monic passage through type `33` leaves on a
non-anchor upper occurrence.  Under `(NF_m)` it reaches the projective
boundary or a mesh with `p=0`; Claim 57's local matching then leaves its lower
monic endpoint unmatched.  Hence it cannot pass through a second type `33`
mesh.  Dually, `(NF_e)` prevents a selected epic path leaving type `00` from
meeting a second type `00` mesh.

Thus `(NF_m)` and `(NF_e)` give the same individual-colour uniqueness sought
in Claim 60, from the outgoing rather than the incoming side.  They do not
control the later same-index stitching of distinct colour paths inside one
alternating component.

## 3. Exact endpoint census

The durable verifier now profiles every fixed-charge component before making
any three-mesh matching choices.  In all 749 terminal states:

```text
non-anchor monic components:
  1,816 end at the projective boundary,
     10 have a finite endpoint, all with terminal p=0;

non-anchor epic components:
  1,846 end at the injective boundary,
     10 have a finite endpoint, all with terminal q=3.
```

The campaign-critical sources have the sharper profiles

```text
upper type 33 monic sources: 519 = 513 boundary + 6 lower type (0,2),
lower type 00 epic sources:  546 = 540 boundary + 6 upper type (1,3).
```

There is no no-second-fork failure in this finite scope.  The complete
endpoint-pair census is stored in the machine-readable result, not only the
critical totals above.

Evidence and regeneration:

- [`alternating-component-mark-diagnostics.md`](../../../results/magnitude-module-categories/alternating-component-mark-diagnostics.md)
- [`verify_alternating_component_mark_diagnostics.py`](../../../experiments/magnitude-module-categories/verify_alternating_component_mark_diagnostics.py)
- local machine-readable output
  `data/magnitude-module-categories/alternating-component-mark-diagnostics.json`

The computation uses the source-faithful `qpa` Python binding, `GF(2)`, right
modules, left-to-right path composition, uncapped AR knitting, and every
terminal state in the recorded manifest.  It is finite evidence only.

## 4. What unconditional fork propagation supplies

Brenner's remark after her no-hook lemma applies to an arbitrary
finite-dimensional algebra.  Along a sectional chain of irreducible maps,
an additional irreducible monomorphism at the initial fork propagates monic
diagonals by composition-length inequalities.  When an endpoint of
`(2)`--`(3)` supplies that fork, as type `33` does, the remark gives the
corresponding diagonal monomorphisms without a covering.

It does not by itself prove `(NF_m)`.  If a second monic fork is assumed at
the finite endpoint, propagation from that end recovers the already known
monomorphism at the other end of the strip.  To obtain a contradiction one
still has to show that the two propagated diagonals form a genuine sectional
bypass, or derive another intrinsic finite-degree obstruction.  Translating
the second monomorphism and assuming that it remains monic would instead be
condition `(A)` of Auslander--Bautista--Platzeck--Reiten--Smalø; that condition
is not available in an arbitrary representation-finite component.

Likewise, the theorem that an arrow in a finite AR quiver has no sectional
bypass becomes applicable only after the bypass has been constructed.  The
present strip calculation does not yet identify its endpoints.

Source locators:

- Sheila Brenner, *A combinatorial characterisation of finite
  Auslander--Reiten quivers*, Lemma 3.4 and the following remark on printed
  page 29; local derivative
  `references/derived/text/brenner-combinatorial-characterisation-finite-ar-quivers.txt`,
  lines 928--971.  The fork diagram and subscripts were checked against the
  rendered source page
  `references/derived/pages/a-combinatorial-characterisation-of-finite-Auslander-Reiten-quiv_p17.png`.
- Maurice Auslander, Raymundo Bautista, María Inés Platzeck, Idun Reiten, and
  Sverre O. Smalø, *Almost split sequences whose middle term has at most two
  indecomposable summands*, Theorem 1.6 and the definition of condition `(A)`;
  local derivative `references/derived/text/abprs-two-middle-summands.txt`,
  lines 157--181 and 306--335.
- William Crawley-Boevey, Dieter Happel, and Claus Michael Ringel, *A bypass
  of an arrow is sectional*, Proposition 2 and its representation-finite
  application on printed page 527; local derivative
  `references/derived/text/crawley-boevey-happel-ringel-bypass-sectional.txt`,
  lines 103--136.

## 5. Proof frontier

The next local proof obligation is now exact:

1. start with the squarefree strip `(1)`--`(3)`;
2. assume that the terminal three-mesh has `p>0`;
3. use the initial and terminal monic forks to construct an actual sectional
   bypass, or a pre-sectional path with an infinite degree forced by finite
   repetition;
4. dualize for `(NF_e)`.

The delicate point is step 3.  A translated monomorphism cannot be used until
its monicity has been proved intrinsically.  This is the guard against
silently importing condition `(A)` or a covering ancestry argument.

## Canonical implications

- Record the strip normal form, conditional no-second-fork reduction, and
  exact endpoint census as Claim 61.
- Replace the broader fixed-charge connectedness idea by `(NF_m)` and `(NF_e)`
  as the live outgoing-side individual-path target, while retaining Claim
  60's incoming-side anchor-incidence target as an equivalent route to the
  same uniqueness conclusion.
- Keep source/boundary same-index hook stitching and terminal Hall/equality as
  later independent obligations.
