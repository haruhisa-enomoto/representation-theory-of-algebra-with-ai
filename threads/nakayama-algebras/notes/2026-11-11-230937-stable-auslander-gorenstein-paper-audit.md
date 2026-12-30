Date: 2026-11-11T23:09:37+09:00
Agent: Codex /root
Type: literature and mathematical audit

# Audit of Gorenstein dimensions for stable Auslander algebras

## Verdict and scope

The principal results of arXiv:2611.14057v1 survive this audit, with the
elementary corrections and boundary-case completions below. They support
`proved/literature` in the paper's actual setting: connected, split,
nonsemisimple Nakayama bound-quiver algebras over an arbitrary field.
The audit found no obstruction to the three-distance formula, the
finiteness criterion, Gorenstein symmetry, the finitistic Gorenstein
dimension formula, or attainment on projectives indexed by simple modules.
This is an agent audit, not an owner check or formal verification.

The body of the paper was read in full. The argument checks follow its
homological input, forest lemmas, dimension formulas and opposite-algebra
correspondence. The cited Auslander–Reiten construction was checked in the
original work; the exact Sen and Ringel inputs were matched to local primary
sources. This is not a recursive audit of all results in those older papers.
The finite A4 example was reproduced over Q, and the final radical-square-zero
example checked by hand. The separate QPA assertion `findim B=5` in
`fGd.less.than.findim` remains **unverified here**. Figures and every incidental
numerical example were not independently regenerated.

The result excludes this class of stable Auslander algebras as ordinary
Gorenstein-symmetry counterexamples. It neither settles GSC for arbitrary
algebras nor for stable Auslander algebras of arbitrary representation-finite
algebras. No manuscript or owner campaign direction is changed.

## Bibliographic identity and locators

- Odysseas Giatagantzidis, Carolin Hartung, Nupur Jain, René Marczinzik,
  Martin Rubey and Sven Schmitz, *Gorenstein dimensions for stable Auslander
  algebras of Nakayama algebras*, 2026.
