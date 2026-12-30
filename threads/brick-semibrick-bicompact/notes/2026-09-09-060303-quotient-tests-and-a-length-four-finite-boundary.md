# Quotient tests and a length-four finite boundary

Date: 2026-09-09T06:03:03+09:00
Agent: codex
Status: proved/agent, using an identified literature finiteness criterion

## Results

The nilpotent-square and endomorphism-ring tests for a monic canonical
approximation apply to every uniserial quotient of its target. Those
quotients have the required universal property on targets of bounded
relative Loewy length, although they usually fail the full approximation
property.

Even these simultaneous tests do not imply a filtration-length bound of
three. Over every algebraically closed field there is a 19-dimensional
two-simple tau-tilting-finite algebra with a monic canonical approximation
U -> E such that

    length_Filt(D)(E)=4,          End(E)=k[epsilon]/(epsilon^2).

Every quotient of E of relative length at least two has the same
endomorphism ring. We give a family A_n containing this example, classify
its bricks through a one-arrow algebra, and prove

    A_n is tau-tilting finite  <=>  n<=3.

For n>=4 the family has an explicit infinite semibrick of dimension
vector (6,4). Thus its longer approximation targets do not supply
counterexamples to any of the four campaign conjectures.

## Universality of all short quotients

Use the setting of Claim 41: D and U[1] are two objects of a two-term
simple-minded collection, Hom_A(U,D)=k f with f monic, and

    g:U -> E

is the universal left approximation by C=Filt_A(D). Suppose E is
uniserial in C, of length a. This holds in the absence of an infinite
semibrick by Claim 42. The category C has a finite-dimensional local
algebra model Gamma. Write rad_C for its intrinsic module radical and put

    E_i=E/rad_C^i(E),       g_i=q_i g,       1<=i<=a.

If X in C has relative Loewy length at most i, every homomorphism E -> X
kills rad_C^i(E). Therefore factorization through q_i and universality of
g give bijections

    Hom_C(E_i,X) = Hom_C(E,X) = Hom_A(U,X).                 (1)

In particular (1) applies to every X of relative length at most i.
The composite of g_i with the simple top projection is f up to a nonzero
scalar, so g_i is monic. Every nonzero endomorphism h of E_i also has
h g_i monic: factor h through its image and use its simple top, exactly
as for E.

The ordinary-module pencil proof only uses (1) for X=E_i, the last
monicity assertion, and the fact that D,U[1] are heart simples.
Consequently a nilpotent r in End(E_i) whose square has nonzero nonsimple
relative image produces an infinite semibrick of dimension vector

    dimvec(E_i)-2 dimvec(U).

If no infinite semibrick exists, for every i the ring End(E_i) is
commutative and either has square-zero radical or is k[t]/(t^3).
Every nilpotent square has image zero or D. In the cubic case i=2m+1,
the kernel of a radical generator has length m, and its square has
image soc_C(E_i)=D. The image-compression proof, which only needs (1)
for targets of length at most i, also gives

    dim End(E_i) <= 2+floor(log_2 i).

This applies to nilpotent endomorphisms of E_i that do not lift to E.
It makes no assertion of full universality for i<a. Indeed the next
uniserial layer gives Ext^1_A(coker g_i,D) nonzero, as proved in
[the proper-quotient obstruction](2026-09-08-132910-proper-target-quotients-do-not-shorten-the-cover.md).
The pencil and compression arguments used here are in
[the arbitrary-rank proof](2026-09-09-050655-top-socle-pencils-in-arbitrary-rank.md)
and [the original compression proof](2026-09-08-131733-one-nilpotent-endomorphism-forces-a-semibrick.md).

## The algebra family and conventions

Let k be algebraically closed, with arbitrary characteristic, and n>=1.
We use representations of the quiver

    y:B -> B,       a:B -> U,       b:U -> B.

Products in the displayed relations mean composition of maps: ba means
first a, then b. Define A_n by

    y^2=0,          yb=0,          (ba)^n=0.                (2)

For traversal-order path multiplication the relations are instead
y*y, b*y, (a*b)^n. This convention change does not change the category
of representations being described.

Set c=ba. The nonzero path bases have respective cardinalities

    B -> B: 2n,      B -> U: 2n,
    U -> B: n,       U -> U: n+1.

