# Detecting syzygy-finiteness in the underlying k-linear singularity category

Date: 2027-01-01T04:27:03+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

Let k be any field. Write C_A for finite right modules over
a finite-dimensional k-algebra A modulo projectives, Ω for
syzygy, T_A for their ordinary singularity category and
q_A:C_A→T_A for the canonical functor. Say A is syzygy-finite
if for some b≥0 all Ω^b M belong to add G for one fixed finite
module G. One can use stable summands here and add A at the end.

## 1. An intrinsic criterion

**Theorem.** A is syzygy-finite if and only if the following
condition holds on the **underlying k-linear category** T=T_A.

For every object Z and finite list f₁,…,f_m of endomorphisms
of Z there are

* a retraction Z → P → Z, with maps i,p and pi=1,
* a finite-dimensional unital k-algebra Λ acting on P,

such that i f_j p all come from Λ and

    Hom_T(W,P) is flat as a left Λ-module for every W∈T.                (1)

The action is a unital k-algebra map Λ→End_T(P), and the
left action on Hom is by postcomposition. One may require
the algebra map to be injective. Indeed passing to the image
preserves flatness here, since tensoring over the image on
modules over it is the same as tensoring over Λ. We allow
the zero ring.

Consequently **any k-linear equivalence** T_A≃T_B preserves
syzygy-finiteness. No shift or triangles are required of the
equivalence. This strengthens the
[ordinary triangle invariance theorem](2027-01-01-040400-ordinary-singular-equivalence-preserves-finite-syzygy-type.md).
The proof here uses the stable kernel arguments of §§2,6 of
that note and a different uniformity argument based on the
[restriction of homological functors](2027-01-01-042359-ranks-and-integral-windows-from-the-ordinary-quotient-of-a-syzygy-finite-algebra.md#2-a-fixed-list-for-all-ordinary-homological-functors).

## 2. Necessity

Use the stable facts

    Hom_T(q_A X,q_A Y) = colim_r Hom_C(Ω^r X,Ω^r Y),
    q_A Ω ≅ q_A(−)[−1],          Σ ⊣ Ω on C=C_A,

where Σ is transpose followed by opposite syzygy and transpose
back. For the formulas see §2 of the restriction result above.

Take b,G for syzygy-finiteness. With E=Σ^b G we have
Σ^r X∈add E for every X and every r≥b, by the retraction
of Σ^b Y from Σ^b Ω^b Σ^b Y supplied by the adjunction.
For any finite module U containing E as a summand and
Λ=End_C(U), the module Hom_T(W,q_A U) is flat over Λ.
Indeed write W≅q_A X[s] by truncation and compute

    Hom_T(W,q_A U)
      ≅ colim_{r≫0} Hom_C(Ω^{r−s} X,Ω^r U)
      ≅ colim_{r≫0} Hom_C(Σ^r Ω^{r−s} X,U).

This is a filtered colimit of projectives by the choice of E.

Now represent Z as q_A Y[n] with all f_j lifted to stable
endomorphisms of Y. This can be done by increasing n and
applying syzygies, by the colimit and finiteness of the
list. Use U=Y⊕E and P=q_A U[n] with the natural retraction
and the above algebra Λ. This proves (1).

## 3. Finite tests for flatness at a common stable stage

A pair L→M→N is a weak kernel pair if the composite is
zero and applying Hom from any object gives exactness at
the middle. Suppose a finite collection of objects and arrows
of T_B is represented by objects and arrows of C_B after a
common shift [−n]. Increase n by applying syzygies. Any
fixed finite set of equations between the arrows valid in
T_B holds at every sufficiently high stage, by the stable
Hom colimit. The same is true of the requirement that
a fixed pair be a weak kernel pair.

Indeed take a first stable representative g:M'→N' of
the second map. Adjoin a projective cover of N' to g
and use the kernel K(g) and its projection a:K(g)→M'.
Then a,g form a stable weak kernel pair, and so do
Ω^t a, Ω^t g for all t≥0 by horseshoe. Because the given
pair in T_B is a weak kernel pair, the image of a there
factors through the first map of the pair, accounting
for the shift. Lift the factorization and its equation
along with the zero composite at a common higher stage.
This proves the assertion. Conversely q_B takes stable
weak kernel pairs to weak kernel pairs by preservation
under Ω and the stable Hom colimit.

Suppose now that P∈T_B has a finite-dimensional algebra
Λ acting on it, satisfying (1) for T_B. At a sufficiently
high stage we have a representative Y for P[−n] in C_B
and a Λ-action on Y lifting the given action, by a
basis and the finite multiplication table. We claim
that after increasing n we have simultaneously

    Hom_{C_B}(W,Y) projective as a left Λ-module
                  for every W∈C_B,                                     (2)

at every such higher stage, using the successive syzygies of
Y there. For each simple right Λ-module S take a beginning
of a finite-rank free resolution

    Λ^c → Λ^d → Λ^a → S → 0.

Here exactness is required starting at Λ^d. The matrices
of the first two maps give a pair P^c→P^d→P^a which is a
weak kernel pair by (1), since evaluation by Hom_T(W,−)
is tensoring the displayed free terms with Hom_T(W,P).
Lift these finitely many weak kernel conditions as above.
Now every module M=Hom_{C_B}(W,Y) has Tor₁^Λ(S,M)=0 for
all simples simultaneously. The module M is finite, so a
minimal projective resolution gives (2). The tests and
stage are independent of W.

## 4. Sufficiency

Assume the condition of §1 for T_B. Fix any two finite
right B-modules D,E. Take Z=q_B(D⊕E) and take as f_j the
off-diagonal endomorphisms for a basis of Hom_{C_B}(D,E).
Choose P and Λ as in §1. Lift as in §3, including i,p, the
equation pi=1 and the equations i f_j p=λ_j acting on P
for suitable λ_j∈Λ. We have one common n,Y satisfying (2)
and representing this entire list with Z represented by
Ω^n(D⊕E).

Consider any matrix g:D^u→E^v of stable maps, of arbitrary
size. Its entries correspond by the chosen basis to linear
combinations of the λ_j. Let h:Y^u→Y^v be the matrix on
Y obtained from these elements of Λ. By the splitting
equations h is stably isomorphic to the sum of Ω^n g
and a zero arrow on complementary summands.

The same matrix over Λ gives a right module map
Λ^u→Λ^v, and its kernel is generated by finitely many
columns from Λ^w. Applying these columns to Y gives a pair

    Y^w → Y^u → Y^v

which is a stable weak kernel pair by (2), by tensoring
with every module there. Thus K(h) belongs stably to
add(Y⊕Ω Y). To recall the short argument, the projections
K(h)→Y^u and Y^w→Y^u factor through one another. The
identity on K(h) less the resulting composite through
Y^w factors through Ω(Y^v), since this is the preceding
term in the stable kernel sequence.

The stable kernel object K is additive on sums of arrows,
depends only on their stable isomorphism class, and
commutes with Ω up to isomorphism. Hence for this one n

    Ω^n K(g) ∈ add(Y⊕Ω Y)                stably, for every g.            (3)

Finally (3) for each pair D,E gives syzygy-finiteness by
Loewy induction as in §6 of the ordinary triangle invariance
theorem. In detail, the first syzygy of any extension of
X by V is stably K(f) for the class map f:Ω X→V. Thus
extensions of arbitrary sums of two fixed modules have
uniformly high syzygies in a fixed finite additive closure,
also allowing summands by adding split sequences. For a
module of Loewy length ≤l apply a common number of syzygies
to its radical sequence, using the induction hypothesis
for length ≤l−1 and horseshoe. The radical and top terms
are now in such a closure. Use the extension assertion
once to handle all middle terms, ignoring projectives and
then adjoining B. Length one starts the induction, and
l is bounded by the Loewy length of B.

## 5. Functors preserving weak kernels

There are two useful extensions.

**(a)** Suppose a k-linear functor F:T_A→T_B preserves weak
kernel pairs. Suppose moreover either

* F is full and every object of T_B is a summand of an
  image object, or
* there is a k-linear section up to natural isomorphism.

Then syzygy-finiteness of A implies that of B. Indeed a finite
list as in §1 over B can be realized on a retract of the image
of a single object over A, extending maps by zero or using
the section. Apply the criterion over A and then apply F.
Flatness of the resulting Λ-action follows by exactly the
finitely many weak kernel tests in §3, since F preserves
them. Testing Tor₁ against simples suffices for arbitrary
modules by finite length induction on the right module
and passage to filtered colimits.

In particular (a) applies to a full dense triangle functor.
It also applies to a right adjoint of a fully faithful
k-linear functor T_B→T_A, since the right adjoint preserves
weak kernels by adjunction and has the indicated section.

**(b)** Suppose F:T_A→T_B is a k-linear equivalence supplied
with a natural commutation isomorphism for shift, with no
assumption on distinguished triangles. If A is syzygy-finite,
all the conclusions of the
[stable lift with adjoints and two-sided estimates](2027-01-01-040903-stable-lifts-adjoints-and-two-sided-comparison-for-ordinary-singular-equivalences-of-syzygy-finite-algebras.md)
hold for F. In particular there is a k-linear equivalence
with shift on the opposite singularity categories and
syzygy-finiteness after tensoring with any finite acyclic
quiver is preserved, by §§1–2 of the
[quiver comparison](2027-01-01-041544-syzygy-finiteness-after-tensoring-with-a-quiver-and-triangle-equivalence-on-the-opposite-side.md).

Here is the modification to the proof of the stable lift.
Take G closed under syzygies up to add, as one can by using
the indecomposable types occurring in b-th syzygies. Apply
§2 with U=G⊕E. Transport (1) for Λ=End_{C_A}(U) and q_A U
by F and use §3 to obtain a lift H₀ on add U taking U to Y,
with (2). Indeed the algebra action lifts the functor on
sums and one splits idempotents on both sides. For any
stable weak kernel pair in C_A with terms in add U, apply
Hom_{C_A}(U,−) to get an exact pair of projective right
Λ-modules. Tensor with the modules (2). On add U this is
exactly application of Hom_{C_B}(W,H₀−) by the action
and the direct summand identifications. Thus H₀ preserves
all those weak kernel pairs simultaneously.

Lift the specified loop comparison on add G at a common
higher stage by naturality on a finite basis, as in §2
of the stable lift proof. Then H=H₀ Ω_A^b on all of C_A
preserves weak kernel pairs and commutes with syzygy.
It lifts F on modules up to a shift. The rest of the
proof, §§3–5 there, uses only these properties, finite
additive generation of the high syzygies, commutation with
shift for the functors and the unit and counit, and the
stable Hom colimit. The quasi-inverse is given the induced
shift comparison. This yields (b), including the statements
on ranks read on ordinary singular maps. There is no
conclusion here that F takes distinguished triangles to
distinguished triangles.
