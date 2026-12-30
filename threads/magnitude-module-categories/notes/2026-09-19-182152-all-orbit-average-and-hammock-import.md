# Two further simplifications of the magnitude proof

Date: 2026-09-19T18:21:52+09:00
Agent: Codex (GPT-6)

The first result is proved/agent and awaits independent audit. The second
is an exact literature substitution, with the application checked here.
Neither has been integrated into the live manuscript. Both concern the
existing conjecture proof, not the separate theory-development questions.

## 1. Average all object orbits at once

The current proof averages deletion of one primitive fibre, compares the
standard form with its primitive quotient, and then inducts on rank. For the
main theorem alone, one can instead average deletion of all objects at once.
This retains the existing universal cover and local deletion theorem, but
removes the quotient covering and the general rank induction. Equality follows
directly from positivity of the average.

Here is the precise finite identity. Let a group G act freely on sets M and O,
with finitely many orbits on both. For each Y in M let K_Y be a finite subset
of O and let f_Y(S), S subset O, depend only on S intersect K_Y. Assume

    K_(gY)=gK_Y,      f_(gY)(gS)=f_Y(S).

Choose representatives R for M/G and x_1,...,x_n for O/G. Define

    W_i = {Y : x_i belongs to K_Y},
    Omega_i = (union_(Y in W_i) K_Y) minus {x_i},
    ell_i = |Omega_i|,
    D_i(S) = sum_(Y in W_i) (f_Y(S)-f_Y(S union {x_i})).

Each W_i is finite: for a fixed representative Y, translates gY belonging
to W_i correspond to elements g^(-1)x_i of the finite set K_Y; freeness on
O makes each such g unique. Hence Omega_i is finite as well. Then

    sum_(Y in R) (f_Y(empty)-f_Y(O))
      = sum_(i=1)^n sum_(S subset Omega_i)
           |S|! (ell_i-|S|)! / (ell_i+1)! * D_i(S).        (1.1)

For each i, its weights are positive and sum to one. In particular the empty
set has weight 1/(ell_i+1). If W_i is empty, its summand is simply zero.

Proof. For each Y choose a uniform random ordering of K_Y. Let d(Y,y) be
the expected change in f_Y when y is adjoined after its predecessors in
that order. Telescoping gives

    f_Y(empty)-f_Y(O) = sum_(y in K_Y) d(Y,y).

Equivariance identifies d(Y,gx_i) with d(g^(-1)Y,x_i). The pairs
(Y,y), Y in R and y in K_Y, therefore correspond bijectively to the disjoint
union of the W_i. Both freeness assumptions are used: the object orbit fixes
g uniquely, and the module orbit fixes its representative and translate.
Thus the left side of (1.1) is sum_i sum_(Z in W_i) d(Z,x_i).

For fixed i choose a uniform order on Omega_i union {x_i}. Its restriction
to each K_Z is uniform. A prescribed predecessor set S for x_i occurs in
|S|!(ell_i-|S|)! of the (ell_i+1)! orders. Summing the changes over W_i and
taking expectations gives (1.1).

Apply this to the directed cover C of the standard form B. Take M=ind C,
O=ob C, and use the manuscript's local density rho_S(Y), extended by zero
on removed modules. Set

    K_Y = union_(Z with Hom_C(Z,Y) nonzero) supp Z.

Local representation finiteness makes K_Y finite; the existing incoming-Hom
locality lemma gives its dependence property. The action on indecomposable
classes is free as already proved in the manuscript, and there are finitely
many object and module orbits. One has W_i=W_(x_i) and

    D_i(S)=Delta_(x_i)(C/[S]).

All modules vanish when all objects are deleted, so f_Y(O)=0. The original
covering correspondence identifies sum_(Y in R) rho_empty(Y) with sigma(B).
Consequently

    sigma(A)=sigma(B)
      = sum_i sum_(S subset Omega_i) w_i(S) Delta_(x_i)(C/[S]) >= 0. (1.2)

The only positivity input is directed local deletion on finite support
quotients. No primitive quotient of B and no covering of such a quotient is
used. If sigma(A)=0, every term of (1.2) is zero, including each
Delta_(x_i)(C). The local equality conclusion makes every indecomposable
thin at each representative x_i, and equivariance makes it thin at all
objects. The manuscript's remaining biserial descent and two-sided AR
transfer apply unchanged.

This is the smaller global refactor if the existing covering framework is
retained. It is a direct extension of the finite-order identity in the
September 10 proof, not a claim that the averaging mechanism is new.

## 2. The existing hammock theorem can replace the intrinsic construction

