# What the extension-closure construction means in τ-category calculus

Date: 2026-09-15T21:26:03+09:00
Agent: /root
Status: proved/agent for the deductions below; source statements have the
specific scopes recorded in the source audit. No universal circuit-to-ladder
realization theorem is asserted.

The owner requested an honest comparison with Iyama's τ-category
combinatorics, retaining the immediate module-category setting. There are
two precise connections: a hammock interpretation of the circuit method,
and an actual ladder-based extension-closure test for generating additive
subcategories. They do not establish a general local ladder recursion for
all extension implications.

## 1. Source check

Read Iyama, *τ-Categories I: Ladders*, Algebras and Representation Theory
8 (2005), 297–321, DOI
[10.1007/s10468-005-0968-5](https://doi.org/10.1007/s10468-005-0968-5):

- 3.3: existence for special maps, including the zero/source maps used in
  the radical-layer constructions. It does not say an arbitrary morphism
  has a ladder determined by its source and target.
- 4.1–4.2: ladders describe projective presentations and radical layers
  of the associated cokernel functor.
- 7.1–7.4: recursion, its required semisimplicity hypothesis, radical
  nilpotence, and strictness. The semisimple functor in 7.1 is the
  **covariant** cokernel when computing a right ladder. The superscript was
  checked again in the original page image.

Local evidence: `references/derived/text/iyama-tau-categories-i.txt`, lines
532–543, 783–870, 1366–1479; visually checked
`references/derived/pages/iyama-tau-categories-i/tau-categories-I_p18.png`
(printed p. 314). The original is the cataloged Benson journal PDF.

Also read Iyama–Nakaoka–Palu, *Auslander–Reiten theory in extriangulated
categories*, [arXiv:1805.03776v3](https://arxiv.org/abs/1805.03776v3),
local `references/items/arxiv/1805.03776v3/source/arxiv-source.tex`:

- lines 2367–2484: τ-sequences, strict module categories, ladder existence,
  the θ_i recursion, and its explicit relationship to hammocks;
- lines 3726–3765: the AR combinatorics corollary, in its stated stable or
  costable setting, identifying normalized Hom lengths with sums of layers;
- lines 3488–3497 and 4039–4050: mesh categories and reconstruction of
  the associated completely graded category. This does not identify an
  arbitrary original category with its mesh category;
- lines 1141–1165: ARS duality and its existence from almost split
  extensions, used for the stable/costable Ext-vanishing interpretation.

Iyama II, 1.3(5) and 1.4(2)–(3), supplies the quotient τ-category input
already checked in the
[finite-AR audit](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md).
The zero-middle correction in the quotient translation remains essential.

## 2. Circuits as comparisons of Hom-hammocks

Let A be a representation-finite Artin algebra. Use normalized lengths
under precomposition by End(U); over a split field these are Hom dimensions.
Write θX for the incoming almost-split middle, including θP=rad P, and
put τP=0 at projectives. Iyama's recursion is

    r₀(X)=e_X,    r₁(X)=θe_X,
    rᵢ(X)=(θrᵢ₋₁(X)−τrᵢ₋₂(X))_+.

Its U-coordinate counts the normalized radical layer from U to X. It
terminates, and h_X=Σᵢrᵢ(X) is the column of normalized Hom lengths into X.
Let H have columns h_X. In the module case, strictness permits dropping
the positive part in this particular recursion. Summation gives

    B_full H = I,    B_full=I−θ+τ.

Thus H=B_full^−1, in agreement with the simple-functor projective-resolution
identity H B_full=I. The full matrix includes the boundary columns
e_P−[rad P]. These are essential for the inverse formula but are not
extension mesh relations.

Let B_np consist only of the nonprojective columns, and E_np the same
columns of the identity matrix. Then

    H [ B_np | −I ] = [ E_np | −H ].                       (1)

Left multiplication by an invertible matrix preserves every coefficient
dependence, including its support and signs. Hence the signed circuits
constructed in the
[preceding note](2026-09-15-211213-finite-ar-signed-circuit-classification.md)
can equally be constructed from unit vectors at nonprojectives and the
negative Hom-hammock columns computed by ladders.

A certificate B_np a=p−q, with a≥0 and p,q disjoint nonnegative integer
vectors, says exactly

    H p−H q ≥0, with equality at every projective row.      (2)

In module language, N=⊕X^p_X and M=⊕X^q_X have equal ordinary K₀ classes,
and the Hom-hammock of N dominates that of M. Equality on projective rows
gives equality of the simple composition multiplicities. The established
Hom-order/degeneration argument then forces M whenever N belongs to an
extension- and summand-closed subcategory.

This is a precise τ-combinatorial interpretation of the circuit method.
However the minimal signed-dependency search remains an additional global
operation. A circuit is not specified by the initial data of an ordinary
Iyama recursion. Also p−q records only an Euler relation; it is not an
assertion that p splits into the two endpoints of one short exact sequence
with middle term q. The earlier proof deliberately uses degeneration and
summand closure at this point.

## 3. An actual ladder test when the subcategory contains projectives

Let S be an indecomposable support containing every projective and
C=add S. For each indecomposable X take the minimal right approximation

    0 → K_X → C_X → X → 0,    C_X∈C.                      (3)

The last map is surjective because C contains the projectives.

**Proposition.** C is extension-closed if and only if

    Ext¹_A(T,K_X)=0 for every T∈S and every indecomposable X. (4)

**Proof of necessity.** This is Wakamatsu's lemma; the following argument
specifies the hypotheses needed here. For any minimal right approximation
f:M→X and T∈C, extension closure implies Ext¹(T,f) is injective. Indeed,
if an extension 0→M→Z→T→0 becomes split after pushout along f, there is
a map Z→X extending f. Since Z∈C it factors through f. Right minimality
then makes the composite M→Z→M invertible, so the extension splits.
For the surjective f in (3), right approximation makes Hom(T,M)→Hom(T,X)
surjective. The long exact sequence identifies Ext¹(T,K_X) with the kernel
of Ext¹(T,f). This proves (4).

**Proof of sufficiency.** Extend (3) and (4) to arbitrary X by direct sums.
Suppose 0→U→E→V→0 has U,V∈C, and use (3) for E. Vanishing of
Ext¹(U,K_E) and Ext¹(V,K_E) implies Ext¹(E,K_E)=0 by the long exact
sequence in the first variable. Thus the approximation sequence of E
splits, making E a direct summand of C_E. Hence E∈C. ∎

All parts of (4) have ladder calculations from the marked valued AR graph:

1. Compute the support of K_X by the quotient and reverse-socle ladders
   of the [ENO-018 proof](2026-09-14-075808-eno018-minimal-approximation-reconstruction.md).
2. Form the costable τ-category (mod A)/[inj A].
3. For each nonprojective T∈S and each indecomposable U occurring in K_X,
   compute its factor-Hom hammock into τT. AR duality gives

       Ext¹_A(T,U)=0 iff Hom_(mod A)/[inj A](U,τT)=0.

The quotient Hom computations are precisely the established positive-part
ladder recursions. No circuit enumeration or linear feasibility is required.
Only kernel supports are needed, so the positive residue-length ratios in
the Artin multiplicity formula can be omitted: a kernel multiplicity is
positive exactly when the corresponding integer socle value is positive.
The test therefore uses integer ladder values even in the nonsplit Artin
scope. There is a dual test for subcategories containing all injectives.

## 4. The boundary for arbitrary supports

For representations of 1→2, take C=add(S₁,S₂). The approximation of the
indecomposable projective P₁=[1,2] is the inclusion S₂→P₁, whose kernel
is zero. The approximations of the two simples are identities. Thus all
approximation kernels vanish, but 0→S₂→P₁→S₁→0 shows that C is not
extension-closed. The projective hypothesis in Section 3 cannot be dropped.
This is an elementary analytical example, not a computational claim.

There is still a correct approximation criterion for arbitrary C=add S:

    C is extension-closed iff Ext¹_A(T,f_X) is injective
    for every T∈S and every minimal right approximation f_X. (5)

Necessity was proved above without using surjectivity of f_X. For
sufficiency, let δ represent 0→U --i→E --p→V→0 with U,V∈C, and take
f:M→E. Lift i=fg by approximation. Then f_*(g_*δ)=i_*δ=0, so (5)
implies g_*δ=0. Consequently there exists h:E→M with hi=g. The map
1_E−fh annihilates i and therefore equals tp for some t:V→E. Since V∈C,
write t=fu. Now 1_E=f(h+up), showing E is a summand of M∈C.
The criterion for indecomposable targets implies it for E by direct sums.

Criterion (5) involves induced maps on Ext, not merely kernels as objects
or dimensions of Ext groups. Under AR duality these become surjectivity
questions for composition maps in the costable category. Iyama's 7.1 does
not automatically apply to these arbitrary approximation morphisms: both
ladder existence and the appropriate semisimple-cokernel hypothesis need
justification. No general local recursion for (5) is proved here.

## Canonical implications

The circuit classification remains the complete general finite construction.
Equation (1) provides its exact hammock interpretation. The generating and
cogenerating cases additionally have a direct ladder test via approximation
kernels/cokernels and stable Hom vanishing. Criterion (5) records the precise
remaining map-level problem for a general approximation-based approach.
Link this mechanism under the existing extension-closure claim; do not mark
a general circuit-to-ladder realization as established or start a new program.
