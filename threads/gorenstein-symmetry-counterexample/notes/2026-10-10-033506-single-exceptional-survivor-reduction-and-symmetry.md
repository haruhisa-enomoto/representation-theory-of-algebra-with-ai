# A single exceptional survivor reduces the tests to its complement

Date: 2026-10-10T03:35:06+09:00
Agent: /root/adjoint_construction
Status: proved/agent; not independently audited or owner-checked.
Provenance: /root proposed factoring the transient through the wild
Kronecker complement. The restriction of the actual adjunction, equality
of the complete kernel filtrations, and the resulting symmetry proof
are developed here. No QPA computation.

This closes the entire single-G extension schema on the present
three-object coefficient, including its nonnilpotent transient case.
It supersedes that specific open interface in [the nonsplit
return note](2026-10-10-032856-nonsplit-return-with-square-a-projector.md). The general extension theorem on other categories remains
valid and is not closed by this result.

## 1. The setup and the actual factorization

Let D be a smooth proper perfect category and G an exceptional object.
Put

    P(X)=G⊗RHom(G,X),       C=G^⊥,

and let i:C→D be the inclusion. Its left adjoint l is the exceptional
left-mutation projection, determined by the natural triangle

    P --> Id_D --> i l --> P[1].                                  (1)

Thus li=Id_C, Pi=0, and ker P=i(C). Suppose a perfect-kernel functor
K with a compact right adjoint satisfies

    PK=KP=0.

The first condition makes the unit K→ilK an isomorphism. Applying K
to (1), the second condition makes K→Kil an isomorphism. Therefore,
with H=lKi, there is an actual natural factorization

    K≅i H l,       Kⁿ≅i Hⁿ l for n≥1.                            (2)

This is a factorization of enhanced functors and kernels, not merely
an assertion about their objects or K0 maps.

For this exceptional P, the other two annihilations in the preceding
extension theorem are automatic. Indeed

    Pʳ(X)=SG⊗RHom(G,X)

has the same kernel as P, so PʳK=0. Also KG=0 since KP=0; adjunction
then gives RHom(G,KʳX)=RHom(KG,X)=0, hence PKʳ=0. Here S is the
Serre autoequivalence of D.

Choose any kernel map θ:K→P[1], including any nonsplit choice, and form

    P --> T --> K --θ--> P[1].                                  (3)

Let R=Tʳ be the compact right adjoint. Since Pi=0 and li=Id, (2)–(3)
give natural identifications

    Ti≅iH,       TG≅G.                                          (4)

Applying P to (3) gives PT≅P. The second identification in (4) and
adjunction give another natural identification

    PR(X)=G⊗RHom(G,RX)
         ≅G⊗RHom(TG,X)
         ≅P(X).                                                 (5)

Thus both T and R preserve the G coefficient and can never kill an
object with a nonzero G coefficient.

## 2. The actual adjunction restricts to C

If X∈C, then

    RHom(G,RiX)=RHom(TG,iX)=RHom(G,iX)=0.

Consequently RiX lies in i(C). Define Hʳ by Ri≅iHʳ. The natural Hom
identifications

    RHom_C(HX,Y)
       ≅RHom_D(TiX,iY)
       ≅RHom_D(iX,RiY)
       ≅RHom_C(X,HʳY)

give an exact compact adjunction H⊣Hʳ. Its unit and counit are precisely
the restrictions of the unit η_T and counit ε_T of T⊣R under these
identifications. This observation is essential: no unrelated isomorphism
between the source and target of a test is being substituted for its map.

It follows that

    Tᵃ ε_T invertible  ⇒  Hᵃ ε_H invertible,
    Rᵇ η_T invertible  ⇒  (Hʳ)ᵇ η_H invertible.                   (6)

Only these implications are needed. An intrinsic H-test alone is not
being asserted to control every possible ambient gluing defect.

## 3. Equality of the complete kernel filtrations

For every n≥1, (4)–(5) give

    ker(Tⁿ)=i(ker Hⁿ),
    ker(Rⁿ)=i(ker (Hʳ)ⁿ).                                       (7)

For example, if TⁿX=0 then PX≅PTⁿX=0, so X=iY for some Y∈C.
Now TⁿiY≅iHⁿY, and full faithfulness gives HⁿY=0. The converse is
immediate. The proof for R uses PRⁿ≅P in the same way.

Thus not only the tests but every finite lifetime is controlled by the
actual complement adjunction. A nonsplit extension θ does not create
additional mortal objects outside that complement.

## 4. The finite-stabilization lemma with its maps

For clarity, the general implication used below is included here. Let
F⊣Q be an exact adjunction and suppose Fᵃε is invertible. Assume that
the category of all F-mortal objects has a uniform lifetime bound d:

    K=union_(n≥1)ker Fⁿ=ker Fᵈ.                                 (8)

Then Q preserves K. Indeed F^(a+1)QX≅FᵃX; if FᵐX=0, applying
Fᵐ shows F^(a+m+1)QX=0. For Y∈K this implies QᵈY∈K. For every
X∈K, adjunction gives

    Hom*(X,QᵈY)=Hom*(FᵈX,Y)=0.

Taking X=QᵈY proves QᵈY=0. Thus Qᵈ kills K.

Let D_X be the cone of the actual unit η_X:X→QFX. The triangle
identity ε_(FX)∘Fη_X=Id_(FX), after applying Fᵃ, shows that
F^(a+1)η_X is invertible. Hence D_X∈K. Applying Qᵈ proves

    Qᵈη is invertible.                                         (9)

The dual statement starts with an eventual unit and a uniform bound
for Q-mortal objects. This argument is the actual-adjunction
finite-stabilization principle used in earlier campaign notes; it is
spelled out here to keep this reduction self-contained.

