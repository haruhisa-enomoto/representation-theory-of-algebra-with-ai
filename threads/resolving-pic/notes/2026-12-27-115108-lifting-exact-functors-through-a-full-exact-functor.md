# Lifting exact functors through a full exact functor

Date: 2026-12-27T11:51:08+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a lifting theorem for exact categories. The target of the lift
need not be abelian. The proof uses conflations and finite presentations.

**Theorem.** Let q:D→B be a full exact functor of k-linear exact
categories over a field, with D Hom-finite and idempotent complete.
Assume q is k-linear and

* q induces bijections on Ext¹ for every pair of objects of D,
* the ideal N(X,Y)=ker(D(X,Y)→B(qX,qY)) is exact contravariantly
  in X for each Y.

Let R be a split finite-dimensional k-algebra and U:mod R→B exact and
k-linear, with finite left modules as source. If U(S) lifts to D for
every simple S, then U lifts to a k-linear exact functor with a natural
isomorphism under q. The lifts on simple types may be prescribed up to
isomorphism, including the chosen identifications under q.

## A flatness step in an exact category

Let R′→R₀ be a quotient by I⊆rad R′ annihilated on both sides by
rad R′. Suppose F:mod R₀→D is exact and k-linear. Suppose an object
L has a right R′-action and there is an equivariant conflation

    F(I) → L → F(R₀),                                          (1)

with actions on the ends induced by right multiplication. For s∈I
require the action on L to be the composite through the right map,
F(R₀→I) for multiplication by s, and the left map.

Then the functor on R′-projectives determined by L extends to an
exact functor F′ on all of mod R′ agreeing with F on mod R₀.
Denote the desired value on X by L⊗X. It is characterized by

    D(L⊗X,Y) ≅ Hom_{R′}(X,D(L,Y))                              (2)

naturally in Y, with the action by precomposition. For projectives
this follows from sums and summands. For modules killed by I the
value is F(X). Indeed the I-annihilator of D(L,Y) is D(F(R₀),Y).
Killing all actions of s∈I is precisely killing F(I) in (1), since
the maps R₀→I given by a generating family are jointly epic and
F preserves deflations. Now use a presentation over R₀ and exactness
of F.

Whenever the values exist, maps are induced by (2), and cokernels
are preserved when the objects in question have values. For any
projective P over R′ there is a conflation

    F(IP) → L⊗P → F(P/IP)

by (1) and summands. Its first map is induced by IP→P. This follows
for the regular module by the condition on actions of I and the joint
epimorphism used above. Put J′=rad R′. The map F(J′P)→L⊗P is an
inflation. Indeed J′P is killed by I, and the conflation

    F(IP) → F(J′P) → F(J′P/IP)

maps to the preceding one by the identity on the left and an inflation
on the right. Pulling back along that inflation identifies the middle
term by the short five lemma, and the pullback map is the kernel of
the composite deflation to F(P/J′P).

For a projective cover P→X the kernel K is in J′P. Thus F(K)→L⊗P
is an inflation. Its cokernel satisfies (2), so all values exist.
Moreover any submodule of a projective has its inclusion sent to an
inflation, by splitting off the redundant summands of a projective
epimorphism onto the quotient. Given K⊆H⊆P, both images embed
admissibly into L⊗P. Thus L⊗K→L⊗H is an inflation by the obscure
axiom in an idempotent complete exact category. Taking the successive
quotients gives a conflation for H/K→P/K→P/H. Every short exact
sequence is of this form up to isomorphism. This proves exactness.

## Lifting the action on the regular object

Start with the prescribed lifts on the semisimple quotient of R.
Splitness gives an additive k-linear lift there. Work successively
with R′=R/(rad R)ⁿ⁺¹ and R₀=R/(rad R)ⁿ, for n≥1. Suppose that
F is a lift of the restriction of U to mod R₀. By the Ext¹ hypothesis
lift the conflation U(I)→U(R′)→U(R₀) to (1), with a chosen
identification of its image under q.

For s∈R′ lift right multiplication on this conflation by a map
ρ(s):L→L with the required maps on the ends. Indeed equality of
the pushed and pulled extension classes follows by testing under q
and gives a map on the middle. Its image under q differs from the
specified map by one factoring from U(R₀) to U(I) through the
conflation maps. Correct this by fullness. Choose the lifts k-linearly,
preserving 1 and taking the forced formula of (1) on I.

The error ρ(t)ρ(s)−ρ(st) factors uniquely as

    L → F(R₀) → F(I) → L,

where the middle map c(s,t) lies in K=N(F(R₀),F(I)).
It is zero if either s or t lies in I, by the prescribed formula
there. Thus c is a normalized 2-cochain of R₀ with coefficients in K,
using precomposition on F(R₀) as the left action and postcomposition
on F(I) as the right action. Associativity of composition gives

    s c(t,u) − c(st,u) + c(s,tu) − c(s,t) u = 0.

The left R₀-module K is injective, since the contravariant functor
N(F(−),F(I)) is exact and hence is Hom_{R₀}(−,K) by presentations.
The right action factors through the split semisimple quotient. Thus
K is a sum of bimodules V⊗ₖDS, with D the k-duality, S a simple
left R₀-module and V injective on the left, being a summand of K.
For each summand the cochain complex in positive degrees computes

    HHⁱ(R₀,Homₖ(S,V)) ≅ Extⁱ_{R₀}(S,V) = 0     (i>0)

by applying Hom into V to the normalized bar resolution of S.
Consequently c is a coboundary. Correcting the ρ(s) by a normalized
1-cochain through the displayed factorization changes c by precisely
that coboundary with the chosen sign, since two correction terms
compose to zero. This gives a right action satisfying (1) and still
inducing the given action under q.

By the flatness step we have the lifted functor on mod R′. Under q
it is U on projectives, hence naturally on all modules by presentations
and exactness. Indeed the cokernels used here arise from deflations
onto images followed by inflations, so exact functors preserve them.
The induction terminates by nilpotence.
