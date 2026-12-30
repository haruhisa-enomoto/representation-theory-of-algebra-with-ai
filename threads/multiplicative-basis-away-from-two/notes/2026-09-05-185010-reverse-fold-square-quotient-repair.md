# Excluding the reverse-fold configuration by the square quotient

Date: 2026-09-05T18:50:10+09:00
Agent: Codex
Status: proved/agent — natural-language replacement argument; not owner-checked or formalized

## Scope and source

This note supplies a replacement for the reverse-contour essentiality step
identified in the
[formalization handoff](2026-09-05-182645-reverse-fold-essentiality-handoff.md).
The affected passage is Proposition `prop:6-2`, Step 6, in frozen
`body.tex`,
lines 3526–3529. The controlling snapshot is from repository commit
`c819ea6ddf18035264ca54f737d5c03277c25bcf`.

The proof excludes the remaining relative-loop configuration directly. It
does not establish essentiality of the proposed reverse contour or require
the intermediate conclusion that its exponent is two. The owner requested
recording only: this checkpoint adds this note and makes no manuscript,
frozen-source, Lean, certificate, ledger, or claim-catalog changes.

Products throughout are in traversal order: `pq` means first `p`, then `q`.

## Local statement

Work over an infinite field in the manuscript's finite ray-category setting,
with ray cancellation, nilpotence of the ideal of nonidentity rays, and the
previously established tree coefficient-projection and representation-type
transfer lemmas. Let `P` be mild: every nonzero proper ray-ideal quotient has
representation-finite linearization. These hypotheses hold at the boundary
specified by the handoff; the algebraically closed field of the paper
suffices, in every characteristic.

Let `T` be an object set containing distinct objects `x,z`. Suppose that

```text
p:x→z,   q:z→x,   s:z→z
```

are relative arrows on `T`, and that `qp=s^m` for an integer `m≥2`.
Here a relative arrow is a nonzero noninvertible ray whose every
factorization through an object of `T` has an invertible factor. Then

```text
(pq)² = 0.
```

No corner-parameter hypothesis on `pq` or `s`, ordinary-quiver path choice,
fullness assumption, or contour-essentiality hypothesis is needed for this
local statement.

## Proof

Suppose instead that `ω=(pq)²≠0`. Associativity gives

```text
ω = p(qp)q = p s^m q.
```

Let `I=⟨ω⟩` be the principal ray ideal and put `P'=P/I`. The ideal is
nonzero since it contains `ω`. It is proper since `ω` is noninvertible:
every product containing it is noninvertible, so `I` contains no identity.
Mildness therefore makes `kP'` representation-finite.

### Survival of the entire star

The proper-factor-survival lemma says that, if `ω=uρv≠0` with at least
one nonidentity outside factor, then `ρ` survives the quotient by `⟨ω⟩`.
Indeed, membership would give `ρ=cωd` and hence
`ω=(uc)ω(dv)`, contradicting nilpotence by iteration. This is the earlier
Lemma `lem:proper-factor-survival`, frozen `body.tex:2336–2368`.

Apply it to the following four factorizations:

| Ray to preserve | Factorization of `ω` |
|---|---|
| `s²` | `p · s² · (s^(m−2)q)` |
| `ps` | `(ps) · (s^(m−1)q)` |
| `sq` | `(p s^(m−1)) · (sq)` |
| `pq` | `(pq) · (pq)` |

The exponent `m−2` may be zero. Each displayed outside context is
nonidentity: the first three rows have a factor between the distinct
objects `x,z`, and the last has the noninvertible factor `pq`.
Thus `s²,ps,sq,pq` all survive. Their factors `s,p,q` survive as well,
by closure of the ideal under composition.

### The four-leaf source and its factorization conditions

Take the path category of the following quiver, with no relations:

```text
         z₋
         │ s
         ▼
x₋ ──p──▶z₀──q──▶ x₊
         │ s
         ▼
         z₊
```

Its five vertices are distinct source vertices. Map `z₋,z₀,z₊` to `z`
and `x₋,x₊` to `x` in `P'`, and map its arrows to the indicated surviving
rays. Repeated ambient images do not identify source vertices or arrows.
The four length-two paths have images `s²,sq,ps,pq`, respectively, so
every source path has nonzero image and every source arrow has nonidentity
image.

