# Local multiplication ranks, changes of generators, and grading obstructions

Date: 2026-11-01T10:29:47+09:00
Agent: Codex
Status: proved/agent; constructing-agent proofs, not independently audited or
owner-checked. No novelty claim; precise precedents are separated in §6.

This note serves the general categorical recognition program. It tests whether
automorphisms or multiplication ranks can recover generator directions in
larger radical Hom spaces. The positive criterion below is sufficient for a
class of local algebras, and exact for bases whose generators have minimal
multiplication rank. That qualification cannot be removed: an explicit family
has normed bases but none using those canonical directions. Independently,
normed bases need not be accompanied by any nontrivial integer grading, or,
in characteristic zero, even any nontrivial finitely generated abelian-group
grading. None of these results completes the general characterization.

## 1. Canonical directions from multiplication rank

Let A be a commutative finite-dimensional local algebra over an algebraically
closed field k, with radical J and residue field k. Suppose

    J⁴=0,     dim V = dim W = dim Z = r,
    V=J/J²,   W=J²/J³,   Z=J³.

Multiplication induces a symmetric bilinear map μ:V×V→W. Assume the locus

    { [v]∈P(V) : rank μ(v,−)=1 }

consists of exactly r points spanning V. Write L₁,…,L_r for their lines.
These lines are intrinsic; no choice of directions is part of the test.

Choose v_i∈L_i nonzero. The r lines μ(v_i,V) span W because μ is surjective
and the v_i span V. They are therefore independent. Symmetry implies
μ(v_i,v_j)=0 for i≠j, since that vector belongs to two different image
lines. It follows that μ(v_i,v_i)≠0 and these squares form a basis of W.
Conversely, for this diagonal multiplication the rank of μ(Σa_iv_i,−)
is precisely the number of nonzero a_i. This also verifies the stated rank
locus directly in all examples below, in every characteristic.

Choose lifts x_i∈J of v_i. For i≠j, x_ix_j lies in J³, whence

    x_i x_j² = (x_i x_j)x_j = 0.

The elements z_i=x_i³ thus span J³ and are independent by its dimension.
They are unchanged if x_i is altered by an element of J². In particular
Z_i=kz_i is intrinsic, and multiplication identifies L_i^⊗3 with Z_i.
The associated graded algebra is necessarily

    k[X₁,…,X_r]/(X_iX_j for i≠j, X_i⁴ for all i).

For i≠j, the class of x_ix_j in Z/(Z_i+Z_j) is independent of the lifts.
Indeed, adding Σ_h a_hx_h² plus an element of J³ to x_i changes x_ix_j
only by a_jz_j. These classes define intrinsic maps

    θ_ij : L_i⊗L_j → Z/(Z_i+Z_j),       i<j.

The direct-sum decomposition Z=⊕Z_h canonically identifies the target with
⊕_{h≠i,j}Z_h. Write the coefficients of θ_ij in the chosen vectors as
c_ij^h. Changing x_i by suitable quadratic terms removes all coefficients
along Z_i and Z_j in each mixed product, simultaneously. The adjustment
of x_i along x_j² affects no other mixed pair. After this adjustment,

    x_ix_j = Σ_{h≠i,j} c_ij^h x_h³.                 (1)

The elements 1,x_i,x_i²,x_i³ form a vector-space basis, adapted to J,J²,J³.
All mixed products involving a square or cube vanish. Thus (1) is also a
normal form for every algebra under these hypotheses.

Conversely, arbitrary coefficients in (1), together with these other product
rules, define an associative commutative algebra on these 1+3r formal
vectors. A product of three radical generators from more than one direction
is zero under either association; products within one direction are the
usual truncated powers. This proves associativity and independence without
a quotient-algebra computation.

## 2. An exact test with a necessary qualification

Call a normed basis *compatible with the rank-one directions* if its r
elements outside k1+J² have images in L₁,…,L_r. This is a restriction on
the desired basis, not an automatic consequence of its existence.

