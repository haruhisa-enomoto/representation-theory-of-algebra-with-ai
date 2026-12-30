# ARC for conductor orders in finite free complete-intersection covers

Date: 2026-10-28 02:59:53 JST
Agent: /root
Status: proved/agent, using the recorded normal-ring and regular-quotient results.
Not independently audited or owner-checked. Novelty is unassessed.

## 1. Statement and scope

Let S be commutative Noetherian local with normal completion, and
let I be a nonempty regular-sequence ideal in its maximal ideal.
Suppose

    C=S[U_1,...,U_e]/(f_1,...,f_e)

is finite free over S of rank N>=2, where the f_i form a regular
sequence in the polynomial ring. Then the local ring

    R=S+IC inside C

satisfies ARC for every finite module. No grading, characteristic,
dimension or Cohen--Macaulay assumption is imposed on S.

Alternatively, S may be excellent normal local and I may be any
nonzero proper ideal generated locally by a regular sequence at
every prime in Ass_S(S/I). The same conclusion holds.

The covering algebra is required to have the displayed polynomial
complete-intersection presentation. No assertion about arbitrary
finite flat algebras, or about global presentations for all locally
complete-intersection algebras, is being made.

This includes tensor products of monogenic covers and successive
monic extensions: at step i a monic polynomial in U_i may have
arbitrary coefficients in the earlier algebra. Lift those
coefficients to polynomials in U_1,...,U_(i-1). The resulting
relations are a regular sequence, by successive monicity, and the
algebra is free of rank the product of their degrees. Thus this
theorem strictly enlarges the construction scope of the
[monogenic theorem](2026-10-28-025300-monogenic-conductor-orders-over-normal-bases.md).

The proof uses the depth-one detection lemma and normal-branch
gluing theorem from
[the gluing note](2026-10-28-025136-normal-branch-gluings-and-depth-one-detection.md).
Its exact literature locators apply here as well.

## 2. A finite free deformation with normal covering algebra

First assume S is complete normal. Introduce independent parameters
A_i and B_ij for 1<=i,j<=e, and write y for their whole list. Set

    P_0=S[y]_(m_S,y),       P=S[[y]],
    F_i=f_i(U)+A_i+sum_j B_ij U_j,
    C_0=P_0[U_1,...,U_e]/(F_1,...,F_e).

Let C' be the (m_S,y)-adic completion of C_0. We claim that
C' is a finite free P-algebra of rank N, is normal, and has
C'/yC'=C.

Before localizing, eliminating A_1,...,A_e identifies the displayed
quotient with S[U_1,...,U_e,B_ij]. This is a normal excellent
domain. Hence C_0 is normal excellent. Its closed fiber over P_0
is C/m_S C, a finite-dimensional k-algebra. Consequently only
finitely many maximal ideals contain (m_S,y)C_0, and its completion
is the product of the completions of the corresponding local
rings. Those local rings are excellent normal, so their
completions are normal. This proves normality of C'.

The same finite closed fiber implies that C' is finite over P.
Explicitly, lift a k-basis of that fiber to C_0. Repeatedly express
remainders in (m_S,y)^d using these lifts. Completeness produces
coefficients in P and shows that the lifts span C' over P. This
is the complete form of Nakayama's argument.

The list consisting first of all B_ij and then all A_i is regular
on C_0 at each of these maximal ideals. Under the eliminated
presentation it becomes first the polynomial variables B_ij and
then the regular sequence -f_i in S[U]. All the elements lie in
the local maximal ideal, so this regular sequence can be permuted
there. Flat completion proves that y is regular on C'. Reduction
modulo y gives the m_S-adic completion of C, which is C itself.

Choose an S-basis of C and lift it to C'. Nakayama gives a
surjection P^N -> C'. The Koszul complex of y and its regularity
on C' show that Tor_1^P(C',P/(y))=0. If K is the kernel of the
surjection, reduction modulo y gives K/yK=0, since the lifted
basis is a basis of C. Nakayama gives K=0. Thus C' is P-free
of rank N, as claimed. We may and do choose its basis to start
with 1: the element 1 is nonzero modulo the maximal ideal in
the finite free algebra C, so it is a primitive basis vector.

## 3. The ramification determinant is regular modulo the conductor

In C_0 consider

    D=det( partial f_i/partial U_j + B_ij ).

After eliminating the A variables and reducing modulo I, this
is a polynomial over (S/I)[U] in the B variables. Its highest
total B-degree part is det(B). An order refining that degree,
and putting the diagonal variables first, gives a leading
monomial product_i B_ii with coefficient 1. Thus D is a
nonzerodivisor in that polynomial ring, even if S/I has zero
divisors. Localization and flat completion show that D is a
nonzerodivisor on C'/IC'.

