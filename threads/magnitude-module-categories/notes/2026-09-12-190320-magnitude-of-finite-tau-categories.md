# Magnitude of finite tau-categories

Date: 2026-09-12T19:03:20+09:00
Agent: Codex (GPT-6)

The owner redirected exploration to finite strict and non-strict tau-categories,
including torsion classes and categories arising from extriangulated categories.
The results below are `proved/agent`, using the identified literature interfaces.
They have not received an independent audit; novelty beyond the local thread
has not been established. The frozen module-category proof and manuscript are
unchanged.

## 1. Conventions and magnitude

Let C be a Hom-finite k-linear Krull--Schmidt additive category, where k is
algebraically closed, with finitely many indecomposable isomorphism classes
X_1,...,X_N. Put

    H_ij = dim_k C(X_i,X_j).

Magnitude means the magnitude of this matrix on indecomposables. It exists
over Q if both H w = 1 and c H = 1^t have solutions. Then

    chi(C) = 1^t w = c 1.

This definition permits singular H. We do not count all direct sums as separate
objects. Finitely many indecomposables alone does not imply Hom-finiteness;
categories of lattices over orders need an additional choice of size function
and are not included in these statements.

## 2. Strict tau-categories: the mesh formula survives, positivity does not

For each indecomposable X take the right tau-sequence

    tau X --f_X--> theta X --> X,

with tau X=0 at tau-projective objects. Define the integral matrix Phi by
column X equal to [X]-[theta X]+[tau X]. Let a be the sum of all irreducible
arrow multiplicities and p the number of tau-projective indecomposables.

**Proposition.** If C is strict, then

    H Phi = I,      H^(-1) = Phi,      chi(C) = 2N-a-p.

Indeed, strictness and the right tau-sequence give the exact sequence of
contravariant functors

    0 --> C(-,tau X) --> C(-,theta X) --> C(-,X) --> S_X --> 0,

where S_X(Y)=k for Y isomorphic to X and is zero at the other indecomposables.
Taking dimensions gives H Phi=I. Both matrices are square, so Phi=H^(-1).
The column sums give the claimed magnitude. This is the module-category
argument with the exact property it uses made explicit.

**Counterexample to positivity for general strict tau-categories.** Let Q_r
have two vertices and r parallel arrows from the first to the second, and let
C_r=proj(kQ_r). Order its two indecomposables so that

    H = [[1,r],[0,1]],       chi(C_r)=2-r.

The path algebra is hereditary. Iyama's strict tau-category characterization
applies: global dimension is at most two and the conditions on simples of
projective dimension two are vacuous. Equivalently, the only nonzero radical
maps are the r maps U->V. The right boundary sequences are

    0 --> 0 --> U,           0 --> U^r --> V,

and the left boundary sequences are

    U --> V^r --> 0,         V --> 0 --> 0.

They satisfy the required minimal weak-kernel/weak-cokernel properties by
evaluating Hom at U and V. Both objects are tau-projective and tau-injective.
Thus r=2 gives zero and r=3 gives -1, with no lower bound as r increases.

This family is already a torsionfree-class example: projective modules over
a hereditary algebra are closed under submodules and extensions. Their finite
additive generator gives left and right approximations. More explicitly, a
left projective approximation M->P can be replaced by its image, which is
projective. Its kernel has no maps to projectives: such a map would extend
to M because the projective quotient splits, contradicting universality of
the quotient. This gives the associated torsion pair. Applying k-duality
produces torsion classes of injectives with the same magnitudes.

The ambient algebras in the negative examples are representation-infinite;
the categories C_r themselves have only two indecomposables. Consequently
this does not refute a bound with the extra hypothesis that the ambient
algebra is representation-finite.

## 3. What remains true without strictness

Retain Phi but allow the first morphism in a tau-sequence to have a kernel.
Put

    K_(Y,X) = dim_k ker(C(Y,tau X) --> C(Y,theta X)).

Functor exactness gives

    H Phi = I + K.                                      (3.1)

K has nonnegative integral entries. In functor-category terminology its
column X is the dimension vector of the third syzygy of S_X. Strictness
means precisely that all these columns vanish. Formula (3.1) alone does
not establish existence of magnitude or justify the strict mesh count.

Nevertheless the full valued AR tau-quiver determines H even in this case.
Iyama's radical-layer recurrence, written in the split Grothendieck group, is

    theta_0 X = X,        theta_1 X = theta X,
    theta_m X = (theta theta_(m-1) X - tau theta_(m-2) X)_+.

