# Relative Euler injectivity over radical-square-zero degree zero

Date: 2026-09-10T11:10:54+09:00
Agent: /root; proof by /root/fresh_gsc_route
Status: proved/agent
Scope: finite-dimensional algebras over any field, split degree-zero algebra; finite left modules

The proof was independently checked by /root/fresh_nakayama_route and
/root, including the bimodule gradings, simultaneous determinant
comparison, matrix conventions and nonbasic Morita reduction.

## 1. The precise extension

Let Gamma be a finite-dimensional nonnegatively graded algebra, and write
R=Gamma_0. Assume:

* R is split self-injective and (rad R)^2=0;
* Gamma is projective on both sides over R;
* id(_Gamma Gamma) is finite.

Then the ordinary regular Ext Euler matrix is nonsingular. In a basic
model it is integral unimodular. Consequently every nonzero finite LEFT
Gamma-module M, whether gradable or not, has Ext_Gamma^q(M,Gamma) nonzero
for some q>=0. This proves Strong Nakayama for this class.

The proof handles a singular ordinary Cartan matrix of R. It also treats
the two-cycle degree-zero algebra occurring in the canonical local
Tachikawa construction, but retains the separate, substantive hypothesis
that Gamma is projective over that algebra on both sides. It does not
establish that hypothesis or resolve Tachikawa I or general GSC.

The new input is a determinant comparison for all biprojective bimodules
over this R. The analogous comparison for arbitrary self-injective R is
not proved or refuted here.

More generally, the same conclusion holds if the split self-injective R
has an auxiliary positive grading with semisimple degree zero and every
original homogeneous component Gamma_d admits a compatible grading as an
R--R bimodule. These component gradings need not be compatible with Gamma
multiplication. Sections 2 and 4 prove this general criterion; Section 3
removes its componentwise gradability hypothesis for radical-square-zero R.

## 2. A gradable bimodule comparison does not cancel a singular Cartan matrix

First let R have an auxiliary nonnegative grading with R_0=k^r. Use this
auxiliary grading only in this section, with variable t. Let e_i denote
its primitive degree-zero idempotents, P_i=Re_i, and S_i the simple tops.
Write C_R(t) for the graded Cartan matrix, with column j the graded
composition vector of P_j. Thus C_R(0)=I and det C_R(t) is nonzero.

Let W be an R--R bimodule which is projective on both sides and admits a
compatible auxiliary grading. Define L_W(t) by the graded projective
decompositions

    W tensor_R P_j = W e_j
       ~= direct_sum_(i,s) P_i[s]^(L_(i,j,s)),
    (L_W(t))_(i,j)=sum_s L_(i,j,s)t^s.

The shifts denote actual generator degrees. Define T_W(t) on graded
composition classes by columns h_(W tensor_R S_j)(t). Right projectivity
of W makes this tensor functor exact. Left projectivity makes the
displayed images of P_j projective, also as graded modules.

For completeness, ordinary projectivity of a finite graded module
implies graded projectivity here: an ungraded section of a homogeneous
projective cover has a degree-zero component which is still a section.
Graded projectives then decompose as the displayed shifted P_i.

Applying the same tensor functor to P_j, in the two Grothendieck groups,
gives the exact matrix relation

    C_R(t) L_W(t)=T_W(t) C_R(t).                       (1)

Over Q(t) the Cartan matrix is invertible. Therefore the two matrices
have the same characteristic polynomial. This does not invert C_R(1).
Their determinant identity is an identity of Laurent polynomials in t,
so specialization at t=1 is valid even when det C_R(1)=0.

More generally, take finitely many biprojective W_d, each supplied with
its own compatible auxiliary grading, and introduce an independent
variable z. The SAME C_R(t) gives

    C_R(t)(I+sum_(d>0) z^d L_(W_d)(t))
      =(I+sum_(d>0) z^d T_(W_d)(t))C_R(t).

Taking determinants and then setting t=1 proves

    det(I+sum_(d>0) z^d L_(W_d))
       =det(I+sum_(d>0) z^d T_(W_d)).                 (2)

Here the matrices on the last line are the ordinary projective and
composition-class actions. This weighted-sum conclusion is stronger than
checking the characteristic polynomial of each individual W_d: it uses
simultaneous conjugacy by the common auxiliary Cartan matrix before
specializing. No compatibility between the different auxiliary gradings
or with products W_d tensor W_e->W_(d+e) is assumed.

## 3. Every bimodule over split self-injective radical-square-zero R is gradable

Reduce first to basic R. Give R its radical grading: its semisimple
part is the span of primitive orthogonal idempotents, and rad R has
degree one. Each connected nonsemisimple component is an oriented
cycle with radical square zero. One elementary justification is that
every indecomposable projective-injective has simple essential socle;
its nonzero radical is semisimple and therefore is that one simple.
The socle permutation gives one incoming and one outgoing arrow at
each nonsemisimple vertex. A simple projective-injective is an isolated
semisimple component.

Consider R^e=R tensor_k R^op with the total radical grading. Decompose
it into blocks using the connected factors of R on both sides.
For a pair of nonsemisimple factors A and B, the algebra
C=A tensor_k B^op is self-injective, and

    (rad C)^3=0,
    soc(_C C)=(rad C)^2=rad A tensor_k rad(B^op).       (3)

Indeed the cycle algebras are Frobenius, their tensor product is
Frobenius, and the socle of each tensor product of indecomposable
regular projectives is the tensor product of their simple socles.
This is exactly the radical square in (3). The degree-zero algebra
is split semisimple.

