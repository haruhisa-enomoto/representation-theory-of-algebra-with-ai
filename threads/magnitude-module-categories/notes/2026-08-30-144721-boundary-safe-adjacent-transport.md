# Boundary-safe adjacent tau transport

Date: 2026-08-30T14:47:21+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue in Claim 30's terminal category.  This note proves the adjacent
part of the transport target, including projective and injective middle-term
substitutions.  The proof uses only almost-split sequences, composition
length, and Liu's five-arrow lemma.  It uses no covering or finite-hammock
theorem.

The result is `proved/agent`.  The three- and four-mesh phase inequalities
and the endpoint alternatives remain open.

## 1. Multiplicity-aware fork propagation

We first isolate the one-mesh part of Brenner's no-hook length argument.  Let

```text
0 -> U -> direct_sum_(j=1)^m V_j -> tau^(-1)U -> 0
```

be an almost-split sequence with `m>=2`, counting summands with
multiplicity.  If the component `U->V_1` is monic, then for every other
summand occurrence `V_j` the component

```text
V_j -> tau^(-1)U
```

is monic and `V_j` is not injective.  Indeed,

```text
length(tau^(-1)U)
 =sum_k length(V_k)-length(U)
 >=length(V_1)+length(V_j)-length(U)
 >length(V_j).
```

The irreducible component from `V_j` to `tau^(-1)U` is therefore monic.  If
`V_j` were injective, that monomorphism would split, a contradiction.  The
argument also covers repeated isomorphic middle summands because it uses
summand occurrences and the additive length equation.

This is the length-one case of Brenner's arbitrary-algebra no-hook remark,
with the multiplicity issue made explicit.

## 2. Continuing monic arms cannot reverse

Consider Liu's five-arrow chain

```text
tau X -> Y -> X -> tau^(-1)Y -> tau^(-1)X.              (1)
```

Assume that the first arrow is monic and the last arrow is epic, and that the
almost-split sequence ending at `X` has three middle summand occurrences.
Liu's Lemma 2.1 says that this sequence has at most two noninjective middle
terms.

On the other hand, `Y` is noninjective because `tau^(-1)Y` in `(1)` exists.
Apply the fork propagation of Section 1 to the monic arm `tau X->Y`.  Each of
the other two middle occurrences is also noninjective.  All three middle
terms are therefore noninjective, contradicting Liu.  Hence

```text
tau X -> Y monic
  implies tau^(-1)Y -> tau^(-1)X monic                 (2)
```

whenever the arm continues across two consecutive three-middle meshes.
This is precisely the continuing-arm inclusion that was previously known
only away from projective/injective substitutions.

## 3. Exact boundary decomposition of one gap

Place two consecutive three-middle meshes as

```text
0 -> X     -> direct_sum_s Z_s -> tau^(-1)X -> 0,
0 -> tau X -> direct_sum_t Y_t -> X          -> 0.      (3)
```

Translation pairs the noninjective `Y_t` occurrences with the nonprojective
`Z_s=tau^(-1)Y_t` occurrences, with multiplicity.  Put

```text
a = # continuing pairs for which Z_s->tau^(-1)X is monic
      but tau X->Y_t is epic,
b = # projective Z_s for which Z_s->tau^(-1)X is monic,
c = # injective Y_t for which tau X->Y_t is monic.
```

By `(2)`, there is no continuing pair of the opposite kind.  If `(p,q)` is
the type of the first mesh in `(3)` and `(p',q')` that of the second, direct
counting gives the exact identity

```text
d=q-p'=a+b-c.                                            (4)
```

The fork propagation also shows that `c<=1`.  If `c=1`, choose its monic arm
`tau X->I`, with `I` injective.  The other two middle occurrences are
noninjective.  No second left arm can be monic, since using that arm as the
fork would make `I` noninjective.  Thus

```text
c=1 implies p'=1.                                       (5)
```

## 4. Boundary-safe nonnegativity

If `c=0`, identity `(4)` gives `d>=0`.  Suppose instead that `c=1` and
`d<0`.  Since `a,b>=0`, equations `(4)`--`(5)` force

```text
d=-1,        a=b=0,        p'=1,        q=0.
```

The local type list in Claim 30 says that `q=0` forces the first type to be
`(p,q)=(0,0)`.  But the injective middle occurrence in the second mesh of
`(3)` forces, by the translation pairing and equality of the two middle-term
counts, a projective middle occurrence `P` in the first mesh.  The
irreducible arrow `X->P` must be monic: an epimorphism onto a projective
module splits.  Hence `p>=1`, contradicting `p=0`.

Therefore every adjacent transport gap satisfies

```text
q-p'>=0.                                                 (6)
```

This includes all projective/injective substitutions.

There is a useful equality refinement.  If `d=0` and `c=1`, then `(4)` gives
`a+b=1`, while `(5)` gives `q=p'=1`.  Claim 30 again forces `p=0`, contradicting
the projective middle occurrence in the first mesh.  Consequently `c=0`,
and `(4)` then forces `a=b=0`.  Thus at a zero gap:

- no monic upper left arm ends in an injective middle term;
- no monic lower right arm starts in a projective middle term; and
- every continuing monic upper left arm is matched by a monic lower right
  arm, with no reverse mono creation.

In fact, a zero gap has no projective or injective middle occurrence at all.
Let `k` be the number of projective `Z_s`.  Translation pairs the
nonprojective `Z_s` with the noninjective `Y_t`, and both meshes have three
middle occurrences, so `k` is also the number of injective `Y_t`.  Suppose
`k>0` and choose a projective `P=Z_s`.  The irreducible arrow `X->P` is
monic, since an epimorphism onto a projective splits.  Fork propagation makes
every other lower right arm monic.  If `k>=2`, one of those arms begins at a
projective middle occurrence and contributes to `b`, contrary to `b=0`.
Hence `k=1`.

The other two lower right arms are continuing and monic.  Since `a=0`, their
paired upper left arms are also monic.  Applying fork propagation to either
one makes every other upper middle occurrence noninjective, including the
unique injective occurrence.  This contradiction proves `k=0`.

Consequently a zero gap is completely interior: all three middle
occurrences continue under translation, and the mono/epi orientation of
every arm persists.

## 5. Source locators and next target

- Shiping Liu, *Degrees of Irreducible Maps and Semi-Regular Components of
  Auslander-Reiten Quivers*, PhD thesis, University of Liverpool, 1991,
  Lemma 2.1, thesis pages 54--55; local derivative
  `references/derived/text/liu-1991-thesis-ar-components.txt`, PDF pages
  58--59, lines 89--126.
- Sheila Brenner, *A combinatorial characterisation of finite
  Auslander-Reiten quivers*, LNM 1177 (1986), Lemma 3.4 and the following
  remark, printed page 29; local derivative
  `references/derived/text/brenner-combinatorial-finite-ar-quivers.txt`, PDF
  page 17, lines 900--985.  The displayed hypotheses and arrows were checked
  against the rendered source image.

The one-gap nonnegativity statement is now proved.  The equality refinement
is the correct input for the next step: a global no-hook argument must show
that a stored zero is discharged by enough later positive transport before
another zero occurs.  The endpoint alternatives and rejection equality lift
remain separate.

## Canonical implications

- Add boundary-safe adjacent transport as Claim 48.
- Remove projective/injective substitutions from the open part of the
  one-gap theorem.
- Retain boundary-free zero-gap persistence as the structural input for the
  remaining interval transport inequality.