The positive part is coefficientwise. The multiplicity of Y in theta_m X
is dim_k rad^m(Y,X)/rad^(m+1)(Y,X). Since an additive generator has a
finite-dimensional endomorphism algebra, its radical is nilpotent. Hence

    dim_k C(Y,X) = sum_(m>=0) [theta_m X:Y]

is a finite sum. Thus the full AR tau-quiver determines whether magnitude
exists and, when it exists, its value. No standard-form identification is
required. This is a literature consequence, not a new reconstruction theorem.

The unresolved general question in this investigation is whether every such
finite tau-category has magnitude, and whether there is a useful structural
formula for it. No counterexample to existence was obtained, and no general
existence theorem is claimed. A description of K for non-strict categories
with boundary is the concrete missing ingredient; we have not proved K is
a partial permutation matrix.

## 4. Finite triangulated categories: an existence theorem and a half-count

**Theorem.** Suppose T is Hom-finite, k-linear, Krull--Schmidt, has N
indecomposable isomorphism classes, and has Auslander--Reiten triangles.
If a is the number of irreducible arrows counted with multiplicity, then
magnitude exists over Q and

    chi(T) = N-a/2.                                     (4.1)

The Hom matrix need not be invertible.

**Proof.** Write the AR triangle ending at X as

    A_X --> B_X --> X --> Sigma A_X.

Define M to have column X equal to [X]-[B_X]+[A_X]. This uses the first
term of the AR triangle even when B_X=0; it is not necessarily the matrix
Phi of the intrinsic tau-category at those isolated objects.

The preceding part of the Hom long exact sequence is

    T(-,Sigma^-1 B_X) --> T(-,Sigma^-1 X) --> T(-,A_X)
          --> T(-,B_X) --> T(-,X) --> S_X --> 0.

The first displayed map has image rad(-,Sigma^-1 X), because it is the
shift of the right almost split morphism B_X->X. Consequently its cokernel
is S_(Sigma^-1 X). Exactness therefore gives

    0 --> S_(Sigma^-1 X) --> T(-,A_X) --> T(-,B_X)
          --> T(-,X) --> S_X --> 0.

Let P have column X equal to e_(Sigma^-1 X). Taking dimensions gives

    H M = I+P.

Since P is a permutation matrix, w=M 1/2 satisfies H w=1. Applying the
same argument to the opposite triangulated category, whose Hom matrix
is H^t, produces a coweighting for H. Thus magnitude exists.

Every A_X is indecomposable. Each B_X->X is minimal right almost split,
so the total number of summands of the B_X, with multiplicity, is a.
The sum of all entries of M is 2N-a, proving (4.1).

If B_X=0, the first map in the displayed Hom sequence still has image
rad(-,Sigma^-1 X)=0, so the argument covers this case. In particular it
does not incorrectly regard isolated semisimple triangulated objects as
nonboundary vertices of the intrinsic tau-category.

**Additional consequence.** If every orbit of Sigma on the indecomposables
has odd length, then H is invertible. Indeed I+P is invertible over Q for
an odd permutation cycle, and H M=I+P then forces both square matrices to
be invertible. No converse is claimed.

## 5. Examples and a stabilization identity

### Stable modules over k[x]/(x^ell)

For ell>=2 there are ell-1 nonprojective indecomposables and 2(ell-2)
arrows in the stable AR quiver. The stable category therefore has magnitude
one for every ell. For ell=3 the Hom matrix is explicitly

    [[1,1],[1,1]].

It is singular and has the weighting and coweighting (1/2,1/2). Thus
singularity is a real feature, rather than a technical possibility.

### Dynkin cluster categories

Børve--Horiatakis--Kalck's cluster-quiver count gives

    2N_cluster-a_cluster = chi(mod kQ)+3

for connected Dynkin Q. Applying (4.1) identifies the actual category
magnitude:

    chi(C_Q) = (chi(mod kQ)+3)/2.

In particular:

| Dynkin type | Magnitude of the cluster category |
|---|---:|
| A_n | (n+3)/2 |
| D_n | n |
| E_6 | 7 |
| E_7 | 10 |
| E_8 | 16 |

For A_2 the AR quiver is a five-cycle, giving 5/2. For A_1 the category
has two isolated indecomposables and magnitude two. The factor of one half
distinguishes actual magnitude from the AR Euler characteristic used in
the cited cluster-quiver argument.

### Representation-finite self-injective algebras

