# Lifting complexes of class zero and the role of an even cycle in Auslander–Reiten

Date: 2026-12-26T11:46:37+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a way to change what a tensor functor does to projectives
while keeping what it does to a chosen object and its self-maps.
The reason to do this is that these two calculations can pull in
opposite directions. For instance, setting all arrows of a cycle
to zero kills its period on Ext. It also takes a projective to a
semisimple module, giving unbounded Ext into the image. We want to
keep the first effect and remove the second one.

The general result is about the ordinary Grothendieck group of finite
modules. In the application to Auslander–Reiten we can see the
relevant zero class from the alternating signs around an even cycle.
This gives another proof of the
[construction from generalized Auslander–Reiten](2026-12-25-204458-from-generalized-auslander-reiten-to-auslander-reiten-over-the-same-field.md).
We will also get exceptional objects with arbitrary gaps in their
negative singular maps. In another application all singular self-maps
except the identity vanish. Everything here works over any field,
with the inputs specified in each statement.

## 1. What we will lift

Use finite left modules over finite-dimensional k-algebras, cochains,
derived tensors over algebras, and external products ⊠ over k.
Write O for RHom and [−,−] for all its cohomology. Derived categories
of bimodules use the tensor product with the opposite algebra. Use
D for k-duality.

Fix a finite algebra B with an idempotent e and put X=D(eB).
Assume

    eBe=k,          pd X infinite,          [X,B] bounded.             (1)

Then [X,X]=k by injectivity. For r≥1 write

    C=B^{⊗r},       P=X^{⊠r},        f=e^{⊗r},     J=P⊗ₖDP.

Thus P=D(fC), fP=k. Write c:C→J for the action on P. On tensoring
on the right with P it becomes the identity, under J⊗_C P=P.

**Theorem.** For any finite algebra A let Y be a bounded complex
of finite A-modules of class zero in G₀(A). This means the alternating
sum of multiplicities of each simple in the cohomology is zero.
For some r there is a bounded finite complex K with commuting C-bimodule
and A-actions and a morphism in the derived category of these modules

    i : C ⊠ Y → K,          O_C(P,K)=0,          i ⊗_C P invertible.    (2)

In particular K⊗_C P is P⊠Y. We can use extra left and right algebras
as the two factors of A. In that case (2) compares functors, including
their actions on morphisms. There is no projectivity hypothesis on Y.
The vanishing in (2) uses just the left C-action.

An input (1) is obtained from any nonzero finite Z over R with infinite
pd and [Z,Z⊕R] bounded. Adjoin a scalar sink with incoming row DZ and
take its injective X=(Z,k,evaluation). Restriction takes projectives
to projectives. The induction of Z to B maps to X by the identity
at R. The cone is supported at the sink and bounded, since the sink
entry of the induction is DZ⊗_R Z ≃ D O_R(Z,Z). Thus this cone is
perfect. Testing the induction against B reduces by adjunction to
testing Z against R. This proves (1).

## 2. Why a pair of adjacent degrees lifts

