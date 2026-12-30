# Bounded row normalization and generated images in every characteristic

Date: 2026-11-01T18:01:21+09:00
Agent: Codex
Status: proved/agent; symbolic constructing-agent proofs, not independently
audited or owner-checked. No computational or novelty claim.

## 1. Scope

The [prime-field criterion](2026-11-01-175338-prime-field-descent-and-generated-images.md)
recognizes generated-image diagrams in positive characteristic. Its remaining
characteristic-zero obstruction was the infinite group of residual rational
row units. Zero-or-one evaluation bounds those units relative to a fixed
support forest. This gives a finite test in characteristic zero and a
uniform finite bound in every characteristic.

The relative orbit-prescription argument also extends to an arbitrary
coefficient subfield once the admissible set is finite. When the monodromy
group has invertible order, its Hom→Ext¹ comparison reduces to a rank
test. This includes characteristic zero. The orbit prescription itself
cannot be omitted, even in that semisimple situation.

Consequently the generated-image class is now recognized over every
algebraically closed field. Images outside the canonical incoming span
and general algebras remain outside the theorem. This is not completion
of the original full-scope goal.

## 2. A finite bound for the relative row units

Let k be a field with prime field F, equal to Q or F_p. Let nonzero
observed forms f_e span S⊆V*. Suppose their projective configuration
descends to F, as tested by Lemma 2.1 of the prime-field note. Choose
a matroid basis B and the reference normalized forms r_e=d_e f_e
by setting the entries on a fixed support forest to one. Thus

    r_e=Σ_{b∈B} a_be r_b,       a_be∈F,

and a_be=1 on every forest edge. The support components are the
matroid components. For a component a let r_a be its rank. For s≥1
define the finite subset of F×

    D_s(F)={m/n in F : m,n∈Z, |m|,|n|≤s!,
                                  m and n have nonzero images in F}. (2.1)

Choose one root vertex in each forest component. For every forest edge
be in component a choose δ_be∈D_ra(F), prescribe

    u_e/u_b=δ_be,                                              (2.2)

and set u_root=1. The forest determines all u_e∈F× uniquely.
There are finitely many such tuples. Isolated basis vertices have u=1.

### Lemma 2.1

Suppose some scalings c_e r_e take only values zero or one on a
k-basis of V. Then for some tuple u constructed by (2.2),

    c_e=α_a u_e for e in component a,       α_a∈k×.              (2.3)

Thus the finite forest list contains every possible relative
normalization required by a normed basis. It may contain extraneous
tuples, which the later tests reject.

**Proof.** Fix a component of rank s. The s independent scaled basis
rows c_b r_b have a zero-or-one matrix on the alleged basis of V.
Choose s columns giving an invertible s×s submatrix C. For another
scaled row c_e r_e in the same component, let v be its values on
these columns. They also belong to {0,1}. Its coefficients z_be
in the scaled basis rows solve zC=v.

By Cramer's rule, every nonzero z_be is a ratio of determinants of
s×s zero-or-one matrices. Each determinant is an integer of absolute
value at most s!, by the Leibniz expansion. In positive characteristic
these integers are read in F and the denominator has nonzero image,
since C is invertible. Consequently z_be∈D_s(F).

On a forest edge a_be=1, so z_be=c_e/c_b. Take δ_be to be that
ratio. Propagating from the root gives u_e=c_e/c_root throughout
the component. Set α_a=c_root, proving (2.3). □

The bound depends only on ranks of observed components, not on the
unobserved dimension of V. It does not require enumerating algebra
multiplication tables or choosing a k-basis of V in the criterion.
Cramer's rule uses a hypothetical basis only to prove exhaustion of the
finite list. No efficiency claim is made; s! is a deliberately crude bound.

Projective descent to the prime field is necessary: a matrix with
zero-or-one entries has the same rank over F and k. This remains
the support-forest coefficient test of the preceding note. In characteristic
zero those coefficients must be rational, and (2.2) replaces the infinite
subsequent enumeration of Q×. In positive characteristic the same list
may replace the previous enumeration of all F_p× row units.

## 3. Finite orbit prescriptions over an arbitrary subfield

In the [relative extension theorem](2026-11-01-173232-orbit-prescriptions-and-generated-image-recognition.md),
§2, the assumption that F is finite may be replaced by the explicit
assumption that the admissible H-set E⊆Hom_F(Ω,F) is finite.

Indeed there are only finitely many H-sets X of the prescribed cardinality
and finitely many H-maps X→E. The proof thereafter uses extension of
scalars for finite-dimensional Hom spaces, the permutation-generator
algebra, injectivity and relative conjugacy of embeddings. None requires
F finite. No finite-field descent assertion is used: the candidate
permutation module FX and its evaluation map are supplied explicitly.

In the present application E is finite over any F. Normalized observed
rows include a basis r_b of Ω. The requirement u(r_b)∈{0,1}
gives at most 2^(dim Ω) choices, each determining u. The remaining
zero-or-one and row-pair conditions only discard choices. Thus the
relative extension theorem applies with F=Q.

