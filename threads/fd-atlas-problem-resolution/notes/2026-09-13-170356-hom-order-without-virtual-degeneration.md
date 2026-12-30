# Hom order without virtual degeneration

Date: 2026-09-13T17:03:56+09:00
Agent: /root
Status: proved/agent; not owner-checked

## Exact conclusion

FDA23-066 (the frozen Atlas Question 15.8) has a negative answer.
There is a 53-dimensional complex algebra A and finite left A-modules
M,N, both of dimension 1164, such that

    dim Hom_A(M,X) ≤ dim Hom_A(N,X) for every finite left A-module X,

but M⊕Z does not degenerate to N⊕Z for any finite left A-module Z.
Their dimension vector is (43,44,131,301,301,172,172).

The construction below uses right modules over a bound-quiver algebra Λ;
take A=Λ^op to obtain the stated left modules. All module presentations
are defined over Q and then extended to C. The Hom inequality holds over
every field. The nondegeneration proof here is over C.

This is a proof with explicit finite presentations, not an inference from
a bounded Hom screen.

## 1. The algebra and module presentations

Path products are in traversal order. The old quiver has six vertices
B,O,Tp,To,Sp,So and eight arrows:

| Arrow | Source | Target |
|---|---|---|
| f,g | B | O |
| qp | O | Tp |
| qo | O | To |
| jp | Sp | Tp |
| pp | Tp | Sp |
| jo | So | To |
| po | To | So |

Impose the monomial relations

    f qp = g qo = jp pp = jo po = 0.

Adjoin a new source * and one arrow b_i:*→i for each old vertex i.
There are no further relations. Denote the resulting algebra by Λ.
The old algebra has respectively 6,8,6,4,2 surviving paths of lengths
0,1,2,3,4, and no longer paths, hence dimension 26. Every path starting
at * is either its trivial path or uniquely b_i followed by an old path
starting at i. Thus dim Λ=1+2·26=53. In particular the relations are
admissible and Λ is finite dimensional.

Write P_i=e_iΛ. For an old vertex j let L_j be the reduced path basis
of e_*Λe_j and m_j=|L_j|. In old-vertex order,

    (m_B,m_O,m_Tp,m_To,m_Sp,m_So)=(1,3,7,7,4,4).

Define the following right modules by projective presentations:

    D_j = coker(P_j → P_*^{m_j}),       v ↦ (ℓv)_{ℓ∈L_j};
    D_a = coker(P_j → P_i ⊕ P_*^{m_j}), v ↦ (av,(ℓv)_{ℓ∈L_j})

for each old vertex j and each old arrow a:i→j. All these maps are
injective: the component indexed by b_j is v↦b_jv, and prepending b_j
to surviving old paths starting at j is injective. The notation D_j
is indexed by a vertex, whereas D_a is indexed by an arrow.

The endpoints are

    M = P_B ⊕ P_O ⊕ P_*^26 ⊕ D_O ⊕ D_Tp ⊕ D_To,
    N = D_f ⊕ D_g ⊕ D_qp ⊕ D_qo ⊕ D_jp ⊕ D_pp
        ⊕ D_jo ⊕ D_po ⊕ D_B.

The projective dimension vectors, in vertex order *,B,O,Tp,To,Sp,So,
are the rows of

    P_* : 1 1 3 7 7 4 4
    P_B : 0 1 2 2 2 1 1
    P_O : 0 0 1 2 2 1 1
    P_Tp: 0 0 0 2 0 1 0
    P_To: 0 0 0 0 2 0 1
    P_Sp: 0 0 0 1 0 1 0
    P_So: 0 0 0 0 1 0 1.

Since the presentation maps are injective, subtraction of these vectors
gives dimvec M=dimvec N=(43,44,131,301,301,172,172), with total 1164.
For an additional scalar check, the dimensions of D_f,D_g,D_qp,D_qo,
D_jp,D_pp,D_jo,D_po,D_B are 83,83,193,193,188,109,188,109,18.
The other summands of M have dimensions 9,7,26·27,74,186,186.

## 2. The universal Hom inequality

