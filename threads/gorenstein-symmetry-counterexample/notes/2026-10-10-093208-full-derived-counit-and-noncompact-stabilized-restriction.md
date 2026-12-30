# The stabilized derived counit is invertible, but restriction is noncompact

Date: 2026-10-10T09:32:08+09:00
Agent: /root/abels_tor.
Status: proved/agent, not independently audited or owner-checked.
Continuation of [the finite relation stabilization](2026-10-10-092927-finite-relation-stabilization-clears-the-retained-tor-comparison.md).
The finite diagram construction and Abels source are inherited constructing
inputs; no independent audit of those proofs is performed here.

## 1. Setup and result

Write A for the stabilized finite semi-free derived presentation A' in the
companion note, R=H^0(A), and f:A->A for its actual dg lift of psi:R->R.
Let

    F=A_f tensor_A^L -,       G_f=Res_f,
    H=R_psi tensor_R -,       G=Res_psi,
    C=R tensor_A^L R.

Thus F is extension of scalars along f and G_f is its ACTUAL right adjoint
on unbounded derived module categories. The companion construction gives
an isomorphism of the ACTUAL comparison

    sigma:H C G -> C.

The conclusions are:

1. The actual counit F G_f->Id is invertible on D(A). Thus f is a
   homological epimorphism of dg algebras.
