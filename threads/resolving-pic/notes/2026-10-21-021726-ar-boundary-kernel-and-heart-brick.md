# The distinguished boundary kernel and its heart brick

Date: 2026-10-21T02:17:26+09:00
Agent: /root
Constructing agent: `/root/nakayama_extension`; proof preserved without independent audit.
Status: proved/agent; not independently audited or owner-checked.
No approximation transfer or resolution of PIC is proved.

The brick deduction below was suggested by /root and developed here.
The inputs are the established perpendicular equivalence, finite boundary
tests, and finite-heart theorem, used without an independent audit:

- [Perpendicular reduction](2026-10-21-014024-perpendicular-reduction-and-mutation-growth.md)
- [Finite kernel tests](2026-10-21-015753-finite-boundary-tests-and-perpendicular-correction.md)
- [Finite-heart theorem](2026-10-21-004417-finite-heart-and-counting-defect.md)

## Setting and scope

Let A be a self-injective Artin algebra, and let (C,V) be a complete
hereditary cotorsion pair in finite left modules with basic core U.
Let R be a basic summand of U containing the basic projective generator P.
Put

    B = End_A(R)^op,
    Z = {X : Ext_A^{>0}(R,X)=0=Ext_A^{>0}(X,R)},
    F = Hom_A(R,-).

The inherited exact category Z is Frobenius with projective-injectives
add R, and F identifies it with Gproj B. For the simple B-module S_s
at the projective F(R_s), choose the minimal projective presentation

    F(R_{s,1}) --F(d_s)--> F(R_s) -> S_s -> 0

and put K_s=ker_A d_s. The existing finite test says that K_s has a
right Z-approximation if and only if S_s has a right Gproj B-approximation.

The boundary-morphism statements below have this full Artin scope.
For the explicit finite-heart module, assume in addition that A is
finite-dimensional over a field, matching the recorded finite-heart
theorem. The relative AR-duality formula itself has Artin scope.

## The finite kernels are precisely the projective AR boundaries of Z

**Proposition.** The following are equivalent for each s:

1. K_s has a right Z-approximation in mod A.
2. The object R_s admits a right almost-split morphism in Z.

To prove this, work through F in Gproj B. For an indecomposable
projective B-module Q_s, a map to Q_s is not a retraction precisely
when its image is in rad Q_s: every epimorphism onto Q_s splits.
Thus a right almost-split morphism to Q_s is exactly a right
Gproj B-approximation of rad Q_s followed by its inclusion.

Approximation by Gproj B is invariant under ambient syzygy, as proved
in the finite-test note. Since rad Q_s=Omega_B S_s, approximation of
rad Q_s, of S_s, and of Omega_B^2 S_s=F(K_s) are equivalent. Full
faithfulness of F then proves the assertion.

In particular, the distinguished K_J for R=P direct-sum J is the
missing projective boundary map at J in Z. The same module J is
nonprojective in C, so C has an AR conflation ending at J. That
conflation cannot lie wholly in Z, since J is projective in Z.
Moreover, its right almost-split property applies to sources in C,
whereas Z need not be contained in C. Thus it does not automatically
give the boundary map required by the proposition.

## The distinguished kernel always has an approximation in the other direction

Now take R=P direct-sum J with J indecomposable and nonprojective.
Use the canonical short exact sequence from the finite-test construction:

    0 -> K_J --i--> R_1 --d--> J -> 0,       R_1 in add R.       (1)

The map d comes from the minimal projective cover of rad_B F(J).
In particular it is right minimal, and its image under F is radical.

For every X in Z, Ext_A^1(J,X)=0. Applying Hom_A(-,X) to (1) gives
surjectivity

    Hom_A(R_1,X) -> Hom_A(K_J,X).

Consequently i is a left Z-approximation of K_J, already with
target in add R.

It is left minimal. If an endomorphism h of R_1 satisfies hi=i,
use its Fitting decomposition. The nilpotent summand has zero
component of i. It therefore gives a direct summand of the cokernel
J. Since J is indecomposable, a nonzero such summand would make
d split onto J. That is impossible because F(d) has image rad F(J).
Thus the nilpotent summand is zero and h is invertible.