We give the argument since we need maps **from the identity functor**
in addition to the two coordinate forms in the
[earlier construction, §§2–3](2026-12-25-204458-from-generalized-auslander-reiten-to-auslander-reiten-over-the-same-field.md#2-where-the-identity-splits).
Consider the bounded B-bimodule complex

    F = cone( X ⊗ₖ O_B(X,B) → B )

with evaluation differential. Then O_B(X,F)=0 by [X,X]=k,
since the first map under this test composes with the identity.
Taking e on the left gives a split inclusion eB→eF in the derived
category of right B-modules. Indeed the preceding map
O_B(X,B)→eB=DX corresponds by adjunction to

    O_B(X,B) ⊗_B X → O_B(X,X) ≃ k.

This is zero. Its degree-zero image consists of endomorphisms
factoring through perfect complexes. To see this, use a bounded-above
finite-term projective resolution of X in both places. The tensor
uses direct sums on diagonals. A cycle in degree zero factors through
a finite brutal truncation in the second place by termwise evaluation.
An invertible such image would make X perfect. This proves the
assertion since [X,X]=k, and over the field cohomology detects
zero maps.

Let p be the projection of eF onto the summand eB. Set

    G=X⊗ₖeF,            u:F→G,           v=(1⊗p)u,

where u is coinduction after taking e. On the canonical b:B→F we
have ub=vb. On tensoring on the right by X, u becomes invertible.
Indeed coinduction after taking e acts as the identity on X times
any complex of vector spaces, and the two terms defining F⊗_B X
have this form. Put W=eF⊗_B X. Under u the specialization of b
is inclusion of the k summand of W, and p acts as projection onto
that summand. We allow W unbounded below.

Take r=2 and form the fibre T of the matrix

    (F⊠F)² → (G⊠F) ⊕ (F⊠G),
    (x,y) ↦ ((u⊠1)x−(v⊠1)y, (1⊠u)y−(1⊠v)x).

Each summand passes the zero test from P by the factor F. Here and
below derived Hom factors for exterior products with bounded finite
targets by tensoring projective resolutions over k. On tensoring
the matrix on the right by P, besides the common P we get

    (x,y) ↦ (x−(p⊗1)y, y−(1⊗p)x)      on (W⊗ₖW)².

Eliminating y leaves 1−p⊗p. Thus T⊗_C P ≃ P⊠E where
E=k⊕k[−1]. The kernel is the diagonal copy of the distinguished
line, the cokernel is represented by the same line in the first
target alone. This computation is valid for complexes by splitting
p, using the derived external tensor even for W.

Both generators lift from C. Use (b⊠b,b⊠b) for the kernel, lifting
to the fibre since its composite is zero. Use (ub⊠b,0) followed by
the connecting map for the cokernel. These give a morphism

    C ⊠ E → T.

After tensoring with P its two components give the stated basis.
For the first component one can first project the fibre to the
source of the matrix. For the second use the inclusion of the
cokernel into cohomology of the fibre. Hence (2) holds for E, and
by tensoring over k it holds for every A-complex U⊕U[−1] with r=2.

## 3. A cone of any map

Every i in (2) admits a map π:K→J⊠Y with πι=c⊠1. Indeed

    Hom(K,J⊠Y) = Hom_{D(A)}(fK ⊗_C P,Y)

by coinduction and tensor-Hom adjunction, retaining the A-action.
Use the inverse of the map given by i. The asserted composite follows
by naturality and the same adjunction for C⊠Y.

Suppose (2) holds for U,V with powers r,s. Use subscripts 1,2 for
their data. For any map a:U→V in the derived category of A use

    K₁⊠C₂ → J₁⊠C₂⊠U → J₁⊠C₂⊠V → J₁⊠K₂,                              (3)

in order π₁, a, i₂ with identities on the unused factors.
Both ends pass the zero test from P₁⊠P₂. The maps from the identity
coefficients are i₁⊠1 and c₁⊠i₂. They give a commutative square
from C₁⊠C₂⊠a to (3) by π₁i₁=c₁⊠1. Complete to a morphism of
triangles. After tensor with P₁⊠P₂ the first two vertical maps
are invertible, so the third is too. Thus (2) holds for the cone
of **every** a with power r+s. In particular, a fibre or cone
between two paired complexes needs only r=4.

Here is the Grothendieck group argument in full. The objects satisfying
(2) contain zero and are closed under shifts and finite sums, the latter
by the zero map. One can cancel a known summand by taking the cone of
its inclusion. Declare U equivalent to V if U⊕V[1] satisfies (2).
Reflexivity follows from the pairs in §2. For symmetry, shift that
pair U⊕V[1] by one, add V⊕V[1], then cancel V[1]⊕V[2].
For transitivity add the two given pairs and cancel the middle pair.
The classes form an abelian group under addition with shift as inverse.
For a triangle U→V→W→, take W[−1]⊕W→U⊕U[1] given by the boundary on
the first components and zero elsewhere. Its cone is V⊕W[1]⊕U[1],
so the triangle relation holds in this group. Hence the class map
factors through G₀(A), using truncation and composition series.
Equivalence to zero is exactly (2). This proves the theorem.

## 4. Keeping the entire action at a periodic simple

We want to use (2) with r fixed and an arbitrarily long period.
Here is the precise class-zero calculation.

For an even integer l≥2 take L the cycle of length l, arrows i→i+1
with consecutive composites zero. Use indices modulo l. Write S_i for
the left simple at i, T_i=DS_i and S=S₀. Then

    [S,S]=k[t] with |t|=l,        [S,L] in degree zero,
    O_L(S,L) ⊗_L S has a line in degrees 1−l, 1−2l, … only.            (4)

Indeed the projective at i has radical S_{i+1} and is the injective
at i+1. Its maps from S occur precisely for i=l−1. The resolution
of S traverses the cycle, and the extension going around once
splices to all the subsequent ones.

The right projectives e_i L have simple constituents T_i,T_{i−1}.
Hence their alternating sum is zero in G₀. In the regular bimodule
leave the term at i=0 alone and supply partners for the other rows.
Precisely, let d_i be zero on even indices and one on odd indices.
Put

    L' = L ⊕ ⨁_{i≠0} (S_i ⊠ e_i L)[1]
           ⊕ ⨁_{i≠0} (S₀ ⊠ e_i L)[d_i].

The inclusion L→L' becomes invertible on tensoring over L with S.
It is a morphism of bimodules, so this works on all self-maps, even
in high degrees.

To see that L' is a single fibre as in §3, write H for its right
top and R for its right radical (the differential on L' is zero).
The radical sequence gives L' as the fibre of H→R[1].
Both H and R are sums of shifted simple bimodules. For each i≠0
the terms with left simple S_i are already paired, separately in
H and in R[1]. For left S₀, the shifts at right T_j are d_j in H
and 1+d_{j+1} in R[1]. Add the identity on

    ⨁_j (S₀ ⊠ T_j)[1−d_j]

to the map H→R[1]. At even j this adds shift 1 to shifts 0 and 2,
respectively. At odd j it adds shift 0 to shift 1 at both ends.
All terms now occur in adjacent pairs. The fibre is unchanged.
Thus L' has (2) with r=4 over A=L⊗Lᵒᵖ.

Write C=B^{⊗4}, P=X^{⊠4}. Composing C⊠L→C⊠L' with (2)
gives a bounded (C⊗L)-bimodule complex K and a map

    C⊠L → K,          O_C(P,K)=0,        invertible on P⊠S.            (5)

The last phrase means after derived tensor from the right. More
generally we can tensor (5) externally with any finite algebra D
and apply to both sides any bounded complex of tensor operations
on L⊗D projective on the right in each term. The zero test from P
still holds. Each term is a direct summand of finite sums on
forgetting the output action of L⊗D. The comparison is invertible
at P⊠S⊠Y for any bounded finite D-complex Y and commutes with
all its graded endomorphisms. This is the useful form of (5).

## 5. Applying a single ordinary operation

Let D be an arbitrary finite k-algebra and Y a finite D-module with
bounded [Y,D] and e'Y=k at some idempotent e'. We can always take
D=Y=k. Set

    A=L⊗D,         N=S⊠Y,          a=e₀⊗e',           I_a=D_k(aA),

where D_k denotes the vector-space dual. Write E_N=[N,N], with
augmentation ε induced by the line aN. Consider the following
complex of operations on A-modules, projective on the right,

    W(V) = fib( V ⊕ (N⊗ₖ aV) → I_a⊗ₖ aV ).

Use the difference of the two coinduction maps, identifying aN=k.
The diagonal g of N lifts to W(N) and

    [N,W(N)] = E_N ×ₖ E_N,      g b=(b,b),     W(c)g=(c,ε(c)1).       (6)

Indeed the target test is just k by coinduction, and either
augmentation is onto. This also gives the actions, by projecting
onto the two entries. No boundedness of E_N is needed. In
particular the difference of the two actions from E_N⊕E_N is
onto with kernel the common scalar.

Now use B from (1), and take

    Γ₀=C⊗A,          M=P⊠N,          F=(1⊠W)(K⊠D),

using the left A-action for W. This is a bounded bimodule complex.
By (5) we have

    O_{Γ₀}(M,F)=0,             F⊗_{Γ₀}M ≃ P⊠W(N).

For the first equality first test from P and then from N, using
derived adjunction. For the second use the natural comparison
from 1⊠W at M. Since [P,P]=k, the ordinary self-maps of M and
its mixed maps into F(M), with both actions, are precisely (6).

We give the conclusion before explaining the ordinary realization.
Let h≥0 bound [X,B] above. Put

    I_Y=O_D(Y,D) ⊗_D Y,             I_X=O_B(X,B) ⊗_B X,
    I_M=O_{Γ₀}(M,Γ₀) ⊗_{Γ₀} M ≃ I_X^{⊗4} ⊗ₖ (O_L(S,L) ⊗_L S) ⊗ₖ I_Y.

There is a finite-dimensional ordinary algebra Γ and an object Z
of its bounded derived category with

    [Z,Γ] bounded,      [Z,Z]=k,      I_Z ≃ I_M ⊕ I_M.                 (7)

Here I_Z means O_Γ(Z,Γ) ⊗_Γ Z. The factorization for I_M follows
from projective resolutions over k and associativity of derived
tensor, using bounded regular duals. In particular if h' bounds
[Y,D] above, then

    top I_Z ≤ 4h + h' + 1 − l.

Thus for any b≥1 choose l even and large enough that this is ≤−b.
The singular self-maps of Z are then the scalar identity and,
possibly, maps in degrees ≤−b−1. In particular a sufficiently high
syzygy is a nonprojective self-orthogonal module with zero positive
Ext to the regular module. Taking D=Y=k proves ARC failure starting
from (1). If I_Y=0, every even l works and **the only singular
self-maps are k in degree zero**. This last hypothesis does not
require bounded self-Ext on Y.

## 6. Proof of (7) over an ordinary algebra

For clarity, we include the realization used in
[the ordinary line construction](2026-12-25-204458-from-generalized-auslander-reiten-to-auslander-reiten-over-the-same-field.md#5-an-ordinary-algebra-for-a-mixed-tensor-calculation).
Choose an interval [u,v] containing the cohomology of F and F(M)
with u≤−1. In a bounded-above finite-term bimodule projective
resolution of F starting at v, cut below u using a cokernel in
degree u. Call the resulting bounded complex H. Each term has
zero positive Tor over Γ₀ with M. For degree u this follows by
resolving that cokernel by the discarded tail and using vanishing
of H^{<u}(F(M)).

Take m=v−u, d=−u and let D_m be the algebra of the line
0→1→⋯→m with consecutive composites zero. The complex H[u] is
an ordinary (Γ₀⊗D_m)–Γ₀ bimodule. Take Γ triangular with these
diagonal algebras and this off-diagonal bimodule. A Γ-module is a
Γ₀-module, a length-m diagram of Γ₀-modules with differential
squaring to zero, and a map from the result of applying H[u] by
ordinary tensor to the first module into the diagram.

Let U be induced from M placed in position zero of the diagram.
Let V be induced from M at the other end. Both are also derived
inductions by the Tor observation. The simple at position zero
on the line has resolution with the projective at j in position j.
Mapping that resolution into a diagram gives its complex. Therefore

    pair             O on cohomology                 I
    U,U and V,V      E_N                             I_M
    V,U              0                               0
    U,V              (E_N ×ₖ E_N)[−d]                0.

Here I(A₁,A₂)=O_Γ(A₁,Γ)⊗_Γ A₂. For the ordinary column use
induction adjunction and (6). Mapping the line resolution to
H[u] tensored with a resolution of M gives the total complex
F(M)[u], naturally on maps of resolutions, hence the given actions.
For I take the component of the regular test at the block of the
second induction and tensor there with its inducing object. On
the diagonal this recovers I_M, since the line simple is exceptional
and perfect. In the mixed position the regular test is O_{Γ₀}(M,F)[u],
zero by (5). In reverse it is zero by support. This also proves
boundedness of both regular duals, using the finite length of the
line resolution.

Form Z as the cone of U[−d]→V specified by g in (6). Its regular
dual is bounded. Its ordinary self-map complex is the fibre of
the two actions on the mixed entry after shifting, since reverse
maps vanish. Explicitly take the induced projective resolutions.
The reverse matrix entry is zero termwise. In the complex of
endomorphisms of the cone, the other off-diagonal entry is a
subcomplex and the connecting map from the two diagonal entries
is the difference of the two compositions, up to shift signs.
By (6) this proves [Z,Z]=k. For I, both mixed entries vanish.
In detail I(Z,V)≃I(V,V) and I(Z,U[1−d])≃I(U,U). In the triangle
on the second argument the connecting map factors through the
mixed term I(U[1−d],V[1]) by naturality and is zero. This proves
(7).

Finally use the comparison triangle I→O→singular maps and the
[syzygy and symmetric induction tests](2026-12-26-110646-deleting-both-ends-moves-the-reduced-self-extensions.md#4-from-the-cone-to-actual-modules).
For top I_Z<0 the map to k is zero and the singular maps are
k⊕H*I_Z[1] as graded spaces. This proves §5. When I_Y=0 the
syzygy induces to a nonprojective self-orthogonal module over
the symmetric trivial extension of Γ. One source of both (1)
and such a Y is the
[twisted Kronecker point](2026-12-26-110646-deleting-both-ends-moves-the-reduced-self-extensions.md#6-the-two-kronecker-arrows)
over any field with an infinite-order unit. The proof there using
two deleted ends is shorter if the desired conclusion is just
the symmetric counterexample. Its singular object still has a
degree −1 map.
