# Core-quotient adjoints and the behavior of AR triangles

Date: 2026-10-21T06:08:23+09:00
Agent: /root/ar_boundary; higher-K section by /root/nakayama_extension;
integrated by /root
Status: proved/agent, using the cited established inputs; not independently
audited or owner-checked.

The adjoint assertions apply to all Artin algebras. The explicit examples
work over every field. This note gives a conditional counting criterion
and two obstructions to making its hypotheses automatic. It does not
prove PIC or assert that quotient Hom-finiteness alone implies PIC.

## Setup

Let (C,V) be a finite complete hereditary cotorsion pair over A, with
core add T. Use claim 36's notation and conclusions:

    D=D^b(mod A), X=D^b(C), Y=D^b(V), S=K^b(add T), q:D -> D/S.

The categories X,Y,S are full thick subcategories of D. Every morphism
X -> Y factors through S, X intersect Y=S, and D/S has semiorthogonal
components X/S,Y/S, in that order. Also D/X is equivalent to Y/S, and
D/Y is equivalent to X/S. These are inputs from
[the supporting note](2026-10-21-054033-derived-core-quotient-and-singularity-localizations.md).
Claim 22's rank K_0(C)=rank K_0(V)=(s(A)+|T|)/2 is another input.
None of these inputs is independently rechecked here.

## Adjoints force finite resolutions and counting

**Proposition.** If q has a right adjoint, then Y=S and X=D. Thus every
finite module has finite C-resolution dimension and |T|=s(A). If q has
a left adjoint, then X=S and Y=D, giving finite V-coresolutions and the
same count.

For the first assertion S is right admissible. The admissibility
triangle for V_0 in Y has the form

    S_0 -> V_0 -> Z -> S_0[1],    S_0 in S, Z in S^perp.

Its third term is in Y. Every map X -> Z factors through S and is
therefore zero. Since A and all its shifts belong to X, this forces
Z=0. Hence Y=S. The special precover triangle for any module M now
has both approximation terms in X, so M is in X and X=D. The derived
inclusion criterion identifies X=D with finite C-resolutions of all
finite modules. Also K_0(C)=G_0(A), so the rank formula gives the count.

For the dual assertion the residual term is in X intersect {}^perp S.
Factorization gives Hom_D(Z,Y)=0; the shifts of the ambient injective
cogenerator DA are in Y and detect bounded-complex cohomology, so Z=0.
This proves X=S and then Y=D, with the dual conclusions.

These are adjoints to q. The semiorthogonal projections inside D/S
already exist and do not supply them.

## One approximation and its exact finiteness meaning

For an individual V_0 in Y,

    V_0 has a right S-approximation in D iff V_0 is in S.    (1)

Dually, C_0 in X has a left S-approximation iff C_0 is in S. Approximation
here uses all of the shift-closed category S, not only add T.

Choose a minimal right approximation f:S_0 -> V_0 and complete it to
a triangle S_0 -> V_0 -> Z -> S_0[1]. Minimality is available because
S is Hom-finite and Krull--Schmidt. The triangulated Wakamatsu argument
puts Z in S^perp. Here is that argument explicitly. Given u:S_1 -> Z,
the homotopy pullback yields a triangle S_0 --a--> E -> S_1 -> S_0[1]
and a map v:E -> V_0. Extension closure puts E in S, so v=f w for some
w:E -> S_0. The equation f w a=f and minimality make w a invertible.
Thus a splits, so the connecting map kills u. Consequently u lifts to
a map S_1 -> V_0, which factors through f and has zero composite into
Z. Therefore u=0. Now Z is in Y intersect S^perp, and the preceding
factorization argument gives Z=0. The reverse implication of (1) uses
the identity approximation.

Let G_V be a finite extension generator of V, for example its special
preenvelope of A/rad A from claim 34. Then

    right S-approximation of G_V
    iff G_V is in S iff Y=S iff X=D
    iff every finite module has finite C-resolution dimension. (2)

Indeed G_V in the thick category S puts all of Y in S, and X=D iff
Y=S follows from the preceding proof and X intersect Y=S. The final
equivalence is the established derived-inclusion criterion. The dual
list uses a C-generator and left S-approximations. For V_0 in V,
membership in S is finite projective dimension in the exact category
V, whose projectives are add T. Thus (1)--(2) ask for finite
T-resolutions; they are not approximations supplied by finite
completeness. They give no new general count beyond the finite-resolution
case.

