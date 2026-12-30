# The one-loop corner and the first additional cycle

Date: 2026-12-03T10:02:28+09:00
Agent: /root/dg

Status: proved/agent, unaudited. Let A be a split basic finite-dimensional algebra of finite global dimension, let f be one primitive vertex, and put e=1−f and R=eAe. Suppose J=rad R satisfies J²=0 and its quiver has exactly one loop x, a single arrow at a vertex l. The arrows between different vertices may have arbitrary multiplicities. Write S=R/J, U=fAe, W=eAf, and Q=A//e on the remaining vertex, in homological conventions. Then k[t] on a degree-one generator, with zero differential, maps to Q injectively on homology. If all oriented closed paths of R are powers of x, this map is a quasi-isomorphism, and det C(A)=1. More generally the shortest additional oriented cycle determines the first homology of Q outside the polynomial generator, as calculated below.

## The degree-one relation has nonzero powers of every order

The ordinary no-loop theorem gives H₀(Q)=A/AeA=k. The degree-one group K=H₁(Q) is the kernel of U⊗_R W→rad(fAf). It has dimension one by the [idempotent comparison](2026-12-03-093611-one-vertex-complement-of-a-loopless-radical-square-zero-corner.md), since HH₁(Q)=H₁(Q) and the kernel of HH₀(R)→HH₀(A) is exactly kx. We record explicitly why the generator has a nonzero reverse trace at l. The balanced tensor F=U⊗_R W maps linearly to HH₀(R) by u⊗w↦[wu]. It is well defined by cyclicity, including when u,w have differing sites, and kills commutators under the associative product (u⊗w)(v⊗z)=u(wv)⊗z. The vanishing of [x] in HH₀(A) expresses (x,0) modulo internal R-commutators as matched opposite components of commutators of crossing maps, with forward components summing to an internal commutator sum at f. All such f-commutators lift to commutators in F because the image of F is the entire radical and the residue is scalar. Subtracting these lifts gives an element g∈K whose reverse trace is x. We normalize g by this condition.

Write P=U/UJ and B=W/JW. At each vertex i the top tensor of g is hᵢ∈Pᵢ⊗Bᵢ=Hom(Bᵢ*,Pᵢ). Reverse multiplication takes B_l⊗P_l into kx; let M:P_l→B_l* be its scalar coefficient. This product uses tops, since every reverse product lies in J and J²=0. The l-loop coordinate of the reverse trace of g is tr(h_l M)=1.

Adjoin contracting homotopies for the vertices of e and normalize over S. In homological degree n≥1 the corner at f has the bar string space U⊗_S J^{⊗_S(n−1)}⊗_S W. At degree one the differential is multiplication U⊗_S W→fAf. At higher degrees the two outer actions are its only possibly nonzero terms, since J²=0. A product concatenates two strings and inserts the reverse product of their adjacent end factors in J. This is the usual bar model for idempotent deletion, equivalently obtained from the unnormalized strings by removing degeneracies with an interior identity. Choose any degree-one cycle lifting g and send t to this cycle. The resulting dg algebra map k[t]→Q uses the associative graded polynomial algebra on one odd generator, with t² allowed.

Project a degree-n bar string to its outer top factors and its interior component corresponding to x⊗⋯⊗x. Every boundary has zero projection, since the outer differential lands in UJ or JW. The image of the nth power of the chosen cycle is (h_l M)^{n−1}h_l, up to the harmless single sign fixed by the convention for concatenating strings. If zero, it would imply (h_l M)^n=0, contradicting tr(h_l M)=1. This proves injectivity on homology in all degrees, including positive characteristic.

## Hochschild chains and the first degree of surplus

We use a general comparison. Let T=k[t] as above, let T→Q be a dg algebra map which injects on homology and H₀(Q)=k. Write d for the first degree in which the injection is not surjective, if it exists, and c=dim H_d(Q)−1. Then

    dim HH_d(Q)=dim HH_d(T)+c.

To see this, take a linear contraction of Q onto H(Q) with representatives containing the actual dg subalgebra T. This is possible because the T classes are independent from all boundaries; the contracting homotopy can be zero on the chosen representatives. Transfer yields a strictly unital minimal A∞ model in which T is strict and all higher products vanish on T alone. In the normalized Hochschild complex, a bar contribution has total degree equal to the internal sum plus bar length. Beyond the complex of T, the only new chains through degree d+1 are unsuspended coefficients of degrees d or d+1 and a scalar with one suspended new degree-d class. The unsuspended terms have zero differential by minimality, and the last differential is a commutator with a scalar and is zero. Consequently all d-degree surplus classes contribute separately to HH_d. This argument also applies at d=1.