Let Delta in P be the determinant of multiplication by D on
the finite free P-module C'. It is a nonzerodivisor on P/IP.
For completeness, if an injective endomorphism T of a finite
free module over a Noetherian ring B had zero-divisor determinant,
choose p in Ass B containing det T. In B_p take a nonzero
element z annihilated by pB_p. The singular matrix over k(p)
has a nonzero kernel vector. Lift it to B_p and multiply by z;
this gives a nonzero vector in ker T, a contradiction. Apply
this to multiplication by D on C'/IC', which is free over P/IP.

When Delta is inverted, D becomes a unit in C': its
multiplication matrix is invertible. The P-algebra C' is generated
by the images of the U_i. Indeed, one may choose its basis above
among monomials in U: such monomials span the finite closed fiber,
and Nakayama supplies a P-basis. The relations F_i then imply
that the module of P-differentials vanishes when D is inverted,
by the invertible Jacobian matrix. Since C' is finite free over
P, it is finite etale over P wherever Delta is inverted.

The independent linear parameters are essential to this argument
in positive characteristic: the original derivatives can all
vanish, but the coefficient of product_i B_ii is still 1.

## 4. The conductor order before specialization satisfies ARC

Put R'=P+IC'. With the basis beginning in 1,

    R'=P directsum (IP)^(N-1)

as a P-module. It is a complete local P-algebra: it is finite,
and its residue algebra has the extra summand square zero,
since I^2 is contained in m_P I. The ideal J=IC' is an ideal
of both R' and C', and R'/J=P/IP.

Outside V(J), the local rings of R' agree with those of the
normal algebra C', so they satisfy ARC. A prime q of R'
containing J corresponds to a prime p of P containing I.
There is just one prime over p, again because the extra
summand of R'/pR' is square zero. We have

    0 -> R'_q -> C' tensor_P P_p
      -> (P_p/IP_p)^(N-1) -> 0.                 (1)

If Delta belongs to p, Section 3 gives depth(P_p/IP_p)>=1.
The regular-sequence ideal I has length r>=1, so the middle
term of (1), being P_p-free, has depth depth(P_p/IP_p)+r.
The depth lemma gives depth R'_q>=2. The comparison uses the
common radical of pR'_q and the maximal ideal of R'_q.

If Delta does not belong to p, the finite etale cover admits
a faithfully flat local essentially etale splitting algebra V
over P_p. This V is excellent normal, and

    R'_q tensor_(P_p) V
      = V+IV^N
      = V x_(V/IV) ... x_(V/IV) V.              (2)

The normal-branch gluing theorem applies to (2). ARC descends
along this faithfully flat local extension: Ext for finite
modules commutes with the flat base change, and freeness
descends. This proves ARC for R'_q.

Every localization of R' of depth at most one has therefore
been covered. The depth-one detection lemma proves ARC for R'.

## 5. Regular specialization and the associated-prime version

The parameters y are regular on P and on IP=I[[y]], and hence
on R'=P directsum (IP)^(N-1). Their quotient is exactly
S+IC, including its multiplication. Since R' is complete local,
the regular-element ARC theorem, applied successively, proves
ARC for R. For a base S whose completion is normal, complete
the finite free presentation, apply this proof, and descend
freeness faithfully flatly.

For the associated-prime version, take S excellent normal and
I as in Section 1. Every localization of C satisfies ARC:
it is a regular-sequence quotient of a localization of the
normal excellent polynomial ring S[U]. Complete that local
ring, apply normal-ring ARC and the regular-element theorem,
then descend. Outside J=IC this handles the local rings of R.

At J, a prime q corresponds to p containing I and we have

    0 -> R_q -> C tensor_S S_p
      -> (S_p/I S_p)^(N-1) -> 0.                (3)

If p belongs to Ass_S(S/I), the regular-sequence case already proved applies
over S_p. Otherwise depth(S_p/I S_p)>=1, and ht p>=2: in
height one, the nonzero proper ideal I would give an Artinian
quotient and make p associated. Normality yields depth S_p>=2.
The middle term of (3) is S_p-free, so depth R_q>=2. The
depth-one detection lemma finishes the proof.

## Canonical implications

The normal-base conductor exclusion survives tensor products of
monogenic covers and arbitrary successive monic extensions, as
well as the more general displayed finite free complete-intersection
presentation. These operations cannot reopen the tested Segre
conductors for a different module. A further construction must
leave at least one of the stated hypotheses. The proof does not
settle ARC for arbitrary finite covers or arbitrary local rings.
