# Bicompact hearts: open mono and epi loci, acyclic dependency graphs, constancy of length in families

Date: 2026-11-11T00:01:12+09:00
Agent: Claude Fable 5.2
Status: proved/agent. Not independently audited and not owner-checked.

Provenance. These statements came out of a blind, independent attempt on
[ENO-023](../../enomoto-questions/QUESTIONS.md#eno-023) on 10 November 2026,
run without access to the Git history or to the existing answer. That
attempt rederived the reduction to Asai's conjecture and the heart
reformulations of claims 74, 76, 77, 79 and 86, attacked Asai's conjecture
directly, and did not find the wide-generation answer of
[enomoto-questions:34](../../enomoto-questions/CLAIMS.md#34-functorially-finite-torsion-classes-are-those-whose-cover-labels-generate-mod-a-as-a-wide-subcategory).
Only the parts not already in this catalog are recorded here.

## Setting

A is a finite-dimensional algebra over a field k, and (T,F) = (T(M),F(N))
is a bicompact torsion pair in mod A. Write H = F[1] * T for the HRS heart
(objects with H^{-1} in F, H^0 in T). The catalog uses F * T[-1]; the two
differ by a shift and every statement below is shift-invariant. D and U
are the finite sets of lower and upper labels. By claim 74 the simple
objects of H are the members of D and the U'[1] with U' in U, they are
finitely many, and every nonzero object of H has a simple subobject and a
simple quotient. H is Hom-finite over k.

A *relative T-simple* is a nonzero X in T with no proper nonzero submodule
in T. A *relative F-simple* is a nonzero Y in F with no submodule
0 != Y' != Y such that Y/Y' is in F. ell denotes length in H, possibly
infinite.

## 1. Monomorphisms and epimorphisms are open

**Lemma 1.** For X_1, X_2 in H and f in Hom_H(X_1,X_2):

- f is a monomorphism if and only if f_*: Hom_H(S,X_1) -> Hom_H(S,X_2) is
  injective for every simple S;
- f is an epimorphism if and only if f^*: Hom_H(X_2,S) -> Hom_H(X_1,S) is
  injective for every simple S.

Proof. Hom_H(S,-) is left exact, so the kernel of f_* is Hom_H(S,ker f).
If ker f != 0 it has a simple subobject S, and Hom_H(S,ker f) != 0. The
second statement is dual, using simple quotients of coker f. ∎

**Proposition 2.** Assume k is infinite. If Hom_H(X_1,X_2) contains a
monomorphism and an epimorphism, then X_1 and X_2 are isomorphic.

Proof. The maps f -> f_* and f -> f^* are k-linear into finite-dimensional
spaces of linear maps, and there are finitely many simples. By Lemma 1 the
monomorphisms and the epimorphisms are the k-points of two Zariski open
subsets of the affine space Hom_H(X_1,X_2). Both are nonempty, affine
space is irreducible, and k is infinite, so some k-point lies in both. It
is a monomorphism and an epimorphism, hence an isomorphism. ∎

This is the heart analogue of Asai's statement that an irreducible
component of rep(A,d) cannot meet both T and F (arXiv:2604.04505v1, the
proposition before the hereditary theorem). Applied to
Hom_H(X,Y[1]) = Ext^1_A(X,Y) with X in T and Y in F, it says that the
extensions of X by Y cannot have middle terms both in T and in F.

Without cocompactness the conclusion fails. For the Kronecker algebra and
T = T(R_lambda), the two-dimensional space Hom_A(P_1,P_2) =
Hom_H(P_1[1],P_2[1]) contains monomorphisms (cokernel R_mu[1], mu !=
lambda) and one line of epimorphisms (kernel R_lambda).

**Corollary 3 (no self-subquotients).** Assume k is infinite. If E in H is
isomorphic to M/M' with M' ⊆ M ⊆ E, then M = E and M' = 0.

Proof. The inclusion M -> E is a monomorphism and M -> M/M' ≅ E is an
epimorphism, so M ≅ E by Proposition 2. An endomorphism of an object of a
Hom-finite k-linear abelian category that is a monomorphism or an
epimorphism is an isomorphism: if p is its minimal polynomial and
p(0) = 0, write p = t q; then phi q(phi) = 0 forces q(phi) = 0. Composing
the inclusion M -> E with an isomorphism E -> M gives a monic endomorphism
of E, so M = E. Then E -> E/M' ≅ E is an epic endomorphism, so M' = 0. ∎

Write E ≻ E' if E' is isomorphic to a subquotient M/M' of E with M != E or
M' != 0. By Corollary 3, composing subquotients, a chain
E_0 ≻ E_1 ≻ ... ≻ E_n never has E_n ≅ E_0.

## 2. Dependency graphs are acyclic

**Theorem 4.** Assume k is infinite and (T,F) is bicompact.

1. No dependency graph of (T,F) in the sense of claim 82 has a directed
   cycle.
2. If T is not functorially finite, there are infinitely many isomorphism
   classes of relative T-simples of infinite length in H and infinitely
   many isomorphism classes of relative F-simples Y with ell(Y[1])
   infinite; along any dependency ray the vertices are pairwise
   non-isomorphic.
3. Consequently, if the relative T-simples or the relative F-simples form
   finitely many isomorphism classes, T is functorially finite.

Proof. Recall the two local sequences. A relative T-simple X lies in
Filt Fac(D); its bottom filtration piece is a nonzero submodule in T, so X
is in Fac(D), and the image of a nonzero map S -> X from a label S in D is
a submodule in T, so X ≅ S/K. Every proper submodule of a lower label lies
in F, so 0 -> S -> X -> K[1] -> 0 is exact in H. K has a filtration by
submodules whose factors are relative F-simples, and all its terms and
quotients are in F, so it gives a filtration of K[1] in H. Hence every
relative F-simple factor Y of K satisfies X ≻ Y[1], because Y[1] is a
subquotient of the proper quotient X/S. Dually a relative F-simple Y
embeds in an upper label S', the quotient S'/Y lies in T, the sequence
0 -> S'/Y -> Y[1] -> S'[1] -> 0 is exact in H, and every relative T-simple
factor X' of S'/Y satisfies Y[1] ≻ X'. These are exactly the arrows of a
dependency graph, so an arrow V -> V' gives V ≻ V'. A directed cycle would
give V ≻ ... ≻ V, contradicting Corollary 3. This proves 1.

For 2, if T is not functorially finite then H is not a length category
(claim 74), so some object of T or of F[1] has infinite length, and then
so does some relative simple in its relative-simple filtration. If a
relative T-simple X = S/K has infinite length, K[1] has infinite length
and so does Y[1] for some relative F-simple factor Y of K. If Y[1] has
infinite length, Y != S', S'/Y has infinite length, and so does one of its
relative T-simple factors. This produces an infinite chain
X_0 ≻ Y_0[1] ≻ X_1 ≻ Y_1[1] ≻ ... of objects of infinite length. By
Corollary 3 no two X_i and no two Y_i are isomorphic. The same argument
applies to any ray. Statement 3 is the contrapositive. ∎

Relation to earlier claims. Claim 83 excluded unbranched cycles over an
algebraically closed field; Theorem 4 excludes every cycle over every
infinite field, so the cycle clauses of claims 83 and 84 are now vacuous
for infinite fields, and the residual case of
[the global dependency criterion](2026-08-11-064558-global-dependency-ray-criterion.md)
with one finite relative-simple side does not occur. Relative T-simples
have bounded dimension vectors (claim 81), and two of the same dimension
vector are isomorphic or Hom-orthogonal, since a nonzero map between
relative T-simples is surjective. So a counterexample has an infinite
semibrick of one dimension vector consisting of relative T-simples of
infinite heart length, and dually on the F side. Finite fields are not
covered: Proposition 2 needs
a k-point in the intersection of two open sets, and passing to an
algebraic closure (claim 88) can change the relative-simple collections.

## 3. Length is constant in connected families

In this section k is algebraically closed. A *family* of T-modules over a
k-variety B is an A ⊗ O_B-module, locally free of finite rank over O_B,
all of whose closed fibres lie in T. For a finite multiset mu of simple
objects of H, H(mu) denotes the objects of finite length with
Jordan–Hölder multiset mu.

**Proposition 5.** Let X be a family of T-modules over a connected
k-variety B. Either there is a mu with X_c in H(mu) for every closed point
c, or no fibre has finite length in H. The same holds for families of
F-modules and the objects X_c[1].

Proof. Two closed points of a connected variety are joined by a chain of
irreducible curves, and a family pulls back to the normalization of a
curve, so let B be a smooth irreducible curve. Three facts are used.
(i) dim Hom_A(X_c,S) and dim Ext^1_A(X_c,S') are upper semicontinuous in
c for fixed modules S, S' (resolve X by finitely generated projective
A ⊗ O_B-modules; flatness makes the resolution compatible with fibres).
(ii) Every nonzero fibre has a simple quotient in H, of one of finitely
many types: a lower label S, or S'[1] for an upper label S'.
(iii) A nonzero map from X_c to a simple object is an epimorphism of H,
and its kernel is again a module in T: for a lower label S it is the
kernel of a surjection X_c -> S; for S'[1] it is the middle term of the
nonsplit extension 0 -> S' -> K_c -> X_c -> 0.

Fix c_0 and a simple type Sigma that is a quotient of X_c for infinitely
many c. By (i), Hom_D(X_c,Sigma) != 0 for all c. Let R be the local ring
of B at c_0 with uniformizer t, and G the finitely generated R-module
Hom_{A_R}(X_R,Sigma_R), respectively Ext^1_{A_R}(X_R,Sigma_R). The
sequence 0 -> Sigma_R -> Sigma_R -> Sigma -> 0 shows that G/tG embeds in
Hom_A(X_{c_0},Sigma), respectively Ext^1_A(X_{c_0},Sigma). G has positive
rank, so it has an element g that is not torsion and not in tG. Then
g_{c_0} != 0 and g_c != 0 for all but finitely many c near c_0. Over the
open set where g_c != 0, the kernels in (iii) form a family K of
T-modules: a kernel of a fibrewise surjection of locally free modules,
respectively the middle term of an extension of families.

Openness: suppose X_{c_0} is in H(mu), by induction on |mu|. If mu is
empty all fibres vanish. Otherwise choose Sigma and g as above. Then
K_{c_0} is in H(mu - Sigma); by induction K_c is in H(mu - Sigma) for all
but finitely many c, hence X_c is in H(mu) for all but finitely many c.

Closedness: suppose X_c is in H(mu) for infinitely many c, hence by
openness for all but finitely many c, and let c_0 be arbitrary. Choose
Sigma and g as above. For all but finitely many c, K_c is the kernel of an
epimorphism from X_c in H(mu) to Sigma, so K_c is in H(mu - Sigma). By
induction on |mu|, K_{c_0} is in H(mu - Sigma), so X_{c_0} is in H(mu).

Thus the set of c with X_c in H(mu) is empty or everything. The statement
for F-modules follows by applying this to A^op and the duality
D(-)[1]. ∎

**Corollary 6.** Let W be in T. Every quotient of W is in T, and for a
dimension vector e the set of submodules K in Gr_e(W) with ell(W/K)
infinite is a union of connected components of Gr_e(W). Dually, for Y in
F the set of submodules Z in Gr_e(Y) with ell(Z[1]) infinite is a union of
connected components.

Proof. The universal quotient over Gr_e(W), respectively the universal
submodule over Gr_e(Y), is a family; apply Proposition 5. ∎

**Corollary 7.** If T is not functorially finite, then for some lower
label S and some e the Grassmannian Gr_e(S) has a positive-dimensional
connected component all of whose points K satisfy ell(S/K) infinite; the
dual statement holds for some upper label.

Proof. By Theorem 4 there are infinitely many non-isomorphic relative
T-simples S/K of infinite length, with finitely many labels and, by claim
81, finitely many dimension vectors. So some Gr_e(S) contains infinitely
many such K; some connected component contains infinitely many, hence is
positive-dimensional, and Corollary 6 applies. ∎

## 4. A heuristic consequence, not a claim

Suppose the relative T-simples of infinite length in one component of
Corollary 7 are parametrized by a complete curve C and the first
dependency arrows induce an algebraic self-correspondence of C. A
correspondence of bidegree (a,b) on a rational curve meets the diagonal
in a + b > 0 points, and a fixed point is a relative simple that is a
proper subquotient of itself, which Corollary 3 forbids. On this model a
counterexample needs a correspondence of infinite order without periodic
points, such as a translation by a non-torsion point of an elliptic
curve; in particular it needs a field that is not algebraic over a finite
field. The sheaves O(p), O(p+xi), O(p-c), O_c on an elliptic curve have
exactly the shape S/K_c = X_c, S'/K_c = X_{c+xi}, but there the label
S = O(p) moves in a family, which claim 97 forbids. The September
Sklyanin notes of this thread explore the same region. Nothing in this
section is proved in general: dependency arrows need not come from one
correspondence on one curve.

## Canonical implications

- New claims 168 and 169 in this catalog (Theorem 4 with Proposition 2 and
  Corollary 3; Proposition 5 with Corollaries 6 and 7).
- Asai's conjecture holds for every bicompact pair over an infinite field
  with finitely many relative T-simples or finitely many relative
  F-simples. A counterexample has no dependency cycle; its obstruction is
  an infinite ray with pairwise non-isomorphic vertices.
- Claim 83's cycle exclusion is strengthened and the cycle clauses of
  claim 84 are vacuous over infinite fields. The entries were left in
  place because another session was editing this catalog; curation is
  pending.
