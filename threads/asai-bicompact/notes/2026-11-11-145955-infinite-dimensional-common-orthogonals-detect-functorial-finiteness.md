# Infinite-dimensional common orthogonals detect functorial finiteness

Date: 2026-11-11T14:59:55+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

A is a finite-dimensional algebra over a field k. Modules are right modules,
Mod A is the category of all modules and mod A that of finite-dimensional
ones. D = Hom_k(-,k). (T,F) is a torsion pair in mod A. Put

    D(T,F) = { W in Mod A : Hom_A(X,W) = 0 for all X in T,
                            Hom_A(W,Y) = 0 for all Y in F }.

This note does not settle Asai. It gives a criterion for functorial
finiteness in terms of Mod A, restates Asai with it, and derives one
constraint on a least counterexample.

The class D(M,N) below was introduced in the
[definable-core note](../../brick-semibrick-bicompact/notes/2026-08-11-141759-finite-point-free-definable-core.md),
which proves that it is definable and has no finite-dimensional points.
That note does not prove that it is nonzero for a pair that is not
functorially finite; Theorem 2 does.

## 1. Elementary facts

**Lemma 1.**

1. D(T,F) contains no nonzero finite-dimensional module, and every
   finite-dimensional submodule of an object of D(T,F) lies in F.
2. If T = T(M) and F = F(N), then
   D(T,F) = D(M,N) := { W : Hom_A(M,W) = 0 = Hom_A(W,N) }.
3. D(T,F) is closed under extensions, products, directed unions and images
   of maps between its objects.
4. D sends D(T,F) into the class D(DF,DT) of left modules.

Proof. (1) A finite-dimensional W in D(T,F) has tW = 0 and W/tW = 0. A
finite-dimensional submodule of W has no nonzero torsion submodule. (2) Let
Hom(M,W) = 0 and f: X -> W with X in T(M) = Filt(Fac M). Take the first
step X_i of a Fac M-filtration with f(X_i) != 0. Then f induces a nonzero
map from X_i/X_{i-1}, a quotient of some M^r, to W. Dually, if Hom(W,N) = 0
and f: W -> Y with Y in F(N) = Filt(Sub N), take the first step Y_i
containing f(W); then W -> Y_i/Y_{i-1} is a nonzero map into a submodule of
some N^r. (3) Hom(X,-) for X finite-dimensional commutes with products and
directed unions. Hom_A(W,Y) = D(W tensor_A DY) for Y finite-dimensional,
and - tensor_A DY commutes with products because DY is finitely presented;
it commutes with directed unions. An image is a quotient of the source and
a submodule of the target. (4) For Y in F, Hom(DY,DW) = Hom_A(W,Y) = 0. For
X in T, Hom(DW,DX) = Hom_A(X,DDW) = D(X tensor_A DW) = DD Hom_A(X,W) = 0,
since X is finitely presented. ∎

## 2. The criterion

**Theorem 2.** (T,F) is functorially finite if and only if D(T,F) = 0.

Proof. Assume D(T,F) = 0. Let V be the class of all modules V with
Hom(T,V) = 0. It is closed under submodules, products and extensions, so
it is the torsion-free class of a torsion pair (TT,V) in Mod A. Let TT' be
the class of all modules X with Hom(X,F) = 0. It is a torsion class
containing T, so TT is contained in TT'. For X in TT', the quotient
X/t(X) by its TT-torsion submodule lies in V and in TT', hence in
D(T,F) = 0. So TT = TT'. By the tensor formula of Lemma 1(3), TT' is closed
under products.

