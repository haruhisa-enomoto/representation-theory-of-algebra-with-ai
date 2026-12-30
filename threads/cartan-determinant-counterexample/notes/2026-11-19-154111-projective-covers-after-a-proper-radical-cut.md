# Cutting the radical inside a finite host

Date: 2026-11-19T15:41:11+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

## The cover with a proper conductor

Let B⊂A be finite-dimensional basic algebras sharing a full set of
primitive idempotents. Assume I=rad B is a two-sided ideal of A
contained in J=rad A, B∩J=I, and B/I=∏K_j embeds componentwise in
A/J=∏D_j. The residue division algebras need not split inside A.
For a finite right A-module M let P=P_A(M) be its minimal projective
cover, and put

    T_I(M) = Ω_A(M) ∩ PI = ker(PI→MI),
    c_j(M) = [top_B(res M):S_j^B] − [top_A M:S_j^A].

Both quantities are additive on direct sums. They are invariant up
to isomorphism under choice of minimal cover. Each c_j is nonnegative:
the multiplicity of old top at j is multiplied by dim_(K_j)D_j on
restriction, and MJ/MI contributes the remaining new top. Then

    Ω_B(res M) ≅ res(T_I(M) ⊕ ⊕_j (e_j I)^{c_j(M)}).             (1)

Indeed extend a minimal B-cover map from ⊕ e_jB to a map from the
corresponding ⊕ e_jA by using the same generating vectors. Its
A-kernel is the direct sum of Ω_A M and c_j(M) redundant e_jA
projectives, after an A-projective change of coordinates. The
B-kernel lies in the radical of its cover, which is exactly the
sum of e_jI in that A-cover. Since I is a two-sided ideal this sum
is a characteristic submodule under A-projective coordinate changes:
it is the product of the A-cover with I. Intersecting yields exactly
(1). In particular B-syzygies after the first step on a simple are
again restrictions of finite A-modules, starting with Ω_B S_i^B=e_i I.
It is important to retain the intersection with PI in (1).

## Two finite graph tests

First suppose A is a finite-dimensional split monomial path algebra
over a field D, I is spanned by paths, and B has the chosen vertex
subfields K_j of D and radical I. The proof uses ordinary path bases,
so no assumption on gldim A is necessary. Use as states the finitely
many nonzero principal right ideals pA for nontrivial normal paths
p. The summands of e_iI are the uA on prefix-minimal surviving paths
u that start at i and belong to I. These supply all initial states.

For p ending at v the minimal A-cover is e_v A→pA. Its T_I summands
are precisely uA for the prefix-minimal paths u starting at v with
u∈I and pu=0 in A. Indeed that set of normal paths spans the kernel
on e_v I, is closed under extension by surviving words, and its
prefix-minimal members have disjoint sets of extensions. The
multiplicity [top_B res(pA):S_j^B] equals [D:K_j] times the number
of normal continuations w (including the empty continuation) such
that pw≠0, w∉I and w ends at j: (pA)I=pI and path concatenation
is injective on the surviving words for a fixed p. Subtract one at
j=v to obtain c_j(pA). Add the corresponding multiplicities of all
initial uA at j. This gives the exact next-syzygy matrix on states.
The B global dimension is finite exactly when the directed graph
reachable from the initial states is acyclic. A cycle propagates an
actual nonzero summand arbitrarily often. In the acyclic case the
longest directed paths bound all minimal resolutions. Distinct paths
giving isomorphic modules can be retained as separate states in this
test because (1) describes an actual direct sum at every step.

There is also a finite test for nonmonomial A when all iterates T_I
terminate with a uniform bound d on the nonzero initial modules e_i I.
Compute T_I^r(e_i I) for each i until zero, and draw i→j when
c_j(T_I^r(e_i I))>0 at a computed step and e_jI≠0. Only these
arrows restart the process in (1); all uninterrupted T_I portions
terminate by hypothesis. Consequently gldim B is finite exactly when
this finite graph is acyclic. One sufficient homological hypothesis
for the bound is that A has finite global dimension d and every
submodule of any finite sum of copies of A/I has A-projective
dimension at most one. Namely the image of Ω_A M in P/PI is such
a submodule (P/PI is a direct summand of a finite sum of A/I), and
its kernel is T_I(M). Hence whenever pd_A M>0,

    pd_A T_I(M) ≤ max(pd_A M−1,0),

