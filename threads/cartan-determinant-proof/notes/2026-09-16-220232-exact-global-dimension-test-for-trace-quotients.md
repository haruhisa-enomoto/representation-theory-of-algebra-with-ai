# An exact global-dimension test for elementary trace quotients

Date: 2026-09-16T22:02:32+09:00
Agent: /root
Status: proved/agent

## Theorem

Let A be a finite-dimensional algebra of finite global dimension over k.
Let H be a nonprojective right A-module such that

    End_A(H)=k,       pd_A H<=2,

and suppose evaluation is injective:

    L tensor_k H -> A,       L=Hom_A(H,A).

Write I for its image and R=A/I. Set

    lambda=dim_k(H tensor_A L).

Then

    gl.dim R < infinity  iff  lambda=0.                  (1)

Moreover, writing h for the row dimension vector of H, ell for the
column dimension vector of the left module L, and C_A for the matrix
with entries dim e_i A e_j in the split-basic case, one has

    lambda=h C_A^(-1) ell,
    det C_R=det C_A (1-lambda).                          (2)

If pd H<=1, then lambda=0. Thus in that case R has finite global
dimension and the same Cartan determinant as A.

No algebra section of A->R is required. The argument establishes
finiteness, not preservation of the bound gl.dim A<=4.

The hypotheses hold for a good cyclic terminal ideal in Claim 60 and
for the module soc^2 I_d constructed in Claim 61. In both applications
I is nonzero. The theorem does not prove that lambda vanishes in
projective dimension two.

## 1. Preliminary properties and the Tor vanishing

A map H->A hitting the top of an indecomposable projective component
would split onto that projective. Since End(H)=k makes H indecomposable
and H is nonprojective, this cannot happen. Hence I<=rad A.

For h in H and f in L, the endomorphism of H given by

    u |-> h f(u)

factors through the projective A. Such an endomorphism must be zero:
if a nonzero scalar identity factored through A, H would be projective.
Consequently HI=0 and I^2=0. This reasoning uses H as a right module;
it does not require a chosen embedding of H in A.

Take a projective presentation P_1->P_0->H->0 and set
P_i^*=Hom_A(P_i,A). There is an exact sequence of left modules

    0 -> L -> P_0^* -> P_1^* -> T -> 0.

Dimension shifting, together with pd H<=2, gives

    Tor_i^A(H,L) ~= Tor_(i+2)^A(H,T)=0       (i>=1).     (3)

In particular lambda is the ordinary tensor-product dimension, with
no alternating correction from higher Tor.

## 2. Add H as one endomorphism-ring summand

Put Gamma=End_A(A direct_sum H), and let f and e be the idempotents
for the summands A and H, respectively. With composition multiplication,

    Gamma = [[A,L],[H,k]].

The pairing L tensor_k H -> A is evaluation, with image I.
The opposite pairing H tensor_A L -> k is zero by Section 1.

The multiplication map

    Gamma e tensor_k e Gamma -> Gamma e Gamma

is an isomorphism: in block form its only nontrivial injectivity
requirement is the assumed injectivity L tensor_k H -> A.
Consequently J_e=Gamma e Gamma is projective on both sides and

    Gamma/J_e ~= R,       e Gamma e=k.                 (4)

These facts imply

    gl.dim Gamma < infinity iff gl.dim R < infinity.   (5)

Here are details of the homological step. The sequence
0->J_e->Gamma->R->0 gives pd_Gamma R<=1 on both sides.
Tensoring it with R kills J_e, so Tor_i^Gamma(R,R)=0 for all i>0.
Equivalently restriction identifies Ext_R^n(X,Y) with
Ext_Gamma^n(X,Y) for R-modules X,Y. One can also see this directly:
J_e is a sum of copies of e Gamma as a right module, so
Hom_Gamma(J_e,Y)=0 for every R-module Y; the above resolution
makes R-projectives acyclic for the corresponding Ext calculation.
Thus finite global dimension of Gamma implies finite global dimension
of R.

Conversely suppose R has finite global dimension. Every R-module then
has finite projective dimension over Gamma, bounded by gl.dim R+1.
For an arbitrary right Gamma-module X, evaluation

    Xe tensor_k e Gamma -> X

has both kernel and cokernel annihilated by e: applying (-)e makes
the map an isomorphism. Its source is projective, while kernel and
cokernel are R-modules. This gives a uniform finite projective-dimension
bound for X and proves the converse in (5).

## 3. The new simple detects exactly lambda

Let S_e be the simple right Gamma-module at e. The radical of its
projective cover e Gamma is the module (H,0). Induce H from A=f Gamma f:

    N=H tensor_A f Gamma.

