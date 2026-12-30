# Unbounded double centralizers over a fixed local algebra

Date: 2026-10-26T02:20:48+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The proposed estimate dim End_C(M)>=kappa_C (dim M)^2 for arbitrary
brick-finite C remains open in this investigation. One possible approach
would bound the double centralizer of M using the finite brick set or
the finite collection of wide subcategories of C. The following family
excludes such a uniform bound. It also excludes treating the natural map
to the double centralizer as a ring epimorphism without another hypothesis.
Neither assertion is a counterexample to the proposed endomorphism
estimate or to finite-size semibrick uniqueness.

## A fixed algebra and its modules

Let k be any field and put

    R=k[x,y]/(x,y)^2.

This split local algebra has dimension three and exactly one brick, its
simple module k. Indeed, a module of dimension greater than one has a
nonzero, noninvertible endomorphism obtained by composing an epimorphism
to k with a monomorphism from k.

For an integer m>=2, let J be one nilpotent Jordan block of size m. On
the column space M_m=k^m direct-sum k^m define a left R-action by

    X = [0  0],       Y = [0  0].
        [I  0]           [J  0]

All products among X and Y vanish. The identity, X and Y are linearly
independent, so M_m is faithful. Write

    E_m=End_R(M_m),       D_m=End_(E_m)(M_m),

where both endomorphism algebras act by their displayed operators on
M_m. The second expression is the double centralizer of the R-action.

## Both centralizers

Commuting a block matrix with X forces it to have the form

    [P  0].
    [T  P]

Commutation with Y then says PJ=JP, with no condition on T. The
centralizer of a single Jordan block is k[J]: an operator commuting with
J is determined by its value on a cyclic vector. Therefore

    E_m = { [P  0] : P in k[J], T in Mat_m(k) },
            [T  P]

    dim E_m=m^2+m.                                             (1)

The matrices with P=0 form a square-zero ideal, and the quotient is
k[J], a local algebra. Consequently E_m is local and M_m is
indecomposable.

An operator commuting with every matrix [0,0;T,0] must have the form

    [cI  0].
    [ W  cI]

To see this, write its four blocks as U,V,W,Z. Commutation gives V=0
and ZT=TU for every T. Taking T=I and then all matrix units shows
U=Z=cI. Commutation with the remaining elements of E_m says that W
commutes with every P in k[J], equivalently with J. Thus

    D_m = { [cI    0] : c in k, q(J) in k[J] },
            [q(J)  cI]

    dim D_m=m+1.                                               (2)

As an algebra D_m is k direct-sum V_m with V_m^2=0 and
dim V_m=m. Here the vector space V_m is identified with k[J]; its
square-zero multiplication is not the polynomial multiplication in
k[J]. The natural inclusion R->D_m sends x and y to the radical
vectors I and J respectively.

Equations (1)--(2) prove that double-centralizer dimensions are
unbounded even for faithful indecomposable modules over this one fixed
brick-finite algebra. In contrast,

    dim End_R(M_m)/(dim M_m)^2=(m^2+m)/(4m^2)>=1/4.              (3)

Thus the example is fully compatible with a quadratic lower bound.

## The natural inclusion is not a ring epimorphism

Assume m>=3. Choose a linear functional lambda:V_m->k which vanishes
on I and J and takes the value one on J^2. There are two distinct
unital k-algebra homomorphisms

    f,g:D_m -> k[epsilon]/(epsilon^2),
    f(c,v)=c,             g(c,v)=c+lambda(v) epsilon.

They agree on the image of R. Hence R->D_m is not an epimorphism in
the category of rings, despite inducing the same endomorphism algebra
on M_m. In fact End_(D_m)(M_m)=E_m: one inclusion follows from
R subset D_m, and the other from the definition of D_m.

The failure can also be measured directly. Put U=span_k{I,J} inside
V_m. In D_m tensor_R D_m the balancing relations identify the two
copies of U and annihilate U tensor V_m and V_m tensor U. As a vector
space the tensor product is consequently

    k direct-sum ((V_m direct-sum V_m)/{(u,-u):u in U})
      direct-sum ((V_m/U) tensor_k (V_m/U)).

It has dimension 1+(2m-2)+(m-2)^2=m^2-2m+3. Multiplication onto D_m
is surjective, and therefore

    dim ker(D_m tensor_R D_m -> D_m)=(m-1)(m-2).              (4)

The construction and these calculations hold over every field. They
are symbolic proofs; no finite computation or field sampling is used.

## Consequences for the proposed proof route

Finite brick sets do not bound double centralizers. Moreover, agreement
of endomorphism rings on a faithful module does not make restriction
fully faithful on the entire module category: the natural inclusion in
this family is not a ring epimorphism.

Counting wide subcategories does not repair this argument. A ring
epimorphism alone would not establish extension closure of its module
image. For example R->k is a ring epimorphism, but its semisimple
module image is not extension-closed in mod R, since R/(y) is a
nonsplit self-extension of k.

The general quadratic estimate of Claim 63 is still unproved beyond
its recorded classes. Independently, Claim 157 already gives quadratic
endomorphism growth for the canonical isotypic socle quotients in a
hypothetical minimal finite-size counterexample. A further lower bound
does not control the simultaneous growth of those quotients and their
extension defects. No upper bound, ordinary-rigidity theorem, competing
semibrick, or resolution of the target is obtained here.

## Canonical implications

Record this boundary beside the endomorphism and canonical-quotient
route in ACTIVE.md. The claim catalog and the conjecture's status are
unchanged.
