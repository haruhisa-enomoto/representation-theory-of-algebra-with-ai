# Resolving projective–injective counting in characteristic zero

Date: 2026-12-27T10:47:52+09:00
Agent: Codex /root. The two transfers are due to /root/winding.
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let k be an algebraically closed field of characteristic
zero and A any finite-dimensional k-algebra. Let C be a full additive
summand-closed contravariantly finite resolving subcategory of finite
left A-modules, with the inherited exact structure. Then C has exactly
s(A) nonisomorphic indecomposable relative injectives, where s(A)
counts simple A-modules up to isomorphism. This equals the number of
indecomposable relative projectives.

The two new inputs are the
[Hochschild transfer calculation](2026-12-27-104348-two-hochschild-transfers-of-a-counital-bimodule.md)
and the [cyclic homology argument](2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md).
The first compares two operators on Hochschild homology. It gives
equality of traces in degree zero and projections onto the same image
in positive degrees. The second shows that the difference is nilpotent
on the radical part in degree zero. The quotient therefore gives
equality of two integer traces.

## Proof via the restriction construction

We use the following consequence of the two inputs. Take a
finite-dimensional split k-algebra R and a finite R-bimodule M
projective separately on both sides. Suppose that bimodule maps

    ε : M → R,       Δ : M → M⊗_R M

satisfy (M ε)Δ=(ε M)Δ=1 and coker Δ is projective over
R⊗ₖRᵒᵖ. Then M⊗_R− has the same trace on the split Grothendieck
group of projectives as on the ordinary composition group of R.
This is equation (3) of the cyclic homology argument, using
characteristic zero. In particular R need not have invertible Cartan
matrix. Split means that the semisimple quotient is a product of
matrix algebras over k.

