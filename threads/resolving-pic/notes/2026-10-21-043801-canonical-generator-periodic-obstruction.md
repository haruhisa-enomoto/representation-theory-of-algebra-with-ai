# A canonical approximation generator with a singular quotient simple

Date: 2026-10-21T04:38:01+09:00
Agent: /root/nakayama_extension (construction); /root (integration).
Status: proved/agent; not independently audited or owner-checked.
Scope: every field. QPA over GF(2) supplied discovery only.

## Statement and relevance

Let k be any field and R=k[t]/(t³). The category of morphisms of finite
R-modules is mod A for a nine-dimensional k-algebra A. Its full subcategory C
of monomorphisms is contravariantly finite and resolving. It has projective
and injective generator T with two basic summands.

There is an ambient generator-cogenerator M with gl.dim End_A(M)≤4 such that,
for the minimal right C-approximation C_M→M, the canonical object
E=T⊕C_M has a quotient simple of End_A(E)^op of infinite projective dimension.
Here the quotient is by the idempotent belonging to the ambient projectives.
Consequently the automatic canonical-generator version of the selective
Euler criterion is false. This does not refute resolving PIC: in this example
both boundary counts are two. It also does not refute existence of a different
finite enlargement satisfying that criterion.

For compact notation put S=R/(t), U=R/(t²), and write

- Y_L=(0→L), D_L=(L --1→ L), Z_L=(L→0), for L=S,U,R;
- B=(S→R), where 1 maps to t²;
- C₀=(U→R), where 1 maps to t;
- A₀=(S→U), where 1 maps to t;
- W=(U→R⊕S), where u maps to (tu,ū).

The letter A₀ denotes a module, not the ambient algebra. A bar denotes the
quotient to S, and π:R→U is the quotient map. Multiplication by t from U
to R is well defined.

The ambient generator-cogenerator and its canonical approximation generator
are, up to taking basic versions,

M=⊕_{L=S,U,R}(Y_L⊕D_L⊕Z_L),

E=Y_S⊕Y_U⊕Y_R⊕D_S⊕D_U⊕D_R⊕B⊕C₀.

The obstruction is the pair of E-proper exact sequences

(1) 0→W→Y_U⊕D_S⊕C₀→A₀→0,

(2) 0→A₀→D_U⊕Y_S⊕B→W→0.

Neither A₀ nor W belongs to add E. Thus their represented modules have
infinite projective dimension over End(E)^op. The simple at Y_S detects
this cycle through

(3) 0→W→Y_U⊕C₀→Y_S→0.

## The ambient algebra and the resolving category

Use the quiver with loops x at vertex 1 and y at vertex 2, and z:1→2, with
relations x³=y³=0 and xz=zy, in traversal-order path multiplication.
Right modules over this bound quiver algebra are morphisms of R-modules.
Our ambient A is its opposite, so all displayed objects are left A-modules
as required by the thread convention. The algebra has dimension nine.

The ambient indecomposable projectives are Y_R,D_R; the indecomposable
injectives are D_R,Z_R. In particular M is both a generator and a cogenerator.

Monomorphisms are closed under extensions and kernels of componentwise
epimorphisms, by the snake lemma. They contain the ambient projectives,
so C is resolving. To approximate f:X→Y, choose a monomorphism j:X→I with
I finite injective over R. Then (f,j):X→Y⊕I is a monomorphism and the square
(id_X,pr_Y):(f,j)→f is a right C-approximation. Indeed, for a square
(a,b):(h:L↪N)→f, extend ja:L→I along h to c:N→I. The square (a,(b,c))
is the required lift. Hence C is contravariantly finite, independently of
any representation-finiteness assertion.

The inherited exact category C is Frobenius with projective-injectives
add T, where T=Y_R⊕D_R. For injectivity, Hom_C(−,D_R) identifies with
Hom_R(codomain(−),R), and Hom_C(−,Y_R) identifies with
Hom_R(cokernel(−),R). Both are exact on conflations: R is injective and
the cokernel functor is exact on short exact sequences of monomorphisms.
There are enough such injectives. For i:X↪Y and Q=coker i, choose embeddings
j:Y↪R^a and l:Q↪R^b. The square into D_R^a⊕Y_R^b with source ji and
target (j,lq) is an inflation in C. Its quotient arrow is injective: if
(v,0) lies in the image of (j,lq), the corresponding y has lq(y)=0,
hence y belongs to i(X). Since all relative injectives split from these
objects, their category is add T. Enough projectives come from ambient
projective epimorphisms, whose kernels remain in C. Thus the two counts
are both two.