For example the B -> B basis is c^j,c^j y for 0<=j<n;
the U -> U basis is the identity and a c^j b for 0<=j<n.
Thus A_n is finite-dimensional of dimension 6n+1.

We compare it with C_n, the algebra of the quiver

    K --q--> R,       t:R -> R,       t^n=0.

A C_n-module is a pair of vector spaces K,R, a linear map q:K -> R,
and a nilpotent operator t on R of index at most n.

## Brick classification

There is a bijection between the nonsimple C_n-bricks and all A_n-bricks
except the following four thin modules:

    S_B, S_U, D=(a=1,b=y=0), H=(b=1,a=y=0).

It preserves Hom spaces between the corresponding bricks. We prove this
directly; no transport of tau-finiteness by a derived equivalence is used.

First consider an A_n-brick M for which a is not surjective. If ker b is
nonzero, M has both a quotient and a submodule isomorphic to S_U. Their
composite is a nonzero noninvertible endomorphism unless M=S_U.
Consequently b is injective for every other such brick.

Its U-space is nonzero since a is not surjective. Identify that space
with L=im b in V=M_B. The
operators c=ba and y make V a module over the local algebra

    Gamma_n=k<c,y>/(c^n,yc,y^2).                           (3)

The nonzero subspace L is a Gamma_n-submodule: yL=0 and cL is contained
in L. A nonzero rank-one map

    top_Gamma(V) -> soc_Gamma(L)

gives a Gamma_n-endomorphism of V preserving L, hence an A_n-endomorphism
of M. If dim V>1 it is noninvertible, contradicting brickness. If
dim V=1, injectivity of b forces both spaces to be one-dimensional;
nilpotence gives c=y=0 and hence a=0. This is H.

It remains to consider a surjective. Identify M_U with V/K, where
V=M_B and K=ker a. Then c=ba and y make V a Gamma_n-module, with
K contained in ker c. Conversely such a pair (V,K) determines M, and

    End_A(M) = {h in End_Gamma(V) : h(K) is contained in K}. (4)

If dim V=1 we obtain S_B or D. Assume dim V>1. Let P be the image of K
in top_Gamma(V). If P is proper, a nonzero rank-one top-to-socle map
vanishing on P preserves K and contradicts (4). If K intersects
soc_Gamma(V) nontrivially, a rank-one top-to-that-intersection map gives
the same contradiction. Thus

    P=top_Gamma(V),       K intersect soc_Gamma(V)=0.

Nakayama's lemma gives V=Gamma_n K. Since cK=0 and the relations in (3)
hold, its radical is

    R=rad_Gamma(V)=span{c^j yK : 0<=j<n},       yR=0.

Every vector in K intersect R is killed by both c and y, so is in the
forbidden intersection with the socle. Therefore V=K direct-sum R.
The map q=y|_K is injective, and R=k[c]q(K). In this decomposition the
A_n-module has the form

    M_B=K direct-sum R,     M_U=R,
    a(k,r)=r,              b(r)=(0,t r),
    y(k,r)=(0,q k),        t=c|_R.                         (5)

An A_n-homomorphism between two such modules preserves both K=ker a
and R=rad_Gamma(V). Its two diagonal blocks are exactly a C_n-module
homomorphism. Conversely those blocks define an A_n-homomorphism by
(5). This proves the Hom assertion.

Finally, every nonsimple C_n-brick has q injective: a nonzero kernel
would give a top-to-socle endomorphism through the source simple.
It also satisfies R=k[t]q(K). Otherwise the target simple occurs both
as a quotient of R/k[t]q(K) and as a submodule of R, again producing
a nonzero noninvertible endomorphism. Thus (5) applies to every such
brick. The constructions are inverse up to isomorphism, proving the
classification.

## Exact finiteness threshold and an infinite semibrick

Wang proves that an algebra on the one-arrow, one-terminal-loop quiver
is tau-tilting finite precisely when it has no quotient

    Omega_1 = C_4.

