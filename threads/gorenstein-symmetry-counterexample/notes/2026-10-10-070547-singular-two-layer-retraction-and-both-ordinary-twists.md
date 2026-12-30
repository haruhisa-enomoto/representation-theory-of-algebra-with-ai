# A singular two-layer retraction and its actual adjoint detector

Date: 2026-10-10T07:05:47+09:00
Agent: /root; constructing proof by /root/adjoint_construction

Constructing agent: `/root/adjoint_construction`.
Status: `proved/agent`, using the inherited rational Serre modules and
the explicit arrow minors below. No independent audit or owner check.
Field: Q. No new algebra, Hom, or resolution allocation is made.

This is a new ordinary bimodule outside the ideal family of claim68.
Its return factors through a wild hereditary category with three objects,
so the previous Dynkin or Kronecker factor exclusions alone do not decide
it. The actual return and its right adjoint are both conservative. The
complete bridge seed interface then gives two infinite regular dimensions.

## 1. The ordinary endomorphism and nonideal bimodule

Use the fixed A25 presentation, with paper-left arrows a1,...,a4:1→2
and b1,...,b5:2→3. Define the vertex-preserving map rho by

    rho(a1)=a1, rho(a2)=−a1, rho(a3)=0, rho(a4)=a4,
    rho(b1)=rho(b2)=rho(b3)=rho(b4)=0, rho(b5)=b5.          (1)

Every defining quadratic relation maps to zero: the first three contain
only b1,...,b4; the fourth and fifth leave only multiples of b5a3=0
after applying rho; the sixth again contains b1,...,b4; and the seventh
becomes b5(a1−a1). Thus rho is an actual algebra endomorphism. It fixes
its image generators and is idempotent.

Its image S is the path algebra of

    1 ⇉ 2 → 3,

where the parallel arrows are a1,a4 and the final arrow is b5. The
paths b5a1,b5a4 are independent; in fact all four b5a_i are independent
in A. To see the latter directly, take a linear combination of the seven
defining relations supported only on the four b5a_i. Its coefficients
must successively vanish by considering

    b4a3, b2a2, b2a3, b2a4, b4a1, b4a2, b3a4.

These eliminate relation coefficients1,2,3,5,6,4,7, respectively. Thus
the relation space intersects span{b5a1,...,b5a4} trivially. In particular
dim S=3+3+2=8 and S has no relations. The underlying valued graph is
wild, but no representation-type theorem about it is used below.

Write i:S→A for inclusion and pi:A→S for the retraction, so rho=i pi.
Let

    N={}_rho A,         F=D_k N.                          (2)

These are ordinary25-dimensional bimodules. N has its ordinary regular
right action and its left action precomposed with rho. Since N is
right-free, its tensor functor is exactly restriction along rho:

    T=N⊗_A^L−=Res_rho.

This is not a dual-of-ideal bridge: F=D I would imply N≅I as bimodules.
Dimension would force I=A, whereas N has nonzero left annihilator
ker rho and the regular bimodule A does not.

On P=B0^perp the unshifted return is

    U=l Res_rho j.                                        (3)

The ordinary six-vertex bridge of claim67 has return U[4]. The shift
does not change the arguments below.

## 2. An actual arrow detects the exceptional block

The formal dg model of B0=thick(E,F,G) has semisimple part k³ and
radical square zero in degree2. Each vertex restriction is a pure
semisimple augmentation module, as proved in the vertex-detection note
of claim68. A degree-zero natural transformation between two such
restriction modules has no higher minimal components: a component
with n positive-degree radical inputs would raise the pure fiber
degree by n. Hence the actual arrow map b1:e2→e3 on an arbitrary
Y∈B0 is the direct sum of the ordinary maps b1 on E,F,G, tensored
with their three common augmentation complexes.

All three ordinary b1 maps are nonzero:

    b1(E)=[−1,0], b1(F)=[−1],
    b1(G)=[[0,2],[1,0],[0,0],[0,0]].

Over a field, tensoring a nonzero linear map with a nonzero finite
k-complex cannot give the zero morphism in Db(k). Therefore

    Y∈B0 and b1(Y)=0 ⇒ Y=0.                              (4)

Every Res_rho X has b1=0 by(1). If U X=0 for X∈P, then
Res_rho jX∈B0 and(4) forces it to vanish. Restriction along a
vertex-preserving map preserves every vertex complex, so it is
conservative. Thus

    U is conservative.                                   (5)

The argument applies more generally whenever a killed linear combination
of arrows is nonzero on every pure exceptional generator. It is an
actual natural-transformation criterion, not an Euler test.

## 3. Factor the adjoint through the actual hereditary inclusion

Let

    a=i*:Db(A)→Db(S),       b=pi*:Db(S)→Db(A).

