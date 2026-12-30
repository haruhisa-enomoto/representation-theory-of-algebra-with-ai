# Formal tube families and annihilators of generic modules

Date: 2026-11-06T18:47:26+09:00
Agent: Codex

Status: proved/agent, using the covering theorem of Chaio–Le Meur–Trepode
and Crawley-Boevey's tame parametrization theorems specified below. This is
a constructing-agent argument, not independently audited or owner-checked.
No historical novelty is claimed. Neither Problem 7 nor Problem 12 is
resolved by the results here.

All algebras are finite dimensional over an algebraically closed field k.
Modules are right modules. A generic module means an indecomposable module
of infinite k-dimension and finite length over its endomorphism ring; this
length is its endolength.

## 1. Statements

Let T be a homogeneous stable tube in mod A, with mouth M₁ and modules
M_n of quasi-length n. Put d=dim_k M₁, R=k[[t]], and K=k((t)). Take the
formal R–A-bimodule W constructed in claim 15, so that W is R-free of
rank d and W/tⁿW≅M_n, with t acting by the normalized mesh endomorphism.

Then W_K=K⊗_R W is absolutely indecomposable as an A_K-module. Moreover,

```text
End_(A_K)(W_K) / rad End_(A_K)(W_K) ≅ K.
```

These assertions do not require tameness. In particular, there are
infinitely many indecomposable A-modules of dimension vector dim M₁.
This strengthens claim 15's earlier conclusion about all module orbits.

If A is tame, there is a generic A-module G such that

```text
ann_A G = ann_A T,
endolength(G) divides d.
```

Conversely, for every generic module G over a tame A, some homogeneous
stable tube has common annihilator ann_A G. Thus the sets of annihilator
ideals arising from homogeneous stable tubes and from generic modules
coincide. This is an equality of sets of ideals, not a bijection of tubes
with generic modules.

In particular, a tame algebra has a faithful homogeneous stable tube if
and only if it has a faithful generic module. For domestic algebras,
Problem 7's 1-domesticity conjecture is therefore equivalent to:

> If a domestic algebra has a faithful generic module, then it has exactly
> one generic module up to isomorphism.

The final implication is not proved here.

## 2. The tube modulo the infinite radical

Use the compatible maps from
[the formal-realization note](2026-11-06-172806-problem-12-formal-tube-realization.md):

```text
i_n:M_n→M_(n+1),       p_n:M_(n+1)→M_n,
p_n i_n = i_(n−1) p_(n−1) = t_n,
```

with the corresponding meshes almost split and t_n representing the
action of t on W/tⁿW. The quotient of the full additive tube category
by rad_A^∞ is the usual nilpotent one-variable category, under

```text
M_n ↦ k[z]/(zⁿ),       i_n ↦ multiplication by z,
p_n ↦ the quotient map,       t_n ↦ multiplication by z.        (1)
```

Here the radical is that of the ambient module category. For clarity,
this assertion does not say that T itself is generalized standard.

To obtain (1), lift the normalized meshes to the universal translation
cover Z A∞ of the tube. The chosen maps define a well-behaved functor
from its mesh category to ind T. A homogeneous tube has no multiple
arrows, so its universal cover is also the generic cover in
Chaio–Le Meur–Trepode. Their Theorem B(a) identifies the degree-j mesh
morphisms, summed over lifts of the target, with rad_A^j/rad_A^(j+1).
The source labels this theorem `prop:covering`; it is the second theorem
in the TeX source (see the source record below).

The elementary mesh calculation for a homogeneous tube gives min(m,n)
paths from level m to level n modulo mesh relations, in degrees
|m−n|, |m−n|+2, …, m+n−2. All higher graded spaces vanish. Equivalently,
these are the usual basis maps between k[z]/(z^m) and k[z]/(z^n): moving
an upward/downward pair across a mesh gives the next power of z, and the
mouth relation kills powers beyond the indicated range. The normalized
maps define the same mesh functor on the tube itself. The graded
isomorphisms therefore give

```text
Hom_A(M_m,M_n)
  = (image of these mesh maps) ⊕ rad_A^∞(M_m,M_n).
```

Indeed all graded pieces above m+n−2 vanish, so the radical filtration
has reached rad_A^∞ there; the lower pieces are precisely the displayed
mesh basis. Composition respects the mesh relations, proving (1).

