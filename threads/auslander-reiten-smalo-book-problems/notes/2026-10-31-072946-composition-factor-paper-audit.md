# Composition-factor uniqueness: audit of arXiv:2610.38813v1

Date: 2026-10-31T07:29:46+09:00
Agent: Codex (/root)

## Verdict and scope

The proof of Theorem 1.1 passes this audit. Chen–Chen–Wen–Xia establish
ARS C4 for every Artin algebra: if composition multiplicities distinguish
all indecomposable finitely generated modules, the algebra is
representation-finite. No fatal gap or missing field hypothesis was found
in the main theorem's proof and its supporting lemmas. The canonical
statement can be recorded as **proved/literature**, with this agent audit
and without an owner check or formal verification.

This account assumes familiarity with finite-length modules, radicals,
Ext, and graded modules. All modules are left modules. Write X(A) for
uniqueness of indecomposables from their vectors of simple composition
multiplicities. A brick means a nonzero module with division endomorphism
ring; it need not have endomorphism ring equal to the coefficient field.

The audit read the complete mathematical body, followed the main proof's
dependencies, checked the delicate constructions directly, and verified
the scope of its essential external inputs. It is not an exhaustive audit
of the introduction's historical attributions or a proof verification of
every classical theorem cited. The compared repository results retain
their existing evidence levels; their proofs were not independently
re-audited in this task.

## Source identity