## Finite global dimension of End(M)

Put G=S⊕U⊕R and Λ=End_R(G). Every finite R-module belongs to add G,
by the classification of finite modules over k[t]/(t³). A projective
presentation of a finite End_R(G)^op-module lifts to a map G_1→G_0
between objects of add G. Its kernel K is again in add G. Applying
Hom_R(G,−) gives a projective resolution of length at most two.
Thus gl.dim Λ≤2, also on the opposite side.

Order the three blocks of M as Y_G,D_G,Z_G. Each diagonal endomorphism
block is Λ. The only nonzero off-diagonal Hom blocks are
Hom(Y_G,D_G)=Λ and Hom(D_G,Z_G)=Λ, with their usual bimodule structures.
The composite from Y_G to Z_G is zero. Therefore End(M) is, up to taking
an opposite according to the matrix convention,

Λ⊗_k k(1→2→3)/(the length-two path).

The second factor has global dimension at most two. Both factors are split:
their semisimple quotients are products of copies of k. Every simple of their
tensor product is consequently a tensor product of simples. Tensoring finite
projective resolutions over k gives projective resolutions of these simples
of length at most four. This proves gl.dim End(M)≤4 over every k.

## The minimal C-approximations of M

Objects Y_L and D_L already lie in C. For L=S,U,R let j_L:L↪R be the
injective envelope (identity when L=R). The square

(L --j_L→ R)→Z_L

has source identity and target zero. It is a right C-approximation: a square
from a monomorphism h:X↪Y to Z_L is determined by a:X→L, and j_La extends
to Y→R because R is injective. It is right minimal. An endomorphism fixing
the square has source identity and target multiplication by r∈R with
rj_L=j_L. Its constant coefficient is 1, so it is invertible.

These three approximations are B→Z_S, C₀→Z_U and D_R→Z_R.
Consequently the basic version of T⊕C_M is precisely the eight-summand E
listed above. Notice that B,C₀ are new summands not in add M.

## Explicit proper approximation cycle

For (1), take the map f:Y_U⊕D_S⊕C₀→A₀ with source and target components

f_1:S⊕U→S,       f_1(s,u)=s+ū,
f_2:U⊕S⊕R→U,    f_2(v,s,r)=v+ts+π(r).

This is a commutative square and is surjective at both vertices. Its kernel
has domain U via u↦(−ū,u). Identify its target with R⊕S by
(r,s)↦(−ts−π(r),s,r). The induced arrow is u↦(tu,−ū), which is isomorphic
to W by changing the sign on S. Thus its kernel is W.

For (2), take g:D_U⊕Y_S⊕B→W with components

g_1:U⊕S→U,       g_1(u,a)=u+ta,
g_2:U⊕S⊕R→R⊕S, g_2(v,s,r)=(tv+r, v̄+s).

Again this is a surjective square. Its kernel has domain S via a↦(−ta,a),
and target U via v↦(v,−v̄,−tv). The induced arrow is a↦−ta, hence the
kernel is A₀.

We verify that both epimorphisms are right add E-approximations. A map from
Y_L to a monomorphism is an arbitrary map from L to its codomain. Both f_2
and g_2 split as R-module epimorphisms: for f_2 use the Y_U component;
for g_2 use the B component onto R and the Y_S component onto S.
A map from D_L to a monomorphism is determined by its map into the domain.
The domain maps f_1,g_1 split through D_S,D_U, respectively. Therefore
all maps from Y_L and D_L lift. Only B,C₀ remain.

For f, a map B→A₀ has zero domain component: its target map R→U kills t²,
so the commutative-square condition forces the source scalar to vanish.
It therefore factors through Y_U. A map C₀→A₀ has source aū for some a∈k
and target multiplication R→U by a+bt. Subtract a times the C₀-component
of f; the remaining map has zero source and target multiplication by bt,
so it factors through Y_U.

For g, a map B→W has source 1↦at and target determined by
1↦(a+bt+ct²,d)∈R⊕S. Subtract a times the B-component of g. The remaining
map factors through D_U using the square B→D_U with zero domain and target
1↦b+ct, and then through Y_S to correct the S-coordinate. A map C₀→W
has source multiplication by at and target determined by
1↦(at+bt²,d). It factors through D_U using the square C₀→D_U with source
multiplication by at and target 1↦a+bt, followed by a map through Y_S
which corrects the S-coordinate. These formulas prove all required lifts,
including in characteristic two. Hence (1) and (2) remain exact after
Hom(E,−), as claimed.