Both are ordinary restriction functors, and Res_rho=b a. Their compact
right adjoints are the actual derived coinduction functors. Consequently

    U^R=r a^R b^R j,
    a^R Z=RHom_S(A,Z),       b^R X=RHom_A(S,X).             (6)

No descent of an eventual adjunction test to an arbitrary factor functor
is assumed. Instead we calculate the right orthogonal of a(P) directly.

Let P1,P2,P3 denote the left S-projectives. The left S-module columns
of A have explicit projective decompositions

    A e1=P1⊕P2²⊕P3^9,
    A e2=P2⊕P3^4,
    A e3=P3.                                              (7)

For the first column the two P1 arrow images are a1,a4, the extra P2
generators are a2,a3, and the remaining nine paths supply P3 summands.
The independence proved in section1 makes the b5 maps injective on
these four generators. For the second column P2 is generated by e2
with b5 as its successor, and b1,...,b4 give the four P3 summands.
The final column is immediate. Thus A is projective as a left S-module,
so a^R is ordinary exact coinduction and preserves cohomology.

For Y=a^R Z, with Z any bounded S-complex, (7) gives natural vertex
identifications

    e2Y=Z2⊕Z3^4,         e3Y=Z3.                          (8)

The actual b5 map e2Y→e3Y factors through Z2. It is the arrow map
b5:Z2→Z3 on that summand and zero on Z3^4. Indeed it is induced by
the right-multiplication map A e3→A e2, whose image is precisely the
b5 line inside the P2 summand of(7).

## 4. A small arrow certificate separates coinduction from S_A B0

The inherited exact modules satisfy

    S_A E=M_E[2], S_A F=M_F[2], S_A G=M_G[2],
    dim M_E=(119,50,12), dim M_F=(28,12,3), dim M_G=(6,3,1).

The b5 maps on all three M-modules are surjective. This new statement
has a very small certificate in the existing rational module matrices.
Those saved matrices use source rows and target columns. In their
ninth arrow matrix (b5), the following zero-based row selections,
together with every column, are literal identity matrices:

    M_E: 3,7,9,14,18,22,25,30,35,39,44,49;
    M_F: 3,7,11;
    M_G: 2.

The minors have sizes12,3,1 and determinant1. The replayable program
`experiments/gorenstein-symmetry-counterexample/check_shortcut_serre_arrows.py` checks only these entries in the inherited
archive `data/gorenstein-symmetry-counterexample/liu_shen_higher_serre.zip`,
member `higher_serre_modules.json`. Its SHA256 is
`d011cf6373d12a095bb499984b95c6ef0d89ae886bb13170c589b6012ae2a9bf`,
as recorded by the durable manifest
`results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md`.
It does not reconstruct modules or recheck their Serre interpretation.
Run from the repository root with

    uv run python experiments/gorenstein-symmetry-counterexample/check_shortcut_serre_arrows.py --output data/gorenstein-symmetry-counterexample/shortcut-serre-arrows.json

The checker accepts `--archive` to change the ZIP location and `--verify`
to compare a saved JSON certificate with these literal archived entries.
The [new certificate manifest](../../../results/gorenstein-symmetry-counterexample/shortcut-serre-arrows.md)
records the completed generation and replay check.

The QPA preflight passed for qpa-rust0.1.0 before this bounded probe;
the new certificate itself requires only integer equality of the saved
rational entries. There are no new QPA module calculations.

The common augmentation-module description and the degree argument of
section2 now show that b5 is surjective on the vertex cohomology of
EVERY Y∈S_A B0. Write its three finite common augmentation complexes
as V_E,V_F,V_G. Their unsigned dimensions satisfy

    dim H*(e2Y)−5 dim H*(e3Y)
      =−10 dim H*(V_E)−3 dim H*(V_F)−2 dim H*(V_G).         (9)

This is strictly negative unless Y=0.

Suppose Y=a^R Z also belongs to S_A B0. Surjectivity of b5, combined
with its factorization through Z2 in(8), implies

    dim H*(Z2) ≥ dim H*(Z3),

and then (8) gives dim H*(e2Y)≥5 dim H*(e3Y), contrary to(9) unless
Y=0. Finally a^R is conservative: the retraction pi makes S a direct
summand of A as a left S-module. Therefore

    a^R Z∈S_A B0 ⇒ Z=0.                                  (10)

By adjunction and ker r=S_A B0, (10) is exactly

    a(P)^perp=0.                                          (11)

Only the vanishing of this right orthogonal is used; no unproved
admissibility or generation assertion about thick(a(P)) is required.

## 5. Reverse conservativity and the complete ordinary seeds

If U^R X=0 for X∈P, (6) means that b^RjX is in the right orthogonal
of a(P). It vanishes by(11). But its third vertex is

    e3 b^R jX=RHom_A(S e3,jX)=RHom_A(A e3,jX)=e3 jX.