## Quotient Hom-finiteness is not automatic

Let k be any field and A=k[x,y]/(x,y)^2, with simple module L=k.
For (C,V)=(proj A,mod A), the core is A and D/S=D_sg(A). One has
Omega^n L=L^(2^n). Any map between semisimple modules that factors
through a projective is zero: the first map lands in the radical and
the second kills it. Hence stable Hom_A(L^a,L^b)=Mat_(b by a)(k).
Syzygy induces, up to basis order, the maps

    Mat_(2^n)(k) -> Mat_(2^(n+1))(k),    F |-> F tensor I_2.

They are injective. The standard stabilization formula therefore gives

    End_{D_sg(A)}(qL)=colim_n Mat_(2^n)(k),                 (3)

an infinite-dimensional k-algebra. This refutes automatic quotient
Hom-finiteness even when C itself is of finite type.

For the dual endpoint (C,V)=(mod A,inj A), the core quotient is
D_cosg(A). Vector-space duality identifies it with D_sg(A^op)^op, so
it too fails Hom-finiteness. This endpoint has full nonvacuous module
AR theory in C. Both pairs satisfy PIC; (3) is only a quotient-finiteness
obstruction.

The stabilization formula is the Keller--Vossieck proposition stated
in Xiao-Wu Chen, *The singularity category of an algebra with radical
square zero*, arXiv:1104.4006v1, TeX lines 253--277. The matrix computation
is its direct specialization here.

## A connected locally finite quotient with two unequal components

Use the previously constructed pair in
[the supporting note](2026-10-21-002432-fixed-pair-periodic-criterion-obstruction.md).
Its algebra is the oriented four-cycle modulo paths of length four.
Writing composition words top to socle and indices modulo four, set

    S_i=i, U_i=i(i+1), M_i=i(i+1)(i+2),
    P_i=i(i+1)(i+2)(i+3).

The established complete pair has

    C=add(P_1,P_2,P_3,P_4,U_1,U_3),
    V=add(P_1,P_2,P_3,P_4,S_2,S_4,M_1,M_3),
    core=add A.

A is connected and self-injective. Its core quotient is stable mod A,
with twelve indecomposables, hence Hom-finite and locally finite, with
full AR triangles and the stable Serre functor. Since C,V are Frobenius
here, the two semiorthogonal components are their stable categories:

    U=add(U_1,U_3),       W=add(S_2,S_4,M_1,M_3).            (4)

Both are nonzero and their Grothendieck ranks differ. The two U-objects
are orthogonal bricks, with shift interchanging them. In W all four
objects are orthogonal bricks in the stable category. The only possible
nonzero cross maps among the length-three objects, M_1 -> M_3 and
M_3 -> M_1, factor through P_3 and P_1 respectively. All simple/length-three
cross maps in this list vanish by tops and socles. The shift interchanges
S_2 with M_3 and S_4 with M_1.

These additive categories are semisimple. Their triangles are sums of
identity triangles and rotations, so the Grothendieck relations give

    K_0(U)=Z,   [U_3]=-[U_1],
    K_0(W)=Z^2, [M_3]=-[S_2], [M_1]=-[S_4].               (5)

Thus their ranks are one and two. Their sum is the rank three of
K_0(stable mod A), whose four-by-four Cartan matrix has all entries one.
This rules out automatic equality of component ranks even with
connectedness, local finiteness and full AR theory. The original
boundary counts remain equal to four.

## The AR middle term can disappear under projection

There is an ambient AR conflation

    0 -> U_2 -> M_1 direct-sum S_2 -> U_1 -> 0.             (6)

The final map is the quotient M_1 -> U_1 plus the socle inclusion
S_2 -> U_1, with a sign chosen for its kernel, which has word 23.
To see right almost-splitness directly, a nonisomorphism from an
indecomposable uniserial module to U_1 either has image in its socle
S_2 or is a surjection from a longer module with top S_1. The first
factors through S_2 and the second through M_1 -> U_1. The assertion
extends to finite sums. Neither displayed summand is redundant, so
the map is minimal. This proves the new AR calculation without
rechecking the previously established pair.

