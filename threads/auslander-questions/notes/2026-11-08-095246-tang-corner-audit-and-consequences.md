# Tang's corner counterexamples: proof audit and consequences

Date: 2026-11-08T09:52:46+09:00
Agent: /root (Codex)
Type: literature audit and mathematical consequences

## Verdict and scope

Qiyue Tang's *Disproof of Xi's conjecture on the representation dimension
of idempotent corners* passes this agent's mathematical audit of its main
theorem. The proof supplies, over every field and for each L≥3, a Frobenius
algebra A_L with a commutative local corner B_L such that

```text
repdim A_L = L+1,       repdim B_L = 2L−1.
```

This refutes the inequality in AUS-010, including its projective and
injective formulations. It also refutes the substantive last-radical-layer
bound in AUS-005, by the deduction below. The main theorem is recorded as
proved/literature after proof inspection; the additional deductions are
proved/agent. Neither status means owner-checked or formally verified.
No computational experiment is a dependency of this audit.

The assumed background is representation dimension, generator-cogenerators,
Yoneda Ext, and elementary finite-dimensional algebra theory. Modules are
finite left modules; D is k-duality. Polynomial parameter families are
finite free over their parameter rings.

## Source identity

- Author: Qiyue Tang; manuscript dated 6 November 2026.
- Requested record: <https://hexagonmath.org/2611.00137v1>.
- Audited identity: hexagon:2611.00137v2, as declared in the API's
  `versionId` and compiled PDF filename. On 2026-11-08, after the version
  mismatch was reported, the owner said: “Then it's fine using v2”.
- Server defect: the v2 API endpoint returns 404; the v1 endpoint returns
  `versionId=2611.00137v2`, `versionNumber=1`, and v1 public links.
  Consequently the bytes and the explicit routing record, rather than an
  inference about Hexagon's numbering, identify this audit.
- Local source:
  `references/items/hexagon/2611.00137v2/source/Idempotent_Corners.tex`.
- Source SHA-256:
  `4ee7cce86737ae139501b09f1e039b1c89613ce9274a99f27e1dc662517cc2b3`.
- PDF SHA-256:
  `6224addbc492666bc68eea4d891e964e55352e0680fdf63429ba3abf39378a50`.
- Both hashes match the server's published digests. The unmodified API
  response, BibTeX, archive, PDF, and actual request URLs are preserved in
  the local item. The repository fetcher was used with its downloader
  callback routing v2 requests to the v1 endpoints; no source or API
  response was rewritten, and the shared fetch tool was not changed.
- Declarations: mixed human/AI authorship and partial human understanding;
  the record attributes the main results to GPT-6 Pro and reports Codex
  review and Rethlas-OSV review. These declarations were not used as proof.

All following line locators refer to the pinned TeX. It was read directly;
no OCR or PDF transcription is needed for the main proof.

## Construction and audit of the four bounds

Write Σ=k[x₀,…,x_(2L−3)]/(x_i²), of dimension s=2^(2L−2), and set

```text
B_L = k·1 ⊕ tΣ ⊕ ⋯ ⊕ t^(L−1)Σ ⊂ Σ[t]/(t^L).
```

Its radical J consists of the positive t-degrees and J^a is the sum of
degrees at least a. The host has two diagonal copies of B_L and two
off-diagonal copies of DB_L, with every product of two off-diagonal
factors zero. Thus dim B_L=1+(L−1)s and dim A_L=4 dim B_L. Its corner
at either diagonal idempotent is B_L (lines 59–80).

### Host upper bound, lines 82–108

The functional summing evaluation at 1 on the two dual coordinates is
nondegenerate: each diagonal coordinate pairs with a full dual
coordinate. This checks Frobeniusness rather than assuming it from a
matrix presentation. Commutativity of B_L gives
J^i(DB_L)J^j=0 when i+j≥L, while J^(L−1)DB_L≠0. Hence the host's Loewy
length is exactly L+1.

The displayed radical-layer generator gives the required upper bound
directly. Each nonzero radical layer of an indecomposable projective has
simple essential socle and is indecomposable. Maps between such layers
extend into the injective projective target. At the same or a deeper
source layer, a nonisomorphism lands in the next target radical layer.
Consequently the simple tops of the Hom projectives have projective
dimensions at most a+1 at layer a. This proves global dimension at most
L+1 for the endomorphism ring. The argument does not depend on a
separability assumption on k.

### Parameter lemma, lines 110–143

This is the common lower-bound mechanism. Given G∈add(C⊕DC), the
nonzero product is first detected over End_C(G)^op. For an arbitrary
generator-cogenerator M, localizing a matrix presentation makes
Hom_C(M,X_R) free with arbitrary base change. Restriction to the G
idempotent reflects nonvanishing of the particular product.

The extra two dimensions are justified: an injective copresentation of
the fiber becomes an exact sequence

```text
0 → Hom(M,X) → Hom(M,I⁰) → Hom(M,I¹) → Q → 0,
```

