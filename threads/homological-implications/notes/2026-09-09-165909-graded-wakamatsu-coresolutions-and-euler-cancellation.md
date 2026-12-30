# Graded Wakamatsu coresolutions and Euler cancellation

Date: 2026-09-09T16:59:09+09:00
Agent: /root/fresh_nakayama_route; /root
Status: proved/agent
Provenance: /root/fresh_nakayama_route supplied the proofs and source matches; /root/fresh_arc_route independently audited the lifting, matrix conventions, convergence, and countertests. /root checked the synthesis.

The intended classical target is the full Wakamatsu Tilting Conjecture.
This note does not resolve it, allocate a new target, or propose a proper
class theorem as a replacement objective. It tests the concrete possibility
of extracting finite completion from a graded infinite coresolution.

## Conventions and the exact target

Let A be a finite-dimensional algebra and T a finite LEFT A-module. Set
B=End_A(T), with usual function composition. B acts on the left of T, and
this action commutes with the given left A-action. Thus Hom_A(-,T) takes
values in left B-modules, and Hom_B(-,T) takes values in left A-modules.
The double-centralizer isomorphism for a Wakamatsu tilting module is
A -> End_B(T), a |-> (t |-> at), in these conventions.

Assume that T is self-orthogonal, pd_A T=n<infinity, and that there is an
exact sequence

    0 -> A -> T^0 -> T^1 -> ...

with T^i in add T which remains exact under Hom_A(-,T). Wakamatsu Tilting
asks whether a finite such sequence exists. Equivalently, it asks whether
pd_B T is finite: dualize a finite B-projective resolution of T using
Hom_B(-,T), or dualize a finite add T-coresolution using Hom_A(-,T).

For the graded test, A is positively graded with A_0=k^r and rad A=A_{>0}.
T is given a finite Z-grading. Over an algebraically closed field this
gradability is automatic from Ext_A^1(T,T)=0 by Amiot--Oppermann, though a
grading on the originally supplied infinite coresolution is not automatic
merely from a grading on T. Here M< s > means shifting every element degree
up by s; a homogeneous map of degree q raises element degree by q.

## A compatible graded coresolution can be constructed

Let X_T be the class of modules admitting an add T-coresolution whose
successive images lie in ^perp T. It is extension closed and closed under
direct summands. Suppose X in X_T is graded.

Choose a homogeneous k-basis of the total finite-dimensional space
Hom_A(X,T). A basis element of degree q becomes a degree-zero map
X -> T< -q >. Taking all these components gives a graded map

    f:X -> U,  U in add { T< s > : s in Z },

whose underlying map is a left add T-approximation. Take one of the monic
left approximations j:X -> V from the known ungraded T-coresolution,
with cokernel Y in X_T. Since j factors through f, the map f is monic.
Its cokernel K is graded and lies in ^perp T: Hom_A(U,T) -> Hom_A(X,T) is
surjective, and all higher Ext of X and U into T vanish.

The pushout of f and j gives short exact sequences

    0 -> U -> P -> Y -> 0,
    0 -> V -> P -> K -> 0.

Both split, since Ext_A^1(Y,U)=Ext_A^1(K,V)=0. Hence

    K direct-sum V is isomorphic to Y direct-sum U.

The direct-summand closure of X_T gives K in X_T. Repeating constructs an
entire graded coresolution of X; taking X=A proves the required lifting.
This construction replaces the supplied sequence. It does not assert that
one can simultaneously homogenize its prescribed individual arrows.

No monotone degree-support drift follows from this lifting alone.

## What a positive grading on the endomorphism algebra adds

Now impose the additional hypothesis that the grading on
B=End_A(T), given by degrees of homogeneous endomorphisms, is positive with
B_0=k^m and rad B=B_{>0}. Its primitive degree-zero idempotents decompose
T=T_1 direct-sum ... direct-sum T_m into graded indecomposables.

Wakamatsu duality gives Ext_B^{>0}(T,T)=0 and the graded double-centralizer
isomorphism A=End_B(T). Gradedness of this isomorphism is direct: action by
a homogeneous element a of A has the same degree as a.

Put a=min degree T and b=max degree T. For each primitive idempotent e_i
of A, take the minimal graded B-projective resolution Q_*^i of the direct
summand e_i T of the left B-module T. Its ith stage, here denoted Q_j^i,
has every projective generator in degree at least a+j. Therefore

    U_j^i := Hom_B(Q_j^i,T)
    has max degree <= b-a-j.                                  (1)