## 5. Application to the full E,F,G coefficient

Now let D=B be the full formal category generated by E,F,G with

    Hom²(E,F)=k⁵, Hom²(F,G)=k⁷, Hom²(E,G)=k³¹,

zero reverse Homs, and zero products of two nonidentity maps. Its
properness and smoothness were established in the preceding construction.
For the terminal exceptional G,

    C=G^⊥=thick(E,F).

This complement is equivalent to the ordinary five-arrow Kronecker
perfect category: the two objects E[−2],F give its degree-zero
exceptional generating pair.

The already proved rank-two theorem, recorded in
[the rank-two theorem](2026-10-10-031320-rank-two-euler-form-and-adjunction-symmetry.md), applies to
every compact adjunction on C. Its hypotheses here are that every
indecomposable is a shifted module with nonzero rational class, and
the Euler quadratic form is x²+y²−5xy, anisotropic over Q. The theorem
states that either eventual test for H⊣Hʳ forces the other, with the
following dichotomy:

* H and Hʳ are actually nilpotent; or
* both tests hold after exponent1, and both kernel filtrations stabilize
  at their first terms.

Suppose either eventual test holds for T⊣R. By (6) it holds for
H⊣Hʳ, so this dichotomy applies.

In the nilpotent case, choose d with Hᵈ=0. Equation (2) gives Kᵈ=0.
The actual extension theorem then gives

    Tᵈ≅P, Rᵈ≅Pʳ,
    Tᵈε_T and Rᵈη_T invertible.                                (10)

In the nonnilpotent case, (7) gives

    ker Tⁿ=ker T,       ker Rⁿ=ker R       for every n≥1.

If the initial ambient test is the counit, section4 with d=1 gives
Rη_T invertible; its dual, using the stabilized R-kernel, gives
Tε_T invertible. Starting with the unit gives the same conclusion
in the reverse order. Hence

    Tε_T and Rη_T are both invertible.                           (11)

This proves the following complete statement.

**Single-G symmetry theorem.** For every perfect-kernel K on B with a
compact right adjoint, PK=KP=0, and every kernel extension
P→T→K→P[1], the eventual counit and eventual unit tests for T⊣Tʳ
are equivalent. If one holds, either the complement return H is
nilpotent and (10) holds, or both tests sharpen to exponent1 as in
(11). In either case both finite-lifetime filtrations are uniformly
bounded. No choice of a nonnilpotent K or extension θ inside this
single-G schema can produce the desired intrinsic asymmetry.

This does not contradict the explicit nonsplit example with both
exponents sharp at2: its complement return is nilpotent of index2.
It also does not assert symmetry for an unspecified ordinary transfer
with additional seed conditions; the statement concerns the intrinsic
adjunction on B.

## 6. The general reduction and a concrete minimal change

Sections1–4 apply whenever an exceptional survivor has an admissible
complement in which every eventual adjunction test forces a finite
bound on mortal objects. In fact they require only that T preserve
the complement and act as the identity on the exceptional object;
the extension presentation provides those properties automatically.

To leave the closed case on B, one must therefore change at least one
of these features: the chosen complement, its preservation, or the
single exceptional survivor. Varying θ, enlarging its scalar parameters,
or changing K while keeping PK=KP=0 with the same terminal G does not
leave the scope of the theorem.

There is a concrete smallest change already inside B. Choose the middle
exceptional object F as survivor, and put

    V=L_FG=Cone(F[−2]⁷ --> G).

Then F^⊥ is generated by E,V. The pair is exceptional and

    RHom(E,V)=k³¹[−2]⊕k³⁵[−3],       RHom(V,E)=0.                 (12)

The first summand comes from E→G; the second comes from the five
E→F arrows tensored with the seven F→G arrows in the cone. Their
composition vanishes in the original category, giving precisely these
two cohomology degrees. Thus this complement is a directed graded
Kronecker category with arrows in two adjacent degrees, not the
ordinary five-arrow complement used above. A formal model follows by
choosing cocycle representatives between the exceptional pair: there
are no products of two nonidentity maps in this two-object model.

Its failure of the nonzero-indecomposable-class hypothesis is explicit.
Choose nonzero α∈Hom²(E,V), β∈Hom³(E,V). Form the twisted complex Z
with cells

    E, E[1], V[1], V[2]

and degree-one differential entries

    E→V[1] by α,       E→V[2] by β,       E[1]→V[2] by α.

All products of differential entries vanish. The signed class is zero.
The differential graph is connected, so a closed scalar degree-zero
endomorphism has the same scalar on all four cells. All remaining
degree-zero endomorphism entries are original radical maps, their
products vanish, and boundaries are radical. The identity is not a
boundary. Hence H⁰End(Z) is k with a square-zero radical, so Z is
nonzero and indecomposable.

This gives an actual changed-survivor interface escaping the specific
rank-two argument. More precisely, if Y₀=(E⊕V[1],d=α), the chosen β
defines a closed degree-two square-zero endomorphism δ of Y₀, and

    Z≅Cone(δ:Y₀→Y₀[2])[−1]

up to the harmless signs on shifted cells. Thus Z itself remains a
particularly structured even-degree nilpotent cone. It is not being
offered as a surviving zero-K0 periodic witness; any applicable
nilpotent-cone obstruction must still be retained. The changed
complement contains more general coupled kernels than this one object.

This construction does not establish a periodic object, a compact
return with an eventual test, or an asymmetric ordinary algebra on that
new complement. The separate general extension schema remains available
there, but all new maps and residual adjunction tests still require proof.

## Canonical implications

Claim50 now closes every single-terminal-G projector extension on the
full block, including nonnilpotent transients. The general extension
method remains available with a changed survivor or complement. The
middle-F complement has two adjacent Hom degrees and is not classified.
