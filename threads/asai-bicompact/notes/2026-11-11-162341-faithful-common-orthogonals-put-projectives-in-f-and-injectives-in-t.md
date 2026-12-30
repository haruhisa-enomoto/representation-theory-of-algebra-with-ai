# Faithful common orthogonals put projectives in F and injectives in T

Date: 2026-11-11T16:23:41+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

Conventions are those of the
[common-orthogonal note](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md):
A is a finite-dimensional algebra over a field k, modules are right
modules, (T,F) is a torsion pair in mod A and D(T,F) is the class of all
modules W with Hom(T,W) = 0 = Hom(W,F).

This note does not settle Asai. It strengthens the structure of a least
counterexample recorded in
[Claim 23](../CLAIMS.md#23-a-least-asai-counterexample-has-a-faithful-brick-label-and-induction-kernel-modules-have-infinite-heart-length).

## Statement

**Proposition 1.** Let W be a faithful module in D(T,F). Then every
finitely generated projective module lies in F and every
finite-dimensional injective module lies in T. In particular
Hom_A(DA,A) = 0, and A has no nonzero projective-injective module.

**Corollary 2.** Let A be a counterexample to Asai of least dimension
over k, with bicompact pair (T,F) = (T(M),F(N)) that is not functorially
finite. Then A is in F and DA is in T. Hence:

1. Hom(M,A) = 0 = Hom(DA,N), and Hom_A(DA,A) = 0;
2. the hypotheses "A in F" of
   [Claim 20](../CLAIMS.md#20-bicompact-cotilting-hearts-have-tilting-natural-boundary-representations)
   and "DA in T" of
   [Claim 21](../CLAIMS.md#21-cokernel-and-tor-criteria-for-two-sided-bicompact-boundaries)
   hold together, without choosing a side;
3. for the ring epimorphism A -> E of
   [Claim 22](../CLAIMS.md#22-faithful-wide-subcategories-contain-finite-ring-epimorphisms-and-bicompact-pairs-descend-to-their-targets)
   with C = E/A, every W in D(M,N) has W tensor_A C = 0 and
   Hom_A(C,W) = 0. So W -> W tensor_A E is surjective, with target a
   directed union of finite-dimensional E-modules lying in T, and
   Hom_A(E,W) -> W is injective.

Claim 23 gave "DA in T or A in F", depending on the side of a faithful
label. Corollary 2 gives both.

## Proofs

Proof of Proposition 1. The right annihilators of the elements of W are
right ideals with zero intersection. A is finite-dimensional, so there
are w_1,...,w_n in W with no common nonzero annihilator. Then
a -> (w_1 a,...,w_n a) embeds A_A into W^n. W^n is in D(T,F), and a
finite-dimensional submodule of an object of D(T,F) is in F (Lemma 1 of
the common-orthogonal note). So A is in F, and F is closed under
submodules of finite direct sums and summands.

For a linear form h on W let f_h: W -> DA be the map
w -> (a -> h(wa)). It is A-linear. Its image is a finite-dimensional
quotient of W, hence a module in T. The sum of the images over all h is a
subspace of DA = Hom_k(A,k) whose annihilator in A is the set of a with
Wa = 0, which is zero. So the sum is DA. A finite sum of submodules in T
is in T. So DA is in T, and T is closed under quotients of finite direct
sums and summands.

A nonzero map from an injective to a projective would be a nonzero map
from T to F. ∎

Proof of Corollary 2. D(M,N) is nonzero by Theorem 2 of the
common-orthogonal note, and each of its nonzero objects is faithful by
Proposition 5 there. Apply Proposition 1. (1) follows from M in T, N in F.
(2) is a restatement. For (3): Claim 22 gives C in T and D(_A C) in F. So
Hom_A(C,W) = 0, and Hom_A(W,D(_A C)) = D(W tensor_A C) = 0. Tensor
0 -> A -> E -> C -> 0 with W, and apply Hom_A(-,W) to it. The module
W tensor_A E is an E-module with no nonzero map to an upper label, by
adjunction. The pair over E with the same labels is functorially finite
(Claim 22), so by Theorem 2 over E this module is a directed union of
finite-dimensional submodules in its torsion class, and these restrict
into T. ∎

## Remarks

For two simples E_1 in T and E_2 in F, Corollary 2 says that the socle
of A_A is a sum of copies of E_2 and the top of DA a sum of copies of E_1.

The kernel of W -> W tensor_A E is the image of Tor_1^A(W,C). I do not
know whether it lies in D(M,N). The following weaker statement holds.

**Proposition 3.** In the situation of Corollary 2(3), let W be in D(M,N)
and let t_E(W) be the largest submodule V of W with V tensor_A E = 0.

1. t_E(W) lies in D(M,N).
2. If t_E(W) != 0 for some W, the torsion class
   T_E = { X : X tensor_A E = 0 } = ^perp DE of mod A is contained in T,
   is cocompact and is not functorially finite.
3. If t_E(W) = 0 for every W in D(M,N), then Tor_1^A(E,E) != 0.

Proof. (1) The modules killed by - tensor_A E are closed under quotients,
sums and extensions, so t_E(W) exists. It is a submodule of W, so
Hom(M,t_E(W)) = 0. Every upper label U_j is an E-module, so
Hom_A(V,U_j) = Hom_E(V tensor_A E,U_j) = 0 for V = t_E(W). A module with
no nonzero map to an upper label has no nonzero map to N.

(2) By the same adjunction T_E is contained in ^perp U, which is T. So
Hom(T_E,V) = 0 for V = t_E(W). A finite-dimensional quotient of V is
killed by - tensor_A E, so it has no nonzero map to a module of
T_E^perp. Hence V lies in the class D of the torsion pair
(T_E,T_E^perp). Apply Theorem 2 of the common-orthogonal note.

(3) Let W != 0 be in D(M,N) and K the kernel of W -> W tensor_A E. K is
nonzero: otherwise W would be a directed union of modules in T, and its
finite-dimensional submodules are in F. Tensoring
0 -> K -> W -> W tensor_A E -> 0 with E shows that K tensor_A E is a
quotient of Tor_1^A(W tensor_A E,E). If Tor_1^A(E,E) = 0, then
Tor_1^A(Y,E) = 0 for every E-module Y (present Y by free E-modules and
use Y tensor_A E = Y). So K tensor_A E = 0 and K is inside t_E(W). ∎

## Tilting form

Let (T,F) = (T(M),F(N)) be a torsion pair with A in F and DA in T (for
example the pair of Corollary 2). Put V = tau^{-1} N and C_0 = tau M.

**Proposition 4.**

1. M has no projective summand and N no injective summand. For every
   module X, Hom_A(X,N) = D Ext^1_A(V,X) and
   Hom_A(M,X) = D Ext^1_A(X,C_0).
2. pd V <= 1 and id C_0 <= 1. So T is the class of finite-dimensional X
   with Ext^1(V,X) = 0 and F the class of Y with Ext^1(Y,C_0) = 0; the
   class of all modules W with Hom(W,N) = 0 is the tilting class
   V^{perp_1}. The weight <V,-> = hom(V,-) - ext^1(V,-) is defined on
   dimension vectors and is nonnegative on T.
3. For X in T and Y in F: Hom(X,V) = D Ext^1(V,tau X) and
   Hom(C_0,Y) = D Ext^1(tau^{-1}Y,C_0).
4. The following are equivalent: tau T is contained in T; tau^{-1} F is
   contained in F; V is in F; C_0 is in T; Ext^1(V,C_0) = 0;
   Hom(M,tau^{-1}N) = 0; Hom(tau M,N) = 0.
5. If some nonzero Y in F has tau^{-1}Y in T, the weight
   <tau^{-1}Y,-> is a nonzero weak separator of the pair.
6. Let A = Z_0 < Z_1 < ... be the universal extensions with
   Z_{k+1}/Z_k = V^{m_k}, m_k = dim Ext^1(V,Z_k). Then m_0 = dim N,
   m_{k+1} = m_k dim Ext^1(V,V), and every restriction
   Hom(Z_{k+1},N) -> Hom(Z_k,N) is zero.

Proof. (1) A projective summand of M lies in T and in F; same for N. The
Auslander--Reiten formulas give D Ext^1(V,X) = Hom(X,tau V) modulo maps
through injectives, for V finite-dimensional and X arbitrary, and
tau V = N. A map through an injective module factors through a direct sum
of finite-dimensional injectives, which are in T, so it is zero on N.
The second formula is dual, using Hom(M,P) = 0 for projective P.

(2) pd V <= 1 is equivalent to Hom(DA,tau V) = 0, which holds because DA
is in T and N in F. Dually for C_0. The rest follows from (1).

(3) Ext^1(V,tau X) = D of Hom(X,V) modulo maps through projectives, and
Hom(X,P) = 0 for projective P. Dually for C_0.

(4) By (3) and (2), V is in F iff Ext^1(V,tau X) = 0 for all X in T iff
tau T is in T; since M generates T this is Hom(M,V) = 0, that is
Ext^1(V,C_0) = 0, that is C_0 in T. Dually C_0 is in T iff
tau^{-1} F is in F iff Hom(C_0,N) = 0 iff Ext^1(V,C_0) = 0.

(5) pd tau^{-1}Y <= 1 as in (2). By (1) for Y in place of N the weight
is hom(tau^{-1}Y,X) - hom(X,Y). It is nonnegative on T, and on F it is
-hom(-,Y), which is nonpositive and negative at Y.

(6) Ext^1(V,A) = D Hom(A,N). In the sequence
Hom(V,V^{m_k}) -> Ext^1(V,Z_k) -> Ext^1(V,Z_{k+1}) -> Ext^1(V,V^{m_k}) -> 0
the first map is onto by universality, and the last zero is Ext^2(V,-).
The dual of the middle zero map is the restriction on Hom(-,N), by (1). ∎

By [Claim 10](../CLAIMS.md#10-weak-separators-give-finite-stable-walls-and-rank-reductions)
a counterexample of least rank over an algebraically closed field has no
nonzero weak separator. So in a counterexample of least rank, and of least
dimension among those, no nonzero Y in F has tau^{-1}Y in T, and no
nonzero X in T has tau X in F. The union of the Z_k is the standard
tilting preenvelope of A; when tau T is in T all Z_k are in F and the
union itself lies in D(M,N).

## Label layers of a common orthogonal

Let (T,F) be the pair of Corollary 2, over an algebraically closed field,
with lower labels D_i and upper labels U_j, and let W be in D(M,N).

**Proposition 5.**

1. Ext^1_A(D_i,U_j) = 0 for all i, j.
2. Let W' be the common kernel of all maps W -> D_i. Then W/W' is a
   direct sum of copies of the D_i, and W' lies in D(M,N). W' is nonzero
   if W is.
3. Let W'' be the sum of the images of all maps U_j -> W. Then W'' is a
   direct sum of copies of the U_j, and W/W'' lies in D(M,N).
4. Hence D(M,N) contains a nonzero module of one of two kinds: a directed
   union of finite-dimensional modules filtered by upper labels, or a
   module with no nonzero map from any upper label.

Proof. (1) Ext^1_A(D_i,U_j) = Hom_H(D_i,U_j[1]), a Hom space between
non-isomorphic simple objects of the heart.

(2) Put EE = prod_i End_k(D_i) with the algebra map A -> EE. As a right
module EE is a sum of copies of the D_i, in T, and DA is in T. The socle
of DA in the heart is the image of the map D(EE) -> DA dual to A -> EE,
and this map is a monomorphism of the heart, so its kernel
D(_A(EE/im A)) is in F. Hence W tensor_A (EE/im A) = 0, and
W -> W tensor_A EE is surjective. The target is the sum over i of
D Hom_A(W,D_i) tensor_k D_i, and the kernel is W'. By (1),
Ext^1_A(W/W',U_j) = 0, so Hom(W',U_j) = 0 follows from Hom(W,U_j) = 0.
W' is a submodule of W, so Hom(M,W') = 0. If W' = 0 then W is a sum of
modules of T with all finite-dimensional submodules in F, so W = 0.

(3) A finite sum S of images of maps U_j -> W is a direct sum of labels,
and for a finite-dimensional submodule Y of W containing S the map
S[1] -> Y[1] is a monomorphism of the heart, being injective on the
multiplicity spaces of a semisimple object. So Y/S is in F. Taking the
directed union, every finite-dimensional submodule of W/W'' is in F.
Quotients of W have no nonzero map to N.

(4) Iterate (3) and let W_0 be the union of the resulting ascending
chain. If W_0 = W, W is of the first kind. Otherwise W/W_0 is a direct
limit of objects of D(M,N), hence in D(M,N); a map from U_j to it factors
through a finite stage and lands in the next layer, so it is zero. ∎

## The extension quiver of the labels has an oriented cycle

This part needs no minimality.

**Proposition 6.** Let (T,F) be a bicompact pair over any field that is
not functorially finite, with lower labels D_i and upper labels U_j. Let Q
be the quiver with the labels as vertices and with an arrow

- D_i -> D_i' when Ext^1_A(D_i,D_i') != 0,
- U_j -> U_j' when Ext^1_A(U_j,U_j') != 0,
- U_j -> D_i when Hom_A(U_j,D_i) != 0,
- D_i -> U_j when Ext^2_A(D_i,U_j) != 0.

Then Q contains an oriented cycle. In particular Ext^1_A(D_i,D_i'),
Ext^1_A(U_j,U_j') or Ext^2_A(D_i,U_j) is nonzero for some labels.

Proof. The simple objects of the heart H = F[1]*T are the D_i and the
U_j[1], and Ext^1_H(X,Y) = Hom(X,Y[1]) in the derived category. So Q is
the Ext^1-quiver of the simple objects of H. H is not a length category,
so some object E has infinite length. Every nonzero object of H has a
simple quotient, and tops are of finite length, so the radical series of
E is strictly decreasing with finite-length layers, and E/rad^n E has
Loewy length n. An object of finite length and Loewy length n gives a
path of length n-1 in the Ext^1-quiver: a simple summand of the layer
k+1 has a nonsplit extension by some simple summand of the layer k. A
finite quiver with paths of every length has an oriented cycle. Arrows of
the third kind alone give no path of length two. ∎

## Canonical implications

- New Claim 29.
- Asai's conjecture stays open.