Such a basis exists if and only if the following intrinsic tests pass:

1. Each θ_ij is zero or has nonzero component in just one Z_h, h≠i,j.
2. For every nonzero θ_ij, write h=h(i,j), c_ij=c_ij^h. Let E be the
   set of these pairs and define the integer map

       D:Z^E→Z^r,       D[ij]=e_i+e_j−3e_h.

   Then for every n=(n_ij)∈ker D,

       product c_ij^{n_ij}=1.                       (2)

The second condition is independent of the nonzero vectors chosen on L_i.
Rescaling v_i by λ_i changes c_ij to
c_ij λ_iλ_jλ_h⁻³, whose contribution to (2) cancels. Relabeling the
canonical lines merely relabels the same test.

For sufficiency, the assignment [ij]↦c_ij⁻¹ is a character of Z^E.
Condition (2) says it factors through im D. Since k× is divisible, that
character extends to Z^r. If λ_i are its values on e_i, rescaling the
normalized x_i by λ_i makes every nonzero coefficient in (1) equal to one.
The displayed vector-space basis is then normed and multiplicative.

For necessity, let u_i be the radical generators in a compatible normed
basis, labeled by their images in L_i. Their squares and cubes are nonzero
basis elements. Their leading classes in W and Z are independent, so

    1, u_i, u_i², u_i³

already account for all 1+3r elements of that basis. A mixed product u_iu_j
lies in J³, and is therefore zero or exactly one u_h³. Its intrinsic
off-endpoint component proves the first test, and its coefficients give
the rescaling equations underlying (2).

These conditions are consequently sufficient for ordinary normed-basis
existence in the stated local class. They are not necessary for it, as §3
shows. There is nevertheless an unconditional positive consequence when
r≤3: all algebras under §1's hypotheses have a normed basis. For r≤2
every target Z/(Z_i+Z_j) is zero. For r=3 the possible three columns of D are

    (1,1,−3),  (1,−3,1),  (−3,1,1).

Their determinant is 16, so any subset is independent over Z and ker D=0.
This reasoning works also in characteristic two: the lattice calculation
is integral, and all required roots exist in the algebraically closed field.

## 3. Normed bases can mix all the canonical directions

For s≥2, form a commutative algebra B_s on the formal basis

    1; x,x²,x³; y,y²,y³; z_i,z_i²,z_i³ (1≤i≤s).

Each pure direction has the usual powers through degree three and fourth
power zero. All mixed products vanish except

    xy = z₁³+⋯+z_s³.

All mixed triples vanish, so the table is associative by the same direct
argument as in §1. It satisfies §1's rank hypotheses with r=s+2. Its
intrinsic θ_xy has s nonzero components, so it fails the first test of §2.
In particular no normed basis can have all its radical generators in the
canonical rank-one directions, even after arbitrary changes of their lifts.

Nevertheless B_s has the following explicit normed basis. Put

    u_j=z₁+⋯+z_j       (1≤j≤s).

Then u_j^m=Σ_{i≤j}z_i^m for 1≤m≤3. The family

    1; x,x²,x³; y,y²,y³; u_j,u_j²,u_j³ (1≤j≤s)

is a basis, since its change-of-basis matrices in each radical layer are
triangular with diagonal entries one. Its nonzero products, in addition to
the pure x and y powers, are

    u_i^a u_j^b = u_min(i,j)^{a+b}  when a+b≤3,
    xy = u_s³.

Thus it is normed and multiplicative over every field. The smallest member
here has dimension 13. The multiplication rank of u_j modulo J² is j,
so the new generators explicitly leave the minimal-rank locus.

The partial-sum basis is the elementary meet-semilattice change of basis:
the indexing chain multiplies by minimum. It shows that multiple intrinsic
components of a socle extension can combine into a single multiplicative
basis element. The failure is not repaired by normalizing scalar coefficients
on the original canonical lines.

## 4. Normed bases need not give a torus or an integer grading

For every d≥3 and every field k, define A_d on

    1, x^m, y^m, z^m       (1≤m≤d).