Apply the right-adjoint projection r_U to its stable AR triangle.
The whole middle term belongs to W, and r_U fixes U_1. Therefore
r_U(U_2)=U_1[-1]=U_3 and the projected triangle is

    U_3 -> 0 -> U_1 -> U_3[1],                            (7)

with last map an isomorphism. This is the AR triangle of U. Thus the
projection can remove the entire ambient AR middle term.

The injective envelope of S_i is P_(i+1). Consequently the Nakayama
equivalence sends U_i to U_(i+1), whereas Omega U_i=U_(i+2). The ambient
stable Serre functor Sigma=Omega nu sends

    Sigma U_1=U_4,       Sigma U_3=U_2.                   (8)

It does not preserve U. The Serre functor of U itself is the identity,
as follows from its two orthogonal k-bricks, or from the adjoint formula
Sigma_U=r_U Sigma|_U. For example the index-rotated version of (6) gives
r_U(U_4)=U_1. The projection in this formula is indispensable.

Since both components in (4) are nonzero, the adjoint proposition also
shows that D^b(mod A) -> stable mod A has neither adjoint in this
example. Hom-finiteness, local finiteness and full AR/Serre theory of
the quotient do not supply those adjoints.

## A higher-K boundary does not measure the counting defect

The following separate construction is by /root/nakayama_extension,
using the checked localization input cited below. It is proved/agent
and has not been independently audited.

### The candidate and its obstruction

A possible replacement for the unbounded compact comparison is to use
the localization

    D^b(C) → D^b(mod A) → D^b(mod A)/D^b(C)

and account for lost exact classes using the K₁ boundary of the quotient.
For the split exact category C=proj A this is the ordinary singularity
localization

    Perf(A) → D^b(mod A) → D_sg(A).

Use the standard small stable enhancements and nonconnective algebraic
K-theory. The quotient can be idempotent-completed throughout, which
does not affect the localization statement or its two groups displayed
below. Localization gives the exact segment

    K₁(D_sg(A)) --∂→ K₀(proj A) --c_A→ G₀(A).             (1)

Here c_A is the integral Cartan map. Thus

    image ∂ = ker c_A.                                    (2)

The obstruction is that this boundary image can be free of arbitrarily
large rank even when PIC holds, the resolving category is of finite
type, its module-filtration length is one, its ordinary resolution
bound is zero, and the ambient Loewy length is two. In particular the
boundary is neither necessarily torsion nor controlled by the counting
defect. It cannot simply be discarded in a numerical argument.

### An explicit family

Fix a field k. Let A₀ be the path algebra of the oriented two-cycle

    1 --a→ 2 --b→ 1

modulo both paths of length two. It has basis e₁,e₂,a,b. Its radical
square is zero. Write S₁,S₂ for its simple left modules and P₁,P₂ for
their projective covers. The projectives have radical layers

    top P₁=S₁,  rad P₁=S₂;
    top P₂=S₂,  rad P₂=S₁.

Consequently there are exact sequences

    0→S₂→P₁→S₁→0,
    0→S₁→P₂→S₂→0,                                      (3)

and the Cartan matrix is

    c_{A₀} = [ 1  1 ]
             [ 1  1 ].

The indecomposable injectives have these same length-two modules in
the opposite order, so A₀ is self-injective. Equivalently, the functional
that is one on a,b and zero on e₁,e₂ defines a nondegenerate associative
pairing: its matrix on this path basis is a permutation matrix.

Take the complete hereditary pair

    (C,V)=(proj A₀, mod A₀),    T=A₀.

The finite pair is complete because projective covers give its special
left approximations, and the identity gives its special right
approximations. Heredity is immediate. The inherited exact structure
on C is split, its relative projectives and injectives are both add A₀,
and its boundary counts are both two.

Equation (2) gives

    image ∂ = Z([P₁]−[P₂]).                              (4)

Hence K₁(D_sg(A₀)) has a quotient Z, and this quotient splits as a map
of abelian groups since Z is free. The two sequences in (3) exhibit
the ambient Grothendieck relation [P₁]=[P₂]. They also exhibit the
two-step stable periodicity of the simples. Localization guarantees a
K₁ lift of the class [P₁]−[P₂]; no particular representative in a
chosen model of K₁ is asserted here.

