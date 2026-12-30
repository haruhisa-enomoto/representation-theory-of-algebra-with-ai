# Higher Koszul coherence and the obstruction to induced resolutions

Date: 2026-10-27 13:53:31 JST
Agent: /root/structural_route; promoted by /root
Status: proved/agent; not independently audited or owner-checked.
No new numerical calculation is used.

This continues the exterior-rank theorem in
`threads/commutative-auslander-reiten/notes/2026-10-27-133202-exterior-rank-constraints-for-rigid-modules.md`.
That theorem is used at its recorded status. The new results below are
constructive developments, not an audit of that argument.

There are three conclusions. First, all higher homotopy coherence
obstructions for the scalar Koszul action vanish for a self-orthogonal
module. Second, inducing a complete resolution from an ordinary Koszul
tensor product necessarily introduces a positive self-extension. Third,
strict coherent scalar annihilation does not by itself generate the
residue field: an explicit complete-intersection example separates these
properties. These statements do not exclude selecting a suitable proper
direct summand or constructing a more general Koszul dg module.

## 1. Higher coherent scalar homotopies always exist

Let (R,m,k) be a commutative Artinian local Gorenstein ring, with no
coefficient-field assumption. Let P be the minimal complete free
resolution of a finite module M. Use homological grading: d_P lowers
degree by one, and a degree-n element of End(P) raises it by n.
Suppose

    Ext_R^j(M,M)=0 for every j>0.

Choose x_1,...,x_r in the scalar stable annihilator
Ann_R(stableEnd_R(M)). Independence modulo m^2 is not needed here.
There are R-linear operators h_i of degree one with

    d_P h_i+h_i d_P=x_i id_P.                         (1)

Let K=K_R(x_1,...,x_r) be the homological Koszul dg algebra: its exterior
generators have degree one and differential x_i.

**Coherence theorem.** There is a nonnegatively graded semifree
associative dg R-algebra F and a degreewise surjective quasi-isomorphism
F->K, with the following properties:

* F starts with the free associative algebra on h_1,...,h_r of degree
  one and differential dh_i=x_i.
* All subsequently adjoined algebra generators have degree at least
  three; there are finitely many generators in each degree.
* The chosen homotopies (1) extend to a dg R-algebra map F->End(P).

Thus P itself, with its original finite free terms, carries a full
homotopy-coherent Koszul action. The statement does not assert a strict
K-action on P or that P is induced from another R-complex. Coherence
here is in the associative dg-algebra/module sense; no additional
E-infinity or divided-power enhancement is asserted.

**Construction of F.** Start with T=R< h_1,...,h_r > and its obvious
surjection to K. The kernel J is zero in degrees zero and one; its
first possible elements are the exterior relations in degree two.
Suppose the construction has reached a degree n>=2. Choose finitely
many cycles generating H_n(J) as an R-module and adjoin one algebra
generator of degree n+1 for each chosen cycle, with that cycle as its
differential and with image zero in K. This kills H_n(J). It changes
no terms below degree n+1, so it does not recreate kernel homology in
lower degrees. Continue in increasing degree.

All graded pieces remain finite free over R: there are finitely many
positive-degree algebra generators in every bounded degree, and at
each stage the relevant cycles are submodules of finite R-modules.
Noetherianness supplies the required finite generating sets. The
resulting surjection F->K has acyclic kernel and is a quasi-isomorphism.
It is semifree by its ordered algebra-cell construction. In particular,
there is no degree-two algebra generator in F.

**Extension of the action.** The initial action T->End(P) is (1).
Suppose a generator z of degree n+1 is adjoined, with dz=c of degree
n>=2. The existing action takes c to a cycle of degree n in End(P).
Complete-resolution comparison and Gorenstein stable duality give

    H_n End(P)=stableHom_R(M,M[-n]),
    D H_n End(P)=Ext_R^(n-1)(M,M)=0,                  (2)

where D=Hom_R(-,R) is exact Matlis duality, also in mixed
characteristic. Thus the image of c is a boundary. Choose a primitive
of degree n+1 as the image of z and extend freely. This proceeds
through every cell of F.