- Exact version: [arXiv:2611.14057v1](https://arxiv.org/abs/2611.14057v1),
  submitted 10 November 2026. The version was resolved from the arXiv record,
  then fetched with `uv run python tools/fetch_arxiv.py 2611.14057v1 --source-only`.
- Local original: `references/items/arxiv/2611.14057v1/original/source.tar.gz`;
  SHA-256 `fa9996b696a973c08c714c0479290c3807421b86a3a77346324f1955299e8b05`.
- All line locators below refer to
  `references/items/arxiv/2611.14057v1/source/main.tex`, SHA-256
  `6ae88e1b371a3522a34023bc5ce1b50ef62c3e0efe856a6f546f689ff0b1c2b7`.
  No source original was edited.

| Material | TeX lines / labels |
|---|---|
| Main statements | 185–268, `mainresult1`, `lettercor`, `mainresult2`, `mainresult3` |
| Right-module conventions and actual algebra scope | 294–400 |
| Auslander–Reiten coresolutions and transpose duality | 457–527, `theoreminjcoresstableaus`, `Aus.op` |
| Forest, floors, S-lemma and distance bounds | 540–938; 1215–1254 |
| Module injective dimension and three-distance formula | 945–1047, `lemma:distances`, `three:distance:formula` |
| Evenness and finitistic dimension | 1075–1200, `prop:even`, `prop:findimA` |
| Infinite-global-dimension formula and IG scaling | 1328–1431, `prop:infinite:height`, `cor:finGordim&findim`, `prop:iwanaga-gorenstein` |
| Simple attainment | 1480–1689, `thm:idim-simple-finite`, `theorem:simples` |
| Finiteness criterion and GSC | 1706–1812, `theo:three:components:left:vertex`, `proposition:Gorenstein:symmetry` |
| Finitistic symmetry | 1855–1900, `fingordim.symmetry` |
| Limitations beyond Nakayama | 1911–2004, `not.at.simples`, `fingordim.nonsymmetry` |

## Conventions and exact conclusions

Let A=kQ/I be as above, X the direct sum of one representative of each
indecomposable right A-module, and B=End_stable,A(X), where stable maps are
maps modulo those factoring through projectives. For an indecomposable
nonprojective M put Pbar_M=Hom_stable,A(X,M), a **right** projective B-module.
The composition convention is the usual one giving this right action by
precomposition. Transpose, rather than k-duality alone, identifies
B^op with the stable Auslander algebra of A^op.

Write fG(R) for the supremum of finite injective dimensions of nonzero
finitely generated projective right R-modules. The authors prescribe infinity
if there are no such modules; the nonzero qualification makes that convention
explicit. It is not the little finitistic dimension and not the supremum of
finite Gorenstein-projective dimensions of arbitrary modules.

If c_i and d_i are the lengths of e_iA and D(Ae_i), extend them periodically
to Z. Put psi(i)=i-d_i and gamma(i)=i+c_i. The coresolution forest F has
arrows i→psi(i). Its components have unique doubly infinite spines. A floor
consists of vertices meeting a common ancestor after the same number of
steps. It is an integer interval with one spine vertex. A left vertex is
smaller than that spine vertex on its floor. Let h be the maximum distance
to a spine. These definitions also work with the periodic extension of a
linear Kupisch series; the infinite forest must not be confused with the
finite coresolution quiver modulo the number of simples.

For M=M(i,k)=e_iA/e_iJ^k, 1<=k<c_i, let

```text
a=id_A Omega(M)=dist(i+k-1,gamma(i)-1)-1,
b=id_A P(M)    =dist(i-1,gamma(i)-1)-1,
c=id_A M       =dist(i-1,i+k-1)-1,
d=min(a,b,c).
```

Distances between components are infinite. If d is finite, then

```text
id_B Pbar_M = 3d-1  if a=d;
             3d    if b=d<a;
             3d+1  otherwise.
```

If a=b=c=infinity the answer is infinity. Every finite answer is even.
The priority between cases matters when a minimum is attained twice.

The resulting global statements are:

1. `id(B_B)=infinity` exactly when F has at least three components and
   a left vertex. The same condition holds for A^op; hence
   `id(B_B)=id(_B B)`, including when both are infinite.
2. If `gldim A=infinity` and f=`findim A`, then fG(B)=3f for even f,
   and fG(B)=3f+1 for odd f. Equivalently it is 6h if a non-left vertex
   attains h, and 6h-2 otherwise. One must still apply the finiteness
   criterion to replace fG(B) by id(B_B).
3. For every A in scope, fG(B) is finite, equals fG(B^op), and is the
   maximum of id(Pbar_S) over simple nonprojective right A-modules S.
4. If A is Iwanaga–Gorenstein then B is too. If also `gldim A=infinity`,
   then `id(B_B)=3 id(A_A)`.
5. If g=`gldim A<infinity`, B has finite global dimension, attained at
   one of the Pbar_S, and
   `gldim B <= min(3g-1, 6 ceil(g/2)-2)`.

In particular the formula 3f or 3f+1 must not be applied to finite-global-
dimension A. If A has infinite global dimension, finite positive id(B_B)
cannot be two. Thus the paper does not supply a new singular dimension-two
case for the unrestricted campaign.

## Proof audit

### Homological input and the first zero

Auslander–Reiten, *Stable equivalence of Artin algebras*, LNM 353,
I.3.2–I.3.3, supplies the injective objects Ext^1(-,N), the projectives
Hom_stable(-,M), and the long exact Ext coresolution. The discussion after
I.3.3 supplies the costable-Hom criterion for maps between Ext^1 functors.
II.3.9 supplies `gldim B<=3gldim A-1` when the latter is finite.

These were read in the catalogued retyped PDF
`references/items/papers/benson-auslander-reiten-stable-equivalence-of-artin-algebras-retyped/original/stable-equivalence-of-Artin-algebras-retyped.pdf`.
The existing text derivative is
`references/derived/text/auslander-reiten-stable-equivalence-artin-algebras.txt`,
lines 375–457 and 1104–1110. Rendered PDF pages 6, 7 and 15 were visually
checked because the derivative has unresolved mathematical glyphs. Their
numbering differs from the published page locators in the new paper.

The crucial extra input in the new paper is minimality for Nakayama A.
Here is an expansion of its compressed argument. Starting with a nonsplit
short exact sequence 0→U→V→W→0 of nonzero uniserials, U and V have the
same injective envelope I. Rotating through I gives

```text
0 → W → I/U → I/V → 0.
```

As long as the indicated terms are nonzero, this is again a nonsplit
sequence of uniserials; the middle module is indecomposable. Repeating this
rotation describes the connecting maps as well as the dimension-shifted
maps in the Ext coresolution. An inclusion U→V can factor through an
injective only if V is injective: extending through I(U)=I(V) gives a map
injective on the essential socle. A proper quotient V→W can factor through
an injective only if V is injective: any map I(V)→W sends the proper
radical submodule V into rad W, so cannot restrict to a surjection.
Thus consecutive Ext maps before the first zero are nonzero.

Every nonzero injective term is indecomposable, hence uniform. Exactness
and the nonzero incoming maps make its kernel essential. The truncated
complex is therefore minimal. Its terms in degrees 3r,3r+1,3r+2 are
Ext^(r+1)(X,Omega M), Ext^(r+1)(X,P(M)), Ext^(r+1)(X,M), respectively.
The first zero yields exactly the three cases above. In particular the
formal value -1 in the first case at d=0 cannot occur: an injective
Omega(M) would split off P(M), contradicting nonprojectivity of M.

### Forest calculations and maxima

The endpoint update under cosyzygy gives the distance formula directly;
the allowed module endpoints lie on at most two adjacent levels. The
S-lemma follows from
`psi(gamma(i)-1)<=i-1<psi(gamma(i))`, itself a translation of the
Kupisch/coKupisch relation. These are the inputs used in the distance
comparisons; no numerical picture is needed.

The three pairwise distances are all infinite exactly when the three
endpoints lie in different components. With a leftmost left leaf of maximum
left height, the projective endpoint lies in the previous component and
the interval passes through every other component. If there are at least
three components, an interior endpoint supplies the third. Conversely,
absence of left vertices puts both projective endpoints in the same
component. This proves the finiteness criterion.

The upper bounds come from the common-ancestor distance bound
`dist(u,v)<=2h+|level(u)-level(v)|`. For infinite global dimension,
rightmost maximum-height leaves give the claimed 6h or 6h-2 simple
attainers; the other cases are bounded by the three-distance formula and
its evenness. The self-injective h=0 case must be handled separately.

For finite global dimension, the three-region partition in
`lemma:minimal-distance` preserves or increases each pairwise distance.
The last vertex of the first terminating finite region gives the simple
attainer in `lemma:larger-simple`. The final equal-minimum case must retain
the priority among the three formula cases; the proof of `theorem:simples`
does this. It is stronger than choosing an arbitrary leaf of maximum
height, which the subsequent example correctly warns against.

### Opposites and external inputs

With compatible reversed labels (up to translation of the periodic indices),
negation identifies F_(psi,A^op) with F_(gamma,A). Floor minima in F_psi
are exactly the vertices of spines in F_gamma. This identifies the finite
sets of components and exchanges floor minima with spine vertices.
A floor with a left vertex still has one after passing to the opposite.
This verifies the GSC argument without assuming GSC for arbitrary
endomorphism rings or quotients.

Sen's arXiv:1903.04645v3, `source/arxiv-source.tex`, lines 2306–2319,
states left-right symmetry of findim for cyclic Nakayama algebras (finite
global dimension is separated at the start of its proof). This is the exact
input used at lines 1180–1184 of the audited paper. Together with the
infinite-global-dimension formula, it also gives a short route to
fG(B)=fG(B^op). In finite global dimension, use the finite global dimensions
of B and B^op instead.

Ringel's arXiv:2008.10044v4, `source/arxiv-source.tex`, lines 3656–3718,
Appendix A.1 and Corollary 2, identifies stabilization heights of the two
functional digraphs and proves their equality for cyclic Nakayama algebras.
That is the height input needed in the paper's alternate forest proof of
finitistic symmetry in the infinite-global-dimension case. The cited
corollary is stated for cyclic algebras; the linear case does not require
it here. The final claim to “recover” Sen should be read with its dependency
order in view: `prop:findimA` already invokes Sen. This audit uses Sen as
an explicit prior input, not the final corollary as a new independent proof.

## Corrections and completions in v1

These do not invalidate the principal conclusions.

- Lines 993–997 (`lemma:infinitegldim`) omit **minus one** in the displayed
  global-dimension formula: it is max_i(dist(i-1,i)-1). The finiteness
  equivalence is unaffected.
- Lines 1315–1323 (`arbitrarily.larger`) give `gldim A=n-2` for the linear
  radical-square-zero algebra on n vertices. The correct value is **n-1**:
  Omega(S_i)=S_(i+1) up to the projective sink. Its semisimple stable
  Auslander algebra still has global dimension zero, so the example's
  intended unbounded gap survives.
- Line 1344 wrongly infers the existence of a leaf from infinite global
  dimension alone. Separate the self-injective case h=0 first: its stable
  Auslander algebra is self-injective, so fG=0 and the statement is valid.
- Line 1420 in `prop:iwanaga-gorenstein` must use **i-1**, not i, as the
  first endpoint of P_i. The following endpoint argument uses the correct
  vertices and proves the stated scaling.
- Line 1784 in `lemma:cyclic:vertices` calls **psi(i^(j))** the smallest
  child. The intended child is **i^(j)**; its parent is psi(i^(j)).
  The resulting identity gamma(i^(j-1))=i^(j) is correct.
- In `lemma:larger-simple`, set ell=level(i'-1); the symbol is used without
  being introduced. In the last displayed chain of `theorem:simples`
  (line 1681), distances are d+1, not d. The comparisons are unchanged.
- The proof of `fingordim.symmetry` starts with a formula that assumes
  infinite global dimension. Supply the finite-global-dimension case first
  using the classical AR bound and equality of left/right global dimension.
  Also separate h=0; when h=1, the initial nonvertebra already establishes
  the required lower bound and no negative-index v_j is needed. Alternatively
  use the preceding Sen-based proof, which avoids these omissions.

The phrase “strictly decreasing” applied to psi means psi(i)<i, not that
psi reverses order; psi is order preserving. The prose before the S-lemma
also misidentifies gamma(i)-1: it is the **socle index of P_i**, not the
top index of the injective corresponding to i. Use the formulas rather
than those phrases.

## Checks of the limiting examples

### The hereditary A4 example

The example `not.at.simples` is correct over Q in the reproduced calculation.
For Q: 1→2←3→4, the six nonprojective intervals are S1,U=M13,V=M14,
W=M23,S3,Z=M34. Because A is hereditary, Hom from a nonprojective
indecomposable to a projective vanishes: its image is projective, and the
surjection onto that image would split. Thus the ordinary endomorphism
algebra of these six modules is already the stable endomorphism algebra.

The displayed arrows correspond to the natural projections and inclusions
between intervals, in the reverse direction for the right-projective quiver.
They satisfy alpha*epsilon=0 and beta*delta=gamma*zeta. Their composites
span the Hom spaces (total dimension 15), verifying the presentation.
The table of projective injective dimensions is [1,1,2,2,1,1] in the
paper's order, whereas the two simple-indexed projectives have dimension 1.
The exact QPA check and manifest are in
[the computation record](../../../results/nakayama-algebras/audit-2611-14057-a4.md).
That computation has rational-field scope and is not evidence for all
representation-finite algebras.

### Finitistic Gorenstein dimension need not be symmetric

The example `fingordim.nonsymmetry` also checks out by a field-independent
module argument. Let Q have arrows alpha:1→2, beta:2→1, gamma:2→3 and
relations alpha*beta=beta*alpha=alpha*gamma=0. All products of two arrows
are zero. With right-module conventions, P1=I2 is projective-injective,
P2 has top S2 and socle S1⊕S3, and P3=S3. The injectives I1,I3 have
top S2 and socles S1,S3 respectively.

The injective envelope of P2 is I1⊕I3 with cokernel S2. The cosyzygies of
S2 and S1 alternate, since I(S2)=P1 and I(S1)=I1. The cosyzygy of S3
is S2. Thus the right projective injective dimensions are [0,infinity,
infinity]. Dually, the left projective injective dimensions are the right
projective dimensions of I1,I2,I3. They are [1,0,infinity]: I1 is the
quotient of P2 by the projective S3, I2=P1, and Omega(I3)=S1. Finally
Omega(S1)=S2 and Omega(S2)=S1⊕S3 ensure nontermination.
Therefore fG(A)=0 and fG(A^op)=1 although both regular injective dimensions
are infinite. This is **not** a counterexample to ordinary GSC.

### Unreproduced numerical assertion

At lines 1437–1444, for coKupisch series [4,4,4,3], the new formula supports
fG(B)=4. The equalities `findim B=findim B^op=5` are attributed to a QPA
enumeration without an accompanying certificate in the source archive.
This audit has not reproduced that enumeration and does not promote those
two numerical equalities to a repository claim. None of the main proofs
depends on them.

## Canonical implications

- Add the modulewise dimension formula, global classification and symmetry,
  and simple-attainment theorem to `nakayama-algebras:2–4`.
- Cross-reference `nakayama-algebras:3` from the Gorenstein-symmetry proof
  thread as a checked restricted class. The general target remains open.
- Retain primary ownership here; do not duplicate these claims in the
  GSC catalog. No new research thread, campaign, owner priority or change
  to a manuscript follows from this audit.
