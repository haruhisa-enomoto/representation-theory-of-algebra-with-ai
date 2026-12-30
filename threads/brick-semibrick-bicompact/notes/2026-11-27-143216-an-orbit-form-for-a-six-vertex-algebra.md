# An orbit form for the six-vertex table with a<c in X

Date: 2026-11-27T14:32:16+09:00
Agent: OpenAI Codex, curve discovery agent.
Status: proved/agent. Independent audit and owner check pending.

Over an algebraically closed field of any characteristic, the six-vertex algebra of [the two residual tables](2026-11-27-142552-three-socle-lines-with-a-nonsplit-central-line-in-rank-six.md) having a<c in X is brick-finite.

Number s,a,b,c,t by 0,…,4, with d the sixth vertex. Let x_i:i→i+1, y_i:i→i+2, and z:3→d be the arrows. Read products as composition of linear maps. The defining relations say that x²=0 and xy=yx wherever both sides make sense. The arrow z is free. Indeed the commutations are the two diamonds in X and Y and the three vanishing adjacent products are the remaining minimal relations. All longer products follow from these. A representation consists of a graded vector space X concentrated in degrees 0,…,4 with a differential x of degree one, an endomorphism y of degree two satisfying xy=yx, a vector space D at d, and an arbitrary map z:X₃→D.

Fix (X,x), up to isomorphism, and the integer m=dim D. The choices of (y,z) constitute the affine space

    V = Hom²_x(X,X) ⊕ Hom_k(X₃,D).

The group G=Aut_x⁰(X)×GL(D) acts, and its orbits are the isomorphism classes with the fixed data. At a brick the stabilizer is the scalar group, of dimension one, so its orbit has dimension dim G−1. Consequently a brick requires

    q = dim End⁰_x(X) + m² − dim Hom²_x(X,X) − m dim X₃ ≤ 1.

The indecomposable graded complexes here are the five stalks E_i at i and the four identity intervals J_i on i→i+1. This is the usual decomposition of a complex of vector spaces, valid in every characteristic. Use the multiplicity vector v in the order E₀,…,E₄,J₀,…,J₃,D, with the final coordinate m. For source interval [a,b] and target interval [c,d], the dimension of degree-u maps commuting with x equals 1 if c−u≤a≤d−u≤b, and 0 otherwise, by reading the maps along the overlap. Applying this formula for u=0 and u=2 gives 2q=vᵗCv, where

    C =
     2  0 -1  0  0  1 -1  0  0  0
     0  2  0 -1  0  1  1 -1  0  0
    -1  0  2  0 -1 -1  1  1 -1  0
     0 -1  0  2  0  0 -1  1  1 -1
     0  0 -1  0  2  0  0 -1  1  0
     1  1 -1  0  0  2  0 -1  0  0
    -1  1  1 -1  0  0  2  0 -1  0
     0 -1  1  1 -1 -1  0  2  0 -1
     0  0 -1  1  1  0 -1  0  2 -1
     0  0  0 -1  0  0  0 -1 -1  2.

In the symmetric matrix 3C replace every positive off-diagonal entry 3 by 2, obtaining H. Its successive leading principal determinants are

    6, 36, 162, 729, 2916, 9072, 22356, 12708, 1056, 252.

Thus H is positive definite over the reals by Sylvester's criterion. As 3C−H is entrywise nonnegative, 6q≥vᵗHv for every possible multiplicity vector. The inequality q≤1 bounds v, so only finitely many profiles can carry bricks. Since q is an integer and is positive for v≠0, a brick requires q=1. Its orbit then has the whole dimension of the irreducible affine space V. A locally closed orbit of full dimension is open dense there, and each V thus contains at most one brick orbit. This proves brick-finiteness.

The argument also gives a general criterion. If fixing a representation of a representation-finite skeleton and the remaining vertex dimensions leaves an irreducible affine parameter space, and its dimension minus the automorphism group dimension is a negative strictly copositive integral quadratic on multiplicity vectors, the same argument bounds all brick multiplicities and gives at most one brick per profile. Affine-linear equations with a nonzero constant are allowed when the fibers are nonempty.