For the square-zero algebra R use relative Hochschild chains over the split vertex algebra S. In positive degree j their two summands have bases the closable sequences of j arrows with a vertex coefficient and the cyclically composable sequences of j+1 arrows with radical coefficient. The sole differential from the former is the signed difference of two endpoint rotations in the latter one degree lower. Thus if the only closed paths are the powers of x, this group agrees in every positive degree with HH_j(k[x]/x²). The bimodule sequence for the free algebra on t computes HH_i(T) by graded-commutator coinvariants of words of length i together with cyclic invariants of words of length i−1. The same signed rotation maps compute HH_{i−1}(k[x]/x²), for all i≥2, including characteristic two. More explicitly, on tensors of d degree-one letters the relevant operator is 1−(−1)^{d−1}rotation in each description. Localization gives HH_i(Q)≅HH_{i−1}(R) for i≥2. Therefore the first surplus cannot occur. We have Q≃T.

The simple k over T has a two-term free dg resolution: multiplication by t embeds the free ideal generated in internal degree one, and the cone contributes a second free generator in homological degree two. Thus Ext_Q(k,k) is one-dimensional in degrees zero and two only. Restriction along the homological epimorphism A→Q identifies this with Ext_A(S_f,S_f) (the full derived quotient is equivalent to its f-corner). Therefore (C_A⁻¹)_{ff}=2. Ordering R by its strongly connected components gives diagonal Cartan blocks (1) except for (2) at l, so det C_R=2. The cofactor formula now gives det C_A=1.

## Shortest additional oriented cycles

Assume there is a closed path not supported entirely on x, and let g≥2 be the minimum length of such a path. Let c_j count cyclic rotation orbits of length-j paths using at least one arrow different from x. Through lengths g and g+1 these nonpure words have full rotation orbit (a shorter period would provide a shorter nonpure closed path). Distinct parallel arrows count separately. Each such cyclic orbit contributes one dimension to the coinvariants and one to the invariants in the relative Hochschild complex of R: the product of the g or g+1 rotation signs is always +1 on an orbit of full length. It follows that

    H_i(Q)=k·tⁱ  for 1≤i<g,             dim H_g(Q)=1+c_g.

Indeed localization and the first-surplus comparison force equality through degree g−1. At degree g the only extra relative-Hochschild contribution is the radical-coefficient orbit of length g. Since the relative dimensions up to degree g are already fixed, the same comparison forces precisely these c_g additional homology classes.

There is one more constraint. Choose a complement L of k·t^g in H_g(Q) and let r be the rank of the span of the graded commutators [t,L] in H_{g+1}(Q) modulo the ordinary boundaries from T in that same coefficient slot, i.e. modulo the span of [t^a,t^b] with a+b=g+1. Then

    dim H_{g+1}(Q)=1+c_{g+1}+r,        0≤r≤c_g.

Through total degree g+1 the new chains relative to T consist of the new unsuspended coefficient terms and k[L] at degree g+1. Boundaries from total degree g+2 contribute [t,L] to the coefficient slot; this includes both possible positions of the bar. No boundary can hit k[L] involving a surplus input, since doing so would require that input and a further positive input in a length-two bar, of total degree at least g+3. Higher multiplications on T vanish. Thus the Hochschild dimension difference in degree g+1 is (dim H_{g+1}(Q)−1)+c_g−r. The normalized complex for R gives the corresponding difference c_{g+1}+c_g, proving the equality.

These formulas give integer path constraints on the arms. Let V=ker(P⊗_S J→UJ), W'=ker(J⊗_S B→JW) with dimension vectors v,w respectively, and let B_J be the adjacency matrix of J in tensor order. Since the simple syzygies over R are semisimple, continued projective covers give, for j≥3,

    H_j(Q)=Tor^R_{j−1}(U,W)≅V⊗_S J^{⊗_S(j−3)}⊗_S W'.

In particular dim H_j=vB_J^{j−3}w. Both v_l and w_l are nonzero: the nonzero all-loop projection of t³ belongs to the all-l outer-syzygy component in V⊗_S W' in the degree-three top bar model. Equivalently the relations g·U=0 and W·g=0 force images of h_l M and its opposite along the l-loop into these kernel coordinates, and their traces are nonzero. In the case with no other cycles all the scalars vB_J^j w equal one; in particular v_l=w_l=1 and no additional directed syzygy paths contribute. For general R the displayed first surplus relations need only the first two additional cyclic lengths. The sign for arbitrary extra cycles is open here.
