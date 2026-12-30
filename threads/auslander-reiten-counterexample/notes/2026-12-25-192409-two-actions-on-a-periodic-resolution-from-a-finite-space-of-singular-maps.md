# Two actions on a periodic resolution from a finite space of singular maps

Date: 2026-12-25T19:24:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

All constructions work over **any field**. Use finite left
modules and finite-dimensional algebras, allowing intermediate
proper connective dg algebras. Write O for derived Hom and
Q for maps between projective resolutions modulo maps with
only finitely many nonzero components. For clarity, the complexes
are related by the triangle

    I_A(X,Y) → O_A(X,Y) → Q_A(X,Y) → ,       I_A(X,Y)=O_A(X,A) ⊗ᴸ_A Y.

This is termwise evaluation on projectives for ordinary
algebras. The groups of Q give [maps in the singularity
category](../../representation-at-infinity/notes/2026-12-24-062320-quasi-functors-to-a-singularity-category-are-represented-by-bimodules.md#1-maps-on-tails-of-projective-resolutions). Over dg algebras we use the cone formula. Write
proper for finite total cohomology, connective for vanishing
in positive degrees, and exceptional for O(X,X)≃k via the
unit. In formulas all tensors and Homs over algebras are
derived unless stated otherwise. Use cochain shifts and
D for k-duality.

**Theorem.** Suppose Z over R has bounded regular and
self-Ext and Q_R(Z,Z) is **nonzero and proper**. There
is a construction of an ordinary counterexample to the
Auslander–Reiten conjecture (ARC) over a further algebra
over the same field.

In particular **every generalized ARC counterexample over
a symmetric algebra suffices**, regardless of the endomorphism
ring or which self-extensions survive. Indeed for a symmetric
algebra R≃DR as a bimodule, O_R(Z,R)≃DZ and

    D I_R(Z,Z) ≃ O_R(Z,Z).

Thus Q is proper. Its identity is nonzero by infinite
projective dimension. Over an arbitrary algebra the extra
condition beyond generalized ARC is boundedness of the
**negative** groups of Q. We do not assume it follows
from bounded positive Ext.

## What changes in the comparison of periods

In the [construction from any generalized counterexample](2026-12-25-190323-from-any-generalized-auslander-reiten-counterexample-to-an-ordinary-one.md)
an operator on the class t of a periodic resolution sends it to
q t. Taking q=0 would make the two comparison vectors (1,1)
and (1,0) independent for **every** power over **every**
field. The difficulty is that simply setting the return arrow
to zero takes projectives to modules with unbounded Ext from
the periodic simple. This spoils the regular test.

Here the operation is performed with coefficients. The whole
coefficient vanishes when tested on the regular module, but
reappears on a specified nonperfect module. Thus we can even
use zero on every arrow of one copy of the cycle. To obtain
the coefficient we use three steps.

1. Use evaluation to turn the singular maps of Z into a space
   of ordinary maps, with the regular test zero.
2. Keep one copy of this space while acting on a second copy.
   The kernel and cokernel of a projection give two adjacent
   degrees, independent of the original space.
3. The two contractions on this two-dimensional space give a
   projective right module over the cycle. On applying the
   periodic simple there is just one surviving place. On the
   left we may either keep the arrows or set them all to zero.

The last step is given explicitly in §4. Its array is independent
of the input apart from choosing a sufficiently long even
period. The proof uses the [external Hom and induction
formulas](2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md#1-two-observations-about-proper-modules),
the [operation on either of two factors](2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md#1-arbitrary-operators-on-either-of-two-factors),
and [ordinary realization](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#4-returning-to-ordinary-modules).
The cited repository results have status proved/agent.

## 1. Evaluation on the regular module and on a chosen object

Here are the data to be used in §§2–3.

* B,C are proper connective dg algebras and X over B, Y
  over C are proper exceptional with proper regular duals.
  At an idempotent e of B we have X=D(eB) and eX=k.
* F is tensor with a proper B–C bimodule. For a nonzero
  finite graded space V we have

      O_B(X,F(C))=0,                  F(Y)≃X⊗ₖV.                         (1)

  Take V with zero differential. No bound is required on
  the images under F of arbitrary modules.

First recall how to make a chosen object exceptional. For
a proper module Z with proper self and regular tests, over
a proper connective R, adjoin a scalar sink with incoming
bimodule (DZ)[c], with c large enough for connectivity.
Let j be the new idempotent, A the new algebra and
K=D(jA)[c]. Restriction ρ to R takes A to R, K to Z.
By evaluation at j the self test of K is k. Its regular
dual is proper. Indeed the induction triangle for K has
terms induced from Z and from the two scalar entries
jK and (DZ)[c]⊗_R Z. The last is the shifted dual of
O_R(Z,Z) and hence proper. Testing the three terms on
A now gives the assertion. Consequently in (1), on the
C side, whenever Y has proper self and regular tests we
can use K instead, composing F with ρ.

For the initial data take R,Z of the theorem and the
same construction with c=0. Thus B=C=A is ordinary,
X=Y=K, e=j. The singular maps of X have the same
cohomology as Q_R(Z,Z). Indeed the map from the
induction of Z to X has perfect cone, by the scalar
calculation above. On induced objects both ordinary
and finite-component maps agree with the originals by
block adjunction, also seen by testing the regular
dual on the inducing idempotent. Thus I_B(X,X) is
proper as well. Put Xᵛ=O_B(X,B) and take

    F(C) = cone( X ⊠ Xᵛ → B )

using bimodule evaluation. This is proper. Testing it
from X gives the cone of the isomorphism
O_B(X,X)⊗Xᵛ→Xᵛ by exceptionality. On Y=X we get

    F(Y) = cone( X⊗ₖI_B(X,X) → X ) ≃ X⊗ₖ Q_B(X,X).

In fact the arrow corresponds under the tensor adjunction
to the evaluation I→O_B(X,X)≃k. This gives (1), taking
V to be the cohomology of Q_B(X,X). The construction below
can start with any data (1).

## 2. Arbitrary operations on one of two factors

Make new algebras and three tensor functors T₀,T₁,T₂.
Their values on a new module will be respectively

    X′⊗(V⊗V),          X′⊗(L₁⊗V),          X′⊗(V⊗L₂),                    (2)

where X′=X⊠X over B′=B⊗B. Here L₁,L₂ are specified
finite graded spaces. We require any given finite list
of homogeneous maps f:V→L₁ and g:V→L₂. There will be
natural maps T₀→T₁, T₀→T₂ acting in (2) by f⊗1 and
1⊗g. Moreover all three tests vanish as in the first
part of (1), with X′ on the new regular images.

Use the three blocks C⊗C at 0 and C at 1 and 2,
with arrows from 0 to 1 and 2. For each f of degree
d use the bimodule for

    (eF ⊠ id)[c−d]

to vertex 1, and for each g of degree d use
(id ⊠ eF)[c−d] to vertex 2. Take c sufficiently
large for connectivity. The algebra C′ is proper.
In it choose Y′ with entries

    Y⊠Y,             (L₁⊗Y)[c],           (Y⊗L₂)[c],

using f⊗1 and 1⊗g on the arrows with their specified
shifts. This is possible since eF(Y)≃V. The object
has proper self and regular tests. In the induction
triangle the modules used at 0 are Y⊠Y, and at the
other vertices they are sums of shifts of Y, including
the incoming tensors. The regular targets restricted
to 1 and 2 are sums of shifts of C. Thus the tests
are proper by the exterior product formulas. We may
and will take the exceptional replacement at the end
of §1, composing the following functors with restriction.

On diagrams N use

    T₀(N) = (F ⊠ F)(N₀),
    T₁(N) = (X ⊠ F(N₁))[−c],        T₂(N) = (F(N₂) ⊠ X)[−c].

For the maps to T₁ use the unit F→X⊗eF in the first
factor and apply F in the second factor to the structure
map at 1. Use the reversed factors for T₂. These are
maps of kernels, by using the free diagram with its
commuting right action. On the chosen module the unit
is an isomorphism since X=D(eB), eX=k and F(Y)=X⊗V.
This proves (2) and the assertion on maps. Each T_i
is proper at the regular module. Its test there from
X′ is zero since at least one factor still uses F(C).
In particular these assertions also hold for sums,
shifts and cones of the T_i. The new X′ is the
coinduction from the scalar vertex e⊗e.

Throughout, finitely many maps from copies of T₀ to
copies of T₁,T₂ can be used simultaneously. Their
values on Y′ can be computed on the graded spaces in
(2) even for constructions on the whole diagram of
these maps. Indeed all arrows go from a source to a
sink with no two composable. Choose projective models,
closed maps and the indicated identifications at the
vertices. Homotopies on the separate arrows give an
equivalence of the diagrams. Explicitly a homotopy
commutative family of squares gives a map from the
two-term induction presentation of the source diagram
to the target, using the chosen homotopies on its
arrow summands. It is a quasi-isomorphism at each
vertex. In particular any additive assembly of these
maps into the differential and arrow blocks of a
two-term cone uses the indicated values. We spell
out that use below.

## 3. Producing two adjacent degrees

Shift F so that V has a line in degree zero. Take
L₁=L₂=V, and let p be a degree-zero projection onto
a chosen line there. In §2 use the identity and p on
each side. Form the fibre of the indicated map, written
on the multiplicities in (2),

    T₀ ⊕ T₀ → T₁ ⊕ T₂,
    (x,y) ↦ (x − (p⊗1)y, y − (1⊗p)x).

Eliminating y leaves 1−p⊗p. Thus the kernel and
cokernel are lines in degree zero. The new
functor satisfies (1) with

    V = k u ⊕ k v,                  |u|=0,              |v|=1.            (3)

If the initial V already has this form, skip this step.

Use §2 a second time on (3), now with L₁=L₂=k.
In each position take the two coordinate forms α,β,
dual to u,v. We have the three functors and maps,
suppressing the common X′ in their values,

    T₀ : V⊗V,             T₁ : V,             T₂ : V,
    a=α⊗1, b=β⊗1  to T₁,         c=1⊗α, d=1⊗β  to T₂.                    (4)

Their degrees are 0,−1,0,−1 in the order a,b,c,d.
Both target arrows to T₂ use the usual graded signs.
From now on write B,C,X,Y for the **resulting**
algebras and exceptional objects B′, the enlarged
C′, X′ and the exceptional replacement of Y′. Thus

    T_i(Y) ≃ X tensor the space in (4),           O_B(X,T_i(C))=0.        (5)

Choose an even integer l≥2 so large that

    l−1 ≥ max( top O_B(X,B) + top X, top O_C(Y,C) + top Y ),

where top is the last nonzero cohomological degree,
or −∞ if acyclic. At this point both bounds are fixed.

## 4. A coefficient for a periodic resolution

Let L be the radical-square-zero algebra of the
oriented l-cycle, with arrows i→i+1 and indices
modulo l, and S the simple at 0. Write e₀ for this
vertex. Let σ₁ be the identity functor and σ₀ the
exact functor keeping all spaces and setting all
arrows to zero. Thus σ_λ is tensor with the bimodule
L_λ obtained from the right regular L by multiplying
every left arrow by λ, for λ=0,1.

We build two kernels K_λ from C⊗L to B⊗L. On a
module with a fixed C input Y we need just the
following comparison, with its naturality in the
L variable N,

    X ⊠ σ_λ N → K_λ(Y⊠N),              an isomorphism for N=S.            (6)

The two kernels have the same row at left vertex
0, with the same comparison there. On projectives
they have the vanishing in (5) in each position.

### The array

At left vertex i and right vertex j put a cone of
a map from a sum of shifts of T₀ into a sum of
shifts of T₁,T₂. All zero entries in the following
table are actual zeros. For signs the summand from
the source of a cone is A[1] for A→B, so a degree
−1 map out of A is a degree-zero arrow on this
summand.

    position                  map defining the cone
    i=0, j even               T₀ → T₁ ⊕ T₂[−1]       (a,d)
    i=0, j odd                T₀ → T₁ ⊕ T₂            (a,c)
    i≠0, j=i                  T₀ → T₁                 a
    i≠0, j=i−1                 0 → T₁
    elsewhere                  0 → 0.                                     (7)

The right arrows decrease j. From every T₀[1]
summand use b to the T₁ in the next position
(i,j−1). The left arrows increase i. From the
T₀[1] at (i,i) use λ b to T₁ at (i+1,i). All
other entries of all arrows are zero. These are
chain maps because they go from the shifted source
to the target of the next cone. Every composite
of two arrows is zero, so the left and right actions
commute. This defines the kernels. In particular the
left vertex-zero row, as a kernel with right L action,
is the same in both. The regular-image assertions
follow from (5).

### Verification on the chosen object

After evaluation on Y over C, discard the common X
in the notation. We can compute on (4). Indeed (7)
and its arrows use only maps from shifted sources
to targets. The operation on a diagram of these maps
is functorial on strict diagrams and sends objectwise
quasi-isomorphisms to quasi-isomorphisms of bimodules
by the cone triangles at each position. Thus it sends
the equivalences at the end of §2 to equivalences
with both L actions. Denote the resulting graded-vector-
space model of cones by W_λ.

Compute at each position the kernel part, shifted
by [1], and the cokernel part. Below write vw for
v⊗w. A representative in a cokernel in the table
uses just the T₁ summand.

    position                 kernel part             cokernel part
    (0,j), j even             vu                      v
    (0,j), j odd              vv                      u
    (i,i), i≠0                vu, vv                  none
    (i,i−1), i≠0              none                    u, v.               (8)

For example at the even positions of the first row,
uu maps into the first summand alone, vv into the
second alone and uv to (v,u). At odd positions uu
maps to (u,u), while uv,vu supply the two v entries.
This gives the table in every characteristic.

In each row the right arrow matches every kernel
vector to the corresponding cokernel vector at
the next position. The degrees match, including
the shift in the kernel part. Consequently in
each degree the cohomology is a **projective
right L-module** with the displayed kernel vectors
as its top. In particular the only top vector in
column zero is vu at (0,0), of degree zero.

The bimodule map L_λ→W_λ sending each idempotent
at (i,i) to vu sends the corresponding right arrow
to u in T₁ at (i,i−1). It respects the left arrows
because they give the same values multiplied by λ.
The kernel representatives are cycles and there are
no further products to check. On derived tensor with
S on the right this map is an isomorphism. Indeed a
bounded complex of right modules with projective
cohomology is the sum of its cohomologies in the
derived category of right modules, by lifting the
cohomology through the cycles. The natural comparison
from cohomology tensored with S to the cohomology of
the derived tensor therefore gives an isomorphism.
The only surviving vector is exactly vu at (0,0).
Checking after forgetting the left action suffices
to detect this isomorphism.

Restoring X and tensoring the bimodule map with N
now gives (6). This argument controls the **action
on extensions**, in addition to identifying the value
on S. In particular the two maps on a period will
be the identity and zero.

## 5. The comparison with no restriction on k

Let W be the algebra of diagrams on two copies of L
and a common scalar sink with structure maps

    e₀N₁ → N₀ ← e₀N₂.

Take the functors from L to W

    G(N)=(N,e₀N,N),                G′(N)=(N,e₀N,σ₀N),

with the identity arrows. Denote the common value
on S by P. We have

    [S,S]=k[t],        |t|=l,           top I_L(S,S)=1−l,
    [P,P]={ (f,g)∈k[t]² : f(0)=g(0) },
    G(t^m)=(t^m,t^m),               G′(t^m)=(t^m,0)     (m>0).             (9)

Brackets list the cohomology groups of O, with
products. To recall the proof, the projectives on
the cycle are injective. Their radicals are the
successive simples, so one turn gives a generator
t and the first map from S into a projective of
its resolution occurs in position l−1. Mapping
from S into the resolution computes I since
O_L(S,L) is concentrated in degree zero. The sum
of inductions of S from the two arms of W maps
onto P with scalar sink projective as kernel.
Thus its self test compares the two ordinary
endomorphisms at the sink, giving the common
constants in (9), while restriction reads the
two positive parts. The exact functor σ₀ factors
through the semisimple vertex algebra. This gives
the last formula. The same presentation from the
arms proves that G(L) has projective dimension
at most one.

Take the kernel Φ from C⊗L to B⊗W given on the
two arms by K₁,K₀ of §4 and at the sink by their
common row with identity structure maps. By (6)
there is a comparison

    X ⊠ G′(N) → Φ(Y⊠N)

which is invertible at S. It is obtained by a map
with the right L action, because the row comparisons
in §4 were the same. Next let

    A₁=B⊗L,         A₂=C⊗L,          H=(1 ⊠ Gᴿ) Φ : A₂ → A₁

where the right adjoint Gᴿ is O_W(G(L),−) with its
L action. It is given by tensor since G(L) is perfect,
and takes proper modules to proper modules. In
particular H is tensor with a proper kernel, by the
values on the regular module in (5),(7). Put

    U₀=X⊠S,                          V₀=Y⊠S.

We obtain

    O_{A₁}(U₀,H(A₂))=0,             H(V₀) proper,
    [U₀,H(V₀)] = [P,P].                                                  (10)

Indeed use adjunction to test Φ(A₂) and Φ(V₀) from
X⊠P. For the former, testing from X already gives
zero at each vertex by (5). The induction triangle
for P then gives zero. For the latter apply the
comparison at S and exceptionality of X. On (10)
the two end actions of t come from G and G′,
respectively, by adjunction and naturality in N.
This is where using the maps in (6) with their
commuting action matters.

### The last algebra and object

Use just one arrow A₂→A₁ with bimodule H(A₂)[h],
taking h large enough for connectivity. Denote its
algebra by Γ and the two inductions by J₁,J₂. Set

    U=J₁U₀,                        V=(J₂V₀)[−h−1].

Both are proper, including the incoming tensor by
(10). Both have proper regular duals. For U use
the ordinary regular test on U₀ together with the
first equality of (10). For V use the one on V₀.
They are proper by the regular bounds on X,Y
and injectivity of L. Adjunction gives

    [U,U]=[V,V]=k[t],      [V,U]=0,      [U,V]^{i+1}=[P,P]ⁱ.             (11)

The I terms between U,V in either order vanish.
In general for inductions the formula before shifts
is

    I_Γ(J_i M,J_j N) = O_{A_i}(M,e_i Γ e_j) ⊗_{A_j} N,

using the two block idempotents. This follows by
adjunction into the regular module and tensoring
along the second idempotent. Apply (10) and use
the absent block for the two mixed tests. The
diagonal I terms have top at most zero. Indeed
they are I_B(X,X) and I_C(Y,Y), respectively,
tensored over k with I_L(S,S), by the exterior
Hom and tensor formulas. The first factors
have top at most the bounds on the regular duals
plus the respective tops of X,Y. The bound
for tensor over a connective dg algebra follows
by taking free approximations in degrees at or
below the top of the input. In particular (9)
proves the assertion.

Take the triangle V→K→U→V[1] with last map
corresponding to the identity of P. Applying Hom
in both variables shows that the endomorphism
complex of K is the fibre of the comparison on
the two diagonal terms into O(U,V)[1]. For example
use the subcomplex of upper triangular maps of the
cone, whose quotient is acyclic by [V,U]=0.
On cohomology this comparison is

    k[t] ⊕ k[t] → [P,P],        (f,g) ↦ G(f) − G′(g)

up to the signs of shifts. In degree zero the two
identities read the common constant. In every
positive multiple of l the columns (1,1),(1,0)
are independent. Therefore

    [K,K]=k,      K and O_Γ(K,Γ) proper,      top I_Γ(K,K)≤0.

For the last assertion use exactness of I on
the triangle in both variables. Thus Q_Γ(K,K) has
no positive cohomology. It is nonzero since K is
not perfect. Restriction to the source A₂ takes
perfects to perfects and gives a shift of V₀,
which has unbounded self-Ext. To see directly that
the identity survives in Q, if it came from I it
would factor through a finite free-cell approximation
of K. Indeed a semifree resolution is a filtered union
of finite cell subcomplexes and the tensor defining I
commutes with this union. Evaluation from any such
piece factors through that perfect object.

### Return to an ordinary algebra

Apply [ordinary realization on the left](2026-12-24-125944-keeping-the-whole-category-of-infinite-grade-in-an-ordinary-realization.md#1-ordinary-realization)
to Γ. For the two assertions about K used here,
see [the cone calculation](2026-12-25-143954-one-positive-self-extension-on-the-orbit-over-every-field.md#4-returning-to-ordinary-modules).
In each step, the comparison with induction from the
old block has perfect cone because the regular dual
of K is proper. Thus Q is unchanged, and the regular
dual remains proper. The subsequent Morita equivalence
preserves both properties by evaluation on a perfect
generator. These facts use no lower bound on Q.

In the ordinary bounded derived category take a high
syzygy of the image of K. In a bounded-above resolution
take the cokernel at position −n of the incoming
differential, with −n below all cohomology and n
above the top of the regular dual. This gives a module
with zero positive regular Ext. Its Q on itself is
unchanged by discarding a bounded projective complex
and shifting both arguments alike. Its I now has top
at most zero by the regular vanishing. Hence positive
self-Ext is the positive part of Q and vanishes.
Nonzero Q excludes projectivity. This proves the
theorem over the original field.
