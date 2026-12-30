# Audit of Chen–Guo's representation-finite Artin Cartan theorem

Date: 2026-10-23T00:02:58+09:00
Agent: /root (Codex)
Type: mathematical proof and literature-source audit

## Verdict and scope

**Pass.** I found no mathematical gap in Liang Chen and Qianqian Guo,
*The Cartan determinant conjecture for representation-finite Artin algebras*,
[arXiv:2610.14638v2](https://arxiv.org/abs/2610.14638v2), dated
18 October 2026. The theorem supports `proved/literature` at its stated scope:
if A is a representation-finite Artin algebra of finite global dimension,
then its integral Cartan determinant is one. No perfectness, splitness,
algebraic closure, or characteristic assumption is needed.

The audit covers the whole mathematical argument in v2, the hypotheses and
conventions of its cited inputs, and its relation to this thread's existing
result. It is an agent audit, not an owner check or formal verification.
The cited categorical theorems are used as literature inputs; this is not a
recursive proof audit of all their antecedents. No mathematical correction
to v2 is required by the checks below. This is not an exhaustive priority
audit or an audit of v1.

The main new input relative to the thread's earlier proof is the recovery
of nonprojective syzygy summands from stable Hom lengths. It supplies the
homological comparison needed to use a graded replacement over arbitrary
Artin bases. It does not require a module-category equivalence between A
and that replacement.

## Source identity and conventions

The checked local source is
`references/items/arxiv/2610.14638v2/source/main.tex`; all unqualified
source-line references below refer to this file. Its SHA-256 is
`98f662114cf5d67697c5886e89c5b611ec9fc0e7b654ba35b8885eaca3c3eb53`.
The downloaded source archive has SHA-256
`6887265df6352267476a0ded61ab479afefffbffee17ca8293ac16ca87617460`;
the downloaded PDF has SHA-256
`626554b6092834b8ec10d7ad42b4a6eb80527aa2fb3f35c1c6dcfd464dd33f69`.
Both downloaded hashes agree with the item metadata. The versioned arXiv
page agrees with the source's authors, title, date, abstract, and Artin
scope. The theorem is at lines 72–77; the proof occupies lines 169–423.

An Artin algebra here is finite over a commutative Artin ring K. Modules
are finitely generated left modules unless arbitrary modules are explicitly
mentioned. The Cartan entry in row i and column j is the composition
multiplicity `[P_j:S_i]`, where P_i covers S_i. This agrees with the
thread's matrix convention. It is not an unnormalized matrix of Hom
dimensions. Write `[N:X]_⊕` for the multiplicity of an indecomposable direct
summand X of N, and `w_X = length_K(End(X)/rad End(X))`.

## Dependency checks

| Use in v2 | Checked source and locator | Outcome |
|---|---|---|
| Strictness and radical grading, lines 183–211 | O. Iyama, *The relationship between homological properties and representation theoretic realization of Artin algebras*, Trans. AMS 357 (2005), 709–734, §2.5 and Lemma 2.5.1; [arXiv:math/0307392v1](https://arxiv.org/abs/math/0307392v1), `TAU4new.tex`, lines 561–568 | Exact Artin-algebra input; radical-layer sequences are short exact, including their leftmost term. |
| Abelian realization, lines 213–221 | Same paper, Theorem 3.3(5) ⇒ (3), TeX lines 679–700 | The transferred length function has precisely the required defect support. Strictness alone is not substituted for this hypothesis. |
| Stable-category combinatorics, lines 145–165 and 278–290 | O. Iyama, H. Nakaoka, Y. Palu, *Auslander–Reiten theory in extriangulated categories*, [arXiv:1805.03776v3](https://arxiv.org/abs/1805.03776v3), `arxiv-source.tex`, lines 2449–2485, 3525–3532, 3602–3618, 3649–3676, 3715–3760 | Theorem 7.15(2), Lemma 7.17(2), Definition 7.6, and Corollary 7.21(3) supply exactly the stable τ-data and right-endomorphism-ring lengths used. |
| Positive grading, lines 365–421 | M. Saorín, *Monoid gradings on algebras and the Cartan determinant conjecture*, Proc. Edinburgh Math. Soc. 41 (1998), 539–551, Corollary 1.9 | The statement applies to positively graded left Artinian rings with radical equal to the positive part. V2 also proves the needed special case directly. |
| Earlier representation-finite theorem, lines 70 and 436–439 | H. Enomoto, [arXiv:2608.23132v1](https://arxiv.org/abs/2608.23132v1), `main.tex`, lines 79–136 and the standard-algebra proof beginning at line 278 | The attribution to the algebraically closed-field theorem is accurate; its standard-host endomorphism-algebra result has a separate, broader direction of scope. |
| Unimodularity, line 68 | S. Eilenberg, *Algebras of cohomologically finite dimension*, Comment. Math. Helv. 28 (1954), 310–319, Proposition 21, p. 319 | The historical citation is expressly restricted to the algebraically closed case. The general Artin assertion is independently justified in v2 by finite projective resolutions. |

Iyama's published pp. 718 and 721 were compared with the arXiv statements
using the existing derivatives `iyama-homological-published.txt`, lines
702–729, and `iyama-homological-published-realization.txt`, lines 16–46,
and rendered source pages 10 and 13. Saorín's printed p. 544 and
Eilenberg's p. 319 were likewise visually checked against the existing text
derivatives. This confirms the signs and hypotheses that extraction could
otherwise obscure. INP was checked in the versioned TeX, including the
proofs surrounding the cited stable-category results; the AMS endpoint was
unavailable, so the checkable INP locators here refer to arXiv v3 rather
than to an independently inspected publisher PDF.

The INP results used here are categorical statements for Krull–Schmidt
extriangulated categories with the specified almost split and projective
properties. Their application does not impose a field or separability
assumption. Module categories of Artin algebras satisfy the required
hypotheses. Representation-finiteness supplies nilpotence of the categorical
radical, so the radical-separated length formula has finite sums.

## Proof audit

### 1. The graded Auslander algebra retains both sides of the τ-data

After Morita reduction, take one representative of each indecomposable
A-module and let G be their direct sum. Put

```text
Γ = End_A(G)^op,  I = J(Γ),  Λ = gr_I Γ.
```

The equivalence `Hom_A(G,-): mod A → proj Γ` identifies a right τ-sequence
with the minimal projective resolution of the corresponding simple
Γ-module. Iyama's Lemma 2.5.1 gives the exact sequences

```text
0 → I^(r-1) Q_(τ⁺X) → I^r Q_(θ⁺X) → I^(r+1) Q_X → 0
```

for r ≥ 0, with `I^(-1)Q = Q`. Quotienting adjacent sequences produces
the graded resolution with shifts 2, 1, 0 in v2. In degree one its
leftmost quotient is zero, because `I^(-1)Q/I^0Q = 0`; thus the boundary
index convention causes no extra term. The maps have radical image, so
forgetting the grading preserves minimality. This proves preservation of
τ⁺ and θ⁺, including their zero values and multiplicities.

Applying the same argument to Γ^op, using projective duality, gives τ⁻
and θ⁻. This is essential: right data alone would not justify the left
defect computation later. The module length function `l(X)=length_A X`
has defect one at projective or injective boundary vertices and zero at
the appropriate interior vertices. Transfer of this entire function
satisfies Iyama's realization criterion. Consequently `proj Λ` is
equivalent to a module category. There is no inference here that an
arbitrary radical grading preserves an abelian realization.

### 2. The correct projective corner is an Artin K-algebra

Let e be the sum of the idempotents indexed by the indecomposable
projective A-modules, and put `B=eΛe`. In the abelian realization,
`Λe` is a projective generator. Its endomorphism ring has opposite B,
so Yoneda gives a K-linear equivalence

```text
proj Λ → mod B,   Λε_X ↦ X♯ = eΛε_X.
```

All indecomposable B-modules occur in this way, and projective vertices
correspond. The potentially non-K-linear intermediate realization causes
no problem: the final Yoneda equivalence uses the original K-linear
category. Since `J(K)I^r ⊆ I^(r+1)`, the action on Λ factors through
K/J(K); Λ and B remain finite K-modules.

The opposite-ring conventions also agree: the corner
`ε_X Γ ε_Y` identifies with `Hom_A(X,Y)` as a K-module, and the
corresponding corner of Λ is its associated graded K-module. Thus

```text
length_K Hom_B(X♯,Y♯) = length_K Hom_A(X,Y),
End_B(X♯)/rad End_B(X♯) ≅ End_A(X)/rad End_A(X).
```

These are numerical and residue-ring comparisons, not a claimed
equivalence between mod A and mod B. Also, B is the projective corner
of the graded Auslander algebra, not generally `gr_(J(A)) A`.

### 3. Stable Hom lengths are preserved, including boundary cases

The stable category is the quotient by maps factoring through projectives.
INP determines its valued τ-quiver from the full module-category AR data.
V2 correctly includes the exceptional case where an almost split sequence
has entirely projective middle term: the stable right τ-sequence is then
`0 → 0 → X`. Simply deleting projective vertices and retaining every old
translation would be wrong; that shortcut is not used.

For nonprojective indecomposable Y, every endomorphism factoring through
projectives is noninvertible and hence lies in the radical of its local
endomorphism ring. Therefore its stable endomorphism ring still has residue
division ring Δ_Y and simple-module K-length w_Y. The INP length formula,
with right action by precomposition, becomes

```text
length_K stableHom_A(Y,M) = w_Y Σ_(r≥0) [Θ_r(M):Y]_⊕.
```

The recursion for Θ_r, the multiplicities, and the weights all agree
under ♯. The same holds for projective Y because both sides are zero,
and for direct sums by additivity. Nilpotence passes to the stable
quotient and makes the sums finite. No unproved equivalence of stable
categories, or compatibility of syzygy functors with such an equivalence,
is being assumed.

### 4. The local syzygy formula is valid and proves preservation of projective dimension

For any direct-sum-additive function f, define

```text
δ_X f = f(X) − f(θ⁻X) + f(τ⁻X).
```

Write `h_N(Y)=length_K Hom_A(Y,N)` and
`u_M(Y)=length_K stableHom_A(Y,M)`. The left τ-sequence yields

```text
δ_X h_N = w_X [N:X]_⊕.
```

For an injective X the boundary sequence is
`X → X/soc X → 0`; its factorization property gives the same formula.
The identity therefore holds at the boundary as well as at ordinary
almost split sequences.

For a projective cover `P_M → M`, the image of
`Hom(Y,P_M) → Hom(Y,M)` is exactly the maps factoring through projectives:
every map from a projective to M lifts through the cover. Consequently

```text
h_(ΩM) − h_(P_M) = u_M − h_M.
```

Apply δ_X and take X nonprojective. The projective-cover term contributes
zero direct-summand multiplicity, giving

```text
[Ω_A M:X]_⊕ = −[M:X]_⊕ + δ_X u_M / w_X.
```

Every quantity on the right is preserved. Thus the nonprojective summands
of the two syzygies agree under ♯, with multiplicities. For projective
dimension one the new syzygy is projective and nonzero; nonzero follows
because M♯ remains nonprojective. For projective dimension m ≥ 2 the
nonprojective summands of ΩM have maximum projective dimension m−1.
Induction gives exactly the same maximum on the B side. Hence
`pd_B M♯ = pd_A M` for every nonzero M in the theorem's setting.

All simple B-modules occur among the M♯, so their projective dimensions
are bounded by d = gldim A. This also bounds arbitrary B-modules:
J(B) is nilpotent, each module has a finite radical filtration with
semisimple factors, and arbitrary direct sums of simples admit projective
resolutions of length at most d. Thus the use of global dimension, rather
than only a finitely generated version, is justified.

### 5. Integral Cartan matrices agree without splitness

For indecomposable projectives the exact functor Hom(P_i,−) gives

```text
length_K Hom(P_i,P_j) = [P_j:S_i] length_K End(S_i).
```

The map `End(P_i) → End(S_i)` is surjective by projectivity and has
radical kernel, so `length_K End(S_i)=w_(P_i)`. Both the numerator and
this positive denominator agree for P_i and P_i♯. It follows that
`C_A=C_B`, with the same projective-index ordering. This step is what
prevents a false inference from equality of unnormalized Hom lengths
over a nonsplit field or an Artin base.

### 6. The graded determinant argument applies

B inherits a finite nonnegative grading, with
`B_0=e(Γ/I)e` semisimple and `J(B)=B_(>0)`. Its graded Cartan matrix
C_B(t), using composition multiplicities over B_0, has
`C_B(0)=1_n` and `C_B(1)=C_B`.

Semisimplicity of B_0 splits the graded top of each module over B_0.
The resulting map `B ⊗_(B_0) top V → V` is a graded projective cover
and an ordinary projective cover after forgetting the grading. Iteration
terminates because gldim B is finite. For a simple concentrated in degree
zero, all generator degrees are nonnegative. Alternating graded projective
multiplicities therefore give a matrix E(t) over Z[t] satisfying

```text
C_B(t) E(t) = 1_n.
```

Its determinant is a unit in Z[t] with value one at zero, hence identically
one. Specialization at t=1 and `C_A=C_B` prove the theorem. This argument
uses semisimplicity of the actual degree-zero subring of B; it does not
assume a coefficient-ring splitting inside the original A.

## Relation to the existing thread and literature limits

The [August proof](2026-08-18-204337-representation-finite-algebras-have-cartan-determinant-one.md)
uses standardness, the ordinary no-loop theorem, and a mesh grading over
an algebraically closed field. Its τ-category discussion explicitly stopped
short of recovering finite global dimension. Chen–Guo's stable-Hom and
syzygy argument supplies that missing comparison and gives a different
proof at Artin scope. It avoids scalar extension and the multiplicative-basis
classification used in the earlier argument. V2 credits Enomoto's theorem
and identifies the differing mechanism accurately.

The standard-host assertion in Claim 52 remains independently useful:
it applies to finite-global-dimension endomorphism algebras of arbitrary
finite sums of indecomposables over a standard representation-finite host.
Such an endomorphism algebra need not itself be representation-finite.
V2 does not establish preservation of global dimension for every selected
corner of the graded Auslander algebra. Its proof must not be extended to
all partial-Auslander algebras without another argument.

Forward-citation discovery was run with `tools/reference_citations.py`
for arXiv:2610.14638v2. Both Semantic Scholar and OpenAlex resolved the
correct work and completed pagination, each reporting zero citing works
(Semantic Scholar ID `edbf943069d6ccbb3283a22f9ee7028ef196fe23`, OpenAlex
ID `W7221793568`). Initial rate limits were retried successfully. Focused
web searches found no correction to inspect. These checks do not prove
that no correction or additional precedent exists. Search results still
using v1's perfect-field title were not treated as statements about v2.

The local catalog had incorrectly extracted `10.1007/BF02566937` from
the bibliography as this paper's DOI. That is Eilenberg's DOI. The local
item and indexes were corrected to the arXiv DOI
`10.48550/arXiv.2610.14638`, with manual provenance; downloaded originals
were preserved. This was a catalog defect, not an error in the manuscript.

## Canonical implications

- Record the representation-finite Artin theorem as `proved/literature`
  in Claim 70. Any finite-global-dimension Artin counterexample to the
  Cartan determinant conjecture must be representation-infinite.
- Retain Claim 52's standard-host endomorphism-algebra assertion and its
  original proof provenance; it is not subsumed in that direction by v2.
- Preserve the active unrestricted `(2,4)` and `(3,3)` targets. The audited
  theorem removes representation-finite cases but does not settle either
  whole cell or change owner-controlled campaign status.
- The note records the reusable graded realization and syzygy comparison.
  No manuscript, formalization target, or separate campaign is changed.

No `data/` outputs were produced. The source collection and rendered
reference pages remain local literature artifacts.
