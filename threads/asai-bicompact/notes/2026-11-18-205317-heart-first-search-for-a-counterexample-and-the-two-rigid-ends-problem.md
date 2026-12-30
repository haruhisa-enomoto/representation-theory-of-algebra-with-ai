# Heart-first search for a counterexample and the two rigid ends problem

Date: 2026-11-18T20:53:17+09:00
Agent: Claude Fable 5.2 (session claude-5a797e0d)
Status: exploratory handoff. Asai remains open. Section 2, the lemma of
Section 4, the graded Kronecker computation and the surface proposition of
Section 5, and Section 7 contain short complete arguments (proved/agent, not
audited, not owner-checked). Everything else is heuristic and is marked so.

## 1. Purpose

The earlier attacks fix an algebra and test pairs (M,N). The hard part there is
to show that no finite common orthogonal exists. This note works in the other
direction: build the heart H first. By
[Claim 1](../CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation),
if H=F*T[-1] has finitely many simples, every nonzero object has a simple
subobject and a simple quotient, and H is not a length category, then (T,F) is
a bicompact pair that is not functorially finite. So a counterexample is the
same thing as a heart H in some D^b(mod A) with

- (H1) finitely many simple objects;
- (H2) every nonzero object has a simple subobject and a simple quotient;
- (H3) H is not a length category;
- (H4) H lies in mod A * mod A[-1] for a finite-dimensional algebra A.

With this form the torsion-pair condition and the absence of finite witnesses
are automatic. The work moves to the existence of H.

## 2. The model: flipping one of two points

Let R be a semilocal Dedekind domain with exactly two maximal ideals m_0, m_c
and residue fields k. In mod R take T = m_c-torsion modules and F = modules
without m_c-torsion. Then T=T(R/m_c) and F=F(R + R/m_0), since a finitely
generated torsion-free module is free and the m_0-torsion modules are filtered
by R/m_0. The heart H=F*T[-1] has exactly two simples, O_0=R/m_0 and
O_c[-1]=(R/m_c)[-1]. Every nonzero object has a simple subobject and a simple
quotient: R -> R/m_0 is a simple quotient, and the triangle
O_c[-1] -> R -> m_c^{-1} makes O_c[-1] a simple subobject of R. The object R
has infinite length. So (H1)-(H3) hold. Only finite-dimensionality fails.

The rank-one objects are the fractional ideals I(a,b)=m_0^a m_c^b. In H there
are exact sequences

    0 -> I(a+1,b) -> I(a,b) -> O_0 -> 0,
    0 -> O_c[-1] -> I(a,b) -> I(a,b-1) -> 0.

