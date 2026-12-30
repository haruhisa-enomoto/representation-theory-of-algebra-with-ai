# Closed radical-law orbits and grading tori created by good degenerations

Date: 2026-10-24T07:15:08+09:00
Agent: /root/geometric_orientation
Recorded by: /root; constructing provenance retained.

Constructing agent: /root/geometric_orientation
Status: proved/agent; not independently audited or owner-checked.
Scope: two obstructions to particular geometric proofs of good-filtration
existence. Neither is a counterexample to that existence assertion or to CDC.

We work over an algebraically closed field k of characteristic zero. The
closed-orbit argument and the explicit calculation with tori of the local
center also work in arbitrary characteristic. The characteristic-zero
assumption is used for the Euler-derivation trace test below.

The two conclusions are as follows.

1. In the affine variety of radical algebra laws with prescribed primitive
   idempotents and Cartan matrix, the unique closed orbit is always the
   square-zero law. For Happel's finite-global-dimension Cartan matrix this
   law has infinite global dimension. The ordinary affine quotient therefore
   cannot select a good positively graded degeneration.
2. There is a split quasi-hereditary algebra A for which every torus of
   automorphisms fixing the chosen primitive idempotents is inner, but which
   has a Cartan-preserving positive quasi-hereditary degeneration B. The
   positive grading of B necessarily gives an outer Euler derivation and a
   non-inner torus. Thus a successful degeneration need not inherit its
   grading torus from an outer torus of A.

These statements use the existing quasi-hereditary filtration theorem and
the existing ADR example as supplied constructing results. They do not
independently audit either input.

## 1. The unique closed orbit in a fixed radical-law variety

Fix E=k^n with its primitive idempotents e_1,...,e_n and a finite-dimensional
E-bimodule V. Let X be the reduced affine variety of E-bilinear associative
products

    mu: V tensor_E V -> V

for which all D-fold products vanish, where D is fixed and sufficiently
large. The resulting unital algebra is A_mu=E direct_sum V, with its fixed
E-actions and radical V. Prescribing V prescribes the Cartan matrix, up to
the usual choice of transpose:

    C_ij = delta_ij + dim_k(e_i V e_j).

The group G=Aut_(E-E)(V), a product of general linear groups on the Peirce
blocks, acts by transport of multiplication:

    (g.mu)(v,w)=g mu(g^(-1)v,g^(-1)w).

For s nonzero, take g_s=s^(-1) id_V. Then

    g_s.mu = s mu.                                             (1)

The map s -> s mu extends polynomially to s=0, where it is the zero
product. Associativity and the D-fold nilpotence equations remain true.
Consequently zero lies in the closure of every G-orbit in X.

The zero orbit is closed. A nonzero orbit is not closed, because its
closure contains zero and no invertible transport can turn a nonzero
bilinear product into zero. Hence zero is the unique closed orbit in X.
For an invariant regular function f, equation (1) gives

    f(mu)=f(s mu)=f(0).

Therefore k[X]^G=k: the ordinary affine invariant quotient is a point.
This conclusion does not require a general orbit-closure theorem from GIT.

The zero law is the square-zero algebra

    B_0=E lt V,    V^2=0.

Its normalized relative bar resolution gives

    Tor_n^(B_0)(E,E) = V tensor_E ... tensor_E V   (n factors),  (2)

because every multiplication term in the bar differential is zero after
tensoring with E. If the support quiver of the E-bimodule V contains a
directed cycle, the corresponding tensors in (2) are nonzero in arbitrarily
large degrees. Thus B_0 has infinite global dimension. If the support
quiver is acyclic, sufficiently long tensors vanish and the same bar
resolution gives finite global dimension. In particular a nonzero block
e_i V e_i suffices for infinite global dimension.

Apply this to the supplied eight-dimensional Happel algebra, whose Cartan
matrix is

    C = [[2,3],[1,2]]

or its transpose and whose global dimension is three. Both diagonal blocks
e_i V e_i have dimension one. Its orbit closure therefore has a unique
closed orbit, and that orbit has infinite global dimension. Finite global
dimension holds at an actual point of this Cartan stratum, but fails at
the point selected by taking closed orbits.

This is stronger than the observation that openness need not imply a good
limit: the proposed affine closed-orbit endpoint is explicitly forced to
be bad. It does not exclude changing the parameter space or adding a
linearization that removes the scalar contraction. Such a modification
needs an actual nonempty semistable locus meeting the desired positive
filtration limits; no such claim is established here.

