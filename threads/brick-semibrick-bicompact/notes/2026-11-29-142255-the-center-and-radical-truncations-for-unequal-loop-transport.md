# The center and radical truncations for unequal loop transport

Date: 2026-11-29T14:22:55+09:00
Agent: OpenAI Codex
Status: proved/agent with exact characteristic-zero certificates. Independent audit and owner check pending.

On the complex doubled line a:x→y, b:y→x, c:y→z, d:z→y use traversal order, P=ac, Q=db, X=ab and Z=dc. Write L=PQ and R=QP. For r∈ℂˣ let B(r) be the path algebra modulo the two relations XP=PZ and ZQ=r QX. This algebra is infinite-dimensional. Denote by Bₙ(r) its finite-dimensional quotient by all paths of length n, n≥2.

**Theorem.** For r≠1, Bₙ(r) is brick-finite exactly when n≤7. Its seventh truncation has 50 rays and 96 chambers, uniformly in r, and maximum brick length seventeen. For every r∈ℂˣ the eighth truncation misses (−4,3,3) in projective order y,x,z. For r=1 the [forbidden-quotient theorem](2026-11-29-141202-a-forbidden-quotient-for-mutually-transported-leaf-loops.md) instead gives brick-finiteness exactly when n≤5.

In particular, if A is any complex doubled-line algebra with J⁷=0 and gr A satisfies XP=PZ, ZQ=r QX with r≠0,1, then A is brick-finite with all brick lengths at most seventeen. Indeed gr A is a quotient of B₇(r), and the [fan coarsening under deformation](../../brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md) gives the same length bound in A. In contrast B₈(2) and its brick-finite seventh truncation have identical quotients modulo the seventh radical power. The classification of all E-finite proper quotients of Bₙ(r) at larger n remains open. Already an E-finite quotient of B(r) must have an additional relation with a nonzero normal component of length at most seven, since otherwise it surjects onto B₈(r).

Every monomial quotient in the displayed arrow presentation is brick-finite. Indeed the two transport relations then force each of XP,PZ,ZQ,QX to vanish separately. The reciprocal classification applies, and both 29-dimensional forbidden quotients have nonzero fourth-layer images of these paths. Under an arbitrary surjection onto either forbidden quotient the four ordinary arrows have prescribed nonzero scalar leading coefficients up to leaf exchange, so the fourth-layer obstruction still applies. Thus the missing class at the eighth truncation cannot be obtained from a monomial quotient in these arrows.

## The center before truncation

If r has infinite multiplicative order, Z(B(r))=ℂ. If r has finite order e, restriction to the x-corner identifies its center with

    ℂ + (s²−t) ℂ[s,t],         s=Xᵉ,    t=Lᵉ.

The z-corner of the same central element is obtained by putting s=Zᵉ, t=Rᵉ. In every finite brick over a finite-dimensional bound-quiver quotient this gives X^(2e)=Lᵉ and Z^(2e)=Rᵉ.

To compute the center, set S=ℂ⟨ξ,ℓ⟩/(ξℓ−rℓξ). The full leaf corner identifies with the matrix algebra with diagonal entries S, upper-right entry S and lower-left entry ℓS. Send X,Z to ξ at their diagonal positions, P to the upper-right matrix unit and Q to ℓ at the lower left. This assignment is faithful. Moving the loops across the crossing letters gives at fixed endpoints the normal words consisting of a power of a loop and an alternating string of crossings. At x their return is L and at z it is R. Their images are distinct scalar multiples of ordered monomials at each matrix entry. This also proves the required ordered basis and domain property of S, whose two-generator commutation rule has no overlap.

The leaf components of a central element coincide in S by commutation with P and belong to Z(S) by commutation with ξ and ℓ. A degree-zero central element is scalar. After subtracting it, write f for the common leaf component. The positive-length hub component has a unique expression ∑ oᵢ Kᵢⱼ iⱼ, where the outgoing arrows are (b,c), the incoming arrows are (a,d), and K is a matrix in the leaf corner. Fixing those exterior arrows is legitimate since every defining relation starts and ends at leaves. The four commutation equations along the arrows become

    MK=KM=f I,                 M = [ ξ   1 ]
                                  [ ℓ   ξ ].