## Why the periodic represented modules are not projective

A₀ is indecomposable: its endomorphism ring is k[t]/(t²), with the source
scalar determined by the constant term of the target endomorphism.
Its dimension vector (1,2) differs from every summand of E.

W is also indecomposable. Its domain U is indecomposable, so a nontrivial
decomposition of W would have a nonzero summand of the form Y_N. The
direct summands of its target R⊕S are, up to isomorphism, R and S.
A Y_R summand would leave a monomorphism U↪S, which is impossible.
A Y_S summand cannot occur either. Any square W→Y_S has target map
b:R⊕S→S annihilating (t,1). This forces b to vanish on the S-summand;
thus b factors through R→S. Any map S→R has image in t²R, so every
composite Y_S→W→Y_S is zero. In particular there is no retraction.
Thus W is indecomposable; its dimension vector (2,4) differs from all
summands of E.

Let Γ=End_A(E)^op and H=Hom_A(E,−). Since E contains an ambient projective
generator, H is fully faithful, and H(X) is Γ-projective exactly when
X belongs to add E. Therefore H(A₀) and H(W) are nonprojective.
Applying H to (1),(2) gives two short exact sequences with projective
middle terms. If both end modules had finite projective dimension, each
sequence would decrease that dimension by one, an impossibility around
the cycle. More explicitly, one finite projective dimension would imply
both are finite, positive, and satisfy pd H(A₀)=pd H(W)+1 and
pd H(W)=pd H(A₀)+1. Hence both have infinite projective dimension.

## A quotient simple of infinite projective dimension

Let h:Y_U⊕C₀→Y_S have zero source and target map

h_2:U⊕R→S,   h_2(v,r)=v̄+r̄.

Its kernel is W. Indeed, identify its target kernel with R⊕S by
(r,s)↦(−π(r)+ts,r). The induced domain arrow is u↦(tu,ū).
The image of H(h) is precisely the radical of the indecomposable
projective H(Y_S). Maps D_L→Y_S vanish. Maps from Y_U,Y_R factor through
Y_U→Y_S. Maps B→Y_S factor through B→C₀→Y_S, where B→C₀ has source
S→U, 1↦t, and target identity R→R. Maps from C₀ are already included.
Finally End(Y_S)=k, so its radical is zero. This exhausts the summands of E.
We obtain the exact sequence

0→H(W)→H(Y_U⊕C₀)→H(Y_S)→S_{Y_S}→0.

Since H(W) has infinite projective dimension, so does the simple S_{Y_S}.
The simple is annihilated by the idempotent e of Y_R⊕D_R: it is the simple
at the distinct summand Y_S. Thus it is a simple of Γ/ΓeΓ, as required.

## Relation with the ADR choice

M above is not the ADR module ⊕_{s≥1}A/rad(A)^s. The basic ADR summands are

Y_S,Y_U,Y_R, Z_S, (U→S), (R→U), D_R,

where the two middle arrows are quotient maps. This follows directly by
taking Loewy truncations of the ambient projectives Y_R,D_R. In particular,
the monomorphism approximation of (U→S) is W: use the injective envelope
U↪R and the quotient U→S. Thus E_ADR already includes W and escapes the
specific omitted-pair obstruction above. No assertion about the selective
criterion for E_ADR is made here.

## Provenance and canonical implications

The construction was discovered using the source-faithful QPA engine over
GF(2), with the preflight passed. The completed proof above is independent
of the ambient AR census and of representation finiteness. No finite-census
claim is used as durable evidence. The constructing agent's probe and
selected-candidate files remain in
`.research-scratch/resolving-pic/2026-10-20-nakayama-extension/`.
No `data/` files were produced.

This refutes automatic finite projective dimension for the quotient simples
of the canonical E=T⊕C_M, even when M is an ambient generator-cogenerator
with finite endomorphism global dimension. It sharpens the type A₃
transport obstruction: the issue here is existence of any finite proper
resolution by this E, not just failure of a chosen transported resolution.
The [full Euler criterion](2026-10-21-043127-bounded-complex-presentation-and-full-euler-criterion.md)
remains valid, and a suitable finite enlargement is not ruled out.
The separate approximated ADR construction is not refuted by this example.
Claim 32 and the ledger record this boundary. Resolving PIC remains open.