More explicitly, with an independent H-permuted set D⊂V, W=kD,
a split sequence 0→W→V→Q→0, a permutation quotient Q, and an
H-stable form Ω⊂V* with k-span S, enumerate X=D⊔X' with
kX'≅Q and H-maps a:X→E extending actual evaluations on D.
Put j_a(r)(x)=a(x)(r). A candidate is realized by a permutation
basis fixing D precisely when, for every K≤H,

    im[Hom_kH(V*,k[H/K])→Hom_kH(S,k[H/K])]
      = k⊗ im[Hom_FH((FX)*,F[H/K])→Hom_FH(Ω,F[H/K])].           (3.1)

The left side is the canonical kernel of the Hom→Ext¹ connecting
map for 0→S→V*→V*/S→0. The full Plücker-ratio formula (5.2)
of the prime-field note remains valid over Q, with rational candidate
coordinates.

### Lemma 3.1: the semisimple case

If |H| is invertible in F, condition (3.1) is equivalent to

    rank_F j_a=dim_F Ω,
    equivalently span_F a(X)=Hom_F(Ω,F).                       (3.2)

In this case the incoming sequence splits automatically, though the
permutation type of Q and compatibility with D still need to be tested.

**Proof.** Maschke's argument makes FH and kH semisimple: average a
linear projection onto an invariant subspace over H and divide by |H|.
Thus every restriction image on the left of (3.1) is its entire ambient
Hom space. If j_a is injective, each map from Ω to F[H/K]
extends across it by semisimplicity, so the right side is also full.
Conversely a realized permutation basis has spanning evaluations, so
the relative theorem gives (3.2). Equivalently the regular summand
K=1 in (3.1) detects any nonzero kernel of j_a. □

Hence in characteristic zero no connecting-kernel rationality or
Plücker-ratio conditions remain. One still needs a candidate H-set of
the correct permutation-module type and an equivariant assignment with
full evaluation rank. The same simplification applies in positive
characteristic whenever the normalized group has order prime to p.

## 4. Recognition of generated images in every characteristic

Let k be algebraically closed, P a finite poset, and M a finite-dimensional
right I(P,k)-diagram. Use the canonical incoming closure of the preceding
notes: seed rank-one noninvertible image lines and one-dimensional fibers,
then close under all forward and inverse invertible transports.
Dependence of distinct lines obstructs normedness. After this test
passes, let W_x be their span and assume

    Im T_xy⊆W_y for every noninvertible transport.               (4.1)

Failure of this condition remains outside scope.

### Theorem 4.1

The generated-image recognition criterion holds over every algebraically
closed field, with the following precise modifications to Theorem 6.1
of the prime-field note:

1. Use the prime field F=Q in characteristic zero and F=F_p otherwise.
   Test projective F-descent of the observed configuration by its
   support-forest coefficients.
2. Enumerate row-unit tuples using (2.1)–(2.2), before the equivariance
   equations (3.1) of that note. Continue with one reference solution
   per successful branch and the remaining component-orbit scalars.
3. Form the finite admissible set of zero-or-one evaluations with all
   translated row-pair exclusions. Use the relative theorem in §3
   for the finite orbit prescriptions.
4. Retain the finite normalized groups, characters into μ_2d(k),
   incoming stabilizer, splitting and permutation-quotient tests, and
   all scalar equations (6.4)–(6.7) of that note.
5. In modular components retain the full Plücker-ratio equations.
   When the group order is invertible, replace those equations by
   the finite rank test (3.2), and omit the automatic splitting test.

These are necessary and sufficient for A(P,M)=[k M;0 I(P,k)] to
admit a normed multiplicative basis.

**Proof.** Necessity of prime-field descent follows from the actual
zero-or-one row matrix. Lemma 2.1 proves that its relative scalings
occur in the finite list. The equivariance equations then retain its
normalization, with the remaining continuous freedom given by one scalar
per group orbit of matroid components. The actual normed basis gives
the finite admissible orbit prescription and all incidence and coefficient
equations. Section 3 supplies the required restriction-image or rank test.

Conversely, a successful branch solves the same finite scalar equations
as before and gives a permutation basis in each invertible component,
fixing incoming vectors and realizing the admissible evaluations, by §3.
The generated-image condition (4.1) makes those evaluations the entire
output coefficient vectors. They have at most one nonzero entry, equal
to one. Scaled invertible maps permute the bases, and the incidence
cocycle makes incidence products correct. This gives a multiplicative
basis. Every radical-power corner from the new vertex is a sum of
images of composite transports, hence coordinate. The basis is normed.
Lemma 3.1 proves the semisimple simplification. □

All stages use finite choices and linear or monomial tests; the continuous
scalars are decided by the integer-character relations of their exponent
matrices, using divisibility of k×. No new projectivity, spanning,
finite-fundamental-group or rank restriction is introduced.

## 5. A uniform polynomial criterion for trivial projective monodromy

