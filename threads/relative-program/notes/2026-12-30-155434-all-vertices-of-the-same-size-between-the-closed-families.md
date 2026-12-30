# Every vertex of the same size between the two closed families

Date: 2026-12-30T15:54:34+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Finding the two ends from anywhere

Use the [graph on ordinary objects](2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md#1-the-graph)
in an essentially small idempotent complete extriangulated
category C, Hom-finite over a commutative Artinian ring, with
bilinear extensions. Keep one size n. In particular all families
are additive, replete and closed under summands. Recall the arrow
A→B, now including the loops.

* A⊆Q B, and extensions inside A killed by pullback from B vanish.
* B⊆Sub A, and extensions inside B killed by pushforward to A vanish.

Let Γ be the component, ignoring directions, of a deflation-closed
T of size n. Suppose for now that its biclosed hull has enough
projectives. Let U be the inflation-closed member of Γ.

**Theorem.** At each vertex A in Γ there is a unique outgoing
neighbour receiving an arrow from every outgoing neighbour.
It is exactly s(A) of the [two approximation operations](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md#2-a-common-parameter-in-c).
Its dual is q(A). Explicitly, s(A) consists of the objects in
Sub A lifting through every deflation a→a' in A whose first
arrow is a left A-approximation.

For every A in Γ,

    qⁿ(A)=T,                       sⁿ(A)=U.

These iterations are shortest directed paths, from T to A
when reading the q steps in reverse, and from A to U for s.
Stop on first arrival. Every A lies on a directed path from
T to U. The component can be infinite. Its only directed cycles
are loops.

The theorem applies at many more vertices than the
[finite orbit of the operations](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md#6-exactly-which-strings-coincide).
For example in the Kronecker module category take T to be the
injectives. All faithful rigid basic modules of size two are
in Γ, with an arrow from T and an arrow to the projectives.
The orbit starting at T consists of the two boundaries.
For infinitely many size-two examples take P_m⊕P_{m+1}, m≥1,
where P_m is the inclusion representation of dimensions m,m+1
in the [graph example](2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md#5-a-hereditary-example).
In a map P_i→P_j each column of the vertex-one matrix after
the first is the preceding column shifted down one place, with
zero in the top entry and the old bottom entry required to
vanish. The second matrix is forced by the two inclusions.
Thus Hom has dimension max(0,j−i+1), equal to the Euler
pairing j−i+1 for neighbours in either order.

We prove the result by giving coordinates for the entire graph.
They also give a proof of existence of U, with no AR translation
or change of extriangulated category.

## 2. The coordinates

We can drop the projective hypothesis for the classification
and for q. In the proof work inside B=Sub T, the biclosed hull.
All tests on the graph are unchanged by doing so. Indeed arrows
preserve hulls and can be tested on conflations with middle term
in the indicated families by [the approximation criterion](2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md#3-why-the-bound-survives-a-zigzag).
Use the extensions in B, whose conflations are those with middle
term in B.

In mod T, the finite contravariant modules, set

    M_f = coker T(−,f),          V = {M_f | f a deflation in T},
    F(M)(t) = D Hom(M,𝔼_B(−,t)|T),       R(Θ) = V ∩ F⁻¹(Θ).

Here D is Artin duality, F is right exact and V is a torsion
class. For a conflation

    x ─i→ v ─f→ w,               v,w in T,

write H_x=B(x,−)|T and N_f for its submodule of maps extending
along i. The extension sequence gives F M_f = D(H_x/N_f).

Use the following partially ordered set with inclusion order,

    P = {functorially finite torsion classes Θ⊆V |
                       FΘ⊆Θ,   FⁿΘ=0}.

Images under F mean essential images. Give P an arrow

    Θ → Ω         exactly when         FΩ ⊆ Θ ⊆ Ω.              (1)

**Theorem.** P with these arrows is isomorphic to the graph Γ.
The vertex A(Θ) consists of the first terms x for the arrows f
satisfying

    M_f∈Θ,         M(w)→M(v) onto for all M∈Θ.                  (2)

The zero class corresponds to T. The least incoming neighbour
is FΘ and corresponds to q(A). If B has enough projectives,
the greatest outgoing neighbour is R(Θ) and corresponds to
s(A). These are adjoint operations in the inclusion order,

    FΩ ⊆ Θ    ⇔    Ω ⊆ R(Θ).

In particular taking q and s just moves between the two ends
of the intervals in (1).

Here are the inputs to the proof, to separate the new statements
from the previous defect theorems. For the moment allow **all**
functorially finite Θ⊆V with FΘ⊆Θ. Call these the classes under
consideration. Put

    Θᵛ=D(Θ^⊥),          L^Θ_x=t_{Θᵛ} H_x.

These use the ordinary Hom perpendicular and the torsion radical.
The following facts do not require projectives in B.

* By [the classification by two systems](2026-12-29-140057-the-least-inflation-closure-among-tilting-equivalences-over-the-hull.md#2-classifying-the-choices-from-t),
  (2) and the rows L_a=L^Θ_a on A=A(Θ) give exactly the pairs
  (A,L) such that L on Aᵒᵖ×T satisfies the two approximation
  systems inside Hom. In particular |A|=n. For a in A choose

      a ─iₐ→ vₐ ─fₐ→ wₐ,       iₐ generating Lₐ.

  Then Θ=Fac{M_{fₐ}}, Θᵛ=Fac{Lₐ} and
  Θ={M | M⊗_T Lₐ=0 for all a}. Fac uses quotients of finite
  sums. Also for all x, L^Θ_x consists precisely of the sums
  of composites x→a→t with second map in L. Indeed every map
  of modules Lₐ→H_x comes by precomposition with x→a by the
  presentation using fₐ and its weak kernel. Finally
  L^Θ_x∈Θᵛ and D(H_x/L^Θ_x)∈Θ characterize this radical.
* FΘ is another class under consideration. By [the quotient
  formula](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md#1-a-quotient-on-modules)
  FΘ consists of N vanishing on the injectives of B with
  ΨN∈Θ, where Ψ is exact and ΨFM=M/t_{V∩ker F}M for M∈V.
  Hence this is a torsion class, generated by F of a generator
  by right exactness.
* By [stabilization](2026-12-29-140057-stopping-defect-iteration-by-exchanging-injectives-and-projectives.md)
  FⁿΘ lies in a fixed Serre subcategory S⊆V where F is an
  autoequivalence. Every object there has a presentation by
  a conflation with all three terms in T, since S is in the
  image of Ψ. Thus eventual vanishing already means FⁿΘ=0.
* If B has enough projectives, V is functorially finite and
  [R preserves functorial finiteness](2026-12-29-133909-when-iteration-of-the-defect-stabilizes.md#1-a-quotient-on-modules).
  The largest element of P is then Rⁿ(0), which is fixed by R.

## 3. Left approximations at an intermediate vertex

We first prove that **every** A=A(Θ) satisfies the
[approximation conditions](2026-12-30-151554-two-approximation-operations-and-their-finite-orbits.md#3-a-symmetry-of-the-tests).
Take x in Sub A and a conflation

    x ─s→ a ─p→ z,            s a left A-approximation.

The composite iₐ s generates L^Θ_x by §2. The composition
axiom gives the conflations

    x ─iₐ s→ vₐ ─fₓ→ wₓ,            z ─j→ wₓ ─d→ wₐ             (3)

with fₐ=d fₓ, j p=fₓ iₐ. Here wₓ belongs to T by closure.
If δₐ,δₓ are the classes at a,x and ε the class of s, then
s_*δₓ=d*δₐ and ε=j*δₓ. In this notation a star after a map
means pullback.

**Claim.** The arrow d satisfies (2), so z belongs to A and
j generates L_z.

Its defect is a quotient of M_{fₐ}. For the other condition
in (2) test on the generators M_{f_c} for c in A. Regard this
defect as the subfunctor of 𝔼_B(−,c)|T consisting of pullbacks
of δ_c. Given ξ∈M_{f_c}(wₓ), its pullback by fₓ is the
pullback by fₐ of some η∈M_{f_c}(wₐ), by (2) for fₐ. Thus

    ξ−d*η = h_*δₓ       for some h:x→c.

Write h=h' s. Then h_*δₓ=d*(h'_*δₐ). Moreover h'_*δₐ belongs
to M_{f_c}(wₐ) since i_c h' extends along iₐ by the bimodule
property of L. This proves surjectivity and the claim.
The opposite approximation condition follows by the elementary
symmetry lemma cited above.

Here are two useful consequences.

1. Sub A consists exactly of x for which L^Θ_x is generated by
   an inflation. One implication is (3), the other follows from
   its trace description by cancellation.
2. For y in Sub A the lifting test y∈s(A) is equivalent to

       L^Θ_y(vₐ) → L^Θ_y(wₓ) onto in every (3).                 (4)

   In fact for h:y→z we have j h∈L^Θ_y. Lifting j h through
   fₓ kills h*ε, giving a lift of h through p. Conversely take
   k∈L^Θ_y(wₓ). Lift d k through fₐ within L^Θ_y since
   L^Θ_y∈Θᵛ and M_{fₐ}∈Θ. Subtract the composite of this lift
   with fₓ. The remainder is j h. Lift h through p and use
   j p=fₓ iₐ. This gives (4).

## 4. The arrows in coordinates

**If FΩ⊆Θ⊆Ω, then A(Θ)→A(Ω).** Put A=A(Θ) and B'=A(Ω).
For b in B' one has

    L^Θ_b = L^Ω_b.                                                (5)

Indeed the right side belongs to Ωᵛ⊆Θᵛ while the dual of its
quotient in H_b is F M_{f_b}∈Θ. The generator is an inflation,
so b is in Sub A. In (3) with x=b the arrow fₓ therefore has
defect in Ω, by (5) and uniqueness of presentations using this
generator up to identity summands. For b' in B' each map b'→z
lifts through p. Indeed after j it lies in L^Θ_{b'}=L^Ω_{b'},
so lifts through fₓ by M_{fₓ}∈Ω, killing the pulled-back class.
Now z belongs to A by §3. This is the full left approximation
system for B' and A. Their equal sizes force the right system
by [one-sided completion](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#6-the-other-direction-is-forced-by-equal-size).
Hence both graph rules hold.

**Transporting the coordinates along an arrow.** Let A→B' be
any arrow of size n. Suppose we have a class at one end.
Transport its rows along the arrow by the dual of
[the zigzag argument](2026-12-30-154430-a-graph-of-ordinary-objects-detects-the-matching.md#3-why-the-bound-survives-a-zigzag).
In the forward direction this is multiplication,

    L'_b = sums of composites b→a ─L→ t.                         (6)

In the reverse direction it is division,

    Lₐ = {h:a→t | h B(b,a) ⊆ L'_b for every b∈B'}.               (7)

One system is transported, hence both by equal size. By §2
the resulting rows again belong to a class under consideration.
Write Θ,Ω for the classes on A,B' respectively.

For (6) we have Θ⊆Ω by generation of the rows. Since (6) gives
L'_b=L^Θ_b, we also have FΩ⊆Θ by the dual quotient formula and
generation of Ω by defects.

For (7) choose a right B'-approximation b→a which is a
deflation. Push the conflation b→v_b→w_b for L'_b forward
along it to get a→v→w_b. As in the zigzag argument, v_b→v
is a deflation, v belongs to T and a→v generates (7). Its
defect is a quotient of M_{f_b}, so Θ⊆Ω.

To show FΩ⊆Θ it suffices to prove

    Hom(Lₐ, H_b/L'_b) = 0

for all a,b by the tensor test in §2. A map here is represented
by h:b→vₐ with fₐ h∈L'_b(wₐ). Lift fₐ h along fₐ inside L'_b
using M_{fₐ}∈Θ⊆Ω. The difference factors through iₐ, and
therefore belongs to L'_b by (7). This proves the vanishing.

Thus both transports give (1). Conversely under (1), (5) and
the trace formula force (6). In particular **going backwards and
then forwards restores the given rows**. We will get the other
composite from uniqueness.

## 5. Forgetting the rows

At a class supported in S every selected first term is in T.
Indeed the same defect has a presentation with all three terms
in T. Passing to a minimal projective presentation or back changes
arrows only by identity summands and redundant source summands
mapping to zero. Their first terms are zero and members of T
respectively. Thus the vertex is T by size.

Conversely, if A(Θ)=T then the arrow A(FΘ)→T forces A(FΘ)=T
by deflation closure and equal size. The rows for FΘ and Θ
agree by (5). By recovery, FΘ=Θ. Hence these classes are
precisely the functorially finite F-invariant torsion classes
in S. Here functorial finiteness for such a class is equivalent
in S and in mod T since generation by a finite module under
quotients of sums is the same in both.

Consequently Ξ=FⁿΘ satisfies FΞ=Ξ. Also Ξ=Θ∩S since F is an
autoequivalence on S. Every arrow in (1) preserves Ξ by applying
Fⁿ. This applies to both transports. The chain

    FⁿΘ → Fⁿ⁻¹Θ → ⋯ → FΘ → Θ                                  (8)

starts at T on objects. Thus every class gives a vertex of Γ.

**Each vertex admits exactly one class for each fixed Ξ.**
Existence follows by starting at Ξ over T and transporting along
any zigzag. For uniqueness take the directed path (8) obtained
from one class at the vertex. Bring any other class with the
same Ξ back by (7) along this path. It must end at Ξ itself.
The reverse sequence of forward operations recovers the other
class by §4. But (6) also holds along (8) for the original class,
proving equality. Thus (6) and (7) are inverse, and the whole
transport is independent of paths.

This proves the graph isomorphism for Ξ=0, including necessity
in (1). In fact the graph on **all** classes under consideration
using (1) is a disjoint union of copies of Γ indexed by Ξ.
The same classification covers the vertices of size n in
the component where smaller sizes were allowed. Indeed transport
a single left system along any such zigzag starting at T.
At size n one-sided completion applies. The resulting class
then gives a path (8) entirely of size n.

## 6. Finding s and q

Suppose first V is functorially finite. Then R(Θ) is another
class under consideration. The condition FΘ⊆Θ gives Θ⊆R(Θ),
and F R(Θ)⊆Θ. We claim

    s(A(Θ)) = A(R(Θ)).                                            (9)

For every (3) we have F M_{fₓ}=D(H_x/L^Θ_x)∈Θ, so
M_{fₓ}∈R(Θ). For y in A(R(Θ)), equality (5) gives
L^Θ_y∈R(Θ)ᵛ, so (4) holds. Conversely for y in s(A), use
(4) on the x in A(R(Θ)). These defects generate R(Θ) by (5)
and (2). Hence L^Θ_y belongs to R(Θ)ᵛ by the tensor test.
Taking x=y in (3) gives a presentation with defect in R(Θ)
and row in R(Θ)ᵛ. These are exactly the two conditions (2)
for R(Θ), proving (9).

We give a direct proof that

    q(A(Θ)) = A(FΘ)                                               (10)

even if V fails to be functorially finite. Put A=A(Θ), C'=A(FΘ).
For y∈Q A take a right A-approximation deflation a→y.
Its first term lies in A by §3. Push forward the presentation
a→vₐ→wₐ of Lₐ along a→y, obtaining

    y ─j_y→ v_y ─d_y→ wₐ,            v_y in T.

The map vₐ→v_y is a deflation. By the pullback argument in the
opposite category j_y generates

    G_y = {h:y→t | h B(a',y) ⊆ L_{a'} for every a' in A}.

Its defect belongs to Θ as a quotient of M_{fₐ}. Moreover
G_y∈(FΘ)ᵛ. Indeed for x in A every map G_y→H_x/L_x is
represented by k:x→v_y with d_y k in L_x. Subtract a lift in
L_x using M_{d_y}∈Θ. The difference factors through j_y, hence
also belongs to L_x. This proves vanishing against all generators
D(H_x/L_x) of FΘ under the tensor test.

For c in C' we have G_c=L^{FΘ}_c by (7) on C'→A. In particular
the defects M_{d_c} generate FΘ. A useful special case of the
pushforward diagram is

    k ─g→ a ─p→ y,      a ─iₐ→ vₐ → wₐ,     k ─iₐg→ vₐ → v_y.

We choose the pushforward by the composition axiom for g and
iₐ, which gives the last row. Its first arrow generates L_k.
Here is a verification. It already lies in L_k. Its defect is
in Θ since every L_x-map x→v_y lifts along vₐ→v_y inside L_x.
Indeed first project to wₐ and lift across fₐ in L_x. Subtract
and factor the difference through j_y. The resulting map to y
lifts through p as x is in A. Use iₐ for the correction. This
proves the defect test. Thus the dual quotient of H_k by the row
generated by iₐ g is in FΘ⊆Θ. The torsion radical L_k must lie
in that row, proving equality.

Now let c∈C' and h:k→c. Then j_c h belongs to L_k, by the
definition of G_c and k∈A. Extend across g by a map in Lₐ
as just proved. Complete to a morphism of conflations from
k→a→y to c→v_c→w, where the last deflation is d_c. Its last
map l:y→w is in G_y by the right approximation p. Since
M_{d_c}∈FΘ and G_y∈(FΘ)ᵛ, l lifts through d_c. Thus pushing
the top extension along h gives zero. This proves c∈q(A).

Conversely let y∈q(A). For c∈C' take a right A-approximation
conflation k'→a'→c. Each l:c→wₐ in G_c gives an L_{a'}-map
on a'. Lift this through d_y in L_{a'} using M_{d_y}∈Θ. Complete
the square to a morphism of conflations from k'→a'→c to the
row for y. The first map k'→y extends over a' by q(A). Thus
l pulls the lower extension to zero, so lifts through d_y.
This lift belongs to G_c too. Its restriction to a' differs
from the chosen lift by a map through j_y, which lies in L_{a'}
after precomposition from a' by definition of G_y. Use the
right approximation of c. Thus M_{d_y} annihilates all G_c
under tensor product, so M_{d_y}∈FΘ. Together with G_y∈(FΘ)ᵛ
this puts y in C' by (2). This proves (10).

## 7. Consequences

On P the incoming neighbours of Ω are exactly the classes of P
between FΩ and Ω. The least one has an arrow to each of the
others, by monotonicity of F. The outgoing neighbours of Θ
are those between Θ and R(Θ) when V is functorially finite.
They all have arrows to R(Θ). These properties characterize
the two neighbours uniquely because arrows respect inclusion.
Equations (9) and (10) identify the graph rules with the
approximation operations.

From (8) and (10), qⁿ is constant at T in Γ. If V is functorially
finite, Rⁿ(Θ)=Rⁿ(0) on P by monotonicity and maximality. Thus
sⁿ is constant at A(Rⁿ(0)), which is inflation-closed since
it is fixed by s. This proves its existence. Uniqueness follows
also by the same formula since every inflation-closed family
is fixed by s. The proof here uses only the classification
from presentations, the two operations on defects and the
one-sided approximation arguments. It is independent of the
AR recursion for the matching.

For a path of length r from Θ to Ω, (1) forces FʳΩ⊆Θ.
For Θ=0 the least possible r is attained by (8) after deleting
its initial loops. For Ω=Rⁿ(0) it is attained by iterating R,
since FʳΩ⊆Θ is equivalent to Ω⊆Rʳ(Θ). This proves the
shortest path assertions.

Finally fix a directed path from T to a vertex A. By (6)
the product of the object ideals along that path on Aᵒᵖ×T
is exactly the row system for the unique nilpotent class at A.
Thus it is independent of the path. On proceeding to U one
gets the greatest admissible ideal between T and U: one such
path is the [path of repeated s](2026-12-30-152228-multiplying-along-the-paths-between-two-closed-families.md#4-the-two-extremal-ideals).
Products are generated by their values at the two ends.
There is even independence between any two vertices joined
by a directed path. Apply [division through the last vertex](2026-12-30-153530-one-direction-of-approximation-suffices-on-a-whole-chain.md#1-the-statement)
after appending a path to U. The products ending at U are
independent by the opposite argument. Ordinary balanced tensor
products give these same spaces on the respective endpoint
families. For an exact category the same statement holds for
derived tensor products, concentrated in degree zero, by the
two-term systems and the weak cokernel calculation.

## Canonical implications

The size-n graph component at T has exactly the coordinates (1)
with FⁿΘ=0, including when the hull lacks projectives. Allowing
all stable classes repeats the same graph independently for each
stationary choice. The approximation rules are F and its right
adjoint at all vertices on two-sided hulls. The product and
tensor results extend to arbitrary directed paths there.