Liang Chen, Zhenxian Chen, Yongyi Wen, Weiheng Xia,
*Composition factors and finite representation type*,
[arXiv:2610.38813v1](https://arxiv.org/abs/2610.38813v1), submitted
28 October 2026. The arXiv record listed v1 as the only version when
checked. The source acknowledges ChatGPT assistance with ideas and the
organization of arguments; this audit assesses the supplied proof.

Local source: `references/items/arxiv/2610.38813v1/source/main_5_.tex`.
Original source archive SHA-256:
`932423ab223faf81546db5dc5e58c071ceb51bed9b4d28360fa41ec9bbe1a832`.
All line ranges below refer to that frozen TeX file. Originals are retained
under the ignored reference workspace.

## Proof audit

### 1. Structural restrictions and replacement (lines 779–1540)

The reductions to a local commutative Artin base and a basic algebra
preserve the question. Lemmas 3.1–3.3 establish that each primitive corner
A_i=e_iAe_i is local Nakayama, that e_iAe_jAe_i=0 for i≠j, and that the
radical of either endpoint corner annihilates e_iAe_j.

The proof of the last assertion uses two modules with equal composition
vectors and different tops. Its pushout module really is indecomposable:
the two specified indecomposable submodules are invariant under every
endomorphism, intersect nontrivially, and generate the module. An
idempotent therefore restricts to the same scalar idempotent on both.
Merely having two intersecting indecomposable submodules would not suffice;
the invariance argument at lines 963–979 supplies the necessary step.

For the replacement lemma, let R have residue field k, let D_i be the
residue division ring of A_i, and let ℓ_i be its Loewy length. Replace A_i
by D_i[t_i;σ_i]/(t_i^ℓ_i), where σ_i is determined by the first radical
layer. Keep the off-diagonal bimodule H and its multiplication. This
construction requires no section of R→k or A_i→D_i,
and does not assume D_i separable over k. The original central maximal
ideal annihilates H and each first radical layer, so the new algebra
really is finite-dimensional over k.

The substantial issue is whether higher corner-ring information could
change the classification of modules. Lines 1100–1275 resolve it by
quotienting corner-module morphisms by the ideal of maps vanishing on
both top and socle. The table of induced maps records the σ_i twists,
including when source and target lengths differ. It identifies these
quotient categories compatibly with tops and semisimple modules.

The H-action factors through the top and lands in the corner socle.
Consequently its structure equations and morphism equations are detected
faithfully in these quotient categories: maps from a semisimple source
cannot lie nontrivially in the discarded ideal. This checks the lifting
and multiplication compatibility at lines 1278–1468. The discarded ideal
is nilpotent, since successive maps increase radical depth. Isomorphisms
modulo it lift to actual isomorphisms: lift inverse maps and invert their
composites, which differ from identities by nilpotents. Together with
fullness and density, this gives the asserted direct-sum-compatible
bijection of module classes.

Finally, applying e_i to a composition series gives
[M:S_i]=length_(A_i)(e_iM). The correspondence retains the multiplicities
of the local uniserial summands and hence this length. Thus the
replacement preserves precisely the composition vectors needed for X,
not just a weighted total dimension. No equivalence of the original
module categories is asserted or needed.

### 2. Finite residue fields (lines 1551–1697)

X gives a polynomial bound for indecomposable classes of bounded
dimension. After a finite splitting-field extension K/k of degree h,
every indecomposable over K⊗A is a summand of an extended indecomposable
over A of controlled dimension. The displayed estimate
b_(K⊗A)(d)≤hd·b_A(hd) is valid; it does not assume restriction preserves
indecomposability. Infinite representation type then contradicts this
polynomial bound through Bongartz's embedding and the
(q^p−q)/p irreducible polynomials of prime degree p over F_q.

The required direction of representation-type transport can also be
checked without the cited base-change equivalence: if K⊗A had only
finitely many indecomposables, restriction of those modules would
contain every indecomposable A-module among their summands, because
restriction of K⊗M is M^h. Thus the argument does not conceal an
inseparable scalar-extension assumption.

### 3. Infinite fields without simple self-extensions (lines 279–374, 1700–2135)

The shortest-nonbrick lemma reduces a failure of the brick property to
a nonsplit self-extension of a brick whose pullbacks to proper
submodules split. Its use of image minimality is valid, including the
dual kernel/cokernel argument. One compressed sentence can be expanded:
if the minimal image I decomposed, projecting the surjection M→I onto
a nonzero proper summand and including back into M would produce a
nonzero radical endomorphism of smaller image.

The polynomial-family lemma has another short implicit justification.
Although X only controls indecomposables, it also implies finitely many
module classes of any fixed composition vector: there are finitely many
subvectors, at most one indecomposable of each, and finitely many
multiset decompositions of the fixed vector. Thus an infinite set of
fibers has one repeated isomorphism class, as used at lines 1730–1736.

The rest of that lemma handles non-algebraically-closed fields correctly.
Finite generation of Ext over k[t] allows a repeated fiber isomorphism
to lift at some parameter. Clearing denominators and dividing out the
maximal power of t shows the generic fiber is a brick, using only that
the special fiber has a division endomorphism ring. X then identifies
the repeated fiber with the special one. A normalized nonzero map back
to the family supplies a section of the first-order extension.

Proposition 4.3 constructs a polynomial kernel family from a putative
shortest nonbrick. Vanishing Ext¹(S,S) supplies the extra map needed to
make every specialization exact. The comparison at lines 2079–2123
identifies its first-order extension with the original nonzero extension
under isomorphisms. The splitting lemma gives the contradiction.
Skowroński's Corollary 4.6 then supplies finite type from the assertion
that all indecomposables are bricks. Neither this proposition nor the
family argument requires perfectness.

### 4. Finite supports and a uniform bound (lines 2144–2879)

For a fixed finite set of multidegrees, the supported graded category
is a finite-dimensional algebra's module category. It inherits X:
forgetting grading preserves indecomposability, and two gradings on one
indecomposable differ by a shift; equality of finite supports forces
that shift to vanish. The specified diagonal radical degrees exclude
self-extensions of graded simples. Proposition 4.3 therefore makes
every indecomposable in the finite-support category a brick and gives
finitely many such classes.

This alone would not imply finite type of A. Proposition 4.5 supplies
the essential uniform bound, and its six claims check out. In particular:

- A homogeneous square-zero endomorphism with at least two nonzero
  degree coordinates becomes degree zero after quotienting by the
  primitive vector in its direction. This quotient is free abelian,
  and none of the simple-loop degrees is killed. The finite-support
  brick result applies again, giving a contradiction.
- Top-to-socle maps in both directions between nonsimple summands at
  one corner force their graded supports onto a common coordinate line.
- Overlapping intervals which are not nested yield a nonzero degree-zero
  square-zero endomorphism: the proposed map kills the source socle
  and lands in the target radical, hence commutes with H.
- A maximal interval separates the entire module into three submodules
  according to that coordinate. Indecomposability leaves only its middle
  interval, so the width in coordinate i is at most ℓ_i−1.

After a shift, every graded indecomposable is supported in the finite
box ∏_i{0,…,ℓ_i−1}. There are consequently finitely many gradable
ungraded indecomposables. The final passage to all modules uses a
projective in each block: its entire AR component is gradable, hence
finite, so the bounded-component theorem forces that block to be
representation-finite. This avoids assuming without proof that every
module was gradable initially. Section 5 then combines the two residue
field cases and the replacement to prove the stated Artin theorem.

## External inputs checked

- Bongartz, *Representation embeddings and the second Brauer–Thrall
  conjecture*, arXiv:1611.02017v5, local `arxiv-source.tex`, lines 754–769:
  the finite-free polynomial bimodule embedding and its explicit split-field
  extension. This is the same input used by repository Claim 6.
- Farnsteiner, *Support varieties, AR-components and good filtrations*,
  lecture notes dated 30 April 2009, pp. 1–6: arbitrary-field conventions;
  Corollary 1.3; Proposition 1.4(2); Theorems 1.5 and 2.1; Corollary 2.4.
  [Original](https://www.math.uni-bielefeld.de/~sek/2009/farnsteiner.pdf),
  filed as `references/items/papers/farnsteiner-graded-lectures-2009/`.
  These statements do have the required free-abelian-grading and
  arbitrary-field scope. The printed shift convention has the opposite
  sign to the audited paper, which defines and uses its own consistently.
- Skowroński, *Minimal representation-infinite Artin algebras* (1994),
  Corollary 4.6, printed p. 242: the all-bricks criterion holds for Artin
  algebras. Local text `skowronski-minimal-representation-infinite-artin.txt`,
  lines 646–655; checked against the original's page 14 image.
- ARS, *Representation Theory of Artin Algebras*, VI.1.4, printed p. 193:
  a bounded-length AR component forces a connected Artin algebra to be
  representation-finite. Checked against original PDF page 203.

The corner skew-polynomial classification, cleft-extension description,
and invariance of isomorphism classes modulo a nilpotent ideal were
checked directly in the supplied construction; the audit does not claim
separate source verification of the AAS, Eisenbud–Griffith, Beligiannis,
or Pirashvili citations. Gordon–Green provides the classical graded
context, but the explicit multigraded argument and the checked
Farnsteiner/ARS inputs suffice for the last implication.

## Comparison with current repository results

| Assertion | Repository before this audit | Effect of the paper |
|---|---|---|
| X(A) implies finite type | ARS Claim 6: finite-dimensional A with separable A/rad A; proved/agent | Theorem 1.1 covers every Artin algebra; proves the remaining C4 scope |
| A uniform finite bound on all composition-vector fibers characterizes finite type | ARS Claim 6, same separability scope | Not established in arbitrary Artin scope by this paper |
| Ordinary Brauer–Thrall II | ARS Claim 6 over infinite fields in that scope | No unrestricted C1 conclusion; two modules with one vector do not give infinitely many at infinitely many lengths |
| Composition-preserving Artin companion | Conceptual-proof Claim 47 for all representation-finite Artin algebras; proved/agent | A different construction, under X before finite type is known; no replacement of Claim 47's AR-data assertions |
| Composition-vector shortening/no-gap | Conceptual-proof Claim 48 for all representation-finite Artin algebras; proved/agent | No new general no-gap theorem or resolution of the representation-infinite campaign |

The September 6 [Galois-descent proof](2026-09-06-090317-composition-factors-and-galois-descent.md)
uses a finite splitting extension, isotypic restriction with bounded
fibers, and a fixed-vector representation embedding. The new paper's
finite-field part shares the embedding/counting idea but uses a coarser
polynomial counting bound. Its substantive extension beyond the
repository's C4 theorem is the Artin replacement together with the
infinite-field deformation and multigrading argument.

The October 23 [Artin companion](../../multiplicative-basis-conceptual-proof/notes/2026-10-23-075402-artin-companions-and-composition-vector-transfer.md)
starts from an already representation-finite category and applies
Iyama's associated-graded realization. It preserves more AR information,
but cannot be used to deduce finite type from X without circularity.
The paper's corner replacement is applicable before that conclusion.
Conversely, it does not establish the repository's general companion
or shortening results. Combining its C4 theorem with recorded Claim 48
does give shortening for X-algebras, with the latter input's unchanged
proved/agent status; no additional independent catalog claim is needed.

The repository note predates the preprint, but neither chronology nor
mathematical overlap establishes public priority, author access, or
dependence on private work. No such attribution claim is made here.
Finite representation type still does not imply X; the oriented
two-cycle with radical square zero remains a valid counterexample.

## Canonical implications

- Add ARS Claim 10 for full-Artin C4 at proved/literature and update the
  C4 entries in the ledger and status report.
- Retain Claim 6: its bounded-fiber and ordinary Brauer–Thrall conclusions
  are not subsumed by the paper. Keep its original scope and provenance.
- Leave C1's unresolved broader scope, the no-gap campaign, and the
  companion claims unchanged. This literature resolution is not a new
  agent campaign resolution and changes no owner direction or tally.
- No manuscript edit, algebra computation, or `data/` output is part of
  this checkpoint.