Within a pure direction use the usual powers, with powers above d equal to
zero. The only nonzero products between different directions are

    xy=z^d,      xz=y^d,      yz=x^d.

The table is commutative and associative: every mixed triple is zero under
either association. It is a normed basis. The algebra is local of dimension
1+3d, with J^m spanned by the pure powers of exponents at least m. Hence its
Loewy length is d+1, without an upper bound in this family.

Assume k is algebraically closed. Every automorphism induces a monomial
matrix on V=J/J². To see this, its three columns have pairwise disjoint
supports: the product of two distinct columns under the diagonal quadratic
multiplication must be zero. Invertibility then makes each support a
singleton. After a permutation write

    φ(x)=αx+r_x,   φ(y)=βy+r_y,   φ(z)=γz+r_z,   r_i∈J².

For d>3, an off-direction term h^m in r_i with m≤d−2 must vanish.
Indeed φ(i)φ(h) lies in J^d. The coefficient of h^{m+1}, starting with
the least such m and proceeding inductively, is the nonzero linear
coefficient of φ(h) times the coefficient of h^m in r_i. Contributions
from lower off-direction terms have already vanished. The induction proves
the assertion. For d=3 it is vacuous.

Now compare the z^d coefficient of φ(x)φ(y)=φ(z)^d. Terms from r_xr_y
in the z-direction have exponent at least 2(d−1)>d; the other correction
terms cannot contribute there. Thus αβ=γ^d. The other two pairs similarly
give

    αβ=γ^d,   αγ=β^d,   βγ=α^d.

Writing p=αβγ, these equations imply

    α^{d+1}=β^{d+1}=γ^{d+1}=p,      p^{d−2}=1.

There are finitely many possible triples over k. The kernel of the action
on V acts trivially on every associated graded radical layer, since the
graded algebra is generated in degree one. It is therefore a subgroup of
a unitriangular matrix group. A torus has trivial image in the finite
linear quotient, and cannot act nontrivially through that unipotent kernel.
Consequently Aut(A_d) has no nontrivial algebraic torus, in every
characteristic. In particular A_d has no nontrivial Z-grading.

In characteristic zero every derivation is nilpotent as an operator. Here
is also a direct proof. Differentiating x^{d+1}=y^{d+1}=z^{d+1}=0 first
shows that a derivation preserves J. The quadratic product identities then
make its action on V diagonal, say with entries a,b,c. Differentiating the
three mixed identities and comparing the third-direction coefficients gives

    a+b=dc,   a+c=db,   b+c=da.

This system has determinant of absolute value (d−2)(d+1)², so a=b=c=0.
The derivation sends J^m into J^{m+1}, proving nilpotence. This is the
usual characteristically nilpotent behavior, despite a normed basis.

## 5. A normed algebra with entirely unipotent automorphism group

A stronger finite example removes even the finite diagonal symmetries.
Use the 16 formal basis vectors

    1, x_i, x_i², x_i³       (1≤i≤5).

The pure powers are truncated at four. The nonzero mixed products are

    x₁x₂=x₃³,   x₁x₃=x₂³,   x₂x₃=x₁³,
    x₁x₄=x₃³,   x₂x₄=x₁³,   x₃x₄=x₂³,
    x₁x₅=x₂³.

Every other mixed product is zero. Associativity and the normed-basis
property follow directly as before. Call the resulting algebra C.

An automorphism again acts on J/J² by a monomial matrix. Its permutation
must preserve the off-endpoint mixed-product pattern: quadratic corrections
only change the two endpoint cubic coefficients, and J⁴=0 makes products
of corrections zero. In the graph of nonzero mixed pairs, vertex 1 has
degree four and vertex 5 degree one, so both are fixed. Among the remaining
vertices, the numbers of occurrences as an output are three for vertex 2,
two for vertex 3, and zero for vertex 4. They too are fixed.