As a left A-module, f Gamma is A direct_sum L. Equation (3) shows
that tensoring a projective resolution of H with f Gamma stays exact.
Therefore pd_Gamma N<=2. All terms in that induced resolution are
sums of projectives supported at f, so

    Ext_Gamma^i(N,S_e)=0       for every i>=0.           (6)

The components of N are (H,H tensor_A L). The vanishing opposite
pairing makes its e-component a submodule, yielding

    0 -> S_e^lambda -> N -> rad(e Gamma) -> 0.           (7)

Applying Hom_Gamma(-,S_e) and using (6), then shifting across
0->rad(e Gamma)->e Gamma->S_e->0, gives

    Ext_Gamma^(n+2)(S_e,S_e)
       ~= Ext_Gamma^n(S_e,S_e)^lambda       (n>=0).

Also End(S_e)=k and Ext_Gamma^1(S_e,S_e)=0. In particular

    dim Ext_Gamma^(2j)(S_e,S_e)=lambda^j,
    Ext_Gamma^(2j+1)(S_e,S_e)=0.                        (8)

If lambda>0, Gamma has infinite global dimension, and so does R by (5).

Suppose instead lambda=0. Then (7) identifies rad(e Gamma) with N,
so pd_Gamma S_e<=3. We show that Gamma has finite global dimension.

For any finite-dimensional right A-module X, induce a finite projective
resolution along f Gamma. The result is a bounded complex of projective
Gamma-modules. Its higher homology groups are supported at e, because
f Gamma f=A and Tor_i^A(X,A)=0 for i>0. These homology modules are sums
of S_e and hence perfect. It follows by finite truncation triangles that
its zeroth homology X tensor_A f Gamma is perfect as well.

Now take any right Gamma-module Y and apply the preceding conclusion
to X=Yf. Evaluation

    Yf tensor_A f Gamma -> Y

has kernel and cokernel supported at e. Both are perfect, as is its
source, so Y is perfect. Applying this to the finitely many simple
Gamma-modules proves finite global dimension. Together with (5) and
the lambda>0 case, this proves (1).

## 4. The Cartan calculation

In the split-basic convention, the right projective dimension vectors
are the rows of C_A. The alternating projective multiplicity row of
a finite resolution of H is therefore h C_A^(-1). Tensoring the
resolution with L and using (3) gives the first formula in (2).

Since I~=L tensor_k H, its corner-dimension matrix is ell h. The
ideal is radical, so A and R have the same primitive vertex set and

    C_R=C_A-ell h.

The determinant lemma proves the second formula in (2).

In particular, if det C_A=-1, the three cases are:

- lambda=0: R has finite global dimension and det C_R=-1;
- lambda=1: R has infinite global dimension and det C_R=0;
- lambda>=2: R has infinite global dimension and det C_R=lambda-1>0.

The last two cases are not counterexamples to the Cartan determinant
conjecture, because their quotient has infinite global dimension.

## 5. Projective dimension one forces the zero case

Let K_0 be the image of P_0^*->P_1^* in Section 1. If pd H<=1,
then Tor_1^A(H,K_0)=Tor_2^A(H,T)=0. Hence

    H tensor_A L -> H tensor_A P_0^*

is injective.

Identify H tensor_A P_0^* with Hom_A(P_0,H). The displayed map
factors as tensor evaluation into End_A(H), followed by precomposition
with P_0->H. But tensor evaluation has image consisting of endomorphisms
of H factoring through A, and all these endomorphisms are zero by
Section 1. Its injectivity therefore forces H tensor_A L=0.

Thus the genuinely unresolved case of this trace reduction is pd H=2
and lambda>0, as well as existence of a suitable H in the first place.

## Scope of the reduction

This gives an exact quotient test for the two trace constructions already
obtained. It replaces the earlier insufficient request for an algebra
section by an ordinary tensor-product question. It does not prove the
tensor product is zero.

Even in the zero case, an induction restricted to global dimension four
requires another argument: this proof has not shown gl.dim R<=4.
A smaller finite-global-dimension algebra with the same negative Cartan
determinant would be a reduction for a dimension-minimal counterexample
among all finite global dimensions, but not automatically for the
current fixed-global-dimension campaign.

No new bounded computation or algebra realization is asserted.

## Canonical implications

- Add the exact trace-quotient criterion as Claim 62.
- Both the cyclic trace of Claim 60 and the several-generator trace of
  Claim 61 are eligible for this test.
- The remaining quotient obstruction is lambda>0, not an unspecified
  splitting question. In that case the quotient is provably singular.
- Do not identify sign-preserving quotient reduction with resolution of
  the rank-two global-dimension-four conjecture.
