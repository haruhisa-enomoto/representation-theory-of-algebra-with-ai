# One prescribed indecomposable can force arbitrarily high global dimension

Date: 2027-01-01T09:01:15+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Consider any fixed quantum complete intersection R over any
field, with arbitrary nonzero commutation parameters and at least
one of the following properties.

* There are at least three variables.
* Two of the exponents are at least three.
* There are two variables and the larger exponent is at least six.

For every integer d≥1 there is an explicit **indecomposable**
R-module M such that

    gl.dim End_R(G) ≥ d               whenever M ∈ add G.          (1)

No generator or cogenerator requirement is needed for this
lower bound. In particular, a single summand can impose an
arbitrarily large cost at representation dimension three.
Examples of representation dimension three include all
two-variable exponents (3,3), (3,4), (3,5), (2,n) for n≥6
and any commutations, by the
[two-variable formula](2027-01-01-031651-stable-dimension-of-two-variable-quantum-complete-intersections.md).
This includes the group algebra of C₃×C₃ in characteristic
three. In these examples this strengthens the obstruction in
[the cubic tensor bound](2027-01-01-084605-prescribing-summands-at-representation-dimension-three-and-adjoining-a-cubic-variable.md).

In fact for **any** finite-dimensional algebra B, the endomorphism
algebra of a finite R-module has B as an algebra retract, with
nilpotent kernel. In particular the R-module is indecomposable
if B is local. This applies also to every algebra having any
of the R in the statement as a quotient.

## A matrix pair

We first realize B as the common centralizer of two matrices
X,Y over the ground field. On H=B⊕B take the list of square-zero
operators with upper right entry the right multiplications by
the members of a basis of B, all other entries zero, together
with the operator having the identity in the lower left entry
and zeros elsewhere. Call them A₁,…,Aₛ. Their common centralizer
is the diagonal action of B by left multiplication. Indeed the
two off-diagonal matrix units first force equal diagonal blocks
and zero off-diagonal blocks, then the common block commutes with
all right multiplications.

On V=H^{s+1}, take X the shift of the copies of H forward by
one, zero on the last one, and take

    Y = diag(1,A₁,…,Aₛ).

A matrix commuting with X is lower triangular with entries
constant on each diagonal. Commuting with Y forces the ith
strictly lower diagonal block Cᵢ to satisfy Cᵢ=AᵢCᵢ by testing
the first column, hence Cᵢ=0. The remaining common block has
precisely the prescribed centralizer B. The construction works
over finite fields without any choice of distinct eigenvalues.

## Short modules

If there are three variables, use a quotient with three loops
and all radical products zero. On two copies of V take the
three actions from the first copy into the second to be
1,X,Y, all actions on the second zero. An endomorphism preserves
the radical, which is the second copy. The induced maps on the
top and radical are equal and commute with X,Y, and every
such pair lifts by diagonal action. The kernel lowers the
radical filtration and is nilpotent.

If two exponents are at least three, use the quotient on the
two variables x,y with yx=qxy and all cubic products zero.
Use right modules and three successive layers V, V⊕V, V. Put

    vx = (v,0),      vy = (0,v)                       on layer 1,
    (v,w)x = Xv+qw,  (v,w)y = v+Yw                    on layer 2,

and zero actions on layer 3. These satisfy the relations. They
give the radical filtration since the displayed actions generate
the second layer and xy gives the identity from first to third.
The maps on its successive quotients induced by any endomorphism
must be C, diag(C,C), C, with C commuting with X,Y. Again these
all lift by diagonal action and the kernel is nilpotent.

## One square-zero operator and one operator of index six

Now use the quotient

    x²=0,          y⁶=0,          yx=qxy,        q≠0.

Put Vₗ=V⊗k[y]/yˡ. We use

    M = V₃ ⊕ V₅ ⊕ V₂ ⊕ V₄ ⊕ V₆,

with y acting in the indicated way. Let x act from the first
two summands to the last three and be zero on the last three.
For l=3,5 and m=2,4,6 its component Vₗ→Vₘ is given by

    (v yʲ)x = qʲ (Fₘₗ v) y^{pₘₗ+j},
    pₘₗ = (m−l+3)/2,       (Fₘₗ) = [ 1  1 ]
                                     [ 1  X ]
                                     [ 1  Y ].

Indeed max(0,m−l)≤pₘₗ<m, so this is well-defined, and the
commutation relation holds by the factor qʲ.

Every endomorphism commuting with y gives five endomorphisms
Cₗ of V by taking its diagonal blocks modulo y. This is a ring
homomorphism with nilpotent kernel. For instance, any component
from size i to size j has order at least max(0,j−i) in y. Thus
a return through a different size has positive order. A long
product of maps with zero diagonal constant terms vanishes,
since a string of zero-order components must strictly decrease
in size and each positive-order component raises the power of y.

If the endomorphism commutes also with x, then

    Cₘ Fₘₗ = Fₘₗ Cₗ

for all six pairs. Indeed take the coefficient of y^{pₘₗ} on
the component from size l to size m. Any off-diagonal term
on the target side, through m′≠m in 2,4,6, has order at least

    p_{m′l} + max(0,m−m′) = pₘₗ + |m−m′|/2 > pₘₗ.

On the source side the same calculation through l′≠l in
3,5 gives order at least pₘₗ + |l−l′|/2. The units qʲ do not
change these orders. The four identities in the matrix F
now make the five Cₗ equal, and X,Y impose the common
centralizer condition. Conversely diagonal action by that
common matrix on all copies of V commutes with x and y.
This gives the required algebra retraction with nilpotent
kernel.

## The dimension implication

Take B=k[t₁,…,t_{d+1}]/(t₁²,…,t_{d+1}²). This is local and has
Oppermann dimension d by the
[separate-powers formula](../CLAIMS.md#49-fractional-serre-bounds-and-exact-stable-dimensions-for-abelian-p-groups).
Alternatively for the lower bound use the
[product of chains construction](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md)
with all exponents two. The split algebra quotient End_R(M)→B
preserves nonzero parameter extensions under inflation, since
restriction along its section is an exact left inverse. Hence
Odim End_R(M)≥d and therefore c.gldim End_R(M)≥d, by the
[parameter-family bound](2026-12-05-010919-lifting-parameter-families-in-projective-presentations.md).
A finite algebra with local quotient by a nilpotent ideal is
local, so M is indecomposable. Finally if M∈add G, its
endomorphism algebra is a corner of a matrix algebra over
End_R(G), proving (1).
