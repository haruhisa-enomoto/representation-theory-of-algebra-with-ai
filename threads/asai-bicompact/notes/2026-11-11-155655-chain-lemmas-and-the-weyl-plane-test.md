# Chain lemmas and the Weyl-plane test

Date: 2026-11-11T15:56:55+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

Conventions are those of the
[common-orthogonal note](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md):
right modules, D(M,N) is the class of all modules W with
Hom(M,W) = 0 = Hom(W,N), and a torsion pair is functorially finite iff
D is zero.

This note does not settle Asai. It records two lemmas on chains inside an
object of D(M,N), one explicit torsion class over a Weyl-type algebra that
is cocompact, not functorially finite and not compact, and a partial
exclusion of that algebra as a source of counterexamples. It replaces the
unproved exclusion sketched in Section 4 of the common-orthogonal note,
which assumed that M and N are sheaves on curves and is withdrawn.

## 1. Chain lemmas

Let (T,F) = (T(M),F(N)) be a bicompact pair and W a nonzero object of
D(M,N).

**Lemma 1 (ascending chains).** Let W be the union of a chain
W_0 < W_1 < ... of finite-dimensional submodules. Then W_{i+1}/W_i is not
in T for infinitely many i.

Proof. All W_i are in F. If W_{i+1}/W_i is in T for all i >= i_0, the
restrictions Hom(W_{i+1},N) -> Hom(W_i,N) are injective for i >= i_0. So
Hom(W,N), the inverse limit, is isomorphic to Hom(W_j,N) for large j. It
is zero, so W_j is in T and in F, hence zero for large j. ∎

**Lemma 2 (descending chains).** Let ... -> V_3 -> V_2 -> V_1 be
surjections between nonzero finite-dimensional quotients of W, and V their
inverse limit. If the kernels of V_{n+1} -> V_n lie in F for all n >= n_0,
then Hom(M,V) != 0.

Proof. The V_n are nonzero modules of T = T(M), so Hom(M,V_n) != 0. For
n >= n_0 the maps Hom(M,V_{n+1}) -> Hom(M,V_n) are injective. An inverse
limit of injective maps between nonzero finite-dimensional spaces is
nonzero, and Hom(M,V) is this limit. ∎

**Lemma 3 (families).** Let X_s, s in S, be a family of modules of one
dimension vector over an irreducible variety S (the structure maps are
regular functions of s). Then the set of s with X_s in T and the set of s
with X_s in F are open, and at most one of them is nonempty.

Proof. The conditions Hom(X_s,N) = 0 and Hom(M,X_s) = 0 are open, and no
nonzero module is in both T and F. ∎

## 2. The algebra and its Weyl modules

