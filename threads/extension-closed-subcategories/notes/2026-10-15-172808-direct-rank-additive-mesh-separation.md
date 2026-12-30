# Direct mesh separation for arrow-rank-additive extensions

Date: 2026-10-15T17:28:08+09:00
Agent: OpenAI coding agent
Status: proved/agent; not independently audited or owner-checked
Question: covering-free-string-closure

## Purpose and limits

The owner resumed the full covering-free local-closure goal and requested
other routes after the general overlap-pivot attack stalled. This note develops
the numerical route without assuming that local closure implies extension
closure.

The earlier [rank-additive reduction](2026-10-14-231005-covering-free-reduction-to-rank-additive-extensions.md)
used an image-insertion algebra to obtain separating weights for a support
already closed under arrow-rank-additive extensions. Here we give a direct
proof of that separation statement and identify its exact mesh system.
This simplifies an existing reduction; it does **not** supply the still-missing
implication from local overlap closure. No stronger theorem about the desired
supports is claimed.

The general finite-type mesh and Hom-order ingredients have already been
established in the [mesh-weight note](../../enomoto-questions/notes/2026-09-14-083527-eno011-extension-closure-mesh-weights.md).
The present argument is an adaptation of those algebraic proofs, not a
literature-novelty claim. No calculation is a proof input.

## 1. Statement

Let A=kQ/I be a representation-finite string algebra over an arbitrary field.
Keep the original monomial relations, of arbitrary lengths. Let Ω be the finite
set of indecomposable strings modulo inversion; a trivial string is a nonzero
vertex simple. Let S⊆Ω and C=add S, including isomorphism and summand closure.

For an exact sequence σ:0→U→E→V→0, write

    δ_a(σ) = rank E(a) − rank U(a) − rank V(a) ≥ 0.

It is **rank-additive** when every δ_a(σ) is zero. For each ambient AR sequence

    0 → τT → B_T → T → 0,

let r_T=[τT]+[T]−[B_T] in split indecomposable coordinates. Let R₂ be the
matrix whose columns are those r_T for which B_T has two indecomposable
summands, counted with multiplicity.

**Theorem.** The following are equivalent:

1. C is closed under every rank-additive extension.
2. There is a rational function b on Ω with

       b=0 on S,   b≥1 on Ω\S,   R₂ᵗ b≥0.

Moreover, a real-valued additive function on modules is subadditive on all
rank-additive extensions if and only if it satisfies R₂ᵗ b≥0. This last
assertion does not assume nonnegativity of b or closure of S.

In particular, the inequalities for **all** admissible overlaps and those for
just the two-middle ambient AR meshes define the same cone of functions.
Here this is a numerical statement, not an assertion that closing supports
under individual AR middles suffices.

## 2. Why only two-middle meshes contribute

For a sum of string modules define

    c(X) = dim_k X − Σ_a rank X(a).

On a single string the number of coefficient vertices exceeds the number of
coefficient edges by one. Each arrow matrix has rank equal to the number of
occurrences of that arrow, including either orientation. Consequently c(X)
is the number of indecomposable summands of X, counted with multiplicity.
For every exact sequence σ,

    c(U)+c(V)−c(E) = Σ_a δ_a(σ).                       (1)

The direct string AR formulas give either one or two middle summands. Thus
an AR sequence is rank-additive exactly when it has two middle summands:
the right side of (1) is then zero, and every summand δ_a is nonnegative.
For a one-middle mesh that sum equals one.

For an arbitrary exact sequence the finite functor-defect formula gives

    [U]+[V]−[E] = Σ_T m_T r_T,   m_T≥0,                (2)

where T ranges over nonprojective indecomposables and the coefficients are
nonnegative composition multiplicities. If σ is rank-additive, applying c
to (2) gives

    0 = Σ_(one-middle meshes T) m_T.

Every coefficient of a one-middle mesh therefore vanishes. Applying b to
the remaining terms proves subadditivity from R₂ᵗb≥0. The converse follows
by testing on the two-middle AR sequences themselves.

Every elementary overlap is rank-additive, since it preserves the total
occurrence count of each arrow. Thus the reduced mesh inequalities imply all
overlap inequalities. Conversely each two-middle AR mesh is an admissible
overlap by the direct string AR formulas. This proves the final assertion
of the theorem as well.

## 3. Image saturation and composition

We record directly the exact-structure fact needed for separation; no auxiliary
algebra is necessary.

For a submodule L⊆M, rank additivity of
0→L→M→M/L→0 is equivalent, for every arrow a:s→t, to

    L_t ∩ im M(a) = im L(a).                           (3)

Indeed im(M/L)(a) is the image of im M(a) modulo L_t. Its dimension gives
this equivalence. Suppose L⊆M⊆N and both inclusions satisfy (3). Then

    L_t ∩ im N(a)
      = L_t ∩ (M_t ∩ im N(a))
      = L_t ∩ im M(a)
      = im L(a).

Thus the composite inclusion satisfies (3). Also the induced inclusion
M/L⊆N/L satisfies (3). To check this, an element of M_t/L_t represented by
an element of im N(a) already has a representative in
M_t∩im N(a)=im M(a), since L_t⊆M_t. The image spaces in the quotients are
therefore the required ones.