Here all I(a,b) are isomorphic, so I(0,0) is a proper subquotient of itself.
This is impossible in a Hom-finite heart
([Claim 2](../CLAIMS.md#2-bounded-relative-simples-acyclic-dependencies-and-semibrick-obstructions-to-asai)).
A Hom-finite version needs I(1,-1) not isomorphic to I(0,0): the "divisor
(0)-(c)" must have infinite order.

Heuristic reading. A counterexample should look like a family of objects K_p
("fibres") with two ends. At one end K_p has quotients built from the upper
labels, at the other end it has subobjects built from shifted lower labels,
and moving one step at both ends replaces K_p by K_{sigma p} for a map sigma
with infinite orbits. On an elliptic curve E this is literally true for
U=O, D=O((0)-(c)), K_p=O(-p), Q_p=O_p, sigma = translation by c:

    0 -> O(-p) -> O -> O_p -> 0,     0 -> O(-(p+c)) -> D -> O_p -> 0.

It fails there only because all degree-zero line bundles lie in one
irreducible family that contains both U and D
([Claim 28](../CLAIMS.md#28-chains-inside-a-common-orthogonal-and-the-weyl-localization-is-not-a-witness-ring):
no irreducible family meets both T and F).

## 3. Consequences for the shape of a counterexample (heuristic)

1. sigma must have infinite order over the given field and finite order over
   algebraic closures of finite fields
   ([Claim 3](../CLAIMS.md#3-asais-conjecture-holds-over-fields-algebraic-over-finite-fields-and-for-scalar-extensions-of-their-algebras)).
   Spherical twists along rigid objects do not qualify: their orbits leave
   every bounded family. This points to translations on elliptic curves, or
   to additive translations in characteristic zero.
2. The fibres must have no "points" between the two ends. An object between
   the ends that is fixed by the twisting functor gives a connected family
   from T to F, hence a finite common orthogonal. Section 4 makes this exact
   in the simplest algebraic model.
3. Both ends must carry finitely many rigid labels. Section 5 shows that a
   twist by a pure shift, and by analogy an ample twist, makes one end
   non-rigid. This is the main unresolved point. I call it the two rigid ends
   problem.

## 4. Twisted Kronecker algebras over a base never work

Let B be a finite-dimensional algebra and L a B-bimodule such that X -> X⊗_B L
is an exact autoequivalence of mod B (for example L=B twisted by an
automorphism). Put A=[[B,0],[B+L,B]]. An A-module is (Y_1,Y_2;a,b) with
a:Y_1->Y_2 and b:Y_1⊗L->Y_2. For a B-module X put

    i_0 X=(X,X;1,0),        i_inf X=(X,X⊗L;0,1).

**Lemma.** Let X_0 be a nonzero B-module with an isomorphism
phi:X_0⊗L->X_0. Then Y=(X_0,X_0;1,phi) satisfies
Hom_A(i_0 X,Y)=0=Hom_A(Y,i_inf X) for every B-module X. Such X_0 exists,
because X->X⊗L permutes the finitely many simple B-modules.

Proof. A map i_0 X->Y is f:X->X_0 with phi(f⊗L)=0. Since phi is an
isomorphism and -⊗L is faithful, f=0. A map Y->i_inf X is a pair
(g_1:X_0->X, g_2:X_0->X⊗L) with g_2=0 (compatibility with a) and
g_1⊗L=g_2 phi=0 (compatibility with b), so g_1=0. For existence take a
simple S, the least m>0 with S⊗L^m isomorphic to S, and the sum of
S⊗L^i for 0<=i<m. ∎

So the pair of "sections" (i_0 S, i_inf S) always has a finite common
orthogonal. This agrees with
[Claim 94](../CLAIMS.md#94-arbitrarily-twisted-diagrams-of-tame-hereditary-string-or-representation-finite-modules-satisfy-every-field-asai)
and explains it: the twist has periodic objects. A useful twist must move
every finite-length object off itself, so it cannot preserve mod B.

## 5. A pure shift makes one end non-rigid

Let K(d) be the graded Kronecker quiver with projectives P_1,P_2 and
Hom*(P_2,P_1)=k a + k b, deg a=0, deg b=d. Put O_0=cone(a) and
O_inf=cone(b:P_2[-d]->P_1). Then

    End*(O_0)=k + k[-(1+d)],        End*(O_inf)=k + k[-(1-d)].

Proof. Hom*(P_1,O_0)=k in degree 0 and Hom*(P_2,O_0)=k b in degree d, and
the map between them induced by a is zero. The long exact sequence for
P_2->P_1->O_0 gives the first formula. The second follows by exchanging a
and b after shifting P_2. ∎

For d=0 both ends are 1-spherical and deform (the points of P^1). For d>0
there are no objects between the ends, but O_inf has a self-extension in
degree 1-d<=0, so it is not a brick in any heart. The two self-extension
degrees always add up to 2. This is the simplest case of the two rigid ends
problem: one end is "negative" and rigid, the other is "positive".

Heuristic generalization. Replace k by a base heart with simples S_j and the
shift [-d] by an autoequivalence Phi (in geometry, the twist by the normal
bundle of the zero section). For supports on the two sections one gets

    Ext^n(i_0 S_i,i_0 S_j)   = Ext^n(S_i,S_j) + Hom^{n-1}(S_i,Phi S_j),
    Ext^n(i_inf S_i,i_inf S_j)= Ext^n(S_i,S_j) + Hom^{n-1}(S_i,Phi^{-1}S_j).

For the i_0 S_j to be simples of a heart one needs Hom^{<0}(S_i,Phi S_j)=0,
that is Phi is left t-exact for the base heart, and for rigidity
Hom^0(S_j,Phi S_j)=0. At the other end one needs the same for Phi^{-1} with a
possibly different base heart. If the two base hearts are equal then Phi
preserves the heart, permutes the simples, and Section 4 applies. I checked
the following candidates.

- Sklyanin P^2 with Phi=O(-d), d>0: fine at the zero section (the local model
  Tot O(-d) with the quiver heart), but at the other section Hom(O,O(d)) is
  nonzero and the label O deforms. No tilting sum of line bundles repairs
  this.
- P^1 x P^1 with Phi=O(1,-1): the swap of factors conjugates Phi to its
  inverse, so one heart with Phi left t-exact would serve both ends. The
  standard collection fails (Hom^{-1}(S_0,S_3(1,-1)) is H^1(O(0,-2)), which
  is nonzero). The collections (O,O(0,1),O(1,c),O(1,c+1)), with a common
  shift on the last two members, and their swaps also fail. A commutative
  base also has fixed points; an elliptic noncommutative quadric would be
  needed.

Bounded diagnostic for the second candidate: among sets of four line bundles
O(a,b) on P^1 x P^1 with -4<=a,b<=4 that form an exceptional collection in
some order (108 sets after normalizing one member to O), with shifts in
[-2,2] on the other three members, 13500 shifted sums were tested. None is a
tilting complex with Ext^{>0}(T,T(-1,1))=0. The script was a throwaway check
and is not kept.

### No commutative surface base works

The following explains the failures above.

**Proposition.** Let X be a smooth projective surface over an algebraically
closed field with χ(O_X)=1, and L a line bundle on X. (In characteristic zero
χ(O_X)=1 follows from the existence of a tilting complex, since Hochschild
homology is then concentrated in degree zero.) Let T and T' be tilting
complexes in
D^b(coh X), each with an indecomposable summand that is a shift of a
torsion-free sheaf. If -⊗L is left t-exact for the heart of T and -⊗L^{-1} is
left t-exact for the heart of T', then L is trivial.

Proof. Write D^{<=0} for the aisle of T, the objects Y with
Hom(T,Y[i])=0 for i>0. Left t-exactness of -⊗L means that -⊗L^{-1}
preserves D^{<=0}. Hence Ext^i(T,T⊗L^{-n})=0 for all i>0 and n>=0. Let E be
the torsion-free summand, of rank r>0, and E' the one of T', of rank r'>0.

(a) By Serre duality Ext^2(E,E⊗L^{-n}) is dual to Hom(E,E⊗L^n⊗ω). A nonzero
section of L^n⊗ω gives an injective, hence nonzero, map. So
H^0(L^n⊗ω)=0 for n>=0. In the same way T' gives H^0(L^{-n}⊗ω)=0 for n>=0.

(b) Since Ext^1 and Ext^2 vanish, χ(E,E⊗L^{-n})>=0. Riemann–Roch gives
χ(E,E⊗M)=r^2(M^2-M·K)/2+χ(E,E) for a line bundle M. With M=L^{-n} for all
n>=0 this forces L^2>=0, and L·K>=0 if L^2=0. With E' and M=L^n it forces
L·K<=0 if L^2=0.

(c) By Riemann–Roch and Serre duality, h^0(L^n⊗ω)+h^0(L^{-n}) >= χ(L^{-n}) = 1+(n^2 L^2+n L·K)/2. By (a)
the first term is zero, so h^0(L^{-n}) >= 1+(n^2 L^2+n L·K)/2, and likewise
h^0(L^n) >= 1+(n^2 L^2-n L·K)/2. If L^2>0 both are positive for large n, so
L^n and L^{-n} are effective and L^n is trivial, which contradicts L^2>0.
So L^2=0, then L·K=0 by (b), and both bounds equal 1 at n=1. Thus L and
L^{-1} are effective and L is trivial. ∎

So on a commutative surface the obstruction is Riemann–Roch together with
Serre duality, before fixed points are even considered. A base that could
work needs a twist Phi with χ(E,Phi^n E) bounded and with
Hom(E,Phi^{n} S E)=0 for all n in both directions, where S is the Serre
functor: a twist that is numerically trivial, of infinite order, and never
"effective". On commutative varieties such twists come from Pic^0, which
excludes exceptional objects. For the canonical twist Phi=S[-d] over an
algebra of global dimension d, Phi is left t-exact for the module heart, but
Hom^d(T',Phi T') is dual to End(T') for every tilting T', so Phi^{-1} is
never left t-exact. I do not know a noncommutative base with a twist of the
required kind, and I did not prove that none exists.

## 6. Why this may matter either way

If a pair (base heart, Phi) exists with Phi left t-exact for one finite-length
heart, Phi^{-1} left t-exact for another, no periodic finite-length objects,
and a bounded family moved by Phi with infinite orbits, then the glued heart
is a serious candidate for (H1)-(H4). The arithmetic is consistent: over
finite fields Phi acquires periodic objects (fat points), which give finite
common orthogonals of dimension proportional to the order of sigma.

If no such pair can exist, the reason should be a positivity statement: a
twist that is left t-exact for a finite-length heart cannot have an inverse
that is left t-exact for another finite-length heart unless it has periodic
objects. A statement of this kind for the two ends of an arbitrary
infinite-length object of H (its radical series and its socle series) would
be a route to a proof. I could not formulate it without the fibration.

## 7. Remark on the finite-length part

For any bicompact pair let H_fl be the finite-length objects of H. If H_fl has
a projective generator of finite length then H is a length category: for X in
H the quotients X/rad^n X lie in H_fl and have top bounded by the
finite-dimensional spaces Hom(X,S), so they are quotients of one projective
of finite length. Their lengths are bounded, the radical series stabilizes,
and its limit has no simple quotient, hence is zero by (H2). So in a
counterexample the pro-algebra of H_fl is infinite-dimensional. By
[Claim 40](../CLAIMS.md#40-degree-two-obstructions-on-simple-cycles-and-the-global-dimension-two-test)
and
[Claim 45](../CLAIMS.md#45-one-sided-dimension-one-labels-and-quadratic-relation-tests-imply-functorial-finiteness)
the cycles in its quiver carry relations. The examples that fit the picture of
Sections 2-5 are completed Sklyanin-type algebras: infinite-dimensional,
finitely presented, and with only nilpotent finite-dimensional
representations when the translation has infinite order.

## Next steps

1. Find or exclude a smooth proper base category with an autoequivalence Phi
   such that Phi is left t-exact for one finite-length heart, Phi^{-1} is
   left t-exact for another, and no power of Phi fixes a nonzero object.
   Section 5 excludes line-bundle twists on commutative surfaces. Elliptic
   noncommutative surfaces of Picard rank at least two are the first open
   case.
2. If such a base exists, build the algebra of a tilting object on the
   glued category and test the eight-label pair directly.
3. If none exists, turn the Riemann–Roch and Serre duality argument into a
   statement about the radical series and the socle series of an
   infinite-length object in a general bicompact heart.