Fix any finite right Λ-module X. Write x_i=dim X_i. For every old
vertex j, let W_j⊆X_j be the sum of the images of the paths in L_j,
and put t_j=dim W_j. The W_j form an old-quiver subrepresentation:
appending an old arrow to a path from * produces another path from *
or zero. Therefore Y_j=X_j/W_j defines a representation Y of the old
bound quiver.

For an old arrow a:i→j put

    s_a = dim(im X_a + W_j).

Applying Hom_Λ(-,X) to the defining presentations gives

    dim Hom(D_j,X) = m_j x_* − t_j,
    dim Hom(D_a,X) = x_i + m_j x_* − s_a.

Indeed these Hom spaces are precisely the kernels of, respectively,
the path map X_*^{m_j}→X_j and the map
X_i⊕X_*^{m_j}→X_j with components X_a and all the path maps.
Consequently the specified endpoint sums give the exact identity

    dim Hom(N,X) − dim Hom(M,X)
      = Σ_old i dim Y_i − Σ_old a rank Y_a.                 (1)

For clarity, the coefficient of x_* cancels because
Σ_old a m_target(a)=42 and 42+1−26−3−7−7=0.
The remaining expression before passing to Y is
Σ_old i x_i − Σ_old a s_a −t_B+t_O+t_Tp+t_To.
This equals the right side of (1), since
rank Y_a=s_a−t_target(a).

The four relations give four complexes of finite vector spaces:

    0 → Y_B  --f-->  Y_O  --qp--> Y_Tp → 0,
    0 → Y_B  --g-->  Y_O  --qo--> Y_To → 0,
    0 → Y_Sp --jp--> Y_Tp --pp--> Y_Sp → 0,
    0 → Y_So --jo--> Y_To --po--> Y_So → 0.

For any complex 0→U→V→W→0, the sum of the dimensions of its
three homology spaces is dim U+dim V+dim W minus twice the sum
of the two map ranks. In the displayed four complexes each old
vertex occurs twice and each arrow occurs once. Hence twice (1)
is the sum of all twelve homology dimensions. It is nonnegative.
This proves the required Hom inequalities for every X, over every
field. Division by two takes place in the integers, not in the field.

## 3. A necessary condition for virtual degeneration

Let E be a smooth projective complex curve and let T be a representation
of Λ by coherent O_E-modules. For a finite right Λ-module U define
L(U)=Hom_Λ(U,T), the coherent sheaf of representation homomorphisms.
Concretely it is the kernel of the arrow-compatibility map

    ⊕_i U_i^*⊗_C T_i → ⊕_{a:i→j} U_i^*⊗_C T_j.

It is an additive contravariant left exact functor. Left exactness
can be checked on stalks by ordinary Hom into the stalk representation;
coherence follows from the displayed finite kernel construction.

Write φ(U)=[L(U)] in K_0(coh E). If V degenerates to W, the
Riedtmann–Zwara exact-sequence theorem gives a finite module H and

    0 → H → H⊕V → W → 0.

Applying L and adjoining the cokernel C gives an exact sequence

    0 → L(W) → L(H)⊕L(V) → L(H) → C → 0.

Thus φ(W)−φ(V)=[C], the class of an actual coherent sheaf.
If M⊕Z degenerates to N⊕Z, additivity cancels φ(Z) and yields

    φ(N)−φ(M) is the class of an actual coherent sheaf.       (2)

No exactness or flatness assumption on the sheaves T_i is needed:
the argument uses only contravariant left exactness and its cokernel.
The Riedtmann–Zwara implication used here is recorded in
Smalø–Valenta, *Finitely presented functors and degenerations*,
Comm. Algebra 34 (2006), Section 2, printed p. 1864,
DOI 10.1080/00927870500542838; see also the
[previous exact-certificate audit](2026-09-10-200439-virtual-degeneration-certificates-and-constructibility.md).
The proof does not require the converse functor criterion or a
cancellation theorem for repeated direct sums.

## 4. The elliptic-curve obstruction

Take the smooth projective completion E of

    y²=x(x−1)(x+1)

over C. Let o be its point at infinity and p=(0,0). The rational
function x has divisor 2p−2o. The line bundle O_E(p−o) is nontrivial:
otherwise there would be a nonconstant rational function with one
simple pole, giving a degree-one map E→P¹ and contradicting genus one.

