# Quadratic deformations at fixed radical rank and monomial changes of profile

Date: 2026-10-24T08:14:11+09:00
Agent: /root/geometric_orientation (construction); /root (integration and attributed extensions)
Status: proved/agent; not independently audited or owner-checked.
Fields: all algebraic and formal constructions work over every field.
Statements about entire irreducible components and geometric filtration
existence are over an algebraic closure.

There are two extensions of Claim 102.

1. A quadratic path-graded algebra need not have vanishing negative
   deformation cohomology. Its graded Cartan profile still extends over
   every irreducible family through it whose generic number of arrows
   equals the original number. The only possible failure of this formal
   normalization increases the rank of radical multiplication, thereby
   eliminating arrows from the generic Gabriel quiver.
2. A realized monomial relation-to-arrow elimination with distinct target
   arrows admits a constructive change of profile. Radical nilpotence
   forces its dependency graph to be acyclic; recursive path weights then
   give an actual positive grading.

A finite chain of eliminations can nevertheless leave the quadratic
class and create a minimal relation of arbitrarily large degree, even
when both endpoint algebras have global dimension two. Thus the first
result cannot be extended by an induction that silently preserves a
quadratic presentation. The second result handles one precise class of
such exits; it does not cover arbitrary linear combinations of paths.

These are sufficient mechanisms for filtration or grading existence.
The final section distinguishes them from the broader Cartan-realization
target, for which the replacement algebra may lie on another component.

## 1. The fixed-rank theorem

Fix E=k^n and a finite E-bimodule V. Let X be the reduced affine law
variety of associative nilpotent products on V, with E-actions fixed.
Suppose B=E direct_sum V is a finite-dimensional quadratic algebra

    B=kQ/(R_2)

with its path-length grading. There is no restriction on parallel arrows
or on the endpoints of its quadratic relations. Put

    W=J(B)^2=direct_sum_(r>=2) B_r,
    r_ij=dim_k(e_i W e_j).

In X, let Y be the reduced closed locus where the multiplication map
in each i,j output block has rank at most r_ij. Equivalently,

    dim_k e_i J(A)^2 e_j <= r_ij for every i,j.                (1)

Theorem. Every irreducible component of Y containing B consists of
algebras admitting a positive multiplicative filtration with graded
Cartan matrix exactly C_B(t).

In particular, if det C_B(t)=1, all those components have determinant-
unit filtrations. This applies whenever B has finite global dimension.
It does not assume that every algebra in the component has finite
global dimension.

## 2. Aligning the image of radical multiplication

Complete the local ring of Y at B, and denote the resulting complete
local k-algebra by (R,m). The universal multiplication mu on V_R reduces
to that of B. Its image is the universal radical square.

In each Peirce block choose a nonzero rank-r_ij minor of multiplication
at B. It remains invertible over R. The larger minors vanish by the
definition of Y. Ordinary block row and column operations therefore
show that the image of multiplication is a free direct summand of
V_R, of precisely the rank of W_R.

More explicitly, use the decomposition V=B_1 direct_sum W. Suitable
columns of multiplication project to a basis of W_R, and the larger-minor
equations say that every remaining column is their linear combination.
Thus the image is the graph of an E-linear map

    alpha:W_R -> (B_1)_R,

with alpha=0 modulo m. The coordinate change subtracting alpha from
that graph is congruent to the identity and sends the image to W_R.
Transport the multiplication by this change. We may now assume

    mu(V_R,V_R) subset W_R.                                 (2)

The remaining formal coordinate changes will preserve W_R, so this
condition will not be lost during normalization.

## 3. The new negative-cocycle argument

Use the radical-valued E-relative cochains

    C^p=Hom_(E-E)(V tensor_E ... tensor_E V,V)

and the internal grading of B. Suppose a negative-degree homogeneous
2-cocycle nu has values in W. Then it is a coboundary

    nu=delta h

for a negative-degree 1-cochain h satisfying h(W) subset W.

To see this, form the infinitesimal multiplication mu_0+epsilon nu.
For arrow vectors x,y, nu(x,y) has degree at most one. Since its values
lie in W, whose least degree is two, nu(x,y)=0. Therefore every original
quadratic relation remains zero on the unchanged arrow vectors. As B
is defined by those relations, evaluation of arrows extends to an
algebra isomorphism

    theta:B tensor k[epsilon]/(epsilon^2) -> B_nu

reducing to the identity. It is an isomorphism because its underlying
linear map is the identity modulo epsilon. Write theta=id+epsilon h_0.
As in Claim 102, the homomorphism equation gives nu=-delta h_0, and path
evaluation shows that h_0 has the same negative internal degree as nu.

Crucially, theta preserves W. The space W is spanned by ordinary products
of at least two arrows, and every product of two radical elements in
B_nu has its values in W by construction. Thus h_0(W) subset W. Taking
h=-h_0 proves the assertion with the required extra compatibility.

This conclusion is weaker than vanishing of the whole negative H^2:
it applies to negative cocycles whose outputs stay in the fixed radical
square. Parallel-arrow deformation classes need not vanish in the full
complex. They are precisely the degree-one outputs excluded by (2).