with two projective middle terms. Dimension shifting raises a nonzero
degree-d self-extension to degree d+2. For a finite ground field, a point
can be chosen over a finite separable extension; the separability
splitting proves that extension cannot increase global dimension. This
checks the field scope and the d+2 shift explicitly.

### Corner lower bound, lines 145–372

The anticommuting matrices P_i have ordered product 1 and size invertible
in k; in characteristic two all P_i are the scalar 1. Thus the
parameter action x₀=−Σ λ_i x_iP_i really squares to zero in every
characteristic. The formula for Hom(DB_L,F_L(N)) includes the entire
arbitrary final Hom_k(Σ,N) summand. It commutes with base change; omitting
that summand would not give the relevant Hom representation.

The opposite-ring products in lines 233–241 agree with precomposition
on this representation. In the bar functional, internal faces away from
the distinguished position vanish, adjacent distinguished-position faces
cancel, and its one surviving right face cancels the extra word's left
face. The endpoint identities apply to arbitrary cochains, not just
cochains preserving the displayed layers. Therefore the functional
annihilates all coboundaries.

The ordered derivative product evaluates to −r≠0. The derivative of the
final evaluation map is zero; the derivative of the insertion map supplies
the last factor. This establishes a nonzero product in degree 2L−3 over
End(B_L^r⊕(DB_L)^r)^op. The parameter lemma gives repdim B_L≥2L−1.

### Host lower bound, lines 374–522

Here the degree is L−1, and the calculation takes place in ordinary
Ext over B_L, using a matrix algebra only for Morita equivalence.
Alternating zero-product letters annihilate the internal bar faces.
For even degree the additional matrix Ω in the trace is essential to
kill the left endpoint; the odd-degree trace needs no Ω. The product
evaluates to ±r≠0.

Inflation along the first-coordinate projection A_L→B_L preserves its
nonvanishing because the exact corner functor recovers the original
extensions. Apply the parameter lemma with G=C=A_L to obtain L+1.

### Corner upper bound, lines 524–832

This is the longest part of the proof. The generator consists of the L
radical quotients Q_a=B_L/J^a and L−1 contraction modules C_d. The first
contraction module is DB_L. Scalar top endomorphisms, detected by the
last Frobenius pairing, prove the claimed indecomposability and
distinguish these summands from the cyclic Q_a.

I checked the two lifting rules, the kernels of the displayed covers,
and the projective-dimension inductions. The coefficient splittings are
left Σ-linear; arbitrary vector-space splittings would not suffice.
Maps decompose by degree because the modules are graded and generated
in degree zero. The tensor-layer test excludes a premature ordinary
source layer; at an ordinary layer it forces a Σ-linear top. These facts
give Hom(M,−)-exactness, not merely exactness of underlying modules.

In the paper's notation, put q=s−1, F_r=F_r(Σ), and
U_d=(Σ,(Σ⊗Σ)^(d−1),Σ), where parentheses list successive layers.
The proper two-step resolutions give

```text
pd Hom(M,U_d) ≤ 2d,       pd Hom(M,F_r) ≤ 2r−2.
```

For the U_d cover the coefficient kernel has Σ-rank q². For the
nonmaximal quotient cover it has rank s²−s−1. At the maximal proper
quotient, W=ker(Σ^s→k) has dimension s²−1 and generates Σ^s as a
Σ-module, so its multiplication kernel has rank s²−s−1 as well.
These ranks and the displayed semisimple summands agree with the
layerwise kernels, including the d=1 and Q₀=0 boundary cases.

The resulting simple-module bounds are 2d+2 for C_d, 2a+1 for
Q_a with a≤L−2, 2L−1 for Q_(L−1), and 2L−3 for B_L. Their maximum
is 2L−1. This completes the equality claimed in the main theorem.

## Citation qualification