The source quotient has S e3=A e3 because vertex3 is a sink. The
phantom vertex detector from claim68 makes e3j conservative. Thus
X=0, proving that U^R is conservative.

The complete ordinary bridge has fixed nonzero reverse seed category
r S_A^(-1)(B0). It therefore survives every reverse-return power, so
the LEFT regular dimension is infinite.

For the forward side, `/root/cotilting_construction`'s new endomorphism
calculation identifies the ordered evaluation

    N⊗_A^L DN→DA

with the actual bimodule map

    D rho:{}_rho(DA)_rho→DA.

Its cone Ctilde is nonzero because rho is singular, but e3 Ctilde=0
because rho fixes the one-dimensional column A e3. Vertex detection
on B0 gives l Ctilde≠0. The complete disk seed contains
l(Ctilde⊗_A^L DA), which consequently cannot be zero since DA generates
Perf(A). By(5), this forward seed survives every power too. Thus the
RIGHT regular dimension is infinite.

The use of both ordered evaluation defects and all other complete
seeds remains as in claim67; this proof selects compulsory surviving
seeds rather than replacing the full seed list. The candidate is a
new actual nonideal coupled construction, but it has two infinite
regular dimensions. Neither an unbounded-kernel theorem for arbitrary
wild hereditary factors nor an automatic adjunction-test descent is
used or asserted.

## 6. The opposite, faithful-left twist

Root proposed the materially different ordinary bimodule

    N'=A_rho,       F'=D N'.                               (12)

Its left action is the faithful regular action and its right action is
precomposed with rho. Its tensor functor is derived induction
L=Ind_rho, the LEFT adjoint of R=Res_rho. Therefore its projected
return and actual compact right adjoint are

    U'=l L j,        (U')^R=r R j.                         (13)

This is not the coinduction calculation of(6) with names exchanged.
Use the actual Serre conjugations

    L=S_A^(-1) C S_A,     C=R^R=a^R b^R,
    l S_A^(-1)=S_P^(-1) r.

They give

    U'=S_P^(-1) r a^R b^R S_A j.                          (14)

If U'X=0, (10) applied to Z=b^R S_AjX forces Z=0. Its third vertex
is e3 S_A jX because S e3=A e3. The e3 detector is conservative on
S_A(P) as well: this is another thick subcategory with zero ambient
K0 image, and an object with zero third vertex splits over the
hereditary convex subcategory on1,2 into shifted modules of nonzero
ambient class. Thus S_AjX=0 and X=0. This proves U' conservative.

For the reverse direction, the b1 natural-transformation detector is
also conservative on S_A B0. Indeed b1 is nonzero on each of
M_E,M_F,M_G: the saved matrices have (source-row0,target-column0)
entries2,2,1/3, respectively. The same degree-zero transformation
argument as section2 applies to their common pure shift. These three
entries are included in the replayable certificate program.

If (U')^R X=0, then RjX∈S_A B0, but b1(RjX)=0 by(1). Hence RjX=0,
and vertex-preserving restriction is conservative. Thus X=0.

Both return kernel filtrations are therefore trivial for(12), too.
The nonzero complete reverse seed r S_A^(-1)(B0) survives, proving
the LEFT regular dimension infinite. The existing complete
bounded-mortality transfer makes the two ordinary regular tests
equivalent and therefore proves the RIGHT dimension infinite as well.
This use of the full transfer retains every ordinary forward seed.

Cotilting also supplied a separate direct forward-seed argument for
every proper vertex-preserving retraction in this faithful-left
orientation. Here e1N'=e1A as a right module, so e1 of the actual
evaluation N'⊗_A^L DN'→DA is an isomorphism. Its cone Ctilde' has
e1 Ctilde'=0. It is nevertheless nonzero: dualizing the evaluation
gives the left-regular embedding A→RHom_(Aop)(A_rho,A_rho), while
the right-A-linear endomorphism rho is outside its degree-zero image.
Right-linearity uses rho²=rho; a left multiplication map agreeing
with rho would send1 to1 and hence would be Id, a contradiction.
Thus H^(-1)(Ctilde')≠0. Vertex detection excludes Ctilde'∈B0,
so the complete disk seed is nonzero and survives under U'. This is
cotilting's constructing contribution, not an independent audit here.

In particular, faithful left action does not itself remove this
coinduction obstruction. The degree-zero evaluation for(12) is
surjective, but its derived cone can retain Tor. We have not identified
that cone with its degree-zero quotient or discarded the corresponding
forward seed. The conclusion follows from the actual adjoints(13)–(14),
the surviving reverse seed, and complete bounded transfer.

The new general mechanism is the separation criterion(10): an exact
coinduction image has an arrow factoring through a small vertex space,
whereas the same arrow is surjective on the pure Serre exceptional
fibers and has incompatible positive multiplicities. It controls both
twist orientations without asserting any general bounded-kernel theorem
for arbitrary wild hereditary endofunctors.