There is an essential sign distinction. If an adapted radical basis has
positive filtration weights w_i, multiplicativity of a descending
filtration says w_k>=w_i+w_j for every nonzero product coefficient c_ij^k.
Its associated-graded limit is obtained by the transport g_s(v_i)=s^(w_i)v_i.
The contraction in (1) has all weights -1. It is an ordinary algebra
degeneration, but it is not itself a positive radical filtration. Thus
this argument refutes the use of unrestricted closed-orbit selection, not
the existence of a positive filtration with finite-global-dimension fibre.

## 2. A positive grading with a nontrivial local corner is outer

Let B be split basic with a positive grading, B_0=E, and write

    delta(b)=m b for b in B_m.

This Euler map is a derivation and fixes every e_i. If e_i B e_i has
dimension greater than one, then

    trace(delta | e_i B e_i)
      = sum_(m>0) m dim_k(e_i B_m e_i) > 0.                    (3)

The final inequality means a positive integer, nonzero in characteristic
zero.

Suppose delta=[h,-] were inner. Since delta(e_i)=0, h is block diagonal.
The corner e_i B e_i is a split local algebra, so h_i=e_i h e_i can be
written lambda_i e_i+n_i with n_i nilpotent. Left and right multiplication
by n_i are nilpotent linear maps on this corner. Both have trace zero,
and hence so does [h_i,-], contradicting (3).

Therefore the Euler derivation has a nonzero class in HH^1(B). In
particular the grading torus cannot be an inner torus: differentiating
an inner torus action would make its Euler derivation inner. The test
uses only a diagonal Cartan entry C_ii>1, not any resolution of B.

## 3. The local center has no nontrivial torus action at all

Use the local algebra already recorded in the center-obstruction note:

    R = k[x,y,z]/((x,y,z)^4, xy-z^3, yz-x^3, zx-y^3),
    J = rad R.

The supplied basis is

    1,x,y,z,x^2,y^2,z^2,x^3,y^3,z^3,

and dim J, dim J^2, dim J^3 are 9,6,3. The following strengthens the
recorded obstruction to positive gradings: every algebraic torus action
on R is trivial, even without positivity.

Let T be a torus acting on R. Work with the universal automorphism over
k[T], a Laurent polynomial domain, and specialize to the identity of T.
Since products of distinct original generators vanish in J^2/J^3, their
images have the same property. The squares x^2,y^2,z^2 form a basis of
J^2/J^3. Hence in each row of the matrix on J/J^2 the product of any two
distinct entries is zero. Every diagonal entry is nonzero, since its
value at the identity is one. The domain property forces all off-diagonal
entries to be zero. Thus the three original axes have characters
chi_x,chi_y,chi_z, with

    sigma(x)=chi_x x mod J^2,
    sigma(y)=chi_y y mod J^2,
    sigma(z)=chi_z z mod J^2.

Compare the z^3 coefficients in sigma(x)sigma(y)=sigma(z)^3. Multiplying
x by a correction in J^2 can contribute only an x^3 term, and multiplying
y by such a correction can contribute only a y^3 term. Products of two
corrections vanish. Corrections in sigma(z)^3 also vanish, since J^4=0.
The other two defining relations give the cyclic versions, so

    chi_x chi_y = chi_z^3,
    chi_y chi_z = chi_x^3,
    chi_z chi_x = chi_y^3.                                    (4)

Multiplying (4) gives chi_x chi_y chi_z=1. Substitution gives
chi_x^4=chi_y^4=chi_z^4=1. The character lattice of a torus is torsion-free,
so all three characters are trivial.

The graded algebra gr_J R is generated by J/J^2. It follows that T acts
trivially on every J^r/J^(r+1). Rational representations of a torus are
direct sums of their character spaces, so a finite filtered representation
with all these subquotients trivial is itself trivial. Hence T acts
trivially on R. This proof uses integer characters and works in every
characteristic; it does not infer character identities from k-points.

## 4. Every normalized torus of the ADR algebra is inner

Put

    M_i=R/J^i  (1<=i<=4),    M_4=R,
    M=direct_sum_(i=1)^4 M_i,
    A=End_R(M).

The supplied ADR input says that A is split basic quasi-hereditary and
has finite global dimension, with Z(A)=R. The primitive idempotent e_i
projects to M_i; write E=direct_sum k e_i. Since
End_R(M_i)=R/J^i, the diagonal Cartan entries are

    (1,4,7,10).                                               (5)

We first show that every sigma in Aut_E(A) fixing Z(A) pointwise is inner.
The restriction Z(A)->e_4 A e_4=R is an isomorphism. Thus sigma fixes the
regular-summand corner pointwise. On

    e_i A e_4=Hom_R(R,M_i)=M_i