Claim: every P in TT is the directed union of its finite-dimensional
submodules lying in T. Let P_0 be the sum of these submodules; it is a
directed union because a sum of two of them is a quotient of their direct
sum. Let g: X -> P/P_0 with X in T, and let Z be its image, a module in T.
Choose a finite-dimensional Z' in P mapping onto Z. Then Z' meets P_0 in a
finite-dimensional module, contained in some finite-dimensional T_1 in T
inside P_0. Now (Z'+T_1)/T_1 = Z'/(Z' meet P_0) = Z is in T, so Z'+T_1 is
in T, hence inside P_0, and Z = 0. So P/P_0 is in V. It is also in TT, so
P = P_0.

Let X be finite-dimensional. Let f_i: X -> T_i run over all maps from X to
a set of representatives of T, and let f: X -> P = prod T_i be the product
map. P is in TT' = TT, so the finite-dimensional module f(X) lies in a
finite-dimensional submodule T' of P belonging to T. Each f_i is the
composite of X -> T' with a projection, so X -> T' is a left
T-approximation. A torsion class is always contravariantly finite, so T is
functorially finite.

Conversely let (T,F) be functorially finite. Then F = Sub C for a
finite-dimensional C in F: a right F-approximation C -> DA has this
property, because an embedding of Y in F into a power of DA factors
through a power of C. Let W be a nonzero object of D(T,F) and w a nonzero
element. Let W_j run over the finite-dimensional submodules containing
W_0 = wA. All W_j are in F by Lemma 1(1). The images of
Hom(W_j,C) -> Hom(W_0,C) form a directed decreasing family of subspaces of
a finite-dimensional space; let I be the smallest one. Every W_j embeds in
a power of C, so every image, hence I, contains a map not killing w. The
spaces Hom(W_j,C) are finite-dimensional, so the fibres over a fixed g in
I are nonempty affine subspaces forming an inverse system, and such a
system has nonempty limit (linear compactness). So g extends to a map
W -> C, which is nonzero. This contradicts Hom(W,F) = 0. ∎

**Corollary 3.** For finite-dimensional M, N over A the following hold.

1. (T(M),F(N)) is a torsion pair (a bicompact pair) iff Hom(M,N) = 0 and
   D(M,N) contains no nonzero finite-dimensional module.
2. It is a functorially finite torsion pair iff Hom(M,N) = 0 and
   D(M,N) = 0.
3. Equivalently, with L = DN: the pair is bicompact iff M tensor_A L = 0
   and no nonzero finite-dimensional k-algebra R with a homomorphism
   A -> R has M tensor_A R = 0 = R tensor_A L; it is functorially finite
   iff no nonzero k-algebra R at all has these properties.

So Asai's conjecture over k is the statement: if Hom(M,N) = 0 and no
nonzero finite-dimensional module X has Hom(M,X) = 0 = Hom(X,N), then no
nonzero module has.

Proof. (1) is the common-orthogonal criterion of
[Claim 12](../CLAIMS.md#12-bounded-generators-give-finite-bicompact-detection-and-fixed-algebra-specialization):
for X finite-dimensional in ^perp N, the quotient of X by its
T(M)-torsion submodule lies in D(M,N). (2) follows from (1), Lemma 1(2)
and Theorem 2; if D(M,N) = 0 the pair is a torsion pair by (1). (3) For
A -> R and an R-module X, Hom_A(M,X) = Hom_R(M tensor_A R,X) and
X tensor_A L = X tensor_R (R tensor_A L), so every R-module lies in
D(M,N), and R itself is nonzero. Conversely, for W in D(M,N) put
R = End_k(W)^op with A acting through right multiplication. As a left
A-module R is Hom_k(W,W) with A acting on the source, and as a right
A-module it is Hom_k(W,W) with A acting on the target. For finitely
presented M and L the natural maps

    M tensor_A Hom_k(W,W) -> Hom_k(Hom_A(M,W),W),
    Hom_k(W,W) tensor_A L -> Hom_k(W,W tensor_A L)

are isomorphisms: they are for M = A and L = A, and both sides are right
exact. Both targets vanish. R is finite-dimensional iff W is. ∎

**Corollary 4 (null chains).** A bicompact pair (T(M),F(N)) is not
functorially finite iff there is an infinite chain
0 != W_0 < W_1 < W_2 < ... of finite-dimensional modules in F such that
every restriction map Hom(W_{i+1},N) -> Hom(W_i,N) is zero.

Proof. The union W of such a chain has Hom(M,W) = 0, since an image of M
lies in some W_i, and Hom(W,N) = lim Hom(W_i,N) = 0. Conversely let W be
nonzero in D(M,N) and W_i a finite-dimensional submodule. The images of
Hom(W',N) -> Hom(W_i,N) over finite-dimensional W' containing W_i have a
smallest member, and its elements extend to W as in the proof of
Theorem 2. So the smallest image is zero and is attained by some
W' = W_{i+1}. ∎

In such a chain W_0 lies in the i-th iterate of the reject of N in W_i.
So the length of the filtration of F-modules by submodules of powers of
N is unbounded.

## 3. A least counterexample

**Proposition 5.** Let (T,F) = (T(M),F(N)) be bicompact and I a two-sided
ideal of A such that the restricted pair (T meet mod A/I, F meet mod A/I)
is functorially finite. Let W be a nonzero object of D(M,N). Then:

1. W/WI is a directed union of finite-dimensional submodules lying in T;
2. WI is infinite-dimensional, and so is W/ann_W(I);
3. if V is a submodule of W with VI finite-dimensional, every nonzero
   submodule of V has a nonzero map to N.

The hypothesis holds for every nonzero I when A is a counterexample to
Asai of least dimension over k, because restrictions of bicompact pairs to
quotient algebras are bicompact. In particular W is faithful.

Proof. (1) W/WI is an A/I-module with no nonzero map to a module in F.
Its quotient by the torsion submodule for the torsion class of Mod A/I
generated by T meet mod A/I lies in the class D of the restricted pair,
which is zero by Theorem 2. The claim in the proof of Theorem 2 does not
use functorial finiteness and gives the directed union.

(2) Suppose S = WI is finite-dimensional. By (1), W is the directed union
of submodules W_j containing S with W_j/S finite-dimensional in T. Each
W_j is finite-dimensional, hence in F. A map W_j -> N vanishing on S
factors through W_j/S in T and is zero. So restriction
Hom(W_j,N) -> Hom(S,N) is injective. Its images decrease with j and
become constant. If the constant image contains g != 0, the unique
extensions of g to the W_j are compatible and give a nonzero map W -> N.
So the images are zero for large j, hence Hom(W_j,N) = 0. A nonzero
module of F = F(N) has a nonzero map to N, so W_j = 0 for large j and
W = 0, a contradiction. The second statement is the first one for DW and
the opposite algebra, by Lemma 1(4): I.DW is contained in D(W/ann_W(I)).

(3) A nonzero submodule V' of V with Hom(V',N) = 0 lies in D(M,N) and
V'I is finite-dimensional, against (2). ∎

For a socle path p from a to b (see the
[one-step note](2026-11-11-125207-one-socle-step-adjunctions-and-hulls.md))
and I = kp, the module Wp is a direct sum of copies of E_b; their number
is the rank of p on the top of W at a. So in a least counterexample every
W in D(M,N) has infinitely many independent top elements at a with
independent images under p. This is consistent with the unbounded number
r of that note. Also (rad A)p = 0, so W rad A is annihilated by I, and by
(3) every nonzero submodule of W rad A has a nonzero map to N.

## 4. A tested route

By Corollary 3(3) a counterexample needs a nonzero ring R under A without
finite-dimensional representations. If W is an endofinite object of
D(M,N) with endomorphism ring E, the last nonzero power of rad E times W
is again in D(M,N) (a sum of images of endomorphisms), and it is a
finite-dimensional vector space over the division ring E/rad E. So an
endofinite common orthogonal gives a representation of A over a division
ring Delta. If Delta is finite over its centre this gives a
finite-dimensional common orthogonal over a field. So Delta must be
infinite over its centre, as for the Weyl skew field.

The first candidate, the Beilinson algebra of the homogenized Weyl
algebra, is treated in the
[Weyl-plane note](2026-11-11-155655-chain-lemmas-and-the-weyl-plane-test.md).
An earlier version of this section claimed that the candidate fails
because any two curves in that plane meet. That argument assumed that M
and N are sheaves on curves and is withdrawn. What is proved is weaker:
the full Weyl localization is not a witness ring for a bicompact pair,
and one natural cocompact class is not compact. Pairs with only some Weyl
modules among their common orthogonals are not excluded.

## Canonical implications

- New Claim 27: Theorem 2, Corollary 3, Corollary 4, Proposition 5.
- Asai's conjecture stays open, including for two simples.