2. There is actual quotient compatibility qQ'=Fq for the finite encoder,
   with q:Perf(B')->Perf(A) its enhanced unit-arrow localization.
   The compact idempotent objects W_n=Aq_n satisfy F W_0=0 and
   F W_(n+1)=W_n. Balanced finite-host lifts therefore have terminal
   remainders in the TWO-DENOMINATOR category, not merely in the larger
   kernel of ordinary evaluation to R.
3. If at least one free relation sphere was added, the module G_f(A)
   is NOT compact. Consequently G_f does not restrict to Perf(A).
   The compact exact-adjunction interface is not achieved by this
   stabilized derived source.

We may always arrange a positive number N of spheres: after the comparison
construction, append one further free top sphere with identity comparison,
represented by one further closed relation generator. Conclusion3 is about
this positive-stabilization construction, not all conceivable dg lifts or
all possible presentations of R.

## 2. Base change of the actual counit

Let

    epsilon: A_f tensor_A^L {}_f A -> A

be the multiplication map defining the extension/restriction counit. Its
cone E is a module over A^e. Since A is concentrated in nonpositive degrees,
both its source and target are connective complexes; derived tensor of
connective modules over a connective dg algebra is connective. Thus E is
bounded above.

Extend on BOTH outer sides along A->R. Associativity gives

    R tensor_A^L (A_f tensor_A^L {}_f A) tensor_A^L R
      = R_f tensor_A^L {}_f R
      = R_psi tensor_R^L (R tensor_A^L R) tensor_R^L {}_psi R
      = H C G.

In the middle equality the two R-psi kernels retain their actual source and
target actions; the individual-side projectivity inherited from the Abels
source makes their derived tensors ordinary. The target base change is C.
The base-changed map is exactly sigma: on a bar resolution it applies f to
the middle variables and uses multiplication at the two endpoints. It is
not a separately selected isomorphism. Therefore

    R tensor_A^L E tensor_A^L R = 0.                    (1)

## 3. Bounded-above derived Nakayama

For a connective dg algebra D over a field and a bounded-above D-module M,
base change along D->H^0(D) detects zero objects. Indeed, if d is the highest
integer with H^d(M) nonzero, connectivity and the tensor t-structure give

    H^d(H^0(D) tensor_D^L M) = H^d(M).

One can prove this directly by replacing M by a semi-free resolution with
generators in degrees at most d, or by the connective tensor spectral
sequence. The identity H^0(D) tensor_(H^0(D)) H^d(M)=H^d(M) is its top edge.
A nonzero bounded-above M has such a highest integer d.

Apply this with D=A^e. Over Q, H^0(A^e)=R^e. The base change in(1) is precisely
R^e tensor_(A^e)^L E. Thus E=0, proving

    F G_f -> Id is invertible.                          (2)

This reasoning does not assume any compactness of G_f(A), any smoothness
of the ordinary R diagonal, or any splitting of C->R.

## 4. Enhanced finite-host compatibility and quotient mortality

The finite B'-diagram defining Q' was built from the specified dg map f
in the enhanced unit-arrow quotient, INCLUDING its chosen relation
homotopies. Finite rectification and denominator clearing represent this
same enhanced diagram in Perf(B'). Consequently they give

    qQ' = Fq,                                          (3)

not just its further evaluation along A->R. This is the stronger interface
which the stabilized construction retains.

An idempotent q_n of H^0(A)=R splits on the free A-module in Perf(A). Write
W_n=Aq_n for that perfect summand; no strict chain idempotent is required.
Extension of scalars sends this idempotent to psi(q_n), so the inherited
source formulas give

    F W_0=0,       F W_(n+1)=W_n.                       (4)

Each W_n is nonzero because H^0(W_n)=Rq_n is nonzero. Thus their finite
lifetimes in Perf(A) are exactly n+1.

The predecessor's balanced phantom construction gives finite-host lifts
whose enhanced quotient images are W_n tensor Pi. Applying(3) shows their
(n+1)st iterates map to zero in the enhanced quotient. Their terminal
remainders therefore belong to the thick subcategory generated by the
two unit-arrow cones, with the specified phantom coefficient. This does
not make those remainders zero or mortal in the finite host.

## 5. The first negative homology and the central cross corner

Let e=e_1 and q=q_0=1-e, the two central idempotents of R. Put

    T=H^-1(A).

The edge isomorphism in the companion note identifies this T with H^-2(C).
For positive stabilization,

    T = T_old direct_sum (R tensor_Q R)^N,       N>=1,   (5)

as R-bimodules. The old summand is the predecessor's retained Tor module.

Naturality of that edge isomorphism identifies H^-2(sigma) with the map
induced by H^-1(f). Since R_psi and {}_psi R select the e central factor,
invertibility of sigma says precisely that

    e T e -> T                                         (6)

is an isomorphism after transporting both outer actions by psi:eR->R.
This does not assert T itself vanishes or is perfect.

The actual adjunction unit at A is f:A->G_f(A). Restrict it to the derived
idempotent summand Ae. Denote the resulting map by

    u:Ae -> G_f(A).

It induces an isomorphism on H^0, since Re->Res_psi R is the inherited
central-factor isomorphism. In degree-minus-one it is

    T e -> Res_psi T.

The e part of this map is the isomorphism(6), and the q part maps to zero
because psi(q)=0. Hence it is surjective with kernel q T e.

Let D=Cone(u). The long exact sequence now gives

    H^i(D)=0 for i>-2.                                 (7)

On EVERY H^i(G_f(A)), the source central idempotent q acts by psi(q)=0.
Apply q to the long exact sequence at degree-minus-two. It gives

    q H^-2(D) = q T e.                                 (8)

These are equalities of ordinary left R-modules on cohomology. No assertion
that q is a central chain element of A is made or needed.

By(5), qTe contains the direct summand

    (qR tensor_Q Re)^N.                                (9)

The vector space Re is infinite-dimensional: it is isomorphic, through psi,
to the infinite-dimensional group algebra R. Choosing a Q-basis shows (9)
is an infinite direct sum of copies of the nonzero left qR-module qR.
It is not finitely generated as a left R-module. This elementary statement
does not use a noetherian hypothesis: finitely many elements of a direct
sum occupy only finitely many summands. Thus qTe is not finitely generated.

## 6. Compactness contradiction

Suppose G_f(A) were compact. Since Ae is compact, D would be compact too.
Base change along A->R takes compact A-modules to perfect R-complexes, so

    R tensor_A^L D

would be perfect over the ordinary ring R. Connectivity and(7) show that it
has no cohomology above degree-minus-two, and its top-edge cohomology is

    H^-2(R tensor_A^L D)=H^-2(D).                       (10)

The top nonzero cohomology of a perfect complex over ANY ordinary ring is
finitely generated. To check this without coherence assumptions, represent
it by a bounded complex of finite projectives. Exactness above the top
nonzero degree permits successive splitting and cancellation of the
surjective differentials onto the upper projective terms. The top
cohomology is then a cokernel of a map between finite projectives, hence
finitely generated.

Equations(7),(10) therefore make H^-2(D) finitely generated over R. Its
central direct summand qH^-2(D) would be finitely generated. Equation(8)
and the infinite direct summand(9) contradict this. We conclude

    G_f(A) is not compact.                             (11)

In particular the right adjoint in(2) is an unbounded-derived right adjoint,
not a compact-preserving adjoint on Perf(A). The free relation cells used
to solve the retained comparison create an explicit noncompact cross-corner
obstruction. This is a source-specific conclusion using the infinite Re
factor and the actual central self-quotient.

## 7. Remaining finite-host boundary

The full quotient counit and quotient mortality are proved. The actual
finite-host endokernel Q' is nevertheless perfect and has a compact right
adjoint on Perf(B');(11) concerns the induced restriction after the
nonadmissible quotient and does not contradict that fact.

Neither(2) nor(11) decides an eventual counit for Q' on the finite host.
The selected denominator remainders remain the next construction problem.
The [denominator-persistence lemma](2026-10-10-092927-finite-host-denominators-cannot-all-die.md) rules out
uniformly killing the entire two-cone denominator category; that input is
not re-audited or reproved here.

No computation or new data output was needed.

## Canonical implications

Claim77 now has a chosen finite semi-free presentation and actual endomorphism with invertible unbounded-derived counit. Positive relation-sphere stabilization makes its right adjoint noncompact. Claim76 retains actual enhanced quotient compatibility, placing the selected terminal remainders in the two-denominator category. Neither statement establishes the full finite-host counit or mortality.