it gives an invertible R-linear map g_i, with g_4=id_R. For
f in e_i A e_j and h in e_j A e_4, multiplicativity of sigma gives

    sigma(f) g_j(h) = g_i(fh).

Evaluating at 1 in R and allowing h(1) to range over M_j proves

    sigma(f)=g_i f g_j^(-1).                                  (6)

Thus sigma is conjugation by the block diagonal unit direct_sum g_i.
This also applies algebraically to an action of a group: the maps g_i
are the actual representations on the displayed blocks, so no
pointwise choice of conjugating unit is involved.

Now let a torus T act on A fixing E. Its induced action on the center R
is trivial by Section 3. The construction in (6) gives representations

    g_i:T->Aut_R(M_i)=(R/J^i)^*.

The unit group of R/J^i consists of scalar units times units of the form
1+n, with n nilpotent. On M_i such a unit has only one eigenvalue, its
scalar part. Every element in a torus representation is semisimple, so
g_i(t) must be scalar; equivalently the representation is one character
chi_i times the identity. Consequently (6) is just vertex-character
conjugation:

    t.f = chi_i(t) chi_j(t)^(-1) f
    for f in e_i A e_j.                                      (7)

In particular every normalized torus action on A is inner and is trivial
on each diagonal corner e_i A e_i. The assertion concerns Aut_E(A),
which is exactly the stabilizer relevant to the fixed-idempotent
radical-law variety. No claim about arbitrary choices of semisimple
subalgebra is needed.

## 5. A successful degeneration creates an outer grading torus

Apply the supplied heredity-chain construction (Claim 92) to this A.
It gives a finite positive radical filtration F such that

    B=gr_F A

is split quasi-hereditary and has the same Cartan matrix. This is a
good degeneration in the precise sense under investigation.

By (5), B has local corners of dimension greater than one. Its Euler
derivation is outer by Section 2, and its grading torus is not inner.
By Section 4, A has no such normalized torus. Therefore the grading
torus of a successful finite-global-dimension limit need not come from
a normalized outer torus of the original algebra. Its appearance is a
genuine change in the automorphism structure under degeneration.

This does not assert that dim HH^1 must increase: the argument detects
the type of torus action, not the total dimension of outer derivations.
It also does not assert that all filtered deformations of B are good.
It rules out the specific proposed necessity of a source outer Euler
derivation or a source outer torus with which to construct the grading.

## 6. What remains for the universal existence problem

The two conclusions remove two tempting shortcuts. Unrestricted affine
closed-orbit selection lands at a provably singular algebra in an actual
finite-global-dimension Cartan stratum. Conversely the absence of a
source outer torus does not obstruct a good positive degeneration, even
for a concrete finite-global-dimension source.

A geometric existence proof must control a positive-weight limit inside
the finite-global-dimension locus while allowing new outer torus actions
at the limit. Constructibility and the dimension-uniform resolution bound
from Claim 95 do not provide that point. No proof of nonemptiness for an
arbitrary finite-global-dimension algebra, and no algebra for which this
positive-filtration locus is proved empty, is obtained here.

## Inputs, exact provenance, and scope

- The Happel algebra and its all-field global-dimension-three witness are
  supplied in Section 6 of
  `threads/cartan-determinant-proof/notes/2026-10-24-053139-selective-rees-repair-and-necessary-terminal-torsion.md`.
  That note identifies the earlier canonical Happel record and preserves
  the root agent's explicit path-resolution argument.
- The local algebra R, its basis, the ADR construction, and its center
  are supplied in
  `threads/cartan-determinant-proof/notes/2026-10-24-033902-centers-obstruct-derived-positive-gradings.md`.
  Its exact source inputs are Zeng, Proposition 3.1, printed pp. 270--272,
  and Iyama, arXiv:math/0311281v1, Example 2.2.3(1), local TeX lines
  759--761, with quasi-heredity at lines 976--978. The new assertions
  here are the exclusion of every torus on R and the normalized-torus
  lifting argument for End_R(M).
- The good-filtration input is the constructing theorem of /root in
  `threads/cartan-determinant-proof/notes/2026-10-24-062655-heredity-chains-construct-positive-quasi-hereditary-degenerations.md`.
  It is used at its recorded proved/agent status, without a new audit.
- The algebraic-group arguments above are proved directly. No new
  literature theorem about orbit closures, rigidity, or semicontinuity
  is invoked. The local literature catalog was checked before considering
  additional geometric sources; no additional source was needed.

No computation or data output is used for these results.

## Canonical implications

Claim 76 now includes the distinction between source and degeneration
grading tori. The active grading route excludes ordinary affine closed-orbit
selection and the necessity of an outer torus on the source as universal
construction arguments. Neither obstruction refutes good-filtration
existence.
