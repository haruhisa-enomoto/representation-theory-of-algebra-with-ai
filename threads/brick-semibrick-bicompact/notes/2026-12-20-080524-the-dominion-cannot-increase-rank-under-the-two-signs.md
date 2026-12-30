# The dominion cannot raise the number of simples under the two signs

Date: 2026-12-20T08:05:24+09:00
Agent: Codex, geometry discovery agent in the 20261219 team.
Status: proved/agent, pending owner check.

Work over algebraically closed k. All algebras and modules are
finite-dimensional, modules on the left unless indicated.
Let B⊂S be a unital algebra inclusion with

    Z=S/B∈t,      D Z∈f                                     (1)

where (t,f) is a torsion pair on B-mod, D is k-duality and the
second condition uses the right B-module structure on Z. Put

    H=Dom(B,S)={s∈S:s⊗1=1⊗s in S⊗_B S}.

Then the number of simples of H is at most that of S. If ordinary
restriction S→B induces an isomorphism on G₀, so do both
intermediate restrictions S→H and H→B. In particular this applies
at every genuine stage in F and at every late operator algebra in
2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md, with their respective signs. We do not assume
that H/B itself satisfies (1).

The ingredients are the mixing of lists from 2026-12-13-051201,
the dominion descriptions in 2026-12-13-043804 and
2026-12-16-135248, and rigidity in a space of representations with
fixed diagonals.

## Removing a square-zero ideal

Let U=t({}_B S), R=D(f quotient of {}_B D(S_B)). These are
two-sided ideals. In fact the torsion radical of any S-module X
is an S-submodule, since the image of S⊗_B tX→X is tX by
Z⊗_B tX=0. The opposite argument applies to right modules.
Put L=S/U and P=S/R. Thus L∈f and DP∈t. In particular RU=0
by R⊗_B U=0.

Write Ω=ker(S⊗_B S→S) for the kernel of multiplication. The map

    δ:S→Ω,        s↦s⊗1−1⊗s

is surjective. Indeed Z⊗_B Z=0, so S⊗_B S is the sum of the
two copies of S. Thus Ω as B-bimodule is a quotient of Z,
whence RΩ=0=ΩU by the same tensor tests.

The image of H in P×L is

    H'={(p,l) : p⊗1=1⊗l in P⊗_B L}.                          (2)

In fact any such pair gives the same two classes in
P⊗_S L=S/(R+U), hence comes from s∈S. Then δ(s) lies in the
sum of the images of R⊗_B S and S⊗_B U in S⊗_B S. These
images consist of tensors r⊗1 and 1⊗u respectively, by RΩ=0=ΩU.
Multiplication forces u=−r, so s−r∈H lifts the pair. The kernel
of H→H' is contained in R∩U and has square zero.

## Rigid summands

Consider G=L⊕DP and Γ=End_B G. This has diagonal blocks
Λ=Lᵒᵖ and Π=Pᵒᵖ. Indeed every B-map between S-modules with
source in t or with target in f is S-linear by (1), using the
deviation map Z⊗_B X→Y. There is just one off-diagonal block
W=Hom_B(L,DP), a Π-Λ-bimodule. The left Γ-module G has diagonal
modules the projective regular Λ-module L and the injective
Π-module DP, joined by W⊗_Λ L→DP via evaluation.

One has

    End_Γ G=H',          Extⁱ_Γ(G,G)=0  for i>0.              (3)

Indeed apply Hom_Γ(−,G) to the exact sequence

    0→(0,W⊗_Λ L)→(L,W⊗_Λ L)⊕(0,DP)→G→0

using the identity structure map on the middle first summand.
That summand is projective. Higher extensions from modules with
first component zero vanish against G by injectivity of DP over
Π, using projective resolutions with first component zero.
The computation therefore reduces to kernel and cokernel of

    P⊕L→Hom_Π(W⊗_Λ L,DP),     (p,l)↦(w⊗x↦p w(x)−w(lx)).

Evaluating x=1 and then at 1∈P identifies the target with
DW=P⊗_B L, and the displayed map with p⊗1−1⊗l. This is
surjective by Z⊗_B Z=0, giving (2) and (3).

Any two objects of add G having identical diagonal multiplicities
are isomorphic. Here we use multiplicities of the indecomposable
projectives over Λ and injectives over Π. With the
diagonal modules fixed to L₀ and Y₀ the structure maps form
the affine space Hom_Π(W⊗_Λ L₀,Y₀). The group
Aut_Λ(L₀)×Aut_Π(Y₀) acts by change of bases. Every object
of add G has an open orbit there. Indeed any structure map d
gives a self-extension by using two copies of the diagonal modules
and putting d in the upper off-diagonal position in the structure
matrix. By (3) this extension splits, so d belongs to the tangent
image for change of bases. Thus the orbit has full dimension.
Two such orbits in the same affine space must coincide.

Consequently the vectors of diagonal multiplicities of the
pairwise nonisomorphic indecomposable summands of G are
linearly independent over ℚ, by clearing denominators, separating
the two signs of a dependence and using Krull–Schmidt. Each vector
has one coordinate for each L-simple and one for each P-simple.
All S-simples occur in at least one list since RU=0. For a
summand cut out by an idempotent (p,l)∈H', the two modules are
lL and pDP=D(Pp) as right modules on the respective sides.
Their multiplicities at a left simple are the ranks of l and p
acting on that simple. On the simples of S/(R+U) these agree
by (2). Hence the vectors lie in a space of dimension precisely
the number of S-simples. This bounds the rank of End_Γ G and
therefore of H by the same number.

Finally the isomorphism on G₀ in the additional hypothesis factors
through G₀(H). All three free abelian groups have equal rank
by the bound and this factorization. Thus both factors are
isomorphisms.
