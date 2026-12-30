# An integral numerical adjunction on all finite modules

Date: 2026-12-27T13:49:48+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let A be any Artin algebra. Let C be a contravariantly finite
resolving subcategory of finite left modules with complete hereditary
pair (C,V) and basic core T, the sum of the relative injectives T_j.
Write P_a→S_a for projective covers of the different simples and d_a
for the base length of End(S_a). Write h for the base length of Hom.

The numerical adjunction below is defined on the **entire module
category**. It uses two functions of isomorphism types. Neither a
coefficient field nor a lift to actual functors is assumed.

For each M choose a minimal special precover

    0 → G_M → C_M → M → 0.

Use the [correction b](2026-12-27-130400-integer-matrices-from-presentations-without-functorial-lifts.md)
with b(S_a)=0. Put

    F(M) = C_M ⊕ ⨁ T_j^{b_j(M)},     G(M) = G_M ⊕ ⨁ T_j^{b_j(M)}.

Thus for a short exact sequence in mod A the three corresponding
objects F can be arranged in a conflation in C and the three G in a
conflation in V. Indeed lift the extension of endpoints adding the
redundancies of the endpoints, and use the flag identity for b.
These choices need only be made one sequence at a time.

Choose also a minimal left C-approximation t_X:X→L_X for every X,
available by functorial finiteness. Let N_X be its cokernel and define

    d_a w_a(X) = length im[Hom(L_X,G_{S_a}) → Hom(X,G_{S_a})],
    W(X) = L_X ⊕ ⨁ P_a^{w_a(X)}.

**Theorem.** All w_a(X) are nonnegative integers. Both F and W are
additive on direct sums, have values in C and satisfy

    h(X,F(Y)) = h(W(X),Y)       for all X,Y∈mod A.              (1)

On C one has

    F(Y)=Y⊕⨁ T_j^{b_j(Y)},   W(X)=X⊕⨁ P_a^{h(X,G_{S_a})/d_a}.

Here b_j(Y) is shorthand for b_j on the ambient object Y. These
corrections in add T and add A are additive along conflations of C.

## Proof

The functor Hom(N_X,−) restricted to C is exact. Indeed it is the
kernel of Hom(L_X,−)→Hom(X,−) there, and one can use the dual
[minimal presentation argument](2026-12-27-115259-projective-presentations-of-left-exact-functors.md).
Explicitly take a deflation Y→Z of C and a map L_X→Z killing t_X.
The pullback E→L_X lies in C and receives the map from X with
components t_X,0. This map factors through t_X. The resulting map
L_X→E has composite to L_X fixing t_X, hence invertible. Normalize
by its inverse and project to Y for the desired lift killing t_X.

Consequently every map from N_X to C factors through a projective.
The module N_X has no projective summand, since any epimorphism
N_X→P_a would give a split epimorphism L_X→P_a killing t_X, contrary
to minimality. Thus every map N_X→C_{S_a} has image in G_{S_a},
since it must induce zero on tops. In particular

    h(X,C_{S_a}) = h(L_X,C_{S_a}) − h(N_X,C_{S_a})
                 = h(L_X,S_a) + d_a w_a(X).                   (2)

In the second equality use the precover sequence, the equality
Hom(N_X,G_{S_a})=Hom(N_X,C_{S_a}) under inclusion, and the
definition of w_a(X).

For integrality take the ring of commuting pairs of endomorphisms
of C_{S_a}→S_a. It maps onto End(S_a) by the approximation property.
Any pair inducing a unit on S_a is invertible, by lifting its inverse
and using minimality for the two composites. Thus the ring is local
with the stated division quotient. It is finite over the base and
acts on the image defining d_a w_a(X) by postcomposition on the
kernel G_{S_a}. All composition factors have base length d_a.

For arbitrary Y,

    h(X,F(Y)) − h(L_X,Y) = h(L_X,G(Y)) − h(N_X,F(Y)).

This follows from the approximation X→L_X and the special precover.
The right side is additive along short exact sequences in Y by
orthogonality, exactness proved above and the lifting construction.
Equation (2) determines its values at the simples and proves (1).
Additivity on direct sums follows by minimality of direct sums of
minimal approximations, or by uniqueness of Hom length vectors in
the entire module category. On C both minimal approximations are
identities. The projective correction there is additive by
orthogonality. The other correction is additive because no redundant
summand occurs on lifting a conflation of C by identity presentations.

## Finite lists

Any finite list containing P_a and T_j becomes closed under F,W and
summands after adjoining the summands of its images once. In the
resulting finite Hom matrix H with h(X,Y) in row X and column Y,
and the column multiplicity matrices of F,W,

    H F = Wᵗ H,            tr F − tr W = (p−i)/2,

where p and i count the projective and relative injective types.
Indeed diagonal entries away from C vanish. On C the identity terms
cancel and the two corrections have traces tr G and tr Z in the
[cited formula](2026-12-27-130400-integer-matrices-from-presentations-without-functorial-lifts.md),
respectively. The latter trace uses h(P_a,G_{S_a})/d_a on the
diagonal. Thus a nonsingular such matrix suffices for counting even
over a mixed-characteristic Artin base.

For a vector v in ker H, Fv is supported on C. Its composition class
in mod A vanishes by testing the P rows. On C, b is exact and
b(T^{b(Y)})+b(Y) is determined by the ambient composition class
of Y, as g f j in the cited formula. More directly, for every Y
the exact class [F(Y)] in C is additive on ambient short exact
sequences. Since v has zero ambient class, [Fv]=0 in K₀(C).
Thus b(Fv)=0 and F²v=Fv. Dually W²u=Wu for u in ker Hᵗ.
For clarity one can check the latter without an exact lift of W.
The correction on W u is given coordinatewise by h(Wu,G_{S_a})/d_a
since W u is supported in C. By (1) this equals h(u,F(G_{S_a}))/d_a,
zero since G_{S_a} belongs to V and F on V takes values in add T.
Thus the two kernel actions are idempotent. The resulting corank
bound |p−i|/2 follows by pairing the two quotients. Existence of
a nonsingular closed list in general remains open.