The degree-minus-one part of the stable dg endomorphism algebra does
not obstruct this construction: the first relations need H_2 End(P),
and every subsequent obstruction has still higher homological degree.
In particular, the nonzero H^-1 of the target k[epsilon]/epsilon^2 is
compatible with all the required coherence.

There is also a finite-order statement. Vanishing of Ext^1 through
Ext^q suffices to extend the action through every algebra cell of
degree at most q+2. It does not justify extending further without
controlling the subsequent obstruction groups.

## 2. A single induced Koszul cone is never rigid

Work in the stable category of finite modules over R, or equivalently
in its enhancement by complete free resolutions. For x in m and a
nonzero object X, put

    N=K_R(x) tensor_R X.

Here tensoring the bounded free Koszul complex with a complete
resolution defines the object unambiguously. It gives a triangle

    X --x--> X --i--> N --p--> X[1].                  (3)

The scalar x acts nullhomotopically on N, by exterior multiplication
on its Koszul factor. Hence x_N=0 in the stable category. The
contraction on that factor is the degree-one self-map

    delta=i[1] p : N -> N[1].                        (4)

**Single-cone obstruction.** The map delta is nonzero. Consequently
every nonzero ordinary module representing N has nonzero first
self-Ext.

**Proof.** If delta were zero, applying Hom(N,-) to the shift of (3)
would give a map q:N->X[1] with p=x[1]q. Scalar centrality and x_N=0
then imply p=q x_N=0. The triangle would split, making x:X->X a
split monomorphism. A nilpotent endomorphism of a nonzero object
cannot be a split monomorphism. This is a contradiction, since x is
nilpotent in the Artinian maximal ideal.

The object N is nonzero: otherwise (3) would make the nilpotent x an
isomorphism of the nonzero object X. End of proof.

This argument does not use stable duality. It uses only the enhanced
scalar cone, centrality, nilpotence, and the standard triangle exact
sequence. It applies also when x acts as zero on X: then the cone
splits as X direct_sum X[1], and (4) is the nonzero cross-summand map.

Therefore the natural construction K_R(m) tensor_R P supplies strict
scalar nullhomotopies and the binomial rank pattern, but cannot itself
supply a rigid nonzero output. This is an obstruction to the induced
construction, not to all Koszul dg modules.

## 3. A quantitative bound for a double cone

For two scalars x,y in m and nonzero X, let

    K=K_R(x,y),       N=K tensor_R X.

Let B_n be the R-length of stableHom(N,N[n]), and A_n the R-length of
stableHom(X,N[n]). These lengths are finite, also in mixed
characteristic. The finite-free tensor/Hom adjunction and the Koszul
identities give

    K^*=Hom_R(K,R)=K[-2],
    K tensor_R K = K tensor_R Lambda_R(u,v),          (5)

where u,v have cohomological degree -1 and zero differential. The
second identity follows by subtracting the corresponding exterior
generators in the two copies of K. Thus

    B_n=A_n+2 A_(n-1)+A_(n-2).                       (6)

Gorenstein stable duality gives B_-1=B_0 and B_-2=B_1. Nonnegativity
in (6) gives the coefficientwise inequality

    3(B_1+B_-2) >= B_0+B_-1.

For clarity, the coefficients of A_0,A_-1,A_-2,A_-3 on the right
are 1,3,3,1. On the left they are 6,3,3,6, with additional
nonnegative terms 3A_1 and 3A_-4. Therefore

    length_R Ext_R^1(N,N)
       >= (1/3) length_R stableEnd_R(N) > 0.         (7)

The same bound applies to a longer Koszul tensor by designating any
two of its factors as K and including the remaining factors in X.

## 4. Strict scalar annihilation does not force k-generation

Here is a concrete separation over any field k. Set

    R=k[x,y]/(x^2,y^2),       M=R/(x).

The complete free resolution P of M has P_i=R for every integer i,
and every differential is multiplication by x. It is exact because
ann_R(x)=(x), and it is minimal. Form

    T=K_R(x,y) tensor_R P,

