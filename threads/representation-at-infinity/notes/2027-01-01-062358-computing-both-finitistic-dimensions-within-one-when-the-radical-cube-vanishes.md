# Computing both finitistic dimensions within one when the radical cube vanishes

Date: 2027-01-01T06:23:58+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional with J=rad A and J³=0. Write
f,B for the left little and big finitistic dimensions. Let
d,D be defined in exactly the same way but using only
modules X with J²X=0. Include zero in the suprema.

**Theorem.** Given a prime-field table and n≥1, both predicates

    d≥n,                         D≥n

are decidable, with the same answers after extension to any
fixed field of the given characteristic. One has

    d ≤ f ≤ d+1,                  D ≤ B ≤ D+1.                          (1)

In particular the exact values of f,B are decidable up to
one additive unit in the following senses.

* The algorithm computes d and bounds f between d and d+1.
  It computes D and gives the analogous bounds for B when
  B is finite, stopping precisely then.
* For each n one can decide between f≤n and f≥n+2 under
  that promise, and likewise between B≤n and B≥n+2, allowing
  infinity in the latter alternative.
* Over the prime field the finite minimum witness sizes for
  pd exactly n under J²X=0 have a computable upper bound in
  the algebra table and n. This concerns finite X.

For **any** finite-dimensional algebra, without J³=0,
the same algorithms decide existence of a module of pd
exactly n with J²X=0 in either size class. In the finite
case over the prime field the computable witness bound
also holds in this generality. Only the first-syzygy
argument transferring these tests to the two suprema and
the bounds in (1) needs J³=0.

The uncertainty of one is necessary in general. In the
[nine-vertex examples](2027-01-01-062035-projective-dimension-three-is-undecidable-with-radical-cube-zero.md)
distinguishing two from three is undecidable separately for
f and B, even when both are finite. Those examples also
exclude the last size bound after removing J²X=0. The
present theorem leaves the decision of B=∞ at radical cube
zero open.

The key point is a decision procedure for simultaneous
invertibility and failure of injectivity of linear matrices
on arbitrary representations of a finite acyclic quiver.
The finite-dimensional version needs a separate argument.
We give both proofs. The incidence count for finite modules
is a quiver semistability argument, included explicitly to
handle the extra requirement that a prescribed quotient occur.

## 1. From syzygies to linear maps