Let k have characteristic zero. A B-module is a triple (X_1,X_2,X_3) of
vector spaces with maps x_0,x_1,x_2: X_1 -> X_2 and x_0,x_1,x_2:
X_2 -> X_3 such that the composites X_1 -> X_3 satisfy
x_0 x_i = x_i x_0 for i = 1,2 and x_1 x_2 - x_2 x_1 = x_0 x_0. Here
x_i x_j means: first x_i, then x_j. B is the 15-dimensional triangular
algebra with these modules as right modules (the Beilinson algebra of the
homogenized Weyl algebra). Write S_1,S_2,S_3 for the simple modules;
S_1 is injective and S_3 projective. B is not in the classes of
[Claim 4](../CLAIMS.md#4-asai-holds-for-gentle-geometrically-irreducible-radical-square-zero-piecewise-hereditary-and-tame-algebras)
as far as I can see.

Let A_1 = k<t,d>/(dt - td - 1). For a right A_1-module L put
j(L) = (L,L,L) with x_0 = identity, x_1 = right multiplication by d and
x_2 = right multiplication by t. This is a B-module. A_1 has no nonzero
finite-dimensional module, so a finite-dimensional subspace U of L with
Ud and Ut inside U is zero.

For a B-module X put h_1 = x_0 x_1, h_2 = x_0 x_2, h_3 = x_0 x_0 (maps
X_1 -> X_3) and

    s_X: X_1^3 -> X_3^3,  (a,b,c) -> (-b h_1 - c h_2, a h_1 - c h_3, a h_2 + b h_3).

On j(L) this is (a,b,c) -> (-bd - ct, ad - c, at + b). It is bijective:
the equations ad - c = v, at + b = w, -bd - ct = u give
a = -u - wd + vt, then c and b.

Let O_p be the module (k,k,k) on which x_1 acts by the identity at both
steps and x_0, x_2 act by zero.

## 3. A cocompact class that is neither functorially finite nor compact

Let T_0 be the class of finite-dimensional B-modules X with
X_2 = X_1 x_0 + X_1 x_1 + X_1 x_2 and s_X surjective.

**Proposition 4.**

1. T_0 is a torsion class and T_0 = ^perp N_0 for a finite-dimensional
   module N_0.
2. For every A_1-module L, j(L) lies in the class D of the torsion pair
   (T_0,F_0). So T_0 is not functorially finite.
3. T_0 is not of the form T(M).

So T_0 is not a counterexample to Asai.

Proof. (1) Both conditions say that the cokernel of a map between
finitely generated projectives vanishes after applying Hom(-,X). Such a
condition is closed under quotients and extensions, and it is
Hom(X,N') = 0 for the kernel N' of the dual map between injectives.

(2) Let f: X -> j(L) with X in T_0, and I its image. I is in T_0, and
s_I is a restriction of the injective map s_{j(L)}. So s_I is bijective
and dim I_1 = dim I_3. Since x_0 is the identity on L, I_1 is inside I_2
and I_2 inside I_3 as subspaces of L. So I_1 = I_2 = I_3 = U, and Ud, Ut
lie in U. Hence U = 0. Next let g: j(L) -> Y with Y in F_0 and J its
image. J is generated at vertex 1 and s_J is surjective, because both
hold for j(L). So J is in T_0 and in F_0, hence zero. Now use Theorem 2
of the common-orthogonal note.

(3) Suppose T_0 = T(M). Let L = A_1/dA_1 with basis t^m; then t^m d =
-m t^{m-1} and t^m t = t^{m+1}. The subspaces U_n = (t^n L, t^{n-1} L,
t^{n-2} L) are submodules of j(L). Put X^n = j(L)/U_n. For n >= 2 the
kernel of X^{n+1} -> X^n is spanned by the classes of t^n, t^{n-1},
t^{n-2}; x_1 acts on it by nonzero scalars and x_0, x_2 by zero. So it is
O_p. The X^n are in T_0 by (2). O_p is not in T_0, since s vanishes on it
and its third space is nonzero. A submodule of O_p in T_0 is generated at
vertex 1, so it is 0 or O_p. Hence O_p is in F_0. By Lemma 2, whose proof
uses only that the X^n are nonzero modules of T(M),
Hom(M, lim X^n) != 0. But lim X^n = j(k[[t]]) with the A_1-module k[[t]],
and Hom(M, j(k[[t]])) = 0 by (2). ∎

In positive characteristic Asai holds for B by Claim 3; there A_1 has
finite-dimensional modules and they give finite-dimensional common
orthogonals.

## 4. The Weyl localization is not a witness ring

**Proposition 5.** No bicompact pair (T(M),F(N)) over B has all three
modules j(A_1/dA_1), j(A_1/tA_1) and j(k[[t]]) in D(M,N). In particular
the matrix ring over A_1 obtained from B by inverting x_0 is not a ring R
with M tensor_B R = 0 = R tensor_B DN for a bicompact pair.

Proof. Suppose it has. S_3 is a submodule and S_1 a quotient of j(L), so
S_3 is in F and S_1 in T. The submodules of O_p are 0, S_3, the module
R' = (0,k,k) and O_p. The torsion submodule of O_p is not S_3, and it is
not R' because O_p/R' = S_1 is not in F. So O_p is in T or in F.

Let L'' = A_1/tA_1 with basis d^m; then d^m d = d^{m+1} and
d^m t = m d^{m-1}. Let W''_i be the submodule of j(L'') generated by the
d^m with m <= i at vertex 1; its three spaces are spanned by the d^m with
m <= i, i+1, i+2. On W''_{i+1}/W''_i the maps x_0 and x_2 vanish and x_1
is bijective, so this quotient is O_p. By Lemma 1, O_p is not in T. So
O_p is in F.

With L = A_1/dA_1 and X^n as in the proof of Proposition 4(3), the X^n
are quotients of j(L), and the kernels of X^{n+1} -> X^n are O_p, in F.
By Lemma 2, Hom(M, j(k[[t]])) != 0, against j(k[[t]]) in D(M,N). ∎

## 5. What stays open for this algebra

A pair could have only some Weyl modules in D(M,N), for example only
j(A_1/dA_1). I derived the following for such a pair in the case
S_2 in F, by hand and without writing out every step; it is not part of
the claims above.

- All modules of T are generated at vertex 1, and a cyclic module P_1/Y
  is in T or in F.
- The point modules on the line x_0 = 0 are all in F (Lemma 1 for one of
  them, Lemma 3 and the previous item for the others), so each has a
  nonzero map to N.
- Then every cyclic module of T has zero third space, and
  Hom(M, j(k[[t]])) != 0 by Lemma 2: M has a formal power series
  solution but no polynomial one.

Further necessary conditions in the same case, same caveat:

- Twisting by the affine symplectic automorphisms of A_1 (they extend to
  B and form an irreducible group) and Lemma 3 give: for every affine
  line form l = ad + bt + c, all finite-dimensional submodules of
  j(A_1/lA_1) are in F. So the image of M in j(k[[t]]) is not contained
  in a finite sum of modules e^{g} k[t] with g of degree at most two.
- The same argument for the truncations centred at any point c gives
  Hom(M, j(k[[t-c]])) != 0 for every c in k. So the A_1-module attached
  to M is holonomic with a formal solution at every point and no solution
  in any module A_1/lA_1; Airy-type modules have this shape.
- If I is the image of M in j(k[[t]]) and U its first space, then
  U' O_2 = U O_2 for every hyperplane U' of U, where O_2 is the span of
  1, d, t, d^2, dt, t^2. In particular dim U >= 2 and every hyperplane of
  U generates the same A_1-submodule of k[[t]].
- dim U >= 3. For dim U = 2 the maps O_2 -> U O_2 given by the nonzero
  elements of U form a pencil of surjections, so dim U O_2 <= 5; the
  Kronecker normal form of the pencil then gives relations which force
  Bernstein multiplicity one for the module generated by U, hence a
  module A_1/lA_1, excluded above.
- The point modules O_q[1] cannot all be simple in the heart, so some
  upper label contains almost all O_q; the sum of all O_q, of dimension
  vector (3,2,1), is the natural candidate.

I did not find M and N with these properties, and did not exclude them.
A finite search for U inside one fixed simple holonomic module (for
example the Airy module) is the next concrete test.

## Canonical implications

- New Claim 28: Lemmas 1 to 3, Propositions 4 and 5.
- Section 4 of the common-orthogonal note is withdrawn and now points
  here.
- Asai's conjecture stays open.