In particular C_n is tau-tilting finite for n<=3. The exact source is
Qi Wang, *Tau-tilting finiteness of two-point algebras II*,
[arXiv:2206.00239v2](https://arxiv.org/abs/2206.00239v2),
`source/arxiv-source.tex`, lines 85–99 for the quiver and Omega_1,
1375–1436 for the finite quotient C_3, and 1438–1459 for the general
criterion. The field and right-module conventions are stated at line
131, with no characteristic restriction. The brick classification above and the
brick-finite/tau-tilting-finite equivalence therefore prove finiteness
of A_n for n<=3.

For completeness, infinitude for n>=4 follows from an explicit
semibrick, without using a general brick-infinitude conjecture.
Put R=k[t]/(t^4), and for lambda in k use the two-dimensional subspace

    K_lambda=span{1, t+lambda t^3} inside R

with q its inclusion. It is a C_n-module for every n>=4. A morphism
from the lambda member to the mu member acts on R by multiplication
by some r in R and must send K_lambda into K_mu. Write

    v_lambda=t+lambda t^3.

Since 1 lies in K_lambda, r=x+z v_mu for some x,z in k. The second
condition gives

    r v_lambda=x(t+lambda t^3)+z t^2 in span{1,t+mu t^3}.

Coefficient comparison yields z=0 and x(lambda-mu)=0. Hence each member
has endomorphism ring k, and Hom between distinct members is zero.
This calculation is valid in every characteristic. The Hom-preserving
construction (5) gives an infinite semibrick of A_n-modules of dimension
vector (dim K+dim R,dim R)=(6,4).

Combining both parts proves the claimed exact threshold n<=3.

## The canonical approximation

Let U=S_U and let D be the thin module with a=1 and b=y=0. The torsion
pair with torsion-free class add(U) has torsion class

    T={X : a_X is surjective}=Fac(P_B).

This class is functorially finite. The class T is maximal proper:
an object outside T has U as a quotient, and adding U to T generates
all modules by the torsion decomposition. Thus U is its upper cover
label.

The brick D is a lower cover label. Indeed D lies in alpha(T): for
any map Y -> D with Y in T, invertibility of a_D and surjectivity of
a_Y show that the kernel still has a surjective a-map. Its only
nonzero proper ordinary submodule is U, outside T; hence D is simple
in alpha(T). These are the standard alpha(T)/canonical-label
characterizations used in Claim 4. The corresponding two-term
simple-minded collection contains D and U[1]. Moreover Hom_A(U,D)=k,
and its nonzero map f is monic.

The homogeneous wide category Filt(D) is exactly the subcategory
where a is invertible. Identifying the two vertex spaces by a gives
the local algebra Gamma_n in (3). Conversely every Gamma_n-module
gives such an A_n-module by a=1, b=c. Its unique simple is D.

For X in this category, Hom_A(U,X) identifies with ker(c_X). It is
therefore represented by the left Gamma_n-module

    E_n=Gamma_n/Gamma_n c,

whose basis is 1,y,cy,...,c^(n-1)y. The universal map g:U -> E_n
sends the vector at the U-vertex to 1. In particular it is monic,
and its top composite is f. This is the universal left
Filt(D)-approximation, not merely a map into that category.

The relative radical of E_n is the c-uniserial chain generated by y;
every vector with nonzero 1-coordinate generates E_n. Thus E_n is
uniserial of relative length n+1. Its endomorphisms are determined by
the image of 1, which must lie in

    ker(c:E_n -> E_n)=span{1,c^(n-1)y}.

The second basis vector gives the top-to-socle endomorphism epsilon,
which kills the radical and has square zero. Consequently

    End_A(E_n)=k[epsilon]/(epsilon^2).

The quotient of E_n of length i>=2 has the same description with
basis 1,y,...,c^(i-2)y, and the same endomorphism ring. The length-one
quotient is D and has endomorphism ring k.

Taking n=3 gives the announced 19-dimensional tau-tilting-finite example
with approximation length four. In particular all the quotient tests
from the first part hold while the target has length greater than three.

## Canonical implications

Claim 41's tests strengthen to all relative quotients, with bounded
universality precisely as in (1). They do not produce new adjacent
canonical pairs from proper quotients.

The earlier bound of three in the cyclic uniserial case means that
End(E) is k[t]/(t^a), where a is the filtration length. A mere abstract
truncated-polynomial endomorphism ring does not identify its dimension
with that filtration length. The example distinguishes these statements
inside the tau-tilting-finite case itself.

This family supplies a checked local obstruction to a stronger length
bound; it gives no counterexample to the four conjectures. Whether much
longer targets with small endomorphism rings can occur along the
required infinite canonical chain remains unresolved.