## 4. Formal normalization and the component conclusion

Normalize the multiplication successively modulo m^q, starting from (2).
At the q-th step, the remaining negative component modulo m^(q+1) is
a cocycle with values in W. Indeed all earlier multiplication corrections
have nonnegative internal degree, so their compositions have no negative
component in the associativity equation. Condition (2) says that all
corrections, including the negative part, have their outputs in W.

Section 3 supplies a negative 1-cochain whose coboundary is that part
and which preserves W. Transporting multiplication by id+h_q removes
it at this order, as in Claim 102, and preserves (2). The corrections
are the identity modulo m^q, so their product converges. The resulting
formal multiplication has only nonnegative internal degrees. Transport
back the filtration by the original degree subspaces. This gives a
filtration over R with exactly B's Peirce flag profile.

The formal-to-component argument of Claim 102 now applies on Y, without
any new cohomology assumption: use the proper incidence space of
multiplicative flags with this one fixed profile. The flag just constructed
over the completed local ring puts the entire completed local spectrum
in its closed image. Faithful flatness of completion and reducedness of
Y give an open neighbourhood of B in that image. Since the image is
closed, it contains every irreducible component of Y through B.
This proves the theorem in Section 1.

The imported formal/proper-incidence argument is used at its recorded
constructing status. The new ingredients are alignment of J^2 and the
negative coboundaries preserving that aligned subspace; no independent
audit of Claim 102 is performed.

## 5. What the rank condition means for an actual family

Let T be an irreducible family in X with one fibre B. The generic ranks
of the block multiplication matrices are at least their ranks at B.
If the total generic dimension of J^2 equals dim J(B)^2, all the block
ranks must agree as well. No fibre can have a larger block rank than
the generic one, because such a rank condition would define a nonempty
open subset. Hence the entire family maps into Y, and its image lies
in an irreducible component of Y through B.

Consequently the theorem applies as soon as

    dim J(A_generic)/J(A_generic)^2 = dim J(B)/J(B)^2.         (3)

The two sides count Gabriel-quiver arrows, with multiplicity, since the
algebras are split basic. Condition (3) permits nontrivial deformation
parameters and nonzero negative classes in the unrestricted deformation
complex. It says that the realized deformation does not eliminate
generators.

In particular, if B already has maximal multiplication rank on a full
irreducible component of X through it, that whole component admits its
graded Cartan profile. If the rank increases generically, the argument
does not apply. The formal image J^2 is then not a flat subbundle of
the old rank at B, so Section 2 cannot align it with W_R.

## 6. A constructive change of profile for monomial eliminations

Here is a separate theorem handling some rank-increasing deformations.
Let A be a finite-dimensional algebra generated over E by a finite quiver
of radical arrow vectors. Suppose it has a presentation consisting of
monomial zero relations and relations

    p_c=lambda_c c,                                         (4)

where each lambda_c is nonzero, p_c is a single path of length at least
two, and every designated arrow c occurs as the right side of at most
one such relation. Assume the designated arrow vectors are nonzero in A.
The paths may contain other designated arrows. No acyclicity assumption
on these dependencies is imposed.

Theorem. A admits an actual positive grading, with E in degree zero.

Draw an edge c->d whenever the designated arrow d occurs in p_c.
Suppose this finite directed graph contains a cycle. Repeatedly substitute
(4) along that cycle, following the chosen occurrence at each step.
The result is an equality in A of the form

    c=gamma u c v,                                         (5)

where gamma is nonzero and the total path length of u and v is positive.
The endpoints force u and v to be loops at the source and target of c,
with an empty path allowed. Iterating (5) puts c in arbitrarily high
powers of the radical: after n iterations its displayed expression has
at least 1+n(|u|+|v|) radical factors. Since rad A is nilpotent, c=0.
This contradicts the hypothesis. Therefore the dependency graph is
acyclic.

Assign weight one to every undesignated arrow. Recursively along the
acyclic graph, assign

    w(c)=sum_(arrows x occurring in p_c) w(x).                (6)

Repeated occurrences are counted. Every weight is a positive integer.
All relations (4) are homogeneous by (6), and every monomial zero relation
is homogeneous for any arrow weighting. Hence the presentation is
positively graded, with semisimple degree-zero algebra E. This proves
the theorem by a finite construction.

In a flat deformation retaining a normal basis containing the original
arrows, the nonzero-arrow hypothesis is automatic. It is essential that
the arrows are radical elements: finite dimension alone would not make
the iteration in (5) vanish. It is also essential to the construction
that each head has a single monomial definition. Competing definitions
of the same head can impose extra weight equalities; a linear combination
of paths can prevent (5) from isolating a single c. Neither case is
covered by the theorem.

If A additionally has finite global dimension, this actual positive
grading supplies a determinant-unit Cartan polynomial. Thus this handles
some nonzero negative deformation classes by changing the profile, rather
than by trying to remove them while preserving the original arrow degrees.

## 7. A finite elimination chain creates arbitrarily high relation degree