Applying Hom_B(-,T) gives an exact graded add T-coresolution of A e_i,
because Ext_B^{>0}(e_i T,T)=0 and
Hom_B(e_i T,T)=A e_i. Thus (1) proves that these coresolutions have their
upper degree endpoints tending to minus infinity. It also proves that
every coefficientwise Euler sum used below is finite.

This is a second construction of compatible graded coresolutions; it uses
minimal graded B-resolutions, not a simultaneous grading assumption on
the original ungraded sequence.

## A completed calculation becomes Laurent-polynomial, but not finite exactness

Let C_A(z) be the r by r graded Cartan matrix with entries
H(e_i A e_j). Let H(z) be the r by m matrix whose jth column is the Hilbert
vector of T_j. Because every T_j has finite projective dimension, its
finite graded projective resolution defines a matrix

    P(z) in Mat_(r,m)(Z[z,z^{-1}]),  H(z)=C_A(z)P(z).

Here P records the alternating multiplicities of the shifted indecomposable
A-projectives. Let C_B(z) be the m by m graded Cartan matrix of B, using
the same left-module convention. Its (i,j) entry is the Hilbert polynomial
of Hom_A(T_j,T_i). Self-orthogonality of T and the finite A-resolutions give

    C_B(z)^T = P(z^{-1})^T C_A(z) P(z).                       (2)

The transpose is needed: the (j,i) entry of the right side is the Euler
Hilbert polynomial of Hom_A(T_j,T_i).

On the other hand, (1) permits the alternating sum of the graded add T
multiplicities in each coresolution of A e_i. If these columns form R(z),
then R is an m by r matrix over Q((z^{-1})) and

    C_A(z)=H(z)R(z)=C_A(z)P(z)R(z).                           (3)

For clarity, a summand T_j< s > in U_l^i has
s+max degree T_j <= b-a-l. Thus its shift s tends to minus infinity
uniformly as l increases, so each entry of R is well-defined in this
completion. Exactness of the coresolution proves (3) degree by degree.

Both C_A and C_B have constant matrix I and are invertible over Q(z).
Equation (2) gives m<=r, while (3) gives r<=m. Hence m=r. P is square
and invertible over Q(z). Write p(z)=det P(z). Taking determinants of (2),

    det C_B(z)=p(z^{-1}) det C_A(z) p(z).                     (4)

If u and v are the lowest and highest exponents of p, then the lowest
exponent of p(z^{-1})p(z) is u-v, with nonzero coefficient. The lowest
exponents of both Cartan determinants in (4) are zero, with coefficient
one. Consequently u=v and p=c z^u. Constant coefficients in (4) give
c^2=1. Thus

    det P(z)=+z^u or -z^u,
    P belongs to GL_r(Z[z,z^{-1}]),
    R(z)=P(z)^{-1} is a Laurent-polynomial matrix,
    det C_A(z)=det C_B(z).                                   (5)

These deductions are exact. They show full rank and finite alternating
multiplicity support. They do not show that the underlying minimal
coresolutions have finitely many nonzero terms.

## The load-bearing finiteness inference fails for minimal resolutions

Take B=k[x]/(x^2), with deg x=1, and its graded simple k in degree zero.
The module M=k direct-sum k<1> has H_M(z)=1+z=H_B(z). Its minimal graded
projective resolution is infinite, with projective multiplicity polynomial

    b_i(z)=z^i+z^{i+1}

in every homological degree i>=0. Nevertheless its coefficientwise Euler
sum is

    sum_(i>=0) (-1)^i (z^i+z^{i+1})=1.

Thus a Laurent-polynomial Euler multiplicity vector does not force a
minimal graded projective resolution to terminate, even with radical in
strictly positive degree. Dualizing gives the corresponding warning for
graded coresolutions. This module M is not self-orthogonal and is not
asserted to come from a Wakamatsu bimodule. The example refutes only the
specific inference from (5) to finite completion. To finish this WTC route
one would need a further theorem that uses the remaining homological data
to exclude exactly these cancellations.

The prior graded Strong Nakayama bound cannot be applied directly to the
successive cokernels: they belong to ^perp T, not necessarily to the total
left perpendicular of A. Finite pd_A T kills Ext_A^{>n}(T,A); it does not
kill all Ext_A^i(T,A), and therefore supplies no missing total-perpendicular
condition for those cokernels.

## Degree drift itself occurs in an infinite Wakamatsu coresolution

Let A=k[x,y]/(x,y)^2 with both generators in degree one, and T=D(A), graded
by duality. Then H_A=1+2z and H_T=1+2z^{-1}. T is injective and Wakamatsu
tilting, and B=End_A(T)=A is positively graded. The minimal graded
injective resolution of A begins

    I^0=T<1>^2,
    I^i=T<1-i>^(3*2^(i-1)) for i>=1.

