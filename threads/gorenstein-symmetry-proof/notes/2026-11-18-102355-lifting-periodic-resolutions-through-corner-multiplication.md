# Lifting a periodic resolution through corner multiplication

Date: 2026-11-18T10:23:55+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let A be basic over a field, 1=e+f with f primitive and e≠0, B=eAe,
N=eAf on the left over B and M=fAe on the right. Write b for the
right little finitistic dimension of B and assume b<∞. Multiplication
defines a right B-map

    θ: M → Hom_left-B(N,B),     θ(y)(x)=xy.

Suppose N is periodic with a projective period p≥2, and θ is a
split epimorphism of right B-modules. Then the right finitistic
dimension of A is at most b+p+2. An actual period of one may be
repeated to use p=2. This bound allows nonzero Tor_j^B(M,N) in
every positive degree.

There is a less restrictive pairing test over the dual numbers
B=k[ε]/(ε²). Put

    V=ker(ε:N→N)/εN,    U=ker(−·ε:M→M)/Mε.

For x and y representing classes in V and U, write xy=γ(x,y)ε.
If U→Hom_k(V,k) given by γ is onto, the right finitistic dimension
of A is at most five. The bound is four if N has no free summand.
In particular these conditions suffice for the implication from
finite left to finite right self-injective dimension. The opposite
calculation gives the other finitistic bound if V→Hom_k(U,k) is
onto as well.

## A bounded projective complex supported at f

Suppose X is a bounded complex of finite left A-projectives in
degrees −l through zero, with eX exact and H^*(X)≠0. Put
−h=inf H^*(X). Every cohomology module is supported at f, so the
bottom one contains a left simple of type f. For any finite right
A-module Y of finite pd d, either its minimal projective resolution
lies in add(eA), giving d≤b, or there is a last term containing
fA, in some degree r. The spectral sequence

    E_1^(−i,q)=P_i(Y)⊗_A H^q(X) ⇒ H^(q−i)(Y⊗_A^L X)

has a nonzero surviving class in position (−r,−h). The socle in a
coordinate fA is killed by the first, radical, differential. There
is no column to its left and every later outgoing differential lands
below the bottom row. Since X itself is a finite projective complex,
Y⊗_A^L X has no cohomology below −l. Thus r+h≤l. Beyond r, restriction
to e of the remaining resolution gives d≤r+1+b. This proves

    right finitistic dimension of A ≤ b+l+1−h.                     (1)

It is the bottom-degree argument of the
[corner bound](2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md)
with a chosen projective complex replacing the multiplication cone.

## A lift natural in the projective target

Take an exact period

    0 → N → U_(p−1) → ⋯ → U_0 → N → 0

by finite left B-projectives U_i. Replace the U_i by Ae⊗_B U_i
and both copies of N by Af. The internal maps are induced from B.
The last map into Af lifts by induction and restriction adjunction.
For the first map, restriction to e gives

    Hom_A(Af,Ae⊗_B U_i) → Hom_B(N,U_i).

Under finite projective duality this is θ⊗_B U_i from M⊗_B U_i to
Hom_B(N,B)⊗_B U_i. A right B-section of θ gives compatible lifts
for every projective target and for maps between such targets.
Consequently the lifted first map has zero composite with the next
map, since the composite in the period is zero. At the other end a
map out of Ae⊗_B U_i is determined by restriction to e, so the last
composite is zero too. Taking p≥2 ensures that the map following the
first lift has projective B-target.

The resulting complex X restricts to the exact period on e. Its
degree-zero cokernel is nonzero because every map from add(Ae) to
Af has image in the radical of Af. Its width is l=p+1, giving the
asserted bound by (1).

## Free summands over the dual numbers

Now assume B=k[ε]/(ε²). Products of elements from the two cross
spaces lie in rad B=kε, since e and f are different primitive
idempotents. Multiplying such products by ε gives zero, so γ
is well defined on V×U. Write N=B^a⊕k^m with free generators
u_1,…,u_a and trivial generators x_1,…,x_m. The x_i give a basis
of V. The surjectivity hypothesis gives y_1,…,y_m in M satisfying

    y_i ε=0,       x_j y_i=δ_ji ε.

For each free generator u_t, subtract a linear combination of the
x_j so that u_t y_i=0 for every i. This change preserves the chosen
free complement and the decomposition up to the resulting isomorphism.
Using right multiplication for maps between left projectives, form

    (Ae)^a → Af → (Ae)^m → (Ae)^(m+a) → Af.

The first map uses the u_t, the second uses the y_i, the third
multiplies the first m coordinates by ε with zero in the last a
coordinates, and the fourth uses the x_i followed by the u_t.
The respective composites vanish by u_t y_i=0, y_i ε=0 and
ε x_i=0. On restriction to e this becomes an exact sequence:
the first image is the free part of N, the second image is
(εB)^m, and the third image is the kernel of the final epimorphism
onto N. The terminal cokernel over A again surjects onto the simple
top of Af. Thus l=4 and b=0. If a=0 the leftmost term is absent
and l=3. This proves the two numerical bounds.

For instance take fAf=k[z]/(z^s), s≥2, and let M=N=k with both
corner actions given by residue. For fixed generators put xy=ε
and yx=z^(s−1), with x in N and y in M. These two pairings satisfy
Morita-context associativity since ε and z^(s−1) annihilate both
cross modules. The stable pairing is perfect. Yet
Tor_j^B(M,N)=k for every j≥1, as is seen from the resolution by
multiplication by ε. In particular the uniform Tor hypothesis of the
multiplication-cone bound fails already at Y=A. The lifted complex
still supplies a bound. The construction also permits an arbitrary
opposite local corner when the stated cross actions and pairing exist.

## Canonical implications

Claim 89 records the periodic lift and the dual-numbers pairing test.
In the latter case a counterexample oriented with finite left regular
injective dimension needs a nonzero left kernel of γ. The argument
does not control that kernel for an arbitrary multiplication pairing.
