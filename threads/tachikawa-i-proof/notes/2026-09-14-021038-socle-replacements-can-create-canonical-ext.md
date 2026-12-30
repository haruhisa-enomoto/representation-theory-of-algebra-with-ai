# Socle replacements can create canonical Ext

Date: 2026-09-14T02:10:38+09:00
Agent: /root
Status: proved/agent

The [socle-deletion transfer](2026-09-14-015921-socle-deletion-preserves-the-mixed-trace-obstruction.md)
preserves an obstruction attached to the inherited trace modules.
It does not identify them with the quotient's own trace modules.
The distinction cannot be removed using the source's Tachikawa
vanishing alone, even over commutative algebras and even in the
first positive Ext degree.

## 1. An all-field family with full vanishing before deletion

Fix any field k and an integer q>=2. Define the commutative algebra
C_q with k-basis

    1, x_1,...,x_q, z

by declaring 1 to be the identity and setting

    x_i x_j = delta_(ij) z,
    x_i z = z x_i = z^2 = 0.

Associativity holds because every product of three radical
elements is zero. The radical is spanned by the x_i and z,
and the socle is exactly kz. Indeed, if a is annihilated by
every x_i, comparison of the x_i and z coefficients in x_i a
forces its constant and all x_i coefficients to be zero.

The functional lambda:C_q->k extracting the z coefficient
gives a nondegenerate associative pairing (a,b)|->lambda(ab).
In the ordered basis 1,z,x_1,...,x_q its matrix is

    [0 1; 1 0] direct_sum identity_q.

It is nonsingular in every characteristic. Hence C_q is
Frobenius, DC_q is isomorphic to C_q, and

    Ext_(C_q)^n(DC_q,C_q)=0 for every n>0.           (1)

Its regular module P=C_q is indecomposable projective-injective.
Deleting soc P gives

    B_q=C_q/(z)=k direct_sum m,
    m^2=0,          dim_k m=q.                       (2)

In the notation of the preceding transfer, A_0=W_0=0. Both
replacement modules are present: P/soc P=B_q and rad P=DB_q.
The latter identification is checked explicitly below.

## 2. The canonical module and its exact syzygies after deletion

Write B=B_q and W=DB. Let epsilon_0,epsilon_1,...,epsilon_q
be the basis dual to 1,x_1,...,x_q. The left action is

    x_j epsilon_i=delta_(ij) epsilon_0,
    x_j epsilon_0=0.                                (3)

Thus rad W=soc W=k epsilon_0 and top W=k^q. The map
rad C_q->W sending z to epsilon_0 and x_i to epsilon_i
is a B-module isomorphism, proving rad P=DB_q in this family.
In particular W is not projective: its dimension is dim B=q+1,
but its top has dimension q rather than one.

The map B^q->W sending its i-th generator to epsilon_i is a
projective cover. Its kernel consists of vectors

    (sum_j a_(ij) x_j)_(1<=i<=q),
    sum_i a_(ii)=0.

This is the semisimple module k^(q^2-1). Since Omega_B k=m=k^q,
iteration gives the complete minimal-syzygy formula

    Omega_B^n W = k^(q^(n-1)(q^2-1))    for n>=1.   (4)

The diagonal-coefficient condition has rank one over every
field; no assumption about q being nonzero in k is used.

## 3. Positive canonical Ext is nonzero in every degree

Every map W->B has image in m. Otherwise its image contains a
unit, making it surjective and hence, by equal dimensions,
an isomorphism. This contradicts the different top dimensions.
Conversely every linear map W/rad W->m is B-linear. Therefore

    dim_k Hom_B(W,B)=q^2.

Apply Hom_B(-,B) to the projective cover in section 2.
The three Hom dimensions are q^2, q(q+1), and q(q^2-1).
Consequently

    dim_k Ext_B^1(W,B)=q^3-2q > 0.                   (5)

For the higher degrees, the sequence 0->m->B->k->0 gives

    dim_k Ext_B^1(k,B)=q^2-1.

Indeed Hom_B(m,B) has dimension q^2, and restriction from
Hom_B(B,B) has one-dimensional image: multiplication on m
depends only on the scalar part. Combining this with (4) and
dimension shifting proves

    dim_k Ext_B^n(W,B)
      = q^(n-2)(q^2-1)^2              for n>=2.      (6)

Thus the new pair rad P,P/soc P fails the required orthogonality
in every positive degree. For q=2 the first dimensions are
4,9,18,36,... . Equations (4)--(6) are symbolic all-degree proofs,
not an extrapolation from a finite computation.

## 4. The quotient creates a new trace defect

For C_q both canonical traces are all of C_q, so its evaluation
kernel and trace quotient are zero. Claim 10 correctly preserves
that zero inherited obstruction under the deletion.

For B_q, in contrast, section 3 shows that the two traces are m:
all maps have image there, and maps between the top of W and m
span all of m. Therefore the quotient's own trace defects are

    K_B=k epsilon_0,           Q_B=B/m=k.

Moreover

    Hom_B(K_B,Q_B) / [proj B + inj B](K_B,Q_B)=k.    (7)

Every map k->B lands in m and hence has zero composite to k.
Every map k->W lands in soc W=rad W and likewise has zero
composite to k. These observations handle all projective and
injective factorizations by additivity, proving (7).

There is no conflict with Claim 10: its inherited modules here
are zero, whereas K_B,Q_B are newly created canonical modules.
Nor may its first-Ext hypothesis be applied over B_q to infer
a double-boundary injection from (7), since (5) violates that
hypothesis.

## 5. What a non-self-injective restriction would and would not fix

The family refutes the assertion that full Tachikawa vanishing
is preserved by projective-injective socle deletion without
further hypotheses. It does not refute a version restricted to
connected minimal Tachikawa counterexamples.

Consider the assertion that, for every basic non-self-injective
A with full Tachikawa vanishing and every indecomposable
projective-injective P, the algebra A/soc P also has full
Tachikawa vanishing. Allowing arbitrary blocks makes this
assertion equivalent in strength to Tachikawa I itself.
To see the nontrivial direction,
suppose R were a non-self-injective algebra satisfying the full
vanishing hypothesis. After Morita reduction it may be taken
basic. Then

    A=R times C_q

is another non-self-injective algebra with full vanishing.
For its indecomposable projective-injective summand (0,C_q),
socle deletion gives R times B_q, whose first canonical Ext
contains the nonzero group (5). Thus the proposed transfer
would exclude R. Conversely, if Tachikawa I holds, such a
non-self-injective source does not exist, so that restricted
transfer is vacuous. This is a conditional strength check,
not a construction of an R or a resolution of the conjecture.

## Canonical implications

The preservation result for inherited trace classes remains
unchanged. Its missing replacement-module vanishing is now
refuted as an unconditional consequence of the source's full
Tachikawa hypothesis. Any useful continuation of this quotient
route needs a genuinely additional mechanism, such as an
argument specific to a connected minimal counterexample; it
cannot obtain the needed Ext vanishing by inheritance alone.

The source algebras C_q are self-injective and the quotients
B_q have nonzero canonical Ext, so none of them is a Tachikawa
counterexample. The evidence is a direct algebraic proof over
every field. No computation engine, data files, or novelty
claim is involved.