Define a coherent-sheaf representation T of Λ as follows:

    T_* = 0,
    T_B = O_E(−2o),   T_O = O_E,
    T_Tp = O_{2p},    T_To = O_{2o},
    T_Sp = k(p),      T_So = k(o).

The arrow f is multiplication by x, viewed as
O_E(−2o)→O_E, and g is the usual inclusion.
Their images are O_E(−2p) and O_E(−2o), respectively.
The maps qp,qo are the corresponding quotient maps.
The maps jp,jo are inclusions of the length-one socles into the
length-two structure sheaves O_{2p},O_{2o}; pp,po are the residue
projections. Thus all four complexes from Section 2, evaluated in T,
are short exact sequences. In particular all four defining relations
hold. The six arrows from * act by zero.

Since L(P_i)=T_i, the projective presentations immediately give

    L(D_j)=0                     for every old vertex j,
    L(D_a)=ker(T_i --a--> T_j)    for every old arrow a:i→j.

Here the vanishing T_*=0 makes every framing component zero.
The eight kernels, in arrow order f,g,qp,qo,jp,pp,jo,po, are

    0, 0, O_E(−2o), O_E(−2o), 0, k(p), 0, k(o).

It follows that

    φ(N)−φ(M)
      = [O_E(−2o)]−[O_E]+[k(p)]+[k(o)]
      = [k(p)]−[k(o)].                                      (3)

The second equality follows from
0→O_E(−2o)→O_E→O_{2o}→0 and the length-two filtration of O_{2o}.

The class on the right of (3) has rank zero and degree zero.
An actual coherent sheaf on a smooth projective curve with rank
zero is a torsion sheaf, whose degree is its nonnegative length.
If its degree is also zero, it is the zero sheaf.

But (3) is not zero in K_0(coh E). The determinant homomorphism
K_0(coh E)→Pic(E) sends [k(p)]−[k(o)] to O_E(p−o), which is
nontrivial. One can define the determinant using finite locally free
resolutions; its additivity and det k(q)=O_E(q) follow from
0→O_E(−q)→O_E→k(q)→0. Equivalently, on a curve one combines
the determinant of the locally free quotient with the divisor of
the torsion subsheaf. The standard determinant construction is
also recorded in the [Stacks Project, Tag 0FJW](https://stacks.math.columbia.edu/tag/0FJW).

Therefore (3) cannot be the class of an actual coherent sheaf,
contradicting (2). This excludes every stabilizer Z and proves
the asserted refutation of FDA23-066.

## 5. Verification and scope audit

The [QPA verifier](../../../experiments/fd-atlas-problem-resolution/verify_elliptic_hom_obstruction.py)
reconstructs the algebra, all 14 projective presentations and their
cokernels over Q. It verifies that all presentation maps are injective,
that the endpoints have the stated equal dimension vectors, and that
the outgoing Hom inequalities hold for all seven simples and all seven
indecomposable injectives. The injective tests give equality at each
vertex. The symbolic argument in Section 2, not these 14 tests,
establishes the universal Hom inequality.

The machine-readable certificate
records the quiver, relations, projective columns in QPA's reduced path
basis, all summands, dimensions, and individual Hom checks.
The [computation record](../../../results/fd-atlas-problem-resolution/2026-09-13-elliptic-hom-obstruction.md)
gives exact commands and software provenance. Reconstruction and
certificate verification both completed.

The load-bearing checks are separate: finite dimensionality and equality
of endpoint dimensions follow from injective presentations and path
counts; the Hom inequality is an integer homology identity for arbitrary
modules; nondegeneration uses a contravariant left exact functor and
a nonzero rank-zero, degree-zero K_0 class. Right Λ-modules are exactly
left Λ^op-modules, so no change of the Atlas hypotheses is involved.

The proof is an agent proof. It has not been owner-checked or subjected
to an independent-agent proof audit.

## Canonical implications

FDA23-066 is refuted by an agent proof. The standalone resolution
campaign has reached its exact target. The frozen Atlas catalog now has
12 resolved statements out of 70, leaving 58 nonclosed entries.
This result belongs to the standalone campaign; the separate union's
historical allocation and resolution totals are not changed.
