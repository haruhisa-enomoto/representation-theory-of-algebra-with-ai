# Matrix amplification excludes nonnil augmentation labels

Date: 2026-11-11T15:36:16+09:00
Updated: 2026-11-11T15:42:15+09:00 (matrix consequences in Section 4)
Agent: OpenAI Codex, session 01a1c5c1
Status: proved/agent; not independently audited or owner-checked

Let k be algebraically closed, in arbitrary characteristic, and let
S=T_k(V)/(L) be a connected quadratic algebra with 1<=dim V=d<infinity.
Write S_+ for its positive-degree ideal. Form the three-vertex Beilinson
encoding of S[e], with e central: between each consecutive pair of
vertices take arrows e,x_1,...,x_d, impose the e-commutation relations
and the quadratic relations L. Let B have dimension (1,1,1), identity
e-arrows and zero x-arrows.

**Theorem.** If S_+ is not a nil algebra, B is neither a lower nor an
upper canonical label of any bicompact torsion pair over this finite
encoding algebra A.

Here nil means that every element is nilpotent; it does not mean that
one common power of the ideal is zero. The hypothesis allows a
nonnilpotent element of any degree, including an inhomogeneous one.

This strengthens the [degree-one obstruction](../../brick-semibrick-bicompact/notes/2026-09-08-214859-a-nonnilpotent-linear-form-excludes-bicompact-augmentation-labels.md).
The new ingredient is openness of Filt(U) at every U^r for a canonical
upper label U. The proof does not assert that the orbit of U^r is open.

## 1. The prolongation and its matrix amplifications

Use the construction and conventions of the cited note. For an upper
label U with Hom_A(B,U)=Ext^1_A(B,U)=0, duality and vertex reversal give
N with spaces N_0,N_1,N_2 over H=S^op. Its x-restriction prolongs to

    Q(N)=(H tensor N_0 direct-sum H(-1) tensor N_1)
          /(x_i tensor v - 1 tensor X_i(v)).

The exactness supplied by the two vanishing conditions identifies its
first three graded pieces with N_0,N_1,N_2. The e-arrows extend to a
degree-one H-linear map E:Q(N)->Q(N)(1). Moreover the entire linear
space of possible e-arrows with this fixed x-restriction is

    L(N)=Hom_H^gr(Q(N),Q(N)(1)).

The cited proof establishes these identifications and, using the open
orbit and gradability of U, proves E^b=0 for
b=max(1,dim N_0+dim N_1). We retain that proof and its literature input.

**Amplification lemma.** For every r>=1 and every
F in Hom_H^gr(Q(N)^r,Q(N)^r(1)), one has F^(rb)=0.