We need two consequences. First,

```text
End_A(M_n)/rad_A^∞(M_n,M_n) ≅ k[z]/(zⁿ).             (2)
```

Second, a map M_n→M_n factoring through M_m with m<n has image divisible
by z^(n−m) in (2). This follows directly from the maps between the cyclic
k[z]-modules. A factorization through an indecomposable outside T has
zero image in (2): maps between different Auslander–Reiten components
belong to the infinite radical. This last fact also follows by expanding
finite radical layers into paths of irreducible maps; there are no such
paths between distinct components.

## 3. A generic decomposition contradicts the finite radical layers

Suppose W_K=V₁⊕V₂ with both V_i nonzero, and put d_i=dim_K V_i<d.
Choose A-stable R-lattices U_i in V_i, for example the images of W
under the two projections. Then U=U₁⊕U₂ is a lattice commensurable
with W. Choose a≥0 such that

```text
tᵃW ⊆ U ⊆ t^(−a)W.
```

Multiplication by tᵃ in each direction gives R–A-linear maps W→U→W
whose composite is t^(2a)·1_W. Reducing modulo tⁿ gives a factorization

```text
t_n^(2a): M_n → (U₁/tⁿU₁) ⊕ (U₂/tⁿU₂) → M_n.      (3)
```

Each U_i/tⁿU_i has k-dimension nd_i. Any summand of it lying in T must
therefore be some M_m with m≤floor(nd_i/d). All its other indecomposable
summands lie outside T. By section 2, the image of the right side of
(3) in k[z]/(zⁿ) is divisible by

```text
z^b,       b = n − floor(n·max(d₁,d₂)/d).
```

Choose n so large that b>2a and n>2a. The left side maps to z^(2a),
which is not divisible by z^b in k[z]/(zⁿ). This contradiction proves
that W_K is indecomposable over A_K.

## 4. The residue endomorphism field is K

Set E=End_(R–A)(W), a finite R-subalgebra of End_R(W). Reduction of
f∈E gives compatible endomorphisms f_n of M_n. Applying (2) gives
polynomials q_n(z) modulo zⁿ. Compatibility with p_n implies

```text
q_(n+1)(z) ≡ q_n(z) mod zⁿ.
```

Thus f↦(q_n) is an R-algebra homomorphism ε:E→R. It is surjective:
scalar multiplication by every power series has precisely that series
as its image. The compatibility with the R-action uses t_n↦z in (1).

Clearing denominators in the finite linear equations defining module
endomorphisms identifies K⊗_R E with End_(A_K)(W_K). By section 3 this
is a finite-dimensional local K-algebra. The surjection ε_K to K must
have its unique maximal ideal, hence its radical, as kernel. This proves
the asserted residue-field equality.

For any field extension L/K, endomorphism spaces commute with extension
of scalars. The radical just found extends to a nilpotent ideal, and the
quotient of the extended endomorphism algebra is L. That algebra is
therefore local. Consequently L⊗_K W_K is indecomposable for every L:
W_K is absolutely indecomposable.

If there were only finitely many indecomposable orbits at dim M₁, they
would cover the constructible indecomposable locus of the module variety.
This finite constructible covering persists over algebraically closed
field extensions. The absolutely indecomposable W_K would then become
isomorphic to one of those fixed modules over an algebraic closure of K,
and the isomorphism would be defined over a finite extension of K. This
contradicts claim 15's non-isotriviality argument. Hence there are
infinitely many indecomposable orbits at that dimension vector.

## 5. In tame type, the annihilator is that of a generic module

Assume A is tame. Crawley-Boevey's Theorems 5.5–5.6 allow the following
finite parametrization in dimension d. Choose free realizations U_G over
k[x] for the generic modules G whose endolength e divides d. There are
only finitely many such G. Apart from finitely many indecomposable
isomorphism classes, all dimension-d indecomposables have the form

```text
U_G ⊗_(k[x]) k[x]/((x−λ)^r),       r=d/e, λ∈k.       (4)
```