Let A be basic, representation-finite and self-injective, with n simples
and no simple projective modules. Then

    chi(stmod A) = (chi(mod A)+n)/2.                     (5.1)

To prove this, every indecomposable projective P has simple essential socle,
so rad P is nonzero and indecomposable. Also P/soc P is indecomposable
because its top is simple. The boundary sink and source therefore give
exactly one arrow into P and one out of P. Neither adjacent object is
projective: a projective summand in rad P would split off since projectives
are injective, and a projective quotient P/soc P would split off P.

Maps between nonprojectives factoring through a projective belong to rad^2,
so stable quotient preserves irreducible spaces between the surviving
indecomposables. Consequently N_mod=N_st+n and a_mod=a_st+2n. Substitute
these identities in the strict and triangulated formulas to obtain (5.1).
Semisimple blocks are excluded because their stable categories are zero;
they can instead be separated using additivity over blocks.

## 6. Extriangulated input and the next mathematical questions

Iyama--Nakaoka--Palu prove that an extriangulated Krull--Schmidt category E
with almost split extensions, enough projectives and source morphisms has
a stable tau-category. There is a dual result for enough injectives and
sink morphisms. Their AR combinatorics computes its Hom dimensions.

An exact or extriangulated category with almost split extensions need not
itself be a tau-category. Also its extriangulated AR translation and its
intrinsic tau-category translation can differ at zero-middle-term sequences.
These qualifications matter when importing example quivers. Stable
Frobenius examples which are Hom-finite and have finitely many indecomposables
and AR triangles are directly covered by Section 4.

Three worthwhile questions survive these results:

1. Does magnitude always exist for finite non-strict tau-categories with
   boundary? Can their kernel functors in (3.1) give a formula interpolating
   between the strict and triangulated formulas?
2. What extra hypotheses on a torsion or torsionfree class force positivity?
   Requiring a representation-finite ambient algebra is a meaningful first
   restriction; the two-object counterexamples do not decide it.
3. Can the stable/costable tau-categories supplied by extriangulated theory
   be compared directly in magnitude, and when does stabilization admit an
   identity resembling (5.1)? General extriangulated hypotheses alone do
   not yet give such a formula in this investigation.

These are questions, not newly established conjectures or a full-resolution
campaign. The concrete first results are the strict obstruction and the
triangulated existence and magnitude theorem.

## 7. Literature interfaces

- Osamu Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*,
  [arXiv:math/0307392v1](https://arxiv.org/abs/math/0307392v1).
  Local `references/items/arxiv/math0307392v1/source/TAU4new.tex`,
  lines 382–412: tau-sequences, strictness, torsionfree classes and the
  projective-category characterization; lines 414–426: radical recurrence;
  lines 453–469: strict tau-categories and torsionfree realizations.
- Osamu Iyama, *Tau-categories I: Ladders*, Algebras and Representation
  Theory 8 (2005), 297–321, DOI 10.1007/s10468-005-0968-5.
  Theorems 7.2 and 7.3, printed pp. 314–315 (PDF pages 18–19), give the
  general radical recurrence and its artinian termination. Existing local
  derivative: `references/derived/text/iyama-tau-categories-i.txt`.
- Osamu Iyama, Hiroyuki Nakaoka and Yann Palu, *Auslander--Reiten theory
  in extriangulated categories*,
  [arXiv:1805.03776v3](https://arxiv.org/abs/1805.03776v3).
  Versioned source fetched in this session:
  `references/items/arxiv/1805.03776v3/source/arxiv-source.tex`.
  Lines 2360–2420 give the definitions, examples, and zero-middle-term
  qualification; lines 3525–3532 give the stable/costable theorem;
  lines 3726–3737 give AR combinatorics and Hom reconstruction.
- Erlend D. Børve, Daniel Horiatakis and Martin Kalck, *Magnitude of module
  categories*, [arXiv:2607.07555v1](https://arxiv.org/abs/2607.07555v1).
  Local `references/items/arxiv/2607.07555v1/source/magnitude.tex`,
  lines 234–247: magnitude using weightings and coweightings;
  lines 914–932: cluster AR-quiver comparison; hereditary Dynkin values
  in the theorem at lines 950–971. This source supplies the quiver counts,
  not the triangulated magnitude theorem proved here.

## Canonical implications

Claims 121–122 record the finite tau-category results. Current exploration
follows the owner's general tau-category direction; support coefficients and
magnitude homology remain recorded prior work, not the next assigned task.
No computation artifact or `data/` file was produced. No paper, Lean source,
or frozen proof was edited.