This argument establishes a minimal left approximation; it does not
give the right approximation needed for the boundary test.

## Relative AR duality and a heart object

The category C is functorially finite resolving and has enough exact
injectives. Its AR duality has the form

    D Ext_C^1(X,Y)
      ~= Hom_(stable C)(tau_C^{-1}Y,X),                         (2)

where tau_C^{-1} acts on the injectively stable class of Y.
One may remove injective summands of Y before choosing a representative.
Here stable C means quotient by the ambient projectives.

For an explicit Artin-algebra source for this formula and its
hypotheses, see Hafezi–Muchtadi-Alamsyah,
*Different exact structures on the monomorphism categories*,
[arXiv:1910.03403v1](https://arxiv.org/abs/1910.03403v1).
The local source
`references/items/arxiv/1910.03403v1/source/arxiv-source.tex`
specifies the commutative artinian base at line 328 and states the
ARS duality and the formula (*) at lines 832–858. Its modules are
right modules; passage to opposite algebras gives the present convention.

Both R_1 and J are injective in C, and K_J belongs to C. Sequence (1)
therefore gives

    injdim_C K_J = 1.

The upper bound comes from (1); the lower bound is
Ext_A^1(R,K_J)=S_J != 0.

Let L be a representative of tau_C^{-1}K_J in stable C. Equation (2)
and the injective-dimension bound give

    Hom_(stable C)(L,Omega_A C)=0.                              (3)

Indeed the corresponding Ext group is Ext_C^1(Omega X,K_J)
=Ext_C^2(X,K_J)=0.

Over a field, use the stable-A t-structure whose coaisle is the stable
image of C. Condition (3), together with L belonging to the coaisle,
puts L in its heart H: the aisle is precisely the left orthogonal
of the coaisle shifted by [-1]. Thus tau_C^{-1}K_J is represented
by a finite heart object. The next section identifies it.

## The heart object is an induced corner-simple quotient

Continue over a field. Write S=stable mod A, let Sigma_A be its
Serre functor, and let H^0 be the cohomology functor of the recorded
t-structure. The finite-heart theorem associates to J the
indecomposable heart injective and projective

    I_j = H^0(J),
    Q_j = H^0(Sigma_A^{-1}J).

Since R_1 belongs to add(P direct-sum J), its projective summands
vanish in S, and

    H^0(Sigma_A^{-1}R_1) = Q_j^a

for some a. Let

    p = H^0(Sigma_A^{-1}d): Q_j^a -> Q_j.

**Proposition.** The inverse relative AR translate of K_J is the
heart module

    L_j = coker p
        = Q_j / sum_{a in rad End_H(Q_j)} im a.                 (4)

In particular L_j has simple top S_j, contains S_j with
multiplicity exactly one, and is a brick:

    End_H(L_j) ~= End_H(Q_j)/rad End_H(Q_j).                    (5)

Other heart simples may occur among its composition factors.
It is not being identified with the heart simple S_j in general.

**Identification by duality.** Applying Hom_A(X,-) to (1), for X
in C, gives

    Ext_C^1(X,K_J)
      = coker[Hom_A(X,R_1) -> Hom_A(X,J)].                     (6)

Every map X->J through an ambient projective factors through d,
because d is surjective. Thus the cokernel in (6) is unchanged
when both Hom groups are replaced by ambient stable Hom groups.

The finite-heart theorem, followed by Serre duality, gives naturally
for every X in S

    D Hom_S(X,J) = Hom_H(Q_j,H^0X),

and the corresponding formula for R_1. Dualizing (6) consequently
gives

    D Ext_C^1(X,K_J)
      = ker[Hom_H(Q_j,H^0X) -> Hom_H(Q_j^a,H^0X)]
      = Hom_H(coker p,H^0X).                                  (7)

For X in the coaisle C and a heart object L_j,
t-structure orthogonality identifies

    Hom_S(L_j,X) = Hom_H(L_j,H^0X).

For example, apply Hom_S(L_j,-) to the truncation triangle
H^0X->X->tau^{>=1}X: both relevant neighboring Hom groups vanish.
Thus (7) and the uniqueness of the representing object in (2)
identify L_j with tau_C^{-1}K_J.

**The radical trace in (4).** By the defining radical presentation,

    image Hom_A(J,d) = rad End_A(J).

The ideal of maps J->J through projectives is contained in this
radical because J is indecomposable and nonprojective. After
passing to the stable category, the image is therefore
rad End_S(J). The finite-heart equivalence on the corresponding
projective objects identifies this with rad End_H(Q_j). Hence
the components of p generate all radical endomorphisms of Q_j,
and its image is exactly the sum of their images.

Every radical endomorphism of Q_j has image in rad_H Q_j.
Consequently L_j has the same simple top S_j as Q_j. Applying
Hom_H(Q_j,-), which is exact, to (4) gives

    Hom_H(Q_j,L_j) ~= End_H(Q_j)/rad End_H(Q_j).

The usual simple-coordinate formula for an indecomposable
projective shows that the S_j multiplicity is one, including
when the division algebra of S_j is not the base field.

**The brick assertion.** Let M be the radical trace submodule in (4).
Every endomorphism of Q_j preserves M, since the radical is a
two-sided ideal. It therefore descends to L_j. Conversely, any
endomorphism of L_j lifts along the projective cover Q_j->L_j
to an endomorphism of Q_j. Hence End_H(Q_j)->End_H(L_j) is onto.
The radical acts as zero on L_j by definition of M. Since the
identity does not act as zero, the resulting map from the
division ring End_H(Q_j)/rad is injective as well. This proves (5).

Equivalently, (4) is the finite heart module obtained by inducing
the simple of the local projective corner. The quotient formula
specifies this statement without choosing a left/right convention
for a presenting heart algebra.

## K_J itself is indecomposable

The preceding heart argument shows that the injectively stable
class of K_J is indecomposable, since its inverse AR translate
is the brick L_j.

There are no nonzero C-injective summands in K_J. Suppose I were
such a summand. Since K_J/I and J lie in C, the sequence

    0 -> K_J/I -> R_1/I -> J -> 0

puts R_1/I in C. The sequence 0->I->R_1->R_1/I->0 is then a
C-conflation and splits by injectivity of I. Thus I is a direct
summand of R_1 on which d is zero, contradicting right minimality
of d. Therefore K_J has no C-injective summands.

Krull-Schmidt decomposition now gives that K_J is indecomposable,
and AR duality also gives

    End_(costable C)(K_J) ~= End_H(L_j),

a division algebra. This conclusion uses the field-based heart
identification above; no broader scope is asserted here.

## What this does and does not establish

For X in Z, the same elementary short exact sequence (1) gives
a finite presentation

    Hom_Z(-,R_1) -> Hom_Z(-,J)
      -> Ext_A^1(-,K_J)|Z -> 0.                                (8)

The unresolved Hom functor is the preceding kernel:

    0 -> Hom_A(-,K_J)|Z -> Hom_Z(-,R_1)
      -> Hom_Z(-,J) -> Ext_A^1(-,K_J)|Z -> 0.                   (9)

Thus (8) is finitely presented without assuming that Z has weak
kernels. Relative AR duality identifies its restriction to
C intersect Z with the dual of a functor represented by L_j
in the finite heart. This does not establish finite generation
of the kernel in (9): finite presentation is not closed under
these kernels unless the needed coherence of Z is available.
Nor may the AR-duality formula on C simply be applied to objects
of Z outside C.

The new information is the exact projective-boundary criterion,
the canonical left approximation, and the explicit heart brick
whose relative AR translate is K_J. No right Z-approximation of
K_J, and no proof that K_J fails to admit one, is obtained.
In the odd-codimension case at least one boundary kernel fails
by claim 25; the failure has not been localized to J or to the
ambient-projective vertices.

## Canonical implications

Claim 25 now identifies each finite kernel approximation test with the
existence of a right almost-split morphism at the corresponding projective
object of the perpendicular category. The explicit heart brick identifies
the distinguished kernel but does not settle its right approximability.
The original category's AR conflations do not automatically supply these
projective boundary morphisms.