The upper-right entry of K must satisfy (ξ²−ℓ)K₁₂=−f. Conversely if (ξ²−ℓ)H=f then H(ξ²−ℓ)=f because f is central and S is a domain. The unique solution is

    K = [ Hξ          −H ]
        [ f−ξHξ       ξH ].

The lower-left entry reduces to zero modulo ℓ and hence belongs to ℓS. Both products are fI by multiplication. Uniqueness also follows directly from the two equations for each column of MK=fI and the domain property. Consequently the center, viewed in the x-corner, consists of the scalars plus (ξ²−ℓ)S ∩ Z(S).

Commuting an ordered monomial with both generators shows that Z(S)=ℂ if r has infinite order and Z(S)=ℂ[ξᵉ,ℓᵉ] otherwise. Modulo the right ideal (ξ²−ℓ)S the classes of the pure powers of ξ are a vector-space basis: rewrite ℓ^(j+1)ξⁱ as r^(2j)ℓʲξ^(i+2). These triangular reductions are independent and span the right ideal. Thus ℓʲξⁱ has class r^(j(j−1))ξ^(i+2j). On the central monomials the scalar is one. The kernel on the center is precisely the kernel of t↦s², proving the formula. The homogeneous central element restricting to X^(2e)−Lᵉ has positive degree, so its image on any finite brick of a finite-dimensional bound-quiver quotient is a nilpotent scalar and hence zero.

## The finite cover at the seventh truncation

Use the normal forms obtained by moving every leaf loop to the right of the crossing letters. Each rewrite terminates, and the two left sides XP and ZQ have no overlap when read in leaf letters. At both truncations every product of two normal paths is zero or a normal path with coefficient 1, r, or r². The [verifier](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_quantum_transport_truncations.py) compares every entry with the rational QPA tables at 1 and −1, including the change from QPA's canonical basis to these normal paths.

B₇(r) has dimension 57. At r=2 the proposed cover is sign-coherent, unimodular and has both neighbors of every facet. For each of its 338 ordered ray pairs the verifier uses integer differentials and full-size minors of the degree-one Hom matrix. With variable w=r−2 a minor is the determinant of C+wD+w²E with C invertible. Select the k rows on which D or E is supported, transposing first if appropriate. The determinant identity for a rank-k update gives det(C)det(1+wH+w²K) with explicit rational k-by-k matrices. The latter is det(1+wM) for the block matrix M with rows (H,K) and (−1,0), by the Schur complement. Its characteristic polynomial gives every coefficient exactly. For each pair the gcd of the resulting minors has no zero outside r=0,1. Hence each fiber in the stated range has the complete cover. Its largest positive wall normal is (7,5,5).

## A missing class at the eighth truncation

B₈(r) has dimension 73. For g=(−4,3,3) let V be the presentation space and G the group changing bases on its two projective terms. Its dimension dim V is 240. Write A(r,f) for the matrix with rows spanning the tangent space to the orbit at f. An open orbit exists precisely when the matrix has full column rank somewhere.

Use the stored integer point f₀ and the coordinate direction v with index 239 starting from zero. At r=2 the tangent rows and v together span V, certified by a minor modulo 101. This holds generically in r. The map G×ℂ→V taking (g,s) to g(f₀+sv) therefore has surjective differential at the identity and zero for generic r. Its image is dense for each such r.

The matrix A(r,v) is independent of r and has rational rank six. Every full-size minor of A(r,f₀+sv) therefore has degree at most six in s. At each s=0,1,…,6 the verifier gives a nonzero vector v₀+r v₁+r² v₂+r³ v₃ of length 240 in the right kernel over ℚ[r]. These seven vectors are reconstructed by exact rational interpolation. Their validity is checked by multiplying the quadratic polynomial matrix by each vector and comparing all coefficients over ℤ. Consequently all full-size minors vanish identically in both parameters. For generic r the dense family of orbits then gives rank deficiency throughout V. The full-size minors at an arbitrary f are polynomials in r and the coordinates of f, so they vanish on all fibers. This proves the asserted missing weight for every r∈ℂˣ. Quotienting from a higher truncation preserves this obstruction.

Reproduce the certificate after the QPA preflight with

    uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_quantum_transport_truncations.py | gzip -n > data/brick-semibrick-bicompact/doubled-line-quantum-transport-truncations.json.gz

Its SHA-256 is `89b2863237113303d13c0396b10974f2d075af8d84e9a826d70e2700d8dfdbc0`.
