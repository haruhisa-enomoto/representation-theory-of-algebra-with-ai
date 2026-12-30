# A cohomology-sheaf discriminant for the whole surface phantom

Date: 2026-09-08T23:44:25+09:00
Agent: /root/phantom_presilting; independently audited and curated by /root
Status: proved/agent; no classical resolution claimed.

## Scope and purpose

Let X be a smooth projective surface and let E_1,...,E_r be the full-rank
exceptional line-bundle collection defining the Krah--Mattoo phantom A.
The following test concerns every object of A, with arbitrary cohomological
width. It does not use a chosen cone presentation in the projected Q_j.
The hyper-Ext spectral sequence is standard; this is a route diagnostic,
not a claim of novelty for that spectral sequence or its rigid-sheaf consequence.

Write V_i=H^i(P). The adjacent Postnikov class is

    k_i in Ext_X^2(V_i,V_{i-1}).

All sums below are finite, and missing V_i and k_i mean zero.

## Reconstruction by adjacent classes

Every finite sequence of coherent sheaves V_i and classes k_i determines
an object P up to isomorphism, with these cohomology sheaves and classes.
The statement here concerns existence and determination of objects, not
an equivalence of categories preserving all morphisms.

For the inductive step put T=tau_{<=m-1}P. One must specify an extension

    V_m[-m] -> T[1].

The triangle

    tau_{<=m-2}P -> T -> V_{m-1}[-m+1] ->

and the vanishing Ext_X^j(-,-)=0 for j>2 give

    Hom(V_m[-m],T[1]) ~= Ext_X^2(V_m,V_{m-1}).

Indeed the two outer groups involving tau_{<=m-2}P[1] and [2] vanish
by its finite truncation filtration: the relevant sheaf Ext degrees
are at least 3 and 4, respectively. Therefore k_m lifts uniquely as
an extension morphism and its triangle supplies the next truncation.
No condition on the compositions k_{i-1}k_i is needed; those would
already lie in zero fourth-Ext groups. Inductively an isomorphism of
the sheaves respecting the k_i induces an isomorphism of the objects.

## Exact positive-self-Hom test

Use the standard spectral sequence

    E_2^{p,q}= direct-sum_i Ext_X^p(V_i,V_{i+q})
       => Hom_X(P,P[p+q]).

There are only three nonzero columns p=0,1,2. The only possibly nonzero
differential is d_2, from column 0 to column 2. The column p=1 survives
unchanged. After harmless uniform sign choices define

    d_q: direct-sum_i Hom(V_i,V_{i+q})
          -> direct-sum_i Ext^2(V_i,V_{i+q-1}),
    (f_i) |-> ((-1)^q f_{i-1}[2] k_i - k_{i+q} f_i)_i.

Then P is presilting if and only if all of the following hold:

1. Ext^1(V_i,V_j)=0 for all j>=i.
2. d_q is an isomorphism for every q>=1.
3. d_0 is surjective.

Proof: the three associated-graded pieces in total degree n are
ker d_n, direct-sum_i Ext^1(V_i,V_{i+n-1}), and coker d_{n-1}.
All vanish for every n>0 exactly under the three conditions above.
There are no further differentials or extension issues for deciding
whether a filtered finite-dimensional vector space is zero.

In particular EVERY cohomology sheaf of a presilting object is rigid.
This statement does not say that their direct sum is rigid: reverse
cross-Ext^1, for j<i, is not forced to vanish.

The first isomorphism has a particularly concrete numerical consequence:

    sum_i dim Hom(V_i,V_{i+1}) = sum_i dim Ext^2(V_i,V_i).

At the other end, Ext^2(V_a,V_b)=0 for the extreme nonzero sheaves
V_a,V_b. The orbit map d_0 has the simultaneous identity in its kernel,
so for a nonzero object

    sum_i dim Ext^2(V_i,V_{i-1}) <= sum_i dim End(V_i)-1.

These necessary inequalities do not suffice: their actual composition
maps, including their ranks, are essential.

## Exact phantom-membership test

For each defining exceptional line bundle E_alpha use

    E_2^{p,q}=Ext_X^p(E_alpha,V_q) => Hom_X(E_alpha,P[p+q]).

Again only p=0,1,2 occur. Its d_2 maps, up to sign, are

    Hom(E_alpha,V_q) -> Ext^2(E_alpha,V_{q-1}),
    s |-> k_q s.

Thus P belongs to the total right orthogonal A if and only if, for
every alpha and q,

    Ext^1(E_alpha,V_q)=0,
    k_q o - : Hom(E_alpha,V_q) -> Ext^2(E_alpha,V_{q-1}) is an isomorphism.

At the bottom a, Hom(E_alpha,V_a)=0. At the top b,
Ext^2(E_alpha,V_b)=0. This includes E_alpha=O_X and does not omit
the final member of the exceptional collection.