Write p=s(A) and i for the number of relative injective types.
The [finite cogenerator result](../../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md#finite-injective-cogenerators)
ensures that i is finite. The relative projectives are exactly the
ambient projectives since an epimorphism from a projective onto a
member of C has kernel in C. Take V=C^⊥, using positive Ext degrees.
Then (C,V) is a complete hereditary pair by the
[cotorsion-pair correspondence](2026-10-08-195746-good-wakamatsu-equivalences.md)
and the resolving approximation argument. The core C∩V is add T,
where T is the basic sum of the relative injectives.

By the [restriction construction of /root/fresh](2026-12-26-113923-restriction-to-projectives-over-a-morita-equivalent-subalgebra.md)
there is a unital inclusion of finite-dimensional k-algebras R⊂D with
D/R left projective over R. Write U for restriction and G=Hom_R(D,−)
for its right adjoint. With L=UG and K=ker(L→Id) one has

    K L takes all modules into projectives,
    2(trₚ L − tr₀ L) = i−p.                                   (1)

Here the traces use the two groups just specified, in that order.
All algebras involved are split because k is algebraically closed.
The representing bimodule M=L(R) is projective on both sides, and
K L is represented by a projective bimodule. Indeed its bimodule X
is right projective by exactness. For a full set of simple left
modules Sⱼ and one primitive idempotent eⱼ per type, lift the
isomorphism modulo the right radical from

    ⊕ⱼ (X⊗_R Sⱼ) ⊗ₖ eⱼ R    to    X.

The source is bimodule projective since X⊗_R Sⱼ is left projective.
The map modulo the radical exists by splitness and matrix block
decomposition. Any lift is epic by Nakayama and its kernel vanishes
by right projectivity of X and Nakayama again.

Let ε be the adjunction counit on R and use the natural transformation

    L=UG → UGUG=L²

obtained by inserting the unit of U⊣G between U and G. On R this
is Δ. The triangle identities give both retractions, and coker Δ
identifies with ker(ε M), the bimodule of K L. Thus the trace equality
applies to L, proving i=p by (1).

## A route using just the special precover

Here is a direct version of the reduction. It also explains which
numerical information the two transfers compare. It uses the exact
approximation and rank results of the thread, with the common section
obtained by the dual of /root/winding's simultaneous retraction
argument for preenvelopes.

Pass to a basic algebra without changing either count. Use an
[exact functorial special precover](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)

    0 → G → F → Id → 0,         F(mod A) ⊆ C,   G(mod A) ⊆ V.     (2)

Here G denotes the kernel functor in (2) independently of the notation
for coinduction above. Denote the last map by π. Use the same letters
for the representing bimodules of these k-linear exact functors.
They are right A-projective. Products in this argument mean
composition or the corresponding balanced tensor product.

### A section of both maps from F² to F

The two maps Fπ and πF agree after composition with π. They give a
short exact sequence of bimodules

    0 → G² → F² → F ×_A F → 0.

Indeed πF is epic with kernel GF, on which the other map induces
Gπ:GF→G, epic with kernel G². This proves the assertion by projection
to one factor of the fiber product.

We have Ext¹_{Aᵉ}(F,G²)=0, where Aᵉ=A⊗ₖAᵒᵖ. To see it, filter G²
by its right radical powers. Since G² is right projective, each
subquotient is a sum of terms G²(S_i)⊗ₖDₖ S_j for simple left
modules S_i,S_j and vector space duality Dₖ. Indeed each radical
layer of A is split semisimple as a bimodule. For these terms,

    Ext¹_{Aᵉ}(F,G²(S_i)⊗ₖDₖ S_j) = Ext¹_A(F(S_j),G²(S_i)) = 0.

For the first equality tensor a projective bimodule resolution of F
with S_j. It remains exact by right projectivity of F and gives a
left projective resolution. The second equality is orthogonality.
Lifting the diagonal F→F ×_A F now gives a bimodule map σ:F→F²
with (Fπ)σ=(πF)σ=1.

On C the sequence (2) splits objectwise, so G sends C into add T.
In particular GF is exact with values in add T, and its bimodule
is a sum of exterior terms T_a⊗ₖe_j A with T_a in add T. This follows
by the [rigid column lifting argument](2026-12-12-065537-exact-approximation-functors-and-morita-type.md#a-lifting-argument-with-noncommutative-coefficients):
the right simple columns belong to add T and the off-diagonal
differences of two lifts at successive right radical layers are
removed by Ext¹_A(T,T)=0.

### The endomorphism algebra

Let N be a basic additive generator of add(A⊕T), take R=End_A(N)
without an opposite, and put

    M=Hom_A(N,F N).

The right action is precomposition and the left action is
postcomposition by F of an endomorphism of N. Write W,Q for the
left adjoints of F,G, which exist by right projectivity of their
bimodules. On each X∈C,

    F X ≅ X ⊕ G X,        W X ≅ X ⊕ Q X,        Q X projective.

For the second decomposition apply Hom_A(X,−) to (2) as a sequence
of functors. The resulting sequence is exact by orthogonality and
splits by projectivity of the representable Hom_A(X,−). The functor
Hom_A(X,G−) is exact since G is exact with values in V, proving
projectivity of its representing object Q X. In particular F and W
both preserve add N.

Thus M is right projective by F N∈add N and left projective by
M≅Hom_A(W N,N). For any functor B preserving add N put
M_B=Hom_A(N,B N) as above. For two such functors B,D the map

    M_B⊗_R M_D → M_{D B},      x⊗y ↦ D(x)y

is an isomorphism by the usual evaluation isomorphism on add N
(first for N, then for finite direct sums and summands). It is
natural for transformations in either variable. Therefore π and σ
give the two maps ε,Δ for M, with both retraction identities. The
complementary summand coker Δ is M_{GF} because ker(π F)=GF and
the sequence is split by σ. Each exterior term above contributes

    Hom_A(A e_j,N) ⊗ₖ Hom_A(N,T_a)

with left and right factors projective on their indicated sides.
Hence the complementary summand is projective as an R-bimodule.

### The two traces

On left projectives Hom_A(X,N) for X∈add N, tensoring on the left
by M sends X to W X by adjunction. On right projectives Hom_A(N,X),
tensoring on the right by M sends X to F X by evaluation. The latter
action has the transpose matrix to the ordinary left composition
action by the perfect projective-simple tensor pairing. Consequently
the trace conclusion gives

    tr_{add N} W = tr_{add N} F,                                 (3)

where the traces use the free split group on indecomposable types.

For completeness the numerical conversion is as in the
[adjoint trace formula](2026-12-12-075846-adjoint-approximations-and-finite-hom-matrices.md#traces-on-the-closed-list).
Write r=rank K₀(C) for the exact structure on C, g for the action of
G on add T and q for that of Q on proj A. From the decompositions on
C the right side minus the left side of (3) is tr g−tr q. Now F is
exact into C. Composing its induced map G₀(A)→K₀(C) with inclusion
in both orders gives equal traces. On K₀(C) the trace is r+tr g by
(2) and rectangular trace cyclicity applied to G:C→add T and the
inclusion of add T. Here G carries conflations of C to split sequences
by self-orthogonality of T. On G₀(A) it is p+tr q by the adjunction
with W on projectives and the perfect projective-simple Hom pairing.
Thus (3) implies r=p. The
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
of /root/tensor_goodness gives 2r=p+i, so i=p.

One can also finish without the exact rank theorem. To see finiteness
of the ranks and the required sum, the map

    m:K₀(C)⊕K₀(V) → G₀(A),        (c,v) ↦ c+v

has a section x↦(F x,−G x) by (2). Its kernel consists of differences
([U],−[U]) for virtual classes U in the split group on add T. Indeed
subtracting the section composed with m gives such differences since
G(C) and F(V) lie in add T. The latter membership follows from
extension closure of V. These differences are independent on the
indecomposable basis since (c,v)↦G c+F v to the split group is well
defined by self-orthogonality and takes ([U],−[U]) to −[U]. Thus
both exact groups have finite rank and their ranks sum to p+i.
Repeat the argument for the dual complete pair (DₖV,DₖC) over the
opposite algebra. It gives rank K₀(V)=p and again i=p.

This direct proof works over any characteristic-zero field when
both A and End_A(T) are split. Indeed R=End_A(N) is then split
because its indecomposable labels come from A and T. All the
approximations and column calculations above use only splitness.
Alternatively the assertion for a split pair follows by extending
scalars to an algebraic closure using the
[finite certificate](2026-10-21-031616-finite-completeness-certificates.md),
which then preserves both counts.

## Canonical implications

This proves resolving PIC over every algebraically closed field of
characteristic zero, including ℂ. In the same scope the
[equivalent counting statements](../CLAIMS.md#4-equivalent-resolving-dualizing-exact-and-good-wakamatsu-counting-conjectures)
hold. In particular every good Wakamatsu tilting module has exactly
s(A) indecomposable summand types. The theorem imposes no growth,
grading, Cartan or representation-type assumption. Neither the general
Artin case nor counting for arbitrary stable equivalences follows from
this argument.