Indeed soc A is two-dimensional in degree one, so the first injection is
into T<1>^2. Its cokernel is k^3 in degree zero. Each subsequent injective
envelope replaces k^d in degree q by T<q>^d and has cokernel k^(2d) in
degree q-1. This proves the formula and infinitude in every characteristic.

All upper supports drift to minus infinity as in (1), and the exact
completed Euler identity is

    H_A=(2z-3+6z^{-1}-12z^{-2}+...) H_T.

Here pd_A T is infinite, so this is not a WTC counterexample. It isolates
the fact that liftability, positivity on both endomorphism sides, and
coefficientwise convergence alone do not terminate the coresolution.

## Why the remaining input contains a classical homological problem

For any positively graded A, T=D(A) has a compatible positive endomorphism
grading B=A^op. It is Wakamatsu tilting by its injectivity. In the current
left-module conventions,

    pd_A D(A)=id(A_A),
    pd_B D(A)=id(_A A).

Thus, already for this canonical choice, proving finite completion from
finite pd_A T would prove the corresponding direction of Gorenstein
symmetry for positively graded algebras. The additional positive B grading
does not remove this case. The matrix argument above does not resolve its
remaining homological issue.

## Positivity of B is an additional requirement

For an algebraically closed field and a basic graded T, the radical of its
finite Z-graded endomorphism algebra is homogeneous. Choose homogeneous
bases of all spaces rad Hom_A(T_j,T_i). A basis map of degree q defines a
directed edge j -> i labelled q. Shifting each T_i by s_i changes that
map's degree to q+s_i-s_j.

The condition that all radical maps have strictly positive degree becomes
the integer difference-constraint system

    q+s_i-s_j >= 1 for every edge j -> i.                    (6)

It is feasible precisely when every directed cycle of l edges has total
degree at least l. This is the ordinary criterion for feasibility of
integer difference constraints. If a common positive integer rescaling
of all degrees is also permitted, feasibility is equivalent to every
directed cycle having strictly positive total degree. A degree-zero or
negative-total cycle cannot be repaired by shifting summands.

No argument here shows that Wakamatsu tilting and finite projective
dimension force these cycle conditions. In particular, a positive grading
on A does not by itself constitute a proof that the induced grading on B
can be made positive. This note asserts no counterexample to that more
specific existence statement.

## Sources and boundary

* Haruhisa Enomoto, *Maximal self-orthogonal modules and a new generalization
  of tilting modules*, arXiv:2301.13498v2. Source
  `references/items/arxiv/2301.13498v2/source/arxiv-source.tex`:
  lines 392--423 define X_T and give its extension/direct-summand closure;
  lines 436--442 give Wakamatsu tilting; lines 452--456 give the Wakamatsu
  duality used above. The paper's modules are right modules; replace its
  algebra by A^op to match the left-module formulation here.

* K. Divaani-Aazar, A. Mahin Fallah, and M. Tousi, *On the Wakamatsu tilting
  conjecture*, arXiv:2407.06353v3. Source
  `references/items/arxiv/2407.06353v3/source/On_the_Wakamatsu_tilting_conjecture.tex`:
  lines 304--305 state WTC; lines 418--447 state the Hom-exact coresolution
  definition and double-centralizer/self-orthogonality characterization;
  lines 456--480 prove the finite-opposite-projective-dimension completion
  implication in their endomorphism-ring conventions.

* Amiot--Oppermann, arXiv:1010.1129v1, source
  `references/items/arxiv/1010.1129v1/source/arxiv-source.tex`, lines
  491--496: rigidity implies gradability, with the standing algebraically
  closed hypothesis at line 264.

The local source catalog was checked before the targeted graded-Wakamatsu
search. The search also located generalized Koszul/Wakamatsu literature,
but no theorem from that adjacent literature is used here. Novelty is not
asserted for these graded lifting or matrix observations.

## Selection evidence

The tested step succeeds up to graded liftability, support drift, full rank,
and a unimodular projective-Euler matrix when both induced algebra gradings
are positive. It stops at the explicit distinction between cancellation of
Euler multiplicities and termination of a minimal resolution. A continued
attack must use finite projective dimension and Wakamatsu self-orthogonality
beyond their numerical shadows. The full classical conjecture remains open
in this work, and this note does not justify a new allocation by itself.

## Subsequent refinement

The [stronger cancellation example and actual syzygy calculation](2026-09-09-173121-self-orthogonal-cancellation-and-a-degree-two-obstruction.md) retain Wakamatsu self-orthogonality in the infinite-Euler test and isolate the degree-two tensor obstruction using finite projective dimension. The full termination step remains open.