Their action matrices depend polynomially on λ: in the polynomial
matrices for U_G, substitute the Jordan block J_r(λ). The GL_d-saturations
of these finitely many families and of the exceptional modules are
constructible sets covering the indecomposable locus. Such a covering
over algebraically closed k remains a covering after every algebraically
closed field extension, by constructibility and the existence of k-points
in any nonempty constructible set defined over k.

Apply this to W_K over an algebraic closure Ω of K. Section 4 puts it
in the indecomposable locus. Claim 15 excludes the exceptional constant
modules and also all parameters λ∈k. It is therefore isomorphic to (4)
over Ω for some G and some λ transcendental over k.

For a∈A, let P_a(x) be its polynomial action matrix on U_G. The action
on (4) vanishes exactly when P_a(J_r(λ))=0. Its diagonal blocks are
P_a(λ), so vanishing implies P_a(λ)=0, hence P_a(x)=0 because λ is
transcendental. Conversely P_a(x)=0 clearly gives zero action. It follows
that

```text
ann_A W_K = ann_A(U_G⊗_(k[x])k(x)) = ann_A G.
```

Finally ann_A W_K=ann_A T: W injects into W_K and ⋂_n tⁿW=0. The
choice of family also gives endolength(G)=e dividing d.

For the converse, use the realization U over a localization
S=k[x,f(x)⁻¹] given by Crawley-Boevey's Theorem 5.4. At any λ with
f(λ)≠0, its successive quotients U⊗_S S/((x−λ)^n) form an actual
homogeneous stable tube. An element of A annihilates all these quotients
if and only if its rational action matrix is zero: the intersection of
all powers of (x−λ) in S is zero. This is precisely ann_A G. The two
sets of annihilator ideals therefore coincide.

## 6. Consequence and remaining gap for Problem 7

Crawley-Boevey's Corollary 5.7 says that the domestic bound is at most N
if and only if there are at most N generic modules up to isomorphism.
Combined with section 5, this proves the reformulation in section 1.
It does not show that a faithful generic module excludes other generic
modules of the same domestic algebra. Faithfulness and the finiteness
of the list of generics alone have not been shown to imply that exclusion.

For Problem 12, the new result supplies a generic annihilator for every
prescribed tube, including an exceptional or nonstandard tube. It does
not place that original tube in the generic module's regular family or
transfer a controlled embedding to it. Equal annihilators are weaker
than such a realization, so the full tame-target problem remains open
in the campaign.

## 7. Sources and scope checks

- C. Chaio, P. Le Meur and S. Trepode, *Degrees of irreducible morphisms
  and finite-representation type*, J. London Math. Soc. (2) 84 (2011),
  35–57, [arXiv:0911.2296v1](https://arxiv.org/abs/0911.2296v1).
  Local `source/degree.tex`, lines 427–449 define well-behaved functors
  over an algebraically closed field; lines 347–354 identify generic
  and universal covers when there are no multiple arrows; lines 949–990,
  theorem labelled `prop:covering`, give the radical-layer isomorphisms.
  We apply those isomorphisms to the already normalized tube meshes.
  No generalized-standard hypothesis is added or inferred.
- W. Crawley-Boevey, *Tame algebras and generic modules*, Proc. London
  Math. Soc. (3) 63 (1991), 241–265. Section 5 assumes tame type over
  an algebraically closed field. Lemma 5.2 supplies free realizations;
  Theorem 5.4, pp. 261–262, supplies homogeneous tubes; Theorems 5.5–5.6,
  pp. 262–263, supply the finite generic parametrizations used above;
  Corollary 5.7, p. 264, identifies domestic bounds with generic counts.
  The paper uses left modules; applying its statements to A^op gives
  the right-module version. Local derivative:
  `references/derived/text/crawley-boevey-tame-generic.txt`.
  The load-bearing statements on printed pp. 261–264 were visually
  checked against the PDF (pages 21–24).
- Claim 15 supplies the formal family, compatible meshes, and
  non-isotriviality. Those are inputs to the present proof, not claims
  attributed to either source above.

## Canonical implications

Claim 15 gains absolute indecomposability of its generic fiber and the
infinitude of indecomposable orbits at the mouth's dimension vector.
The equality of annihilator ideals gives a reusable bridge from arbitrary
homogeneous tubes to generic modules in tame type, and an exact generic
reformulation of Problem 7. No new data output or computation is used.