For this tree, the maximal paths starting at the only branching source
vertex `z₀` are its two outgoing arrows. Dually, the maximal paths ending
at the only branching target vertex `z₀` are its two incoming arrows.
Thus the tree coefficient-projection criterion has exactly these four
factorization alternatives:

```text
s = qh,     q = sh,     s = hp,     p = hs.
```

Any such equality of surviving rays in the Rees quotient lifts to the
same equality in `P`. The two alternatives expressing `s` factor that
relative arrow through `x`; the alternatives expressing `p` or `q`
factor that relative arrow through `z`. The ray `h` in each case runs
between distinct objects `x,z`, so is noninvertible. The other factor is
one of `p,q,s`, also noninvertible. Relative atomicity on `T` therefore
excludes all four alternatives.

These exclusions also handle arbitrary morphisms of `kP'` in the tree
criterion: expanding a proposed factorization in the ray basis would give
at least one ray summand with the specified nonzero output, hence one of
the forbidden ray factorizations above. Consequently coefficient
projection gives the natural Hom retraction of the earlier tree and
transfer lemmas (`lem:3-4` and `cor:configuration-transfer`, frozen
`body.tex:1015–1126`).

### Contradiction with mildness

This source is the affine four-leaf tree, the previously established
representation-infinite source A16 (also A13 with the two loop labels
equal). Its infinite family can be seen directly: put `k²` at the center
and `k` at each leaf, take incoming image lines `k(1,0),k(0,1)`, and
outgoing kernel lines `k(1,1),k(1,λ)`, where `λ∈k\{0,1}`.
An endomorphism preserves the first three lines, hence is scalar at the
center and then at all leaves. Each representation is therefore
indecomposable. An isomorphism likewise preserves those three fixed
lines, so it preserves `λ`; distinct parameters give nonisomorphic
representations. The infinite field supplies infinitely many parameters.

The established Hom-retraction transfer now makes `kP'`
representation-infinite, contradicting mildness. Hence `(pq)²=0`.

The construction takes its quotient in the whole category `P`. It does
not require a transport of mildness to a smaller full subcategory.

## Application to the fold and proof dependencies

The reverse-parameter and cross-arrow checkpoint
supplies the remaining relative arrows `p,q,s` on `T={x,y,z}`, with
`pq=r` and `qp=s^m`, `m≥2`. The preceding arbitrary-fold results give
`r³≠0`, hence `r²≠0`. The local statement contradicts this immediately.
Together with the previously closed cases recorded in that checkpoint,
this completes the natural-language exclusion of a nonordinary fold
parameter at the stated evidence level.

The local argument uses only mildness, proper-factor survival, relative
atomicity, and the earlier four-leaf-star coefficient transfer. It does
not use A15, the completed contour classification, the multiplicative-basis
theorem, standardness, or the disputed reverse-essentiality assertion.
The objects `y` and rays `a,b` are needed by the preceding reductions,
but do not enter this final exclusion. The earlier coefficient-bridge
and original-parameter-factor fullness repairs retain their separate
provenance and role.

For a later formalization, the general theorem
`A16.factorizationAlternative_of_quotient_representationFinite` in
`A16Transfer.lean`
already accepts an arbitrary proper ray ideal and precisely the three
arrow survivals and four product survivals used here. Its central object
is `z`, its incoming and outgoing leaf objects are both `x`, and its loop,
incoming, and outgoing ray arguments are `s,p,q`. This is an inspected
interface correspondence, not a compiled application or proof evidence
for this new lemma.

## Canonical implications and outstanding revision

The mathematical obstruction identified by the handoff has a replacement
proof at `proved/agent` level. The frozen assertion that `s^m∼qp` is
essential is unnecessary for the exclusion and should be replaced by the
square-quotient argument; this note makes no independent essentiality claim.
There is no need to establish `m=2` in this branch.

The later manuscript revision should replace frozen `body.tex:3526–3529`
with the quotient `P/⟨r²⟩`, the four proper-factor equalities, and the
four-leaf-star argument. The prior handoff's paper-revision obligation
remains until that integration occurs. Formalization of the replacement
also remains outstanding. This note does not certify other parts of the
manuscript or declare the formalization campaign complete.

The ledgers and Claim 6 currently retain the pre-repair boundary. This
notes-only checkpoint supplies the proof for their later reconciliation
and for a cross-link from the formalization ledger. No computation was
performed and no `data/` artifact was produced.