Any indecomposable nonprojective C-module N is annihilated by soc C.
If soc(Ce_i) acted nontrivially on N, the resulting map Ce_i->N
would be nonzero on its simple essential socle. It would be injective
and split because Ce_i is injective, forcing a projective summand of
N. This contradicts indecomposability and nonprojectivity.

Thus every such N factors through C/(rad C)^2. Every module over this
radical-square-zero graded algebra is gradable: choose a complement
to rad C N stable under the degree-zero semisimple algebra, place it
in degree zero, and place rad C N in degree one. Radical arrows then
have degree one. Projective C-modules already have their natural
gradings. Decomposing an arbitrary finite C-module into indecomposables
therefore grades every C-module.

If one connected factor of R is semisimple, its basic algebra is k;
the corresponding R^e block is itself radical square zero, so the
same top/radical construction applies directly. If both are
semisimple, the block is k. Hence EVERY finite R^e-module, equivalently
every finite R--R bimodule, admits a compatible auxiliary grading.

In particular all the biprojective bimodules Gamma_d admit auxiliary
gradings simultaneously in the sense needed for (2). These choices
need not make the original multiplication of Gamma homogeneous for
the auxiliary degree. Only the original outer degree d is a grading
of the algebra Gamma in the next section.

## 4. Determinant reciprocity and the all-module consequence

Now z again denotes the original Gamma grading; R lies entirely in
outer degree zero. Continue to work in a basic split model. Set

    L(z)=I+sum_(d>0) z^d L_(Gamma_d),
    G(z)=I+sum_(d>0) z^d T_(Gamma_d).

These act on projective and composition classes over R, respectively.
Section 3 and (2) show that

    det L(z)=det G(z)=p(z),     p(0)=1.                (4)

Let H be the r-by-r socle-pairing matrix

    H_(j,i)=dim_k Hom_R(S_i,Re_j).

It is a permutation matrix because R is basic, split, and
self-injective. The target matrix from the relative-bar theorem is

    F(z)_(j,i)=sum_d dim_k Hom_R(S_i,Gamma_d e_j)z^d.

Decomposition of Gamma_d e_j into R-projectives gives the actual order

    F(z)=L(z)^t H.                                   (5)

Let E(z) have entry (j,i) equal to the alternating graded Hilbert
polynomial of Ext_Gamma^q(S_i,Gamma)e_j. The [relative-bar formula](../../homological-implications/notes/2026-09-10-104126-relative-bar-and-uniform-strong-nakayama-detection.md),
section 2, gives

    E(z)=F(z)G(z^-1)^-1.

Finite left injective dimension makes EVERY entry of E(z) an integral
Laurent polynomial: only finitely many q occur, and each Ext group is
finite-dimensional with finitely many internal degrees. Equations
(4)--(5) yield

    det E(z)=det H * p(z)/p(z^-1),
    det E(z) det E(z^-1)=1.                           (6)

A nonzero integral Laurent polynomial whose product with its reversal
is one is a unit. Therefore

    det E(z)=+z^m or -z^m,
    E(z) belongs to GL_r(Z[z,z^-1]).                 (7)

One can also read m=deg p by expansion at infinity. In particular
E(1) is integral unimodular, including when p(1)=0; substituting into
the uncancelled rational quotient in (6) is not used.

For an arbitrary finite, possibly ungraded, left Gamma-module M,
write m_i=[M:S_i]. Finite injective dimension makes regular Ext Euler
characteristics additive on short exact sequences. Consequently its
column of ordinary regular Euler values is

    (sum_q (-1)^q dim Ext_Gamma^q(M,Gamma e_j))_j
       = E(1) m.                                    (8)

If all its regular Ext groups, including degree zero, vanished, (8)
and invertibility would give m=0 and M=0. This proves the claim for
ALL finite modules, rather than only the graded ones in the bar
theorem. In this basic split model the same argument gives the
dimension estimate

    dim_k M <= ||E(1)^-1||_1
                * sum_(q=0)^n dim_k Ext_Gamma^q(M,Gamma),
    n=id(_Gamma Gamma),

where the matrix norm is the maximum absolute column sum.

For nonbasic split R choose a degree-zero full idempotent e with one
primitive representative per type. It is full in Gamma because it
is already full in R. Graded Morita equivalence replaces the pair
by (eGamma e,eRe), preserves finite injective dimension, and preserves
both restriction-projectivities: Gamma e is a direct summand of the
regular restricted module, and applying the Morita functor e(-)
preserves projectives over R. The analogous argument applies on the
right. The basic result therefore proves Strong Nakayama and ordinary
Euler nonsingularity for the original algebra as well.

## 5. What remains open in the general comparison

For arbitrary self-injective R and a biprojective bimodule W, the
ungraded relation C_R L_W=T_W C_R cannot by itself be cancelled when
C_R is singular. Adjunction compares one functor's projective action
with the OTHER, adjoint functor's composition action; it does not
identify L_W with T_W. No general equality of their characteristic
polynomials has been proved here. The auxiliary grading supplies
exactly that missing comparison for the stated radical-square-zero
class.

## Canonical implications

This strengthens [claim 67](../CLAIMS.md) by extending all-module Strong
Nakayama detection to the stated nonsemisimple degree-zero algebras.
The [strict rank-defect theorem](../../homological-implications/notes/2026-09-10-104126-relative-bar-and-uniform-strong-nakayama-detection.md),
section 6, proves that a hypothetical non-self-injective graded-local
Tachikawa I witness fails both restriction-projectivity hypotheses.
Thus the theorem does not close that case or the full Gorenstein
symmetry conjecture. Publication novelty has not been certified.