and T_I(P)=0 for projective P. The T_I-portion lasts at most d+1
steps before zero. In particular the hypothesis on submodules holds
if pd_A(A/I)≤1 and gldim A≤2, by applying the projective-dimension
inequality to a submodule and its quotient. It also holds if
pd_A(A/I)≤1 and gldim(A/I)≤1: every quotient in question has
A-projective dimension ≤2 by resolving it over A/I.

## A sign-preserving cut that eliminates the original returning module

Take a cubic field extension D/K (for example F_3(t^(1/3))/F_3(t)).
Over D use the three-cycle a:0→1, b:1→2, c:2→0, with single relation
abc=0. The maximal paths at the three vertices have lengths 2,4,3:
they are ab, bcab and cab. In the host A, bA≅e_2A, cA≅e_0A
and Ω_A(aA)=bcA≅e_0A, by the indicated path bases. Thus gldim
A=2. Restrict only vertex 0 to K, keeping D at vertices 1 and 2.

First retain the full radical. The smaller algebra B_0 has Cartan
[[1,1,1],[3,2,2],[3,1,2]], determinant −1. Its indecomposable
M=res(aA) has top at the unrestricted vertex 1 and basis a,ab over
D. Its first syzygy is res(bcA)≅res(e_0A). The common-radical
cover then gives Ω² M≅M²: the two redundant copies at vertex 0
contribute two copies of res(e_0J)=M.

Now cut out only the D-line of the tangent arrow a, retaining b,c
and every previously surviving path of length at least two. Their
span I is a two-sided A-ideal, the radical of
B=K e_0 ⊕ D e_1 ⊕ D e_2 ⊕ I. Its Cartan equals

    [[1,0,1],[3,2,2],[3,1,2]],     det=−1.

The radical at 0 is e_0I=D ab=S_2^B; at 1 it is e_1I=bA≅P_2^B
since multiplication by b identifies the entire B-projective e_2 B
with bA by the path list. At 2 it is e_2I=cA. For M=res(aA) the
arrow b still generates ab, so the B-cover has just the one
unrestricted source at vertex 1 and kernel bcA≅cA. In particular
Ω_B M≅Ω_B S_2^B≅res(cA).

Over A, cA≅e_0 A. The new top of res(e_0A) has three copies at
vertex 0 and one further copy at vertex 1, because a has been removed
and ab still lies in I. Thus T_I(e_0A)=0, the redundant multiplicities
are two and one respectively, and (1) gives

    Ω_B² M ≅ Ω_B² S_2^B ≅ (S_2^B)² ⊕ P_2^B.

The old module M is absent from every positive syzygy of M. The only
possible additional case is the common first-syzygy module res(cA)
(or its copies). In cA the vertex-2 space on cab has dimension one
over D. A direct summand M would occupy that whole space and have no
vertex-0 component. The complementary summand would then contain the
whole vertex-0 space cD but no vertex-2 space, contrary to c·ab=cab
and the injective action on its nonzero coefficient vectors. By
Krull–Schmidt the same holds in finite direct sums of these modules.
The cut therefore eliminates the old recurrence while preserving the
negative determinant; the new simple S_2 instead supplies an infinite
resolution.

## Rigidity of the preceding four-level host

Use the [degree-four host and its restriction](2026-11-19-151154-a-negative-residue-restriction-of-a-host-of-global-dimension-four.md).

For comparison, in the previous four-level split host X<y<c<r with
dim_D X=3, restrict vertex 1 from D to degree-three K as before.
No proper two-sided conductor I⊊J can yield determinant −1. This
includes conductors without a monomial basis. Write a,b,c',d for
the four D-dimensions of the Peirce blocks of I in row order. The
new determinant is (1+3a)(1+d)−3bc'. Since d≤1 and d≡1 mod 3
is required, d=1 and the path yc belongs to I. Thus I also contains
the three independent paths Xycr in the first diagonal. The remaining
equation is bc'=2a+1. The old bottom-left dimension is three; hence
c' is either one or three. If c'=1 then a≥3 forces b≥7, the full
upper-right space. That space contains X and c, whose left and
right continuations force the entire old ten-dimensional first
diagonal radical, contradicting b=2a+1≤7. If c'=3 then both y
and r lie in I, again forcing all ten first-diagonal radical paths.
The equation now forces b=7, hence I=J. Replacing the host above
was necessary for a proper two-sided cut at this particular sign.