Now take the product of m copies,

    A_m=A₀×...×A₀,     C_m=proj A_m,     T_m=A_m.

Its Cartan map is a block diagonal sum of m copies of the matrix above.
Therefore

    image ∂_m ≅ Z^m,

generated by the differences of the two projectives within each block.
In particular K₁(D_sg(A_m)) has a direct summand isomorphic to Z^m.
Nevertheless

    |T_m|=s(A_m)=2m.

All algebras in this family have Loewy length two. The resolving category
is add A_m, so its finite and large left classes have filtration length
one and ordinary resolution bound zero. Its large right class is
Mod A_m, whose objects have a two-step Loewy filtration with semisimple
factors in Add(A_m/rad A_m). Thus even uniform finite Add-filtration
bounds on both large classes coexist with the arbitrary boundary rank.

### What this rules out

For this localization candidate, the unbounded information is retained
as a nonzero higher-K boundary, rather than disappearing in an Euler
sum. The example shows why retaining it does not automatically help
with counting: the same contribution is already present in Frobenius
pairs having identical boundary counts.

In particular, none of the following can hold universally under the
finite complete-pair hypotheses:

- the K₁ boundary into the finite exact Grothendieck group vanishes;
- that boundary image is torsion;
- its rational rank is bounded by the absolute counting defect;
- finite module-filtration and Loewy bounds alone bound its rank by a
  constant independent of the algebra and number of vertices.

This does not rule out a more refined comparison of two relative
K-theory sequences, or an invariant that separates the ordinary Cartan
kernel from a contribution particular to the good core. No such
separation or new universal count inequality was obtained here.

### Checked source input

Andrew J. Blumberg, David Gepner and Gonçalo Tabuada,
*A universal characterization of algebraic K-theory*,
[arXiv:1001.2282v4](https://arxiv.org/abs/1001.2282v4).
The source was already present in the local catalog:

    references/items/arxiv/1001.2282v4/source/arxiv-source.tex.

The definition of localizing invariant, including the cofiber sequence
for an exact sequence of stable categories, is at lines 4106–4121,
label `def:loc-invariant`. Nonconnective K-theory is identified as such
an invariant at lines 4128–4133 and 4860–4865. The explicit localization
theorem and proof are at lines 4940–4959, label `thm:localization`.
The comparison in degree zero for idempotent-complete categories is
stated at lines 4931–4938. Applying the long exact sequence of homotopy
groups gives (1).

The projective radical layers, Cartan kernels and product-family
argument are proved above by hand. No QPA calculation, new source fetch, independent audit or data/ output
was used.

## Precise remaining boundary and provenance

An adjoint to the core quotient gives counting by forcing finite
resolutions. The existing semiorthogonal projections do not provide it.
Quotient Hom-finiteness is not automatic; when it holds, the two
components can still survive with unequal ranks and their intrinsic
Serre functors need not be restrictions of the ambient one. No further
count inequality is established by this branch.

The local primary source for the one external formula is
`references/items/arxiv/1104.4006v1/source/arxiv-source.tex`.
Title and author: lines 39--44; stabilization and Keller--Vossieck
attribution: lines 253--277; associated regular algebra: lines 105--119;
endomorphism identification: lines 405--421. The source archive is
`references/items/arxiv/1104.4006v1/original/source.tex.gz`, SHA256
abbc73dd82c5f85855f1c6d9e6303c9342c48dacf29d668a6c35cbaf70b5122b.

The complete pair, quotient theorem and rank formula retain their
original repository provenance. The adjoint argument and AR/Serre
projection calculations are constructed here. No independent audit or
novelty claim is made. No computation or data output was used.

## Canonical implications

Adjoints to the core quotient supply a sufficient counting condition,
but a single relevant core approximation already recovers the known
finite-resolution case. Full AR/Serre theory and local finiteness of the
quotient do not supply those adjoints or equality of component ranks.
The relative K_1 boundary can also have arbitrary free rank while PIC
holds. These are constraints on numerical and AR arguments through the
quotient; they do not refute PIC.