and let N be the finite module represented by T. This gives:

* T is minimal and totally acyclic, with rank T_i=4 for every i.
  Tensoring the bounded finite-free Koszul complex preserves
  acyclicity; over this self-injective R, its finite-free dual is
  acyclic as well. Minimality and nonzero terms exclude
  contractibility, so N is nonprojective.
* Exterior multiplication by the two Koszul generators gives strict
  operators h_x,h_y with dh_x+h_xd=x, dh_y+h_yd=y, squares zero,
  and h_xh_y+h_yh_x=0. Thus m annihilates stableEnd(N).
* The residue-field exterior module is free with one free generator
  in every integer degree. Its ranks are exactly
  4=1+2+1, so the complete binomial constraint is realized.
* Nevertheless k is not in thick(N).

For the last assertion, N belongs to thick(M), by its two cone
construction. The dimensions of stableHom(M,k[n]) are bounded in n
(indeed the complete Betti ranks of M are all one). The property of
boundedness for n tending to positive infinity is preserved by
triangles, shifts, finite sums, and summands, using the long exact
stable Hom sequence. Every object of thick(M) therefore has bounded
positive Betti numbers.

The residue field of R has beta_n(k)=n+1. This is seen without a
numerical calculation by tensoring the one-generator minimal free
resolutions of k over k[x]/x^2 and k[y]/y^2: in degree n the total
resolution has n+1 free summands, is exact by the field Kunneth
formula, and is minimal. Hence k is not in thick(M), and therefore
not in thick(N).

This example is not rigid, as Sections 2-3 already show. It refutes
only the proposed implication from strict coherent maximal scalar
annihilation, even together with the full exterior rank pattern, to
generation of k. It leaves the additional stable-brick condition
unsettled.

## 5. A coupled Koszul module is different from an induced one

Even finite-rank strict Koszul modules need not be induced tensor
products. A small calibration makes the missing coupling explicit.
Let R=k[x]/x^2, and let V have one free R-generator v_j in each even
homological degree 2j, for all integers j. As a graded module put

    P=Lambda_R(h) tensor_R V,        |h|=1.

Give it the Koszul module differential

    d(v_j)=x h v_(j-1),       d(h v_j)=x v_j.         (8)

The Leibniz rule holds for dh=x. Its square is zero because x^2=0.
There is exactly one free R-summand in every integer degree, every
differential is multiplication by x, and the resulting P is the
minimal complete resolution of k. Thus its Koszul action is strict
and its terms are finite free, but the differential on V contains a
nonzero exterior factor h. The resolution is not the tensor of K_R(x)
with an acyclic finite-free complex having a differential on V alone:
such an induced tensor would have ranks q_i+q_(i-1)=1, forcing the
q_i to alternate between zero and one, which cannot be the ranks of
an acyclic nonzero complex.

The module k here has nonzero self-Ext and is not a candidate witness.
The purpose of (8) is to show concretely that coupled strict Koszul
models exist, while the induced construction excluded in Section 2
is a proper subclass. It uses an existing positive boundary ring
only as an intermediate calibration.

## 6. Remaining engineering requirement

For the formal stable-brick input k[epsilon]/epsilon^2, all higher
coherence in Section 1 is available automatically. Hence failure to
choose higher homotopies is not an additional obstruction to that
input. What remains is to realize these coherent data by a suitable
finite-rank complete resolution with sufficiently coupled
differentials, and to arrange its stable endomorphism cohomology.

The present proof does not give a finite-rank strictification of the
F-action to a K-action. Nor does it claim that strictification would
make P an induced Koszul tensor product; Section 5 demonstrates the
distinction. The residue-field generation step is still unproved
under the stable-brick assumption.

Finally, taking proper direct summands after Koszulization is not
excluded by the cone obstruction. Indeed, if a hypothetical target M
already had m acting stably as zero, then K_R(m) tensor M would split
stably into shifted copies of M. Its positive self-extensions could
be cross-summand maps, while the individual target summand remained
self-orthogonal. Selecting the required idempotent remains a genuine
construction problem; no claim that the entire multistage route is
closed is made here.
