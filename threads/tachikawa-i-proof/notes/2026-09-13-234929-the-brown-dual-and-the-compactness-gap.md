# The Brown dual and the compactness gap

Date: 2026-09-13T23:49:29+09:00
Agent: /root
Status: proved/agent, using the source-checked categorical facts identified below

Let A be finite-dimensional over a field k, W=DA, and suppose
Ext_A^{>0}(W,A)=0. Retain the complex T, the quotient Q, and the
evaluation kernel K=DQ from the
[acyclic-splice note](2026-09-13-233031-the-canonical-acyclic-complex-and-its-stable-endomorphisms.md).
In particular, if P is a finite-term projective resolution of W in
degrees <=0, J=nu(P), N=W tensor_A W, and I_N is an injective
resolution, then T->J->I_N->T[1] is its localization triangle.

Write H=K(Inj A), S=K_ac(Inj A), and j:S->H for inclusion.
Injectives in these categories need not be finite. Denote the left
and right adjoints of j by j_lambda and j_rho. Put

    C=j_lambda(W).

The objects C and T are different constructions. C is compact in S;
T represents the k-dual of the functor represented by C. Neither
statement identifies C with T or makes T compact in S.

## 1. The categorical input

Henning Krause, *The stable derived category of a noetherian scheme*,
[arXiv:math/0403526v3](https://arxiv.org/abs/math/0403526v3), supplies
the following facts for the locally noetherian Grothendieck category
Mod A. Its unbounded derived category is compactly generated, as
required in the source. Local source:
references/items/arxiv/math-0403526v3/source/arxiv-source.tex.

- Lines 495--524, `le:com`: for a finite module M and its injective
  resolution iM, restriction gives Hom_H(iM,X)=H^0 Hom_A(M,X)
  for every complex X of injectives. Moreover iM is compact in H.
- Lines 551--571, `pr:gen`: these resolutions compactly generate H,
  and H^c is equivalent to D^b(mod A) under ordinary localization.
- Lines 1116--1233, especially `pr:stable` and `co:stable`:
  j_lambda preserves compact objects, S is compactly generated,
  and D_sg(A) embeds fully faithfully and densely up to direct
  summands in S^c, via j_lambda composed with injective resolution.

These exact statements have proved/literature scope. Since W is
itself injective, its injective resolution is W in degree zero.
Consequently C is the compact object corresponding to the class
of W in D_sg(A).

## 2. A representing-functor duality

For any finite module M, without a regular Ext hypothesis, let
P_M be a projective resolution with finite terms in degrees <=0
and J_M=nu(P_M). There is a natural isomorphism

    Hom_H(X,J_M) ~= D Hom_H(iM,X)       for every X in H.       (1)

Here D is vector-space duality, also on infinite-dimensional spaces;
no identification of an infinite-dimensional space with its double
dual is used.

To construct (1), let Hom_A^oplus(P_M,X) denote the finite-support
total Hom complex: its degree n is the direct sum, over p, of
Hom_A(P_M^p,X^{p+n}). The augmentation P_M->M gives a natural
map of complexes

    Hom_A(M,X) -> Hom_A^oplus(P_M,X).

Termwise finite projectivity and tensor-duality give

    Hom_A(X,nu(P_M)) ~= D Hom_A^oplus(P_M,X)

as complexes, with the usual dual-complex signs. This uses the
product on the left and the dual of the direct sum on the right;
it does not replace an infinite product by a direct sum.
Taking H^0 and using `le:com` constructs the natural map in (1).

If X=iL is the bounded-below injective resolution of a finite
module L, each diagonal of Hom_A(P_M,X) has only finitely many
nonzero entries. Thus finite-support and ordinary total Hom agree.
Since X is K-injective, the augmentation induces a quasi-isomorphism
on these Hom complexes. The map (1) is therefore an isomorphism
on every shift of every such iL. Both sides are contravariant
cohomological functors taking coproducts to products: on the right
this follows from compactness of iM and exactness of vector-space
duality. The objects on which (1) and all its shifts are isomorphisms
form a localizing subcategory. Compact generation now proves (1)
for all X.

The localization triangle for J says T=j_rho(J). Applying (1) with
M=W and the two adjunctions gives, naturally for X in S,

    Hom_S(X,T)
      ~= Hom_H(jX,J)
      ~= D Hom_H(W,jX)
      ~= D Hom_S(C,X).                                      (2)

Thus T is the Brown--Comenetz dual of C, in the precise sense (2).
This is an additional description of the existing obstruction,
not a vanishing theorem.

## 3. Consequences and the compactness distinction

Every compact object U of S is a summand of an object obtained by
finite cones and shifts from the j_lambda(iM), with M finite.
The source comparison gives

    Hom_S(j_lambda(iM),T[r]) ~= H^r Hom_A(M,T).

The right side is finite-dimensional because every term of T is
finite-dimensional. This property passes to finite cones, shifts
and summands. Hence Hom_S(U,T[r]) is finite-dimensional for every
compact U and every r. Since End_S(T)=Q^op is finite-dimensional,
T is endofinite: Hom_S(U,T) has finite length over End_S(T) for
every compact U.

Let G be any totally acyclic complex of injectives. By definition
Hom_A(W,G) is acyclic. The adjunction and (2) imply

    Hom_S(C,G[r])=0,
    Hom_S(G,T[r])=0                  for every integer r.    (3)

The original construction already proved that T itself is totally
acyclic only when A is self-injective. Thus (3) locates T in the
right orthogonal of the totally acyclic subcategory; it does not
put T in that subcategory.

Compactness in H is a different issue. Since ordinary localization
identifies H^c with D^b(mod A), an acyclic compact object of H is
zero. Consequently, under the Tachikawa hypothesis,

    T is compact in H iff A is self-injective.               (4)

Also J is compact in H iff A is self-injective: I_N is compact,
so the localization triangle equates compactness of J and T.
Equation (4) does not say that compactness of T in S is known or
equivalent to compactness in H. Only C's compactness in S has been
established unconditionally here. Endofiniteness is not being
used as a substitute for compactness.

## 4. A countertest for abstract singularity-category vanishing

The existing [Xi--Zhang audit](../../homological-implications/notes/2026-09-01-131515-xi-zhang-singular-presilting-counterexample-audit.md)
already certifies nonzero presilting objects in singularity
categories. Its example gives a stronger test of the present route:
it is an exceptional object, with endomorphism ring the field.
The refinement below is proved/agent, not attributed as an explicit
claim of that paper.

Use a different algebra B and coefficient field F to avoid
identifying this example with the canonical A,W above. Let p be
prime, F=F_p(t), and take Xi--Zhang's algebra for the polynomial
f(z)=z^p. Put n=p. Concretely B has basis

    1, x_0,...,x_n, w_0,...,w_(n-1),

with radical V direct_sum R, where V spans the x_i and R spans
the w_i. Products involving R and the radical vanish. The only
nonzero products among the x_i are

    x_i x_n=w_i       (0<=i<n),
    x_i x_0=-w_(i-1)  (1<=i<=n).

For a in F put h_a=sum_(i=0)^n a^i x_i and N_a=B/Bh_a.
Write t_m=t^(p^m) and M=N_t. The source proves
Omega^m M=N_(t_m), and for a!=b

    stable Hom_B(N_a,N_b) ~= F/(b^p-a)F.                     (5)

For the diagonal a=b, every endomorphism is a scalar identity
plus right multiplication by r in V/ Fh_a. The factorization
part of the same source argument does not require a!=b: such
radical maps factor through projectives precisely modulo

    Fh_a + ker(mu_a),       mu_a(r)=r_n-a r_0.

Indeed a map N_a->B has image of its generator in ker(mu_a)
direct_sum R, and composition with B->N_a produces exactly
these radical maps. Conversely right multiplication by an
element of ker(mu_a) lifts through B. Since
mu_a(h_a)=a^p-a is nonzero for a=t_m, all radical endomorphisms
factor through projectives. N_(t_m) is nonprojective (its
dimension n+1 is strictly between zero and dim B=2n+2), so

    stable End_B(N_(t_m))=F.

Syzygy induces a unital F-linear map on each of these rings,
hence the identity on F. Stabilization therefore yields

    End_Dsg(B)(M)=F.                                        (6)

For r>0, the same stabilization formula gives

    Hom_Dsg(B)(M,M[-r])
      =colim_m stable Hom_B(N_(t_m),N_(t_(m+r)))=0,           (7)

because t_(m+r+1)!=t_m, so every term vanishes by (5).
Positive self-Hom vanishes by Xi--Zhang's checked theorem:
the degree-one transition maps are zero because f'=0, while
the terms for each degree >=2 are zero. Combined with (6)--(7),

    M!=0,  End_Dsg(B)(M)=F,
    Hom_Dsg(B)(M,M[r])=0 for every r!=0.                      (8)

Under Krause's embedding, this is also a nonzero compact object
of K_ac(Inj B) with the same properties. Thus neither compact
presilting nor even the stronger profile (8) implies vanishing
in singularity categories of finite-dimensional algebras in
general. This countertest is in positive characteristic; it
does not assert the same construction in characteristic zero.

It is not a Tachikawa counterexample. The earlier audit proves
dim_F Ext_B^d(M,B)=2n-2 for every d>=1. In particular M is not
in the regular Ext perpendicular, let alone the canonical
injective cogenerator. The positive singular self-Hom vanishing
here uses stabilization killing nonzero maps. The original
Tachikawa problem retains additional ordinary module information.

Sources for this section:

- Changchang Xi and Jinbi Zhang, *Examples of nontrivial presilting
  objects in a singularity category*,
  [arXiv:2608.29044v1](https://arxiv.org/abs/2608.29044v1).
  Local source references/items/arxiv/2608.29044v1/source/8-xz-6-xi3.tex:
  lines 91--155 give the algebra and theorem; 177--235 give
  multiplication and syzygies; 238--394 give stable maps and
  projective factorization; 591--654 prove positive vanishing.
- Sondre Kvamme, *dZ-cluster tilting subcategories of singularity
  categories*, [arXiv:1808.03511v3](https://arxiv.org/abs/1808.03511v3).
  Local source references/items/arxiv/1808.03511v3/source/The_singularity_category_for_dZ-cluster_tilting_subcategories.tex,
  lines 434--476: the stabilization formula for arbitrary integer
  shifts, including zero and negative shifts used in (6)--(7).

## Canonical implications

Claim 7 is strengthened by the duality (2), endofiniteness and
orthogonality (3), and the ambient compactness criterion (4).
The explicit countertest (8) closes only an abstract vanishing
shortcut; it is not a result against Tachikawa I. A further proof
must exploit the canonical injective module structure of W or
its all-degree ordinary regular Ext vanishing. No argument here
eliminates K or proves T contractible. The universal goal remains
open. No computation engine, data files, or manuscript edits
were involved.