Every first syzygy is killed by J². The bounds (1) follow
by taking first syzygies, and d≥n, respectively D≥n, means
existence of a module in the indicated class of pd **exactly**
n. Finiteness of f at radical cube zero is the theorem of
[Green and Zimmermann-Huisgen](https://doi.org/10.1007/BF02571358),
also proved by the [two-term argument](2026-12-24-082531-every-finite-projective-tensor-operation-and-its-terminating-resolutions.md#6-consequences-at-the-first-possible-loewy-length).

It suffices to work over an algebraic closure of the
prime field. The radical commutes with extension from
the prime field by separability of the semisimple quotient.
Extension of scalars and restriction preserve the pd tests
on arbitrary modules, since the Tor tests with the semisimple
right quotient compute the same vanishing upon restriction,
and commute with extension. For the finite-module case over
an extension field, existence descends to a finite extension
by recording the finite action matrices and required ranks
in the Tor tests and using Zariski's lemma. Restriction
then gives a finite witness over the prime field. These
arguments preserve the condition J²X=0.

Pass to a split basic algebra by Morita equivalence. The
Loewy length condition on modules is preserved, as are the
two size classes and projective dimensions. All the finite
data needed are effective over the algebraic closure. For
example one can find a nilpotent ideal with split semisimple
quotient and a system of primitive orthogonal idempotents
lifting diagonal units by enumeration or polynomial equations,
then keep one idempotent per simple. In what follows we use
decidability of finite polynomial equations and inequations
over the algebraic closure, including quantifiers, by
elimination. The algebraic closure of a prime field admits
effective field operations.

Choose a basis of the arrows i→j in e_j J e_i modulo
e_j J² e_i. A module killed by J² can be described by spaces
U_i,V_i and for each such arrow a map U_i→V_j. Indeed
take the radical spaces V_i and complements U_i. Conversely
any such data give a module with spaces U_i⊕V_i by letting
the arrows kill the V-spaces and J² act by zero. There are
no relations on these maps. We allow V to contain extra
semisimple summands. These data are precisely representations
of a finite bipartite quiver.

Take a minimal projective resolution P of the semisimple
right quotient through degree n+2. The differential out
of degree a on P⊗_A X kills the V-part and is given from
the U-part to the preceding V-part by a fixed linear
matrix T_a in the arrow maps. This follows from minimality
and J²X=0. Thus for a≥1 in the needed range

    Tor_a^A(A/J,X)=0  ⇔  T_a injective and T_{a+1} surjective.

Projective dimension at most n means injectivity of T_{n+1}
and surjectivity of T_{n+2}. To obtain exactly n, require
also failure of injectivity of T_n or failure of surjectivity
of T_{n+1}.

An injectivity requirement can be replaced by requiring
a matrix isomorphism, appending an arbitrary column on a
new source vertex. Give it separate free arrows for each
copy of a target space. Similarly append a free row to a
surjectivity requirement, at a new sink. These constructions
just supply complements to an image or a kernel, respectively.
They preserve bipartiteness and the size classes. In the
failure test one can pass to the dual quiver to exchange
injectivity and surjectivity. This works also with arbitrary
spaces since the vector-space dual exchanges the two properties
and detects failure in either direction. An existence statement
transfers both ways by dualizing witnesses.

## 2. A common quiver problem

We give the two algorithms over an algebraically closed
field k as above. Let R be the path algebra of a finite
acyclic quiver. Write its module representations with
arrows acting in the indicated direction, reversing the
quiver for right modules when needed. The algebra is
hereditary. Indeed the usual length-one projective resolution
with generators at vertices and relations along arrows
is exact by sorting paths by their first arrow. It works
for arbitrary spaces.

A linear matrix acting on a left representation is tensor
by a map between finite projective right R-modules, using
the vertex projectives and the entries in R. Dualizing,
the decision problem of §1 is the following.

Given finitely many such maps f and one more map g, is
there a right R-module W in the specified size class with

    Hom_R(f,W) invertible for every f,      Hom_R(g,W) not onto?         (2)

Indeed the failure of injectivity on a left representation
gives the indicated failure by duality. Conversely dualize
a right representation, using finite projectivity to identify
the dual Hom test with tensor.

Write U for the direct sum of all ker f and coker f.
A module W passes the invertibility tests precisely when

    Hom_R(U,W)=0=Ext¹_R(U,W).                                          (3)

This follows by splitting off the projective ker f in
the domain of f, since im f is projective, and applying
Hom to the presentation of coker f. Put P=ker g,
C=coker g and Z=D Ext¹_R(C,R), using D here for
vector-space duality. The failure test is the disjunction

    Hom_R(P,W)≠0            or            Hom_R(W,Z)≠0.                 (4)

In fact the cokernel of Hom_R(g,W) is the sum of the
first space and Ext¹_R(C,W). The dual of this Ext group
is the second space by the tensor presentation

    Ext¹_R(C,W) ≃ W ⊗_R Ext¹_R(C,R),

using a finite projective resolution of length one.
The notation for the two suprema resumes outside this
quiver problem.

## 3. Arbitrary representations

First replace U by a finite list of pairwise Hom-orthogonal
bricks S_i without changing (3), now imposed on each S_i.
Start with U. Whenever a nonzero nonisomorphism between
distinct entries occurs, replace the two by the kernel,
image and cokernel. For a nonzero noninvertible endomorphism
replace that entry by its kernel and image. Drop zero
entries and repeated isomorphism classes. This terminates
by strict decrease of the sum of squared dimensions. To
check the replacements, if both original modules satisfy
(3) in the first argument, their image has zero Hom by
being a quotient of the source and zero Ext¹ by being a
submodule of the target and by heredity. The two short
exact sequences give (3) also for the kernel and cokernel.
The reverse implication is immediate by extensions. The
endomorphism rule uses the same argument.

Starting with R_R successively divide out the sum of all
images from the S_i to the current quotient, until none
remain. Write R'=R/I for this finite quotient module.
The kernel I is a two-sided ideal by functoriality for
endomorphisms of R_R. Every W satisfying (3) is killed
by I, by applying the construction to each map R→W.

There is an R-module L satisfying (3) with an inclusion
R'→L formed by successive universal extensions by the S_i.
Indeed for each finite step Y starting with R', insert Y
in an exact sequence

    0→Y→Y'→⊕_i S_i^{m_i}→0

using a basis of Ext¹(S_i,Y) on each type. The connecting
maps from Hom(S_i,⊕S_j^{m_j}) to Ext¹(S_i,Y) are
isomorphisms since the S_i are orthogonal bricks over an
algebraically closed field. Thus Hom(S_i,Y') is still
zero and the maps on Ext¹(S_i,−) are zero. Take the
countable union L. Finite resolutions show that (3) holds.
Any map from R' to a module M with Ext¹(S_i,M)=0 for all
i extends to L, by choosing extensions at each step.

It follows that a W for the first alternative of (4)
exists precisely when some vertex idempotent e with eR
a summand of P has e∉I. Necessity uses WI=0. Sufficiency
uses W=L with its copy of R'.

For the second alternative the exact criterion is existence
of a nonzero submodule M of the fixed finite module Z with

    M I=0,                       Ext¹(S_i,M)=0 for every i.

Necessity follows by taking the image of W→Z and using
heredity. Conversely any nonzero map R→M factors through
R' and thus extends to L, giving the required nonzero
map L→Z. The test on M uses only bounded dimensions and
finite equations, including the linear ranks computing
the Ext groups. This completes the algorithm for arbitrary
representations.

## 4. Finite representations

Write ⟨−,−⟩ for the Euler form on the quiver representing
right R-modules, so for dimension vectors α,β

    ⟨α,β⟩ = ∑_i α_i β_i − ∑_{a:i→j} α_i β_j.

For finite modules the form is dim Hom minus dim Ext¹ by
the length-one resolution. Use a vector β of nonnegative
integers. The following two conditions will be needed.

* U has a finite filtration with nonzero factors T satisfying

      ⟨dim T,β⟩=0,        ⟨dim T',β⟩>0

  for every proper nonzero submodule T' of T.
* When specifying a quotient M, require its support contained
  in the support of β and Ext¹(T,M)=0 for all these factors.
  Use M=0 if there is no specified quotient.

**Claim.** If a finite W as in (3) of dimension β has a
quotient M, the conditions hold. Conversely under the two
conditions there is for every sufficiently large N a finite
W of dimension Nβ satisfying (3) and admitting M as a quotient.

For necessity, ⟨dim U,β⟩=0. Every submodule U' of U has
Ext¹(U',W)=0 by heredity, hence nonnegative weight
⟨dim U',β⟩. A nonzero proper submodule of weight zero
thus has both vanishings in (3), and its quotient does
as well. Split the problem along these until the desired
factors are obtained. All satisfy (3) against W, so that
Ext¹(T,M)=0 by heredity.

For sufficiency put v=Nβ−dim M, nonnegative for N large.
Choose spaces V_i of dimensions v_i and use spaces V_i⊕M_i
at the vertices. Let W vary in the affine space of all
representations for which the projections to M form a
morphism. Thus on each arrow i→j the components to V_j
from the entire space at i are free, independently. We
claim a general member has no nonzero maps from any one
fixed factor T. Write α=dim T. A candidate map consists
of vertex maps h_i:T_i→V_i⊕M_i with composite T→M a
module map. Write λ_i for the kernel dimensions of h_i.
If it is a module map to W then λ is the dimension
vector of a submodule. For fixed h the arrow equations
on W impose codimension

    ∑_{a:i→j} (α_i−λ_i) v_j,

since those free components are prescribed on the images
of the h_i. We can count nonzero h up to a common scalar.

When λ=0 the dimension of these choices of h is at most

    ∑_i α_i v_i + dim Hom(T,M) − 1.

Subtracting the codimension gives

    ⟨α,v⟩ + dim Hom(T,M) − 1 = dim Ext¹(T,M) − 1 = −1.

For nonzero λ with α−λ≠0, choose the kernels first
in the fixed spaces of T. This costs bounded dimension
independent of N. Then the dimension of choices is at
most ∑_i (α_i−λ_i) v_i + O(1), since M is fixed too.
After subtraction the difference is at most

    N ⟨α−λ,β⟩ + O(1) = −N ⟨λ,β⟩ + O(1),

strictly negative for all large N by the submodule
condition. There are only finitely many possible λ.
Thus each incidence of a nonzero map has image of
dimension less than that of the affine parameter space.
Avoid them all, for the finitely many T simultaneously.
The Hom groups are then zero. The Euler equations give
the Ext¹ vanishings, and the filtration gives (3).
This proves the claim.

We can now decide (2) in finite dimensions.

* For the first alternative of (4) test for such a β and
  filtration with ⟨dim P,β⟩>0 and M=0. This is exactly
  the desired nonvanishing since P is projective.
* For the second test for the two conditions with some
  nonzero M⊆Z. Any nonzero map W→Z supplies its image,
  and conversely a quotient of that form suffices.

To see that these are finite tests, enumerate the signs
of ⟨λ,β⟩ on all dimension vectors with coordinates bounded
by those of U, and on dim P, and enumerate the support
of β. Each sign pattern has an integer solution precisely
when it has a rational solution, by clearing denominators
in the homogeneous equalities and inequalities. This is a
finite linear feasibility problem. For a feasible pattern
all filtrations and submodules in the two conditions have
bounded dimensions. The existence of a flag, the indicated
absence of submodules of given dimension vectors of the
factors, the submodule of Z and the Ext tests are all
first-order conditions on finite matrices. They are
decidable as in §1. This proves the algorithm, including
the case of an empty filtration for U=0.

## 5. Witnesses and scope

For the size bound first apply the finite-dimensional
algorithm. On a positive instance search over finite
prime-field modules and the required ranks until a witness
is found, using the descent in §1. On a negative instance
return zero. This is a total computable bound. No analogous
finite witness in the arbitrary-dimensional problem is
asserted. The construction in §3 does show that a countable
witness suffices there, with the complement operations of
§1 and duality replaced if necessary by a countable exact
subdiagram. Concretely, in any solution of the finitely
many matrix tests start with vectors witnessing the failure,
choose countable summands of spaces, and successively close
under arrow images and under solutions of the required
surjections on bases. A kernel witness stays nonzero and
a vector outside the image stays outside the image.
Taking the union gives the countable solution.
