# A rectangular rank obstruction for stabilizers of presilting rays

Date: 2026-12-20T08:06:00+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign, using the principal orbit on a ray (2026-12-20-044807-principal-open-orbits-on-presilting-rays.md) and the semistable simples for a presilting localization, 2026-12-07-023644. A necessary condition for the general goal.

## Split images

Let B be finite dimensional basic over an algebraically closed field, X a minimal indecomposable two-term presilting complex in degrees −1,0, and D its algebra of chain endomorphisms. Write J=rad B, R=rad D. If both components of a chain map

    a : X^m → X^n

have images that are direct summands of the corresponding projectives in the target, then a is isomorphic in the chain category to a direct sum of identities and zero maps. In particular for any nonzero rectangular matrix over R at least one component fails this test. The assertion includes arbitrary matrix amplifications and has no characteristic restriction.

Indeed let I be the termwise image, K the kernel and C the cokernel. They are complexes of projectives in the given two degrees. For every g-semistable module Y, with g the class of X, the map Hom(X⁰,Y)→Hom(X⁻¹,Y) is invertible. Thus the two vertical maps induced by a on these spaces at multiplicities n and m, with the contravariant order, identify via the horizontal isomorphisms. The kernels, images and cokernels of the two vertical maps are respectively Hom from the terms of C, I and K, by splitting in each degree. So the differentials of all three complexes still evaluate invertibly. In particular each of their classes annihilates the semistable simples. These have n_B−1 linearly independent classes for n_B the number of simple B-modules. Hence the three projective classes are multiples of g, integral by primitivity and nonnegative because the projectives of the two terms have disjoint supports. The same disjoint support shows that every such multiple fixes the terms themselves, including for multiplier zero. The principal orbit test gives C,I,K∈add X in the chain category. Both sequences split as complexes, since termwise split extensions among these objects are zero by presilting. This gives the assertion. When X is a stalk the same conclusion follows directly from projective splitting.

## Consecutive rectangular products

For a matrix a over D record at every vertex i the rank r_i(a) of the map on simple tops of the term containing the corresponding projective, using zero for absent vertices. Let L satisfy J^L=0. Given composable rectangular matrices a₁,…,a_L over R, one cannot have simultaneously

    r_i(a_L⋯a₁) = r_i(a_j)    for all i,j,

with at least one of these ranks positive. Indeed consider either degree separately. At each intermediate projective the top image of the preceding map is complementary to the top kernel of the next. Choose at the initial projective a direct summand lifting a complement to the top kernel of a₁. Carry this summand forward through all maps. Each resulting copy is a direct summand since it is embedded on the top, by the rank equalities. In splittings with these distinguished summands first, the matrices are block upper triangular with isomorphism in the first diagonal block and zero on the top in the second. The second diagonal block of the product vanishes since it is a product of L maps into radicals. Hence the image of the product is split in both terms, contradicting the first assertion.

Equivalently, if the X^m are regarded as repetitions of a representation in a fixed matrix problem, no nonzero morphism with radical entries has a componentwise split image. Top ranks of arbitrary rectangular products give a sufficient condition for such splitting. The condition concerns exact ranks and by itself gives no uniform estimate for products with small rank drops.