There is a bibliographic error unrelated to those proofs: the Psaroudakis
thesis is titled *Representation Dimension, Cohen-Macaulay Modules and
Triangulated Categories*, not *Homological theory of recollements of
abelian categories*. The latter is his 2014 Journal of Algebra paper.
The [author's publication list](https://sites.google.com/view/chrysostomos-psaroudakis/research)
and [institutional thesis record](https://www.didaktorika.gr/eadd/handle/10442/30049?locale=en)
separate them.

The indexed primary thesis text, printed p. 181, Corollary 5.2.5(i),
does state that repdim Λ≤3 implies repdim eΛe≤3. The journal paper's
introduction and Corollary 8.12 give the matching result
([DOI](https://doi.org/10.1016/j.jalgebra.2013.09.020)). Direct access to the
institutional PDF timed out. Thus the attribution and statement have
been located, but this audit does not independently reprove that
older theorem. The main counterexample does not use it. It supports
minimality of the ambient representation dimension four, not minimality
of the vector-space dimensions 132 and 33.

## Consequences for the existing questions

### AUS-010: both projective and injective comparisons fail

The module A_Le is projective and End_A(Ae)^op=B_L. Since A_L is
self-injective, that same module is injective. Opposite algebras have
the same representation dimension. Thus the two specified inequalities
in the original question fail over every field, with difference L−2.
This answers the inequality, not every possible quantitative comparison
suggested by the question's opening sentence.

### AUS-005: a genuine last-radical-layer counterexample

Take L=3. Then B=B₃ has dimension 33, J³=0≠J², and repdim B=5.
The quotient T=B/J²=k⊕tΣ has dimension 17 and radical square zero.
It is torsionless-finite and hence repdim T≤3: Ringel,
arXiv:1107.1861v1, `source/arxiv-source.tex`, lines 1000–1016 and
1178–1187, gives the exact theorem and this class.

For completeness the lower bound works over finite fields too. Map
T onto the radical-square-zero algebra with two loops u,v. For every
m≥1, take top and socle each k^m, let u carry top identically to
socle, and let v carry top by a single nilpotent Jordan block J_m;
both kill the socle. An endomorphism has equal top and socle matrices
commuting with J_m, together with an arbitrary top-to-socle block.
The latter blocks form a square-zero ideal and the quotient endomorphism
ring is k[J_m], which is local. These modules are indecomposable with
unbounded dimensions. Hence T is representation-infinite and repdim T=3.

Therefore the corrected proposed inequality would give

```text
5 = repdim B ≤ max(3, 1+repdim(B/J²)) = 4,
```

which is false. This refutes the substantive AUS-005 question, beyond
the previously recorded semisimple-normalization defect. The deduction
is proved/agent from Tang's audited theorem and the stated classical
radical-square-zero bound; no publication-priority claim is made.

### Ordinary Oppermann dimension is strictly smaller

Retain Claim 63's polynomial-lattice definition of Odim. The family in
Tang's host-lower-bound proof is already a polynomial Oppermann lattice
for B_L of dimension L−1. Over an infinite k, nonzero products at all
k-rational points give the required density. Over finite k, all closed
points have separable residue fields. Restriction of scalars preserves
the needed nonzero product: after extending back to the residue field,
the original point is a direct factor in the decomposition by embeddings,
and its product is still nonzero. Thus Odim(B_L)≥L−1 over every field.

Claim 63 gives Odim(B_L)+2≤repdim A_L=L+1, so

```text
Odim(B_L)=L−1,       repdim(B_L)−(Odim(B_L)+2)=L−2.
```

For the host, the inflated family and the ordinary Oppermann inequality
also give Odim(A_L)=L−1. Hence the gap in the Oppermann bound is
unbounded even for commutative local algebras. This answers negatively
the equality question recorded by Ringel in Section 6.3 of
arXiv:1107.1861v1 (TeX lines 1436–1451).

This deduction uses the lattice part of our earlier Claim 63, whose
induction/localization argument was checked in this comparison. It does
not require the more general complex assertion in that claim. Tang's
larger degree-2L−3 product lives over End(B⊕DB)^op, not in ordinary
Ext_B; it must not be substituted into Odim(B). Our previous necessary
condition is realized, not contradicted. Claim 64 also remains valid:
the host cannot be torsionless-finite since its representation dimension
is at least four.

### AUS-002 and AUS-003: stronger witnesses, unchanged truth values

The off-diagonal ideal I in A_L satisfies I²=0 and
A_L/I=B_L×B_L. Representation dimension of a finite product is the
maximum of the factors: modules and generator-cogenerators decompose
componentwise and their endomorphism rings are products. Consequently

```text
repdim(A_L/I)−repdim A_L = L−2.
```

This gives unbounded increases under square-zero quotients of Frobenius
algebras over every field. AUS-002 and AUS-003 were already refuted;
these are strengthened witnesses rather than additional resolved questions.

### Boundaries for the other threads

The paper supplies no rigid approximation category resolving AUS-036;
that remains the current directed target. It supplies no all-positive-Ext
vanishing module for the commutative ARC thread. Its parameter modules
instead have nonzero products of self-extension classes.

The host is nonsemisimple self-injective, so has infinite global
dimension, both regular injective dimensions zero, and little finitistic
dimension zero. Its two-by-two Cartan matrix has every entry equal to
b=dim B_L and determinant zero. The corner is commutative local with
socle t^(L−1)Σ of dimension s>1, hence is not Gorenstein; its two
regular injective dimensions are both infinite. Its little finitistic
dimension is zero (equivalently use the minimal-free-resolution socle
argument over an Artinian local ring). Thus these witnesses do not
refute Cartan determinant, Gorenstein symmetry, or finitistic dimension,
and do not change those threads' current claims or allocations.

## Canonical implications

- Record Tang's theorem as Claim 66 and refute the AUS-010 inequality.
- Record the exact Oppermann gap as Claim 67, retaining Claims 63–64.
- Record the substantive AUS-005 refutation as Claim 68.
- Synchronize the question dossiers, table, JSON catalog, ledger, and
  stale pool checkpoint. Retain AUS-036 as the owner-selected target.
- Add the stronger square-zero quotient consequence to AUS-002/003.
- No thread is created, parked, resumed, or closed. No manuscript is edited.
- Source artifacts are local under `references/items/hexagon/2611.00137v2/`;
  no `data/` files were produced.