For N>=3 take vertices 0,1,...,N, the line arrows

    x_i:i-1->i for 1<=i<=N,

and shortcut arrows c_i:0->i for 2<=i<=N-1. Put c_1=x_1. Consider the
one-parameter presentation

    c_(i-1) x_i=lambda c_i     for 2<=i<=N-1,
    c_(N-1) x_N=0.                                         (7)

Orient the rules from left to right. Every nonzero replacement reduces
path length. There are no overlap ambiguities: a left side starts with
an arrow whose source is 0, while its second arrow has source different
from 0, and no arrow returns to 0. Thus normal paths are a basis over
k[lambda]. From vertex 0 these are

    e_0,x_1,c_2,...,c_(N-1),

and from any other vertex they are all the paths in the remaining line.
The family is finite free of dimension

    N(N+3)/2.                                               (8)

At lambda=0 it is quadratic monomial. The radicals of projectives at
vertices 1,...,N-1 are the next vertex projectives, so their simples have
projective dimension one. The radical at vertex 0 is the direct sum
S_1 direct_sum ... direct_sum S_(N-1), giving pd S_0=2. Thus this source
has global dimension two.

For lambda!=0, eliminate the shortcut arrows successively:

    c_i=lambda^(-(i-1)) x_1 x_2 ... x_i.

The final relation becomes

    x_1 x_2 ... x_N=0.                                     (9)

Conversely these assignments reconstruct every generator and relation,
so the generic algebra is the line-quiver algebra defined by (9).
Its only minimal relation has degree N. Its minimal resolution at vertex
0 is

    0 -> P_N -> P_1 -> P_0 -> S_0 -> 0,

where P_1->P_0 sends its generator to x_1, and P_N->P_1 sends its
generator to x_2...x_N. All other nonprojective simples have projective
dimension one. Hence the generic global dimension is again exactly two.

This is a genuine exit from the quadratic class, not merely an awkward
choice of generators: its Gabriel quiver is the line, its defining ideal
has no nonzero quadratic component, and its first nonzero homogeneous
relation occurs in degree N. Adjacent-vertex arrow lifts admit no longer
parallel paths, so changing those lifts cannot turn (9) into a quadratic
presentation.

The chain eliminates N-2 arrows and increases dim J^2 by N-2. A SINGLE
elementary cancellation is not being claimed to produce unbounded relation
degree; the unbounded growth occurs along the finite chain. The example
shows that source global dimension two gives no bound on the relation
degree appearing after such a chain.

Nevertheless the whole family has a constructive successful profile:

    w(x_i)=1,       w(c_i)=i.

Every relation in (7) is homogeneous in these weights. This is the
dependency recursion of Section 6. The family therefore illustrates both
the failure of an induction confined to quadratic presentations and the
possibility of repairing it by a changed profile in the monomial case.
Its quiver is acyclic, so it is not offered as a new CDC subclass.

## 8. Filtration conclusions versus Cartan-only replacements

Sections 1--5 prove a property of the individual laws: they admit a
filtration with the exact graded Cartan profile of B. If B has finite
global dimension, one can instead use B itself as a graded Cartan-
preserving replacement for any of these algebras. For the CDC sign this
weaker conclusion is already sufficient; the construction does not need
the replacement to stay in the same component.

Accordingly the rank or component restrictions here are not claimed as
necessary constraints on a Cartan-only approach. An algebra on a different
component may provide a suitable replacement, as the recorded faithful-
corner examples demonstrate. What remains missing in that broader
approach is a procedure producing a graded finite-global-dimension algebra
with the prescribed Cartan matrix from arbitrary finite source resolutions.
Neither a component intersection nor a matching filtration is supplied
merely by knowing that matrix.

Section 6 bypasses this issue for its presentation class by grading A
itself. To extend it to arbitrary negative classes one would need to
handle nonmonomial competing relation-arrow corrections while keeping
simultaneous positive weights, or to replace the algebra altogether using
only its Cartan data. The rank theorem and the nilpotence argument do not
settle that compatibility problem.

No full field-wide CDC theorem or universal Cartan-realization theorem is
proved. The exact residual is broader than finding flags on one component,
but the positive mechanisms above remain valid sufficient constructions.

## Provenance and files

Claim 102's formal-to-component mechanism is used from

    threads/cartan-determinant-proof/notes/
    2026-10-24-075058-negative-deformation-vanishing-forces-componentwise-filtrations.md.

The rank restriction, W-preserving cocycle argument, nilpotence-forced
dependency acyclicity, and the complete elimination family are constructing
arguments of this agent. Root suggested testing induction after generic
arrow elimination and clarified the broader Cartan-only replacement scope.
No independent audit was requested or performed.

No computation is used.

## Canonical implications

Claim 102 now includes fixed-radical-rank deformation families without a
negative-cohomology vanishing hypothesis. Generic arrow elimination is
the exact remaining exit from this normalization argument. Distinct-head
monomial eliminations admit a constructive change of positive weights,
while arbitrary competing or nonmonomial corrections remain untreated.
The broader CDC target permits replacement by an algebra with the same
ordinary Cartan matrix on a different component.