Consequently, composing rank-additive inclusions and taking the corresponding
successive quotient sequences preserves rank additivity. Direct sums and
isomorphic sequences also preserve it.

## 4. Reversing a rank-additive degeneration

Suppose C is rank-additive-extension- and summand-closed, N∈C, and there is a
rank-additive exact sequence

    0 → Z --(f,g)→ Z⊕M → N → 0.                       (4)

Then M∈C. Here is the same nilpotent-unfolding argument as for ordinary
extension closure, with rank additivity checked explicitly.

By Fitting decomposition, cancel the split invertible part of f, using a
block automorphism of Z⊕M to eliminate the associated part of g. The remaining
sequence is still rank-additive: the cancelled split sequence has zero arrow
rank defects. Hence suppose f^r=0. For n≥1 put

    i_n(z)=(f^n z, gf^(n−1)z, …, gfz, gz) ∈ Z⊕M^n,
    Q_n=coker i_n.

The maps i_n are composites of the inclusions obtained from (f,g) by adjoining
identities on copies of M. Each successive inclusion is rank-additive and
has cokernel N. Section 3 therefore gives rank-additive sequences

    Q_1≅N,   0 → Q_(n−1) → Q_n → N → 0.

It follows that Q_n∈C for every n. Since f^r=0, the image of i_r has zero
component in the first Z summand. Thus Z is a direct summand of Q_r and
belongs to C. Now (4) and summand closure put M in C.

This is an algebraic iteration of a module endomorphism. It is not a covering,
a lift of a string to another quiver, or an assertion that Hom order equals
extension order.

## 5. Separation and its exact obstruction

Let D=Ω\S. Apply the finite rational alternative to

    (R₂)_Dᵗ b_D≥0,   b_D≥1.

If the system is infeasible, there is a rational vector a≥0 such that

    z=R₂a,   z_D≤0,   z_d<0 for some d∈D.              (5)

Scale to integral coordinates and form actual modules

    [N]=z_+,   [M]=(−z)_+.

Then N∈C and M∉C. Since each column of R₂ is an exact rank-additive relation,
M and N have the same ordinary dimension vector and the same rank on every
arrow. The normalized Hom/mesh identity gives Hom(M)≤Hom(N): more explicitly,
the Hom-dimension difference is the nonnegative vector a padded by zeros at
all other mesh and projective coordinates.

The algebraic finite-type Artin Hom-order theorem consequently supplies an
exact sequence of the form (4). Its arrow rank defect is

    rank(Z⊕M)(a)−rank Z(a)−rank N(a)
       = rank M(a)−rank N(a)=0.

Section 4 would therefore imply M∈C, a contradiction. This proves necessity
of the separating weights under hypothesis 1. Sufficiency follows from
Section 2: for a rank-additive sequence with U,V∈C,

    0≤b(E)≤b(U)+b(V)=0,

so all its middle summands belong to C. This completes the theorem.

## 6. What remains in the numerical attack

The missing statement is now precisely this:

> For a support S closed under admissible arrow joins and overlap middles,
> the certificate (5) cannot exist.

The support closure rules alone are Boolean implications. Inequality (5)
allows cancellation among many two-middle mesh columns. Excluding such a
certificate requires an additional argument; applying the theorem of Section 1
to S before proving its rank-additive extension closure would be circular.

The original cut-minimization lemma still finishes the full theorem once these
weights have been constructed: it adds the arrow inequalities while preserving
the zero set of an arrow-closed support. This would handle arbitrary classes
and decomposable endpoints. Necessity and the closure-iteration consequence
would then be immediate, but they do not fill the present sufficiency gap.

A first distance-to-support ansatz was investigated in scratch. Neither that
ansatz nor any numerical probe is used in this note. The next structural issue
is cancellation in (5), especially across closed sectional paths. The existing
Zwara theorem equating Hom and extension orders under an extra sectional-path
hypothesis cannot be imported without that hypothesis. No such import is made.

## Covering-free dependency account and canonical implications

- The direct string AR formulas and functor-defect decomposition are the same
  inputs documented in the [covering-free simplicity proof](2026-10-14-220427-covering-free-simplicity-by-cut-minimized-mesh-weights.md).
- The normalized Hom/mesh identity and the algebraic Artin Hom-order theorem
  are used in exactly the scope proved in the general mesh-weight note linked
  above. Its Fitting argument is adapted in Sections 3–4 rather than assuming
  an unproved relative-exact theorem.
- Arbitrary relations and repetitions enter only through actual string modules
  and their direct AR formulas. No occurrence is removed by a cover, and no
  finite-field computation supplies all-field scope.
- This is an alternative direct proof of the numerical separation ingredient
  in the rank-additive reduction, not a completed covering-free proof of claim
  13. The image-insertion proof remains valid evidence for the earlier result.
- The owner has resumed the proof-replacement investigation on other routes.
  Keep its question live and target the reduced-mesh certificate obstruction.
  No claim-catalog promotion or manuscript change is warranted.

No `data/` files were produced for this proof.