To prove it, first consider any extension-filtered object in Filt(U)
with r factors U, and apply duality and reversal. Prolongation on the
first two graded pieces is right exact: it is the left adjoint defined
by the displayed generators and relations. Thus a short exact sequence
N' -> N -> N'' induces

    Q(N') -> Q(N) -> Q(N'') -> 0.

The maps commute with the induced e-actions. If powers a and c of E
kill the outer prolongations, power a+c kills the middle one. Induction
on the filtration therefore gives E^(rb)=0 on its prolongation. This
argument requires right exactness, not injectivity of the first map.

Now fix the x-restriction of N^r and vary its e-arrows in the finite-
dimensional vector space L(N^r). The inverse image of Filt(U) under
this family, after duality and reversal, contains a nonempty open
neighborhood of the point U^r: canonical-subset extension categories
have open membership loci by [Claim 11](../CLAIMS.md#11-canonical-and-finite-wide-categories-have-open-loci-and-their-simples-have-open-orbits).
Every module in this open set has exactly r factors U, by its dimension.
Hence F^(rb)=0 there. This is a closed polynomial condition on L(N^r):
it suffices to test the degree-zero and degree-one generators in the
finite-dimensional graded pieces of Q(N)^r. The vector space is
irreducible, so the condition holds everywhere, proving the lemma.

## 2. Free summands would force the augmentation ideal to be nil

Suppose Q(N) has a graded direct summand H or H(-1). For every r, any
r-by-r matrix of right multiplications by elements of H_1 gives a
degree-one map on the corresponding free summand of Q(N)^r. Extend
it by zero on the complement. The lemma says that its rb-th power
vanishes.

We show that this forces every a in H_+ to be nilpotent. Write

    a=sum_j c_j w_j,

where the w_j are nonempty words in the generators; their lengths may
vary. Construct a directed graph with a root and, for each word w_j,
a path returning to the root whose internal vertices are disjoint
from those of the other paths. Label its edges by the generators of
w_j in the order giving right multiplication by w_j. Multiply one
edge on that path by u c_j, where u is a central indeterminate. A word
of length one gives a loop at the root. Let F(u) be the resulting
matrix of linear forms. It has

    r=1+sum_j (length(w_j)-1)

rows and columns. Every F(lambda), lambda in k, has (rb)-th power zero.
Since k is infinite, polynomial specialization gives F(u)^(rb)=0 over
H[u] as well. Thus (1-F(u))^(-1) is a finite matrix polynomial in u.

On the other hand F(0) has no directed cycle. The root-to-root entry of
the inverse can therefore be expanded u-adically by closed walks.
Every such walk is a concatenation of the chosen word paths. That entry
is exactly

    1 + u a + u^2 a^2 + ... = (1-u a)^(-1).

This reasoning is valid over the noncommutative coefficient ring: u is
central, the order along each path is retained, and each coefficient
has only finitely many walks. A finite matrix polynomial cannot have
infinitely many nonzero coefficients. Hence a is nilpotent. In fact
the finite sum of powers F(u)^j, j<rb, gives a^(rb)=0.

Consequently, if H_+ is not nil, Q(N) has neither sort of free summand.
Nilness is unchanged on passing to the opposite algebra.

## 3. The small common-orthogonal module

Let K be the module of dimension (0,d,1) with e_2=0 and last x-arrows
the coordinate maps k^d -> k. The rest of the degree-one obstruction
now applies without its degree-one hypothesis; here are the uses of
that hypothesis being replaced.

A complement W to the combined x-image in N_1 gives a free summand
H(-1) tensor W of Q(N). Section 2 forces W=0, so Q(N) is generated in
degree zero. Any nonzero degree-zero map Q(N)->H then hits a nonzero
scalar, is surjective, and splits. Section 2 excludes this free H
summand too. Thus Hom_H^gr(Q(N),H)=0, and restriction to the first two
graded pieces gives Hom_A(K,U)=0, exactly as in the cited proof.

Its separate Kronecker-quotient argument, which does not use any
nonnilpotence assumption, proves Hom_A(D,K)=0 for every open-orbit
module D with Hom_A(D,B)=0. Also Hom_A(B,K)=0.

If B were a lower canonical label, all upper labels U would satisfy
the two vanishing conditions and the openness used in Section 1.
Thus Hom_A(K,U)=0 for all of them puts K in the torsion class. All other
lower labels D are open and Hom_A(D,B)=0, so Hom_A(D,K)=0, and the same
holds for D=B. This puts K in the torsion-free class. Since K!=0, this
is impossible. Passing to S^op and reversing the vertices proves the
upper-label assertion.

## 4. Further necessary conditions in the remaining nil case

These statements concern the algebraic hypothesis in Section 2: for some
fixed b, every r-by-r matrix with entries in H_1 has (rb)-th power zero,
for every r. They do not assert that nilness alone implies this hypothesis.

First, every matrix over H_+ is nilpotent. To see this, let Z be a q-by-q
matrix whose entries are polynomials with zero constant term. Repeat the
path construction with q distinguished vertices. For every monomial in
Z_ij, insert a path from the corresponding distinguished vertex to the
other, with new internal vertices, and weight one edge by u times its
coefficient. Choose the orientation to match matrix multiplication. The
resulting r-by-r linear matrix F(u) has F(u)^(rb)=0 as before. The block
of (I-F(u))^(-1) on the distinguished vertices is (I_q-u Z)^(-1): walks
are concatenations of the inserted paths. The former is polynomial in u,
so Z^(rb)=0. Thus all Mat_q(H_+) are nil algebras. This is stronger than
the conclusion about individual elements in Section 2.

For a hypothetical canonical lower label B, some upper label must actually
reach this free-summand case. The lower-label argument puts K in F, so
Hom_A(K,U)!=0 for at least one canonical upper label U: every nonzero
object of F=Filt(Sub U) has a nonzero map to the upper-label sum. If its
prolongation has no H(-1) summand, it is generated in degree zero, and
that nonzero map gives a nonzero graded Q(N)->H and hence a free H
summand. Thus one finite b supplies the matrix bound for H itself.
Duality gives the same necessity when B is an upper label.

Second, put d=dim H_1 and fix a basis x_1,...,x_d. For every r and every
linear functional phi on H_(br), define the formal noncommutative polynomial

    p_phi(z_1,...,z_d)
      = sum_(i_1,...,i_(br)) phi(x_(i_1)...x_(i_(br)))
                              z_(i_1)...z_(i_(br)).

It is a polynomial identity of Mat_r(k). Indeed, for arbitrary scalar
r-by-r matrices Z_i, the hypothesis applied to sum_i Z_i tensor x_i gives
its (br)-th power zero. Applying phi to the H_(br) coefficient gives
p_phi(Z_1,...,Z_d)=0. The assignment phi -> p_phi is injective, since
words of length br span H_(br).

In particular, if H is infinite-dimensional, H_(br) is nonzero for every r:
a zero graded piece would force every subsequent piece to vanish because
H is generated in degree one. Thus the hypothesis would give nonzero
polynomial identities of Mat_r(k) in the fixed d variables and degree br,
for every r. More precisely,

    dim H_(br) <= dim {degree-br identities of Mat_r(k) in d variables}.

Consequently, finding any r for which that identity space is zero excludes
an infinite H satisfying the matrix bound. A general bound that supplies
such an r for arbitrary d,b has not been established here. Neither this
test nor the stable nilness conclusion proves finite-dimensionality.

## Scope

The matrix-amplification lemma is the new mechanism. It uses the actual
canonical open extension locus, not openness of direct-sum orbits or
an unproved absence of self-extensions.

For an augmentation-label counterexample based on this quadratic encoding,
S_+ must therefore satisfy the stronger matrix constraints of Section 4
for some finite b, including nilness of all its matrix algebras. No existence
or nonexistence assertion about infinite-dimensional quadratic nil
algebras is made here. Other encodings
and other labels are not covered. The full Asai and network goals remain
open. This supporting result adds no catalog entry and uses no computation.