Ringel--Vossieck, [*Hammocks*](https://doi.org/10.1112/plms/s3-54.2.216),
Proc. London Math. Soc. (3) 54 (1987), 216--246, proves exactly the structural
facts used for the intrinsic term.
This is a possible reduction in manuscript length by delegation to literature;
it is not a new elementary proof of those facts.

Let A be directed, e primitive, E its simple, and

    D=(mod A)/[mod(A/AeA)],       d_X=[X:E].

Keep the manuscript's elementary quotient/evaluation facts and ambient
composition-additivity calculation. They give a finite acyclic translation
quiver H=Gamma_D, a unique source P=P(E), positive integer values d_X,
and

    d_X - sum_(Y -> X) d_Y + d_(tau X) = [X=P],
    d_X - sum_(X -> Y) d_Y + d_(tau^- X) = [X=I(E)],

with missing translates assigned zero. Also d_P=1, since A is directed.
These verify precisely the definition of a finite left hammock on printed
p. 217 of Ringel--Vossieck: the right recurrence determines its positive
hammock function, and the left equality gives the required inequality at
injective vertices. This check precedes, and does not assume, the unit
boundary conclusion.

The following statements are explicit in that source:

- Section 1, Corollaries 2 and 3, pp. 218--219: the hammock function equals
  one on all projective and injective vertices.
- Section 1, Theorem 2 and Corollary 4, pp. 219--220: H is the AR quiver
  of representations by subspaces of a finite representation-finite poset T,
  with |T|=p-1, where p counts the projective vertices of H. The hammock
  function corresponds to the total-space dimension.
- Section 8, p. 237: the source-to-sink path length L is well-defined,
  L>=|T|, and equality is equivalent to every hammock value being one.

The boundary conclusion immediately gives the manuscript's zero-end
estimate: if one end of an ambient almost split sequence vanishes at e and
the other survives, that survivor is a projective or injective vertex of H,
so its value at e is one. Thus the later Ext compensation proof still has
exactly the input it needs.

To recover the intrinsic estimate, retain only the elementary slice count.
Let v_j count vertices at grade j, a_j arrows from grade j to j+1, and
p_j,i_j projective and injective vertices at grade j. Every vertex lies
on a path from source to sink. The common source-to-sink length therefore
defines a grade, arrows raise it by one, and translation lowers it by two.
Every projective except the source has one incoming arrow, since its value
and its predecessor sum are one. The dual statement holds at injectives.
Translation gives

    v_(j+1)-p_(j+1)=v_(j-1)-i_(j-1),
    a_j-p_(j+1)=a_(j-1)-i_(j-1).

It follows that v_j+v_(j+1)-a_j is constant, equal to one at the source.
Since v_0=v_L=1, summing yields

    a(H)=2|H_0|-L-2,
    epsilon(D)=2|H_0|-a(H)-p-1=L-(p-1)=L-|T| >= 0.

If epsilon(D)=0, the source's equality criterion gives d_X=1 everywhere.
For L=0 the single-vertex case has epsilon=0 directly.

Thus the numerical proof can replace the abstract Iyama realization,
faithful-quotient reconstruction, Schur-image boundary argument, concrete
incidence realization, mesh-presentation proof, purity proof, and the
three-line/two-filtration equality argument by the stated hammock theorem
and this slice recurrence. The ordinary Ext proof and the crossing count
are retained.

If the manuscript also retains the displayed categorical equivalence
D ~= T-Sp as a highlighted structural statement, the same source's Section
10 theorem on printed p. 243 supplies it directly: its category
Hom(P(E),A-mod) is the image category of the faithful evaluation functor.
The elementary kernel calculation identifies this with D: a map has zero
e-component exactly when it factors through X/XAeA, an A/AeA-module.
Opposition adjusts the source's left-module convention, including its poset
order convention, to the manuscript's right-module convention.

Source verification used the preserved original
`[local literature archive: r/ringel-vossieck/hammocks.pdf]`
and its existing derivative `references/derived/text/ringel-vossieck-hammocks.txt`.
The relevant formulas and hypotheses on printed pp. 217--220 and 237 were
checked against rendered source pages. The Section 10 identification, also
visually checked, is at derivative lines 1360--1379 and printed p. 243.
Rendered pages 3--5, 22 and
28 are in `references/derived/pages/magnitude-hammock-length/`; page 2 was
already available under `references/derived/pages/ringel-vossieck-hammocks/`.

The manuscript currently chooses to develop this structure through Iyama
and elementary arguments. Whether to replace it by the classical hammock
package is a choice about which mathematics the paper explains. The new
finite graded global proof does not require this substitution and works
with the entire current directed proof unchanged.

## Canonical implications

Equation (1.2) provides another complete global assembly of Claim 21, with
no change of evidence status. Section 2 identifies a verified literature
compression for the intrinsic directed argument. These are alternatives to
consider during proof simplification, not new theory directions or manuscript
edits. The separate Serre-localization questions are not pursued here.