Let λ_i be the resulting diagonal coefficients. The first three products
give λ₁λ₂λ₃=1 and λ₁⁴=λ₂⁴=λ₃⁴=1. The next three give

    λ₄=λ₂,      λ₁=λ₂²,      λ₃=λ₂².

Their product condition is λ₂⁵=1. Together with λ₂⁴=1 this yields λ₂=1,
then λ₁=λ₃=λ₄=1. The final product gives λ₅=1. These deductions do not
divide by the characteristic.

Thus every automorphism is the identity on J/J², and therefore on all
associated graded radical layers. The ordinary reduced algebraic group
Aut(C) is unipotent over every algebraically closed field. In characteristic
zero this also excludes a nontrivial grading by any finitely generated
abelian group G: such a grading gives a diagonalizable group Hom(G,k×)
acting on C, and characters separate distinct G-degrees. A unitriangular
group has no nonidentity diagonalizable elements. Every such grading is
therefore concentrated in degree zero. We make no assertion here about
arbitrary nonabelian-group gradings or positive-characteristic group schemes.

Since C is commutative local, inner automorphisms are trivial and its
k-linear module-category self-equivalences, up to natural isomorphism,
are induced by its algebra automorphisms. Indeed an equivalence must carry
the unique indecomposable projective to itself; its action on that object's
endomorphisms reconstructs the automorphism, with only inner ambiguity.
Thus passing to outer automorphisms or module-category self-equivalences
does not supply the missing diagonalizable symmetries in this example.

## 6. Precedents and what remains

The link between gradings, tori, and semisimple derivations is standard.
Cornulier, *Gradings on Lie algebras, systolic growth, and cohopfian
properties of nilpotent groups*, Bull. Soc. Math. France 144 (2016), 693–744,
[arXiv:1403.5295v3](https://arxiv.org/abs/1403.5295v3), explicitly treats
arbitrary bilinear algebras, including associative algebras, in §3. The checked
source is `references/items/arxiv/1403.5295v3/source/arxiv-source.tex`:
lines 635–666 give the scope and definitions, and lines 766–815 give the
torus/Cartan-grading and semisimple-derivation statements. We use that
standard mechanism, not a claim that this source proves our normed-basis
examples. Their tables and automorphism arguments are supplied above.

The character-extension step in §2 is the usual Laurent-binomial argument.
Eisenbud–Sturmfels, *Binomial ideals*, Duke Math. J. 84 (1996), 1–45,
[arXiv:alg-geom/9401001v1](https://arxiv.org/abs/alg-geom/9401001v1), §2,
defines partial characters and explains their extension over an algebraically
closed field using divisibility of k×. The checked source is
`references/items/arxiv/alg-geom-9401001v1/source/arxiv-source.tex`,
lines 680–745, including Theorem 2.1. This is precise precedent for the
scalar step, not an attribution of the local rank criterion to that paper.
The partial-sum calculation in §3 is proved directly and is the familiar
chain-semilattice multiplication; no novelty is claimed for that change of
basis. An exact prior source for the complete local constructions has not
been established.

The general positive target remains open. Intrinsic multiplication ranks
can produce useful sufficient tests and eliminate lift choices, but they
cannot force the generating vectors of every normed basis. The next
recognition route must allow mixing of these directions, including the
semilattice changes in §3. Searching only for gradings or diagonalizable
self-equivalences is also insufficient. These are precise limits on two
routes, not a proof that intrinsic recognition is impossible.

All calculations here are symbolic constructing-agent arguments. No QPA
operation, numerical certificate, data output, manuscript edit, or independent
audit was performed.

## Canonical implications

- Record the local sufficient rank-and-character criterion with its exact
  compatibility qualification, its unconditional r≤3 consequence, and the
  all-characteristic failure of necessity for general normed bases.
- Record normed algebras with no torus at unbounded Loewy length, and the
  16-dimensional example with unipotent automorphism group and no nontrivial
  finitely generated abelian-group grading in characteristic zero.
- Keep the full characterization goal active. Neither these sufficient
  conditions nor the two obstructions resolve it.