Consequently the entire phantom presilting question is an exact search
for finite coherent-sheaf sequences and adjacent second-extension
classes satisfying the membership test and the positive-self-Hom test.
The sheaves themselves must be rigid, and must additionally satisfy
Ext^1(E_alpha,V_i)=0 for every alpha and i. This is a more restrictive
selection problem than arbitrary coherent sheaves.

For fixed sheaves all composition matrices depend linearly on the k_i.
The required isomorphism and surjectivity conditions form an open subset
of the finite-dimensional affine space direct-sum_i Ext^2(V_i,V_{i-1}),
after checking all dimension equalities and the fixed Ext^1 vanishings.
This is only a finite-dimensional reduction for FIXED sheaves; no bounded
list of possible rigid sheaves or cohomological widths is known here.

## Two consecutive cohomology sheaves: numerical self-Ext obstruction

Suppose P is nonzero, presilting, has class zero, and has only

    H^{-1}(P)=A, H^0(P)=B.

Neither sheaf can vanish, since a nonzero coherent sheaf has nonzero
class (its Hilbert polynomial is nonzero). Write k in Ext^2(B,A).
Then [A]=[B], so all four Euler pairings of A and B equal an integer e.

The general test becomes

    Ext^1(A,A)=Ext^1(B,B)=Ext^1(A,B)=Ext^2(A,B)=0;

    Hom(A,B) -> Ext^2(A,A) direct-sum Ext^2(B,B),
    f |-> (k f, f[2] k),
       is an isomorphism (component signs do not change this);

    End(A) direct-sum End(B) -> Ext^2(B,A),
    (a,b) |-> a[2] k - k b,
       is surjective.

Put a=dim End(A), b=dim End(B). Since A and B are rigid,

    dim Hom(A,B)=e,
    dim Ext^2(A,A)=e-a,
    dim Ext^2(B,B)=e-b.

The middle isomorphism gives e=2e-a-b. Therefore

    e=a+b>=2,
    dim Ext^2(A,A)=b>=1,
    dim Ext^2(B,B)=a>=1.

Both sheaves must therefore be rigid but have nonzero second self-Ext.
In particular neither is exceptional, nor any sheaf having Ext^2 self
vanishing. The last surjection has (id_A,id_B) in its kernel, giving

    dim Ext^2(B,A)<=a+b-1=e-1.

Riemann--Roch then yields

    dim Hom(B,A)>=dim Ext^1(B,A)+1.

For phantom membership there are further endpoint conditions, for all alpha:

    Hom(E_alpha,A)=Ext^1(E_alpha,A)=0,
    Ext^1(E_alpha,B)=Ext^2(E_alpha,B)=0,
    Hom(E_alpha,B) --k o--> Ext^2(E_alpha,A) is an isomorphism.

These are all exact necessary conditions and, together with the stated
composition-map tests, sufficient for the reconstructed object to be a
presilting object in the phantom.

## Why this is not a resolution

Rigid sheaves with nonzero second self-Ext already exist on this surface:
for example sums of two defining exceptional line bundles joined by a
nonzero forward Ext^2 have no first self-Ext but do have second self-Ext.
Thus one cannot assert a universal rigid-sheaf Ext^2-vanishing lemma.
The two equal-class sheaves and all the indicated composition-rank and
phantom-orthogonality conditions must be treated simultaneously.

The usual rigid-sheaf structure theorems for nef anticanonical surfaces
do not directly apply to the very-general ten-point blowup. No assertion
about the existence or nonexistence of the required pair or longer
sequence has been proved. This does, however, replace arbitrary dg
mixed-cone presentations by an exact coherent-sheaf and Yoneda-product
dependency that applies to the whole phantom.

## Literature locators

The spectral sequence and d_2 formula appear in Ishii--Okawa--Uehara,
*Exceptional collections on Sigma_2*, arXiv:2107.03051v1, Lemma 3.6,
where they cite Ishii--Uehara Section 4.1. The exact versioned source is
`references/items/arxiv/2107.03051v1/source/exceptional_sigma_2.tex`,
lines 2352--2389 (spectral sequence 2358--2370; differential 2379--2385).
It was fetched with `uv run python tools/fetch_arxiv.py 2107.03051v1 --source-only`;
the helper prepared and cataloged it successfully. No PDF was needed.
The source concerns a particular surface in that section, but the displayed
spectral sequence and formula hold for the bounded coherent derived category
of any smooth projective surface, as does the elementary three-column
argument used here. This note does not import the Sigma_2 classification.

## Canonical implications

Claim 78 records the exact surface criterion. It applies to arbitrary
cohomological width in the geometric Boundedness construction of claim 42.
For fixed cohomology sheaves it gives finite open rank conditions; finding
or excluding eligible sheaves remains the unresolved step. No classical
conjecture is resolved and no computational data is used.