For a selected normalization over the prime field F, put

    J=(r_e²−r_e for all observed lines e;
                     r_xy,l r_xy,m for distinct rows of a map)
          ⊆Sym_F(Ω).                                         (5.1)

Then

    J∩Ω=0 ⇔ the admissible zero-or-one patterns span Ω*.         (5.2)

Choose a basis among the r_e. Its relations r_b²−r_b alone
identify the quotient with the algebra of all F-valued functions on
the Boolean cube {0,1}^r: the usual products of z_b and 1−z_b
give its delta functions. The other generators cut out exactly the
admissible subset E. Every ideal of this finite product of fields is
the vanishing ideal of its common zero locus. Thus Sym_F(Ω)/J=F^E
and J∩Ω is the annihilator of span E. This proves (5.2).

### Corollary 5.1

Under (4.1) and trivial projective invertible monodromy, in every
characteristic, normedness is equivalent to prime-field descent and a
finite row-normalization choice passing (5.2) and the scalar evaluation,
map-coefficient, invertible-transport and incidence equations.

The proof is the spanning-set extension argument of the earlier polynomial
criterion: the inverse image of E under evaluation spans the whole fiber
and contains the prescribed independent incoming vectors, so these extend
to a basis inside it. The construction works over every prime field.

For F_p the relations z^p−z for all z∈Ω already follow from the
basis relations r_b²−r_b, because coefficients lie in F_p. Thus
(5.1) gives exactly the preceding finite-field criterion, not a different
test. For F₂ the familiar Boolean pair-product formulation is recovered.

## 6. Semisimplicity does not remove the orbit obstruction

Let H=C₄ act on V=Q⁴ by cyclic coordinate permutation, and take
the observed forms

    x_1,x_2,x_3,x_4,       L=(x_1+x_2+x_3+x_4)/2.

Their Q-span is the full dual, they are permuted as a set by H,
and their zero-or-one evaluation set is

    E={0} ∪ {e_i+e_j : 1≤i<j≤4}.                               (6.1)

Indeed the coordinate forms force binary coordinates and L restricts
the weight to zero or two. These vectors span Q⁴: the three pair
sums on {1,2,3} span those three coordinates, since
(e_1+e_2)+(e_1+e_3)−(e_2+e_3)=2e_1, and e_1+e_4 then adds e_4.

Nevertheless E contains no H-permutation basis. Its nonzero orbits
are the four adjacent pairs and the two opposite pairs. A permutation
basis of the regular four-dimensional C₄-module must contain an orbit
of size four: otherwise g² would act trivially on its basis, hence on V.
That orbit would be the adjacent pairs, but

    (e_1+e_2)−(e_2+e_3)+(e_3+e_4)−(e_4+e_1)=0.

So it is dependent. The polynomial spanning test passes while the orbit
rank test fails. This is a local fixed-normalization example, not a
claim that an algebra with freely rescalable rows is nonnormed.
Rescaling L would change the admissible set, which is why all finite
normalization branches remain in Theorem 4.1.

## 7. Precedents, assessment and remaining scope

The determinant bound is the elementary Leibniz bound for zero-or-one
matrices combined with Cramer's rule. No sharp determinant bound or new
matrix theorem is claimed. Support-forest normalization retains the
precise Hall–Mayhew–van Zwam source comparison in the prime-field note.
The existing relative extension proof was inspected to identify exactly
where finiteness of F had been used: only to ensure finiteness of E.

After a local catalog search returned no matching introduction text,
the author-hosted *Introduction to Representation Theory* by Pavel
Etingof, Oleg Golberg, Sebastian Hensel, Tiankai Liu, Alex Schwendner,
Dmitry Vaintrob and Elena Yudovina was consulted at
<https://math.mit.edu/~etingof/reprbook.pdf>. Theorem 4.1.1(i), printed
p. 61 with proof on p. 62, states Maschke semisimplicity when the
characteristic does not divide the group order. Only that part is used;
the averaging proof is also recalled above. The web-readable original
was inspected; no new local derivative or page-image verification was
produced. This is a classical input, not a precedent asserted for the
whole recognition criterion.

The result removes the characteristic restriction from the entire
generated-image class. Its finite coefficient choices concern a
canonically observed row configuration; they are not a catalogue of
all algebra multiplication tables. Nevertheless this remains a
proper-class recognition theorem, not the requested full intrinsic
characterization. General images lack the forced rows on which these
tests operate, and general algebras have composition through
higher-dimensional old corners. Those gaps remain.

## Canonical implications

- Strengthen Claim 108 to all algebraically closed fields using bounded
  forest normalizations and finite admissible orbit prescriptions.
- Strengthen Claim 109 to the uniform quadratic-ideal criterion over
  the prime field in every characteristic.
- Retain the positive-characteristic proof and its modular Ext-kernel
  conditions; record the rank simplification for groups of invertible order.
- Keep the full-scope goal active. No claim about general images or
  arbitrary finite-dimensional algebras is completed by this theorem.
