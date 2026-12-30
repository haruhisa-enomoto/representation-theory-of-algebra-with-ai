# Equal dimension vectors and translation-permuted labels

Date: 2026-11-11T17:46:06+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

A is a finite-dimensional algebra over an algebraically closed field k.
Modules are finite-dimensional right modules unless said otherwise. tau is
the Auslander--Reiten translation. For modules M, N a common orthogonal is
a module X with Hom(M,X) = 0 = Hom(X,N).

This note does not settle Asai. Section 1 restates Asai's conjecture as an
elementary statement about two modules of equal dimension vectors.
Section 2 gives a second proof, without rank minimality, of the exclusion
of translation cycles of labels found by Codex in the
[translation-cycle note](2026-11-11-170724-canonical-translation-cycles-give-weak-separators.md).

## 1. Asai's conjecture for generators of equal dimension vectors

**Proposition 1.** The following are equivalent.

(a) Every bicompact torsion pair over every finite-dimensional k-algebra
is functorially finite.

(b) For every finite-dimensional k-algebra A and all nonzero modules M, N
with equal dimension vectors and Hom(M,N) = 0 there is a nonzero
finite-dimensional common orthogonal of M and N.

Proof. (a) implies (b). Suppose M, N have no nonzero finite-dimensional
common orthogonal. By
[Claim 27](../CLAIMS.md#27-a-torsion-pair-is-functorially-finite-iff-no-module-of-any-dimension-is-orthogonal-to-both-classes),
Corollary 3(1), (T(M),F(N)) is a bicompact torsion pair. By (a) it is
functorially finite, so T(M) = Fac X for a support tau-tilting module X,
and a weight theta in the interior of its g-vector cone is positive on
every nonzero module of T(M) and negative on every nonzero module of F(N)
(the numerical disjointness used in
[Claim 12](../CLAIMS.md#12-bounded-generators-give-finite-bicompact-detection-and-fixed-algebra-specialization)).
But M is in T(M), N is in F(N) and theta(M) = theta(N).

(b) implies (a). Suppose (a) fails and take a counterexample
(T,F) = (T(M),F(N)) over an algebra A with the least number n of simple
modules. By
[Claim 10](../CLAIMS.md#10-weak-separators-give-finite-stable-walls-and-rank-reductions)
there is no nonzero real weight that is nonnegative on T and nonpositive
on F. Let C be the convex cone in R^n spanned by the dimension vectors of
the modules in T and the negatives of the dimension vectors of the
modules in F. If C were not R^n, the origin would be a boundary point of
C and a supporting hyperplane at the origin would give such a weight. So
C = R^n. The vector z = dim N - dim M is integral, and C is spanned by
integral vectors, so z is a nonnegative rational combination of the
spanning vectors. Clearing denominators and using direct sums gives an
integer m >= 1 and modules X in T, Y in F with

    m (dim N - dim M) = dim X - dim Y.

Put M' = M^m + X and N' = N^m + Y (direct sums). Then M' and N' are
nonzero, have equal dimension vectors, Hom(M',N') = 0, T(M') = T and
F(N') = F. A common orthogonal of M' and N' lies in F and in T, so it is
zero. This contradicts (b). ∎

So Asai's conjecture over k is the statement: two nonzero modules of the
same dimension vector with no nonzero map from the first to the second
have a nonzero finite-dimensional common orthogonal.

**Remark 2 (bricks).** Let M, N be bricks with Hom(M,N) = 0.

1. If Ext^1(M,N) != 0, the middle term X of a nonsplit sequence
   0 -> N -> X -> M -> 0 is a common orthogonal. A map M -> X composed
   with X -> M is zero or an isomorphism, and an isomorphism would split
   the sequence; so it factors through N and is zero. Dually for maps
   X -> N.
2. If dim_k M = dim_k N and f: N -> M is nonzero, the image of f is a
   common orthogonal. M and N are not isomorphic, so f is neither
   injective nor surjective. An endomorphism of M with image inside a
   proper submodule is zero, and an endomorphism of N killing a nonzero
   submodule is zero.

So for bricks, (b) can fail only if Hom(N,M) = 0 and Ext^1(M,N) = 0 as
well. If M and N lie in one irreducible component of a module variety,
(b) holds because both orthogonality conditions are open and nonempty
there; this is the argument for geometrically irreducible algebras in
Claim 4.

**Lemma 2a (descent).** Let (T,F) be a torsion pair, U in T and V in F
nonzero with equal dimension vectors, and f: V -> U a nonzero map. Then
ker f is in F, coker f is in T, both are nonzero, and they have equal
dimension vectors of smaller total dimension. So if d is a nonzero common
dimension vector of a module in T and a module in F of least total
dimension, then Hom(V,U) = 0 for all U in T and V in F of dimension vector
d; in particular no simple module lies in the socle of such a U and in the
top of such a V. In the same way, if M, N are as in Proposition 1(b) and
f: N -> M is nonzero, then coker f and ker f are again as in
Proposition 1(b).

Proof. If ker f = 0 then f is bijective because the dimension vectors
agree, and its inverse is a nonzero map from T to F. The dimension vectors
of ker f and coker f agree because those of V and U do. A map from coker f
to ker f gives a map M -> N, which is zero; since M -> coker f is
surjective and ker f -> N injective, the map is zero. ∎

**Lemma 2b.** In a counterexample (T,F) with the least number n of simple
modules, every vector of Z^n is of the form dim X - dim Y with X in T and
Y in F.

Proof. The set S of these differences is closed under addition and, by the
proof of Proposition 1, spans R^n as a convex cone. For s in S the vector
-s is a nonnegative rational combination of elements of S, so m(-s) is in
S for some m >= 1, and -s = (m-1)s + m(-s) is in S. So S is a subgroup.
It contains the dimension vector of every simple module in T and the
negative of the dimension vector of every simple module in F. ∎

## 2. Labels permuted by the translation

Let (T,F) be a bicompact torsion pair. Its upper labels are pairwise
Hom-orthogonal bricks in F. For a set S of upper labels, Filt(S) is an
abelian length category whose simple objects are the members of S, and
kernels, cokernels and extensions in it are those of mod A.

**Proposition 3.** Let S be a nonempty set of upper labels such that every
U in S is non-injective and tau^{-1}U is isomorphic to a member of S. Then:

1. U -> tau^{-1}U is a permutation pi of S, and for U, U' in S the space
   Ext^1(U',U) is one-dimensional if U' = pi U and zero otherwise;
2. Filt(S) contains an indecomposable injective A-module.

Dually, if tau permutes a nonempty set S of non-projective lower labels,
then Filt(S) contains an indecomposable projective A-module.

Proof. (1) tau^{-1} is injective on isomorphism classes of non-injective
indecomposables, and S is finite. So pi is a permutation, every U in S is
non-projective and tau(pi U) = U. Let 0 -> U -> E_U -> pi U -> 0 be the
almost split sequence, with class eta. Let xi be a nonsplit sequence
0 -> U'' -> X -> pi U -> 0 with U'' in S. The map X -> pi U is not a
split epimorphism, so it factors through E_U. This gives a map of
sequences that is the identity on pi U, with a map f: U'' -> U on the
left, and eta is the pushout of xi along f. Since eta != 0, f != 0, so
U'' = U and f is a nonzero scalar. Hence xi is a multiple of eta.

(2) Suppose no indecomposable injective module lies in Filt(S). Write
W = Filt(S). I claim that for every m >= 1 and every U in S there is a
module U[m] in W, with U[1] = U, such that:

- (i) U[m] is uniserial in W of length m, with composition factors
  U, pi U, ..., pi^{m-1} U from the socle up;
- (ii) tau^{-1}(U[m]) is isomorphic to (pi U)[m];
- (iii) if m >= 2 there is an almost split sequence
  0 -> U[m-1] -> (pi U)[m-2] + U[m] -> (pi U)[m-1] -> 0,
  where V[0] = 0.

For m = 1 this is the hypothesis. Assume it for all lengths up to m, and
let U be in S. By (ii) U[m] is not injective; let
0 -> U[m] -> B -> (pi U)[m] -> 0 be the almost split sequence. If m = 1
put Y = B = E_U, a nonsplit extension of pi U by U, hence uniserial of
length 2 with socle U. If m >= 2, by (iii) there is an irreducible map
U[m] -> (pi U)[m-1], so B = (pi U)[m-1] + Y for some Y. The component
p: U[m] -> (pi U)[m-1] is irreducible and not injective by dimensions, so
it is surjective; its kernel is a subobject of length one of the
uniserial object U[m], so it is the socle U. The component
(pi U)[m-1] -> (pi U)[m] is irreducible and not surjective, so it is
injective with cokernel a simple object C of W. The square formed by an
almost split sequence is a pushout and a pullback. So Y -> (pi U)[m] is
surjective with kernel isomorphic to U, and f: U[m] -> Y is injective
with cokernel C. Thus Y is in W and has length m+1. If Y had a simple
subobject outside f(U[m]), it would map isomorphically onto C, Y would
be f(U[m]) + (this subobject), f would be a split monomorphism, and the
almost split sequence would split. So every simple subobject of Y lies
in the uniserial object f(U[m]), hence equals f(U). The kernel of
Y -> (pi U)[m] is a simple subobject, so it is f(U), and
Y/f(U) = (pi U)[m] is uniserial. Hence Y is uniserial of length m+1 with
the composition factors of (i). Put U[m+1] = Y; then (iii) holds for m+1.

For (ii): U[m+1] is indecomposable and not injective by the assumption.
The map U[m] -> U[m+1] is irreducible, so there is an irreducible map
tau^{-1}(U[m]) = (pi U)[m] -> tau^{-1}(U[m+1]). So tau^{-1}(U[m+1]) is an
indecomposable summand of the middle term of the almost split sequence
starting at (pi U)[m], which by the same construction for pi U is
(pi^2 U)[m-1] + (pi U)[m+1]. If it were (pi^2 U)[m-1], then by (ii) in
length m-1 we would get U[m+1] = (pi U)[m-1], which has smaller
dimension. So tau^{-1}(U[m+1]) = (pi U)[m+1]. This proves the claim.

So W has uniserial objects of every length. By (1) the extension quiver
of the simple objects of W is a disjoint union of oriented cycles. The
complete basic model Gamma of W from
[Claim 19](../CLAIMS.md#19-central-and-polynomial-identity-criteria-for-finite-canonical-models)
is then a continuous quotient of a finite product of complete path
algebras of oriented cycles. Each of these is a finitely generated module
over a central power series ring in one variable, so Gamma satisfies a
polynomial identity. By Claim 19 Gamma is finite-dimensional. Then the
length of a uniserial object of W is at most dim Gamma, a contradiction.

The dual statement is (2) for the opposite algebra and the pair (DF,DT),
whose upper labels are the duals of the lower labels of (T,F). ∎

**Corollary 4.** Let (T,F) be a bicompact torsion pair with DA in T. Then
no nonempty set of upper labels is permuted by tau^{-1}. If A is in F, no
nonempty set of lower labels is permuted by tau. Both hold in a
counterexample to Asai of least dimension, by
[Claim 29](../CLAIMS.md#29-in-a-least-counterexample-all-projectives-are-torsion-free-and-all-injectives-are-torsion).

Proof. If DA is in T, a nonzero injective module in F would lie in T and
F. Upper labels are then non-injective, and Proposition 3(2) excludes the
permutation. Dually for A in F. ∎

Comparison. Codex's note proves that such a permuted set gives a nonzero
weak separator when DA is in T, and then excludes it in a counterexample
of least rank by Claim 10. Corollary 4 needs no rank minimality; it uses
Claim 19 instead of Claim 10. The two proofs are independent.

## Canonical implications

- New Claim 30: Proposition 1, Remark 2, Proposition 3, Corollary 4.
- Asai's conjecture stays open.
