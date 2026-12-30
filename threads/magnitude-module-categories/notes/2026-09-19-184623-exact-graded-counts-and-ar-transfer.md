# Exact interval counts and direct AR transfer for the graded proof

Date: 2026-09-19T18:46:23+09:00
Agent: Codex (GPT-6)
Status: proved/agent; independent mathematical audit pending

## Result and inputs

The [finite graded proof](2026-09-19-182152-finite-graded-global-proof.md)
admits three further simplifications:

1. Its interval surplus is eventually exactly affine, not merely affine up to
   a bounded error. Counting indecomposables and arrows directly removes the
   projective-cover comparison and numerical boundary estimate.
2. Packing separated copies of an interval shows that equality for the
   original algebra forces equality for every finite interval. This replaces
   the successive deletions at selected nonthin module components.
3. Almost split sequences, with the needed projectivity and injectivity
   information, occur in one sufficiently large interval. The two-sided AR
   criterion then replaces descent of uniserial projective radicals.

We retain Sections 1--3 of that note, including their exact standard-form
input and elementary classification of graded indecomposables. All algebras
are basic and finite-dimensional over an algebraically closed field k;
modules are right modules. Let B be the standard form of A and write

    sigma(C) = chi(mod C) - n(C) = 2(N(C)-n(C)) - a(C),

where N counts indecomposable classes, n counts simples, and a counts
irreducible arrows with multiplicities. The full AR correspondence gives
sigma(A)=sigma(B).

The canonical graded indecomposables are M_X, indexed by X in ind B. Choose
h>=1 such that Hom^d(X,Y)=0 for d>h, for every X,Y. Then M_X is supported
in [0,h], and every indecomposable graded module is uniquely M_X<s>, with

    (M_X<s>)_r = (M_X)_(r-s),
    Hom_gr(M_X<s>,M_Y<t>) = Hom^(s-t)(X,Y).

Degree-zero endomorphisms of each M_X are k. The homogeneous degree-one
maps give all irreducible maps in the full graded category.

Let B_m denote the interval algebra whose module category is the full exact
category of graded B-modules supported in [0,m]. Its objects as a finite
k-category are (i,r), 1<=i<=n and 0<=r<=m, with

    Hom((i,r),(j,s)) = (e_j B e_i)_(r-s).

It has n(m+1) simples and is representation-finite and directed. We use only
the established directed primitive-deletion theorem and the biseriality
criteria already present in the manuscript. In particular sigma(B_m)>=0.

## 1. Exact eventual count

For each X, let l_X and u_X be its least and greatest nonzero grading
degrees, and put w_X=u_X-l_X. The shifts occurring in B_m are exactly

    -l_X <= s <= m-u_X.

Consequently, for m>=h,

    N(B_m) = (m+1)N(B) - sum_X w_X.                         (1.1)

We now count arrows without checking projectivity of any module. The
indegree of a fixed target is determined by its incoming Hom spaces and the
factorizations through indecomposables having a nonzero map to that target:
these determine the radical modulo its square. If the target is M_Y<t>,
every such indecomposable is M_X<s> with

    t <= s <= t+h.                                         (1.2)

Suppose m>=2h. Partition targets into the following ranges of shifts.

* For 0<=t<=m-2h, every possible incoming indecomposable has support in
  [t,t+2h], so belongs to B_m. The radical quotients are therefore those in
  the full graded category, and the target's indegree is indeg_B(Y).
* For -h<=t<0, every possible incoming indecomposable has greatest support
  degree at most t+2h<=2h-1. The upper end of the interval imposes no
  condition. Membership, Hom spaces, and all the relevant factorizations
  depend only on the lower end 0, independently of m.
* For m-2h<t<=m, every possible incoming indecomposable has least support
  degree at least t>=m-2h+1>=1. The lower end imposes no condition.
  Subtracting m from every shift identifies the relevant category with a
  fixed category at the upper end 0, independently of m.

All targets lie in these ranges, because -h<=s<=m. A map participating in
a nonzero radical-square factorization has a nonzero final map to the
target, so (1.2) also covers every relevant intermediate object. Thus the
argument controls irreducibles, not just Hom dimensions.

Let L and R be the total indegrees of the lower and upper boundary targets
in the last two cases. They are fixed nonnegative integers. It follows that

    a(B_m) = (m-2h+1)a(B) + L + R,       m>=2h.             (1.3)

Combining (1.1), (1.3), and n(B_m)=(m+1)n(B) gives the exact formula

    sigma(B_m) = (m+1)sigma(B) + kappa,  m>=2h,
    kappa = 2h a(B) - 2 sum_X w_X - L - R.                (1.4)

In particular, sigma(B_(m+1))-sigma(B_m)=sigma(B) for m>=2h.
Nonnegativity of all the B_m proves sigma(A)=sigma(B)>=0.

The constant kappa need not be evaluated. This proof needs neither the
per-vertex density involving projectivity nor a numerical bound for the
boundary contributions.

## 2. Equality passes to every interval

Fix r>=0, let ell=r+h+1, and take q>=1. Inside the degree interval

    [0,M],    M=q ell-h-1,

retain the q subintervals

    [j ell, j ell+r],    0<=j<q,

and delete every primitive vertex in the intervening gaps. Each gap has h
degrees. Homogeneous components of B vanish in degrees greater than h, so
there are no morphisms between different retained blocks. A morphism within
one block cannot factor through a deleted object: degrees are monotone under
nonzero morphisms, and each block is an interval. The resulting quotient
algebra is therefore the product of q copies of B_r.

Successive directed primitive deletions and additivity on products give

    q sigma(B_r) <= sigma(B_M).

For sufficiently large q, (1.4) applies and M+1=q ell-h. Dividing by q and
letting q grow yields

    0 <= sigma(B_r) <= (r+h+1)sigma(B).                    (2.1)

Thus sigma(A)=0 forces sigma(B_r)=0 for every r. This is the entire
amplification argument; no individual module or thick component is chosen.

For a directed representation-finite algebra C with sigma(C)=0, delete any
primitive e first. Directed nonnegativity and deletion monotonicity give

    0 = sigma(C) >= sigma(C/CeC) >= 0.

The equality clause of directed deletion then gives dim Xe<=1 for every
indecomposable X. As e was arbitrary, every indecomposable C-module is thin.
Pogorzaly--Skowronski, Proposition 1, makes C biserial. Hence, when
sigma(A)=0, every B_r is biserial.

## 3. Almost split sequences transfer the equality condition

For a representation-finite algebra C, let beta_R(C) be the largest number
of nonprojective indecomposable middle summands in a right-module almost
split sequence. Let beta_L(C) count noninjective middle summands in those
same right-module sequences; by duality this is the corresponding bound for
left modules. Multiplicities are included, and empty maxima are zero.

We claim that for the single interval C=B_(h+2),

    beta_R(B) <= beta_R(C),    beta_L(B) <= beta_L(C).       (3.1)

Let X be nonprojective. Choose a basis of degree-one irreducible maps
Y -> X and use these as the components of its minimal right almost split
map. Such choices give a minimal right almost split map because they are
bases modulo the radical square; nilpotence of the radical supplies all
factorizations. In graded form this gives an exact sequence

    0 -> K_X -> direct_sum_Y M_Y<1>^(a_YX) -> M_X -> 0,     (3.2)

whose underlying ungraded sequence is almost split. The kernel inherits
its grading. The target is supported in [0,h] and the middle and kernel in
[1,h+1], so (3.2) is a sequence in mod C.

It is still almost split there. A degree-zero map which splits after
forgetting the grading already splits by taking the degree-zero component
of a section or retraction. Thus a nonsplit map in mod C remains nonsplit
over B. Apply the ungraded almost-split factorization and take the
degree-zero component of the factoring map. Minimality also passes from
the ungraded map. This proves the assertion for (3.2).

We must retain the projectivity and injectivity of its middle summands;
preserving the number of summands alone would not prove (3.1).

If Y is nonprojective over B, apply (3.2) to Y and shift the sequence by
one. Its middle and kernel are supported in [2,h+2], and its target is
M_Y<1>. It is a nonsplit epimorphism inside C, proving that M_Y<1> is
nonprojective over C. If Y is projective, the homogeneous degree-zero
lifting argument shows that M_Y<1> is graded projective and remains
projective on the full exact interval category.

If Y is noninjective over B, choose its minimal left almost split map
with degree-one components. Its graded form is an injective map

    M_Y<1> -> direct_sum_Z M_Z^(a_YZ).

The domain is supported in [1,h+1], and the middle term and cokernel in
[0,h]. It therefore gives a nonsplit monomorphism in C, proving that
M_Y<1> is noninjective there. If Y is injective, taking degree-zero
components of extensions proves its graded injectivity and hence its
injectivity in C. Both kinds of middle-summand flags are thus preserved,
and (3.1) follows.

Now suppose sigma(A)=0. Section 2 makes C biserial. The two-sided
Skowronski--Waschbusch criterion gives beta_R(C),beta_L(C)<=2. Equation
(3.1) gives both bounds for B, and the standard-form full AR correspondence
gives them for A. The same criterion makes A biserial;
Pogorzaly--Skowronski, Theorem 2, makes it special biserial in finite
representation type. BHK, Theorem 3.5, supplies the converse, as in the
manuscript.

This uses the same biseriality imports and the same two-sided convention
as manuscript Proposition `prop:biserial-inputs`. It requires no claim that
thinness survives forgetting the grading, no descent of uniserial modules,
and no separate comparison of opposite interval algebras.

## Canonical implications

This refines the alternative proof of Claim 21 at proved/agent status.
It replaces Sections 4--6 of the earlier graded note; that note remains
valid and preserves the original argument. The preferred global assembly
now consists of the grading and shift classification, exact interval counts,
separated interval copies, and transfer of almost split sequences.

The standard-form theorem, finite degree unfoldings, directed primitive
deletion, and classical biseriality criteria remain inputs. The local poset
and Ext compensation arguments have not been replaced. A fully
cover-independent proof has not been obtained. No new research direction,
computation, manuscript edit, F1 change, or Lean change is involved.
