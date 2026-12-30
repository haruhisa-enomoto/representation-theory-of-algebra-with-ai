# Stable dimension rays and E-finite corner classes

Date: 2026-10-17T15:13:32+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Results and scope

Over an algebraically closed field of arbitrary characteristic:

1. A finite-dimensional algebra is brick-finite if and only if the dimension
   vectors of modules stable for some integral weight lie on finitely many
   positive rays.
2. For a triangular algebra [[B,0],[M,R]] with two truncated-polynomial
   local corners and arbitrary finite input, E-finiteness implies
   brick-finiteness.
3. The same implication holds when both local corners have radical square
   zero, without assuming they are representation-finite.
4. Finite corner-restriction lists suffice for the multiplicity-form
   criteria. Under E-finiteness, stable-containing strata have Q=1; in
   rank two the rational-null-direction criterion works with those lists.

Items 2--3 strengthen the earlier U-implications in Claims 145--146. The
new step is not to assume all bricks stable under E-finiteness: item 1
instead guarantees infinitely many stable bricks in a hypothetical
brick-infinite counterexample. None of these class results resolves an
unrestricted named conjecture.

Throughout, dimension vectors are composition multiplicities in the basis
of ordinary simples; one may pass to a basic algebra. The repository uses
left modules. The right-module source statements below apply to the
opposite algebra, with ordinary duality negating stability weights.

## 1. Checked wall--chamber facts and the finite-ray criterion

The load-bearing literature statements are:

- Sota Asai, *The wall-chamber structures of the real Grothendieck groups*,
  arXiv:1905.02180v2. In local source
  `references/items/arxiv/1905.02180v2/source/chamber_structure_arXiv2.tex`,
  lines 2245--2260 give the bijection from basic two-term silting objects
  to chambers of the complement of the closure of all semistability walls.
  Lines 2435--2469 identify the semistable category on a presilting cone
  with a finite-dimensional module category and identify its simple objects.
  In rank two, the relative interior of a nonzero one-summand cone has
  exactly one stable-module isomorphism class. Lines 1922--1943 give the
  face-intersection property, and 2083--2090 give the intersection of the
  Bongartz and co-Bongartz completions. The ambient conventions at lines
  586--592 allow arbitrary fields and use right modules.
- Laurent Demonet, Osamu Iyama and Gustavo Jasso, *tau-tilting finite
  algebras, bricks and g-vectors*, arXiv:1503.00285v6, local source
  `references/items/arxiv/1503.00285v6/source/content.tex`, lines 1033--1052:
  tau-tilting finiteness is equivalent to finiteness of all ordinary bricks.

These exact source facts have literature support. The deduction below and
the class extensions are constructing-agent arguments.

If a module is stable at a real weight, it is stable at a rational weight:
its dimension vector gives one rational equality, and the finitely many
possible proper submodule dimension vectors give strict rational
inequalities. Positive scaling then gives an integral weight.

Suppose all stable-module dimension vectors lie on positive rays generated
by delta_1,...,delta_t. A nonzero theta-semistable module has a finite
composition series in the theta-semistable wide category. Its simple
factors are theta-stable modules. Hence every semistability wall lies in
one of the hyperplanes

    theta(delta_i)=0.

The closure of their union also lies in this finite union of hyperplanes.
Every chamber is open and therefore meets the complement of the finite
hyperplane arrangement. Each connected region of that arrangement is
contained in one chamber. There are only finitely many regions, so only
finitely many chambers. Asai's bijection and the Demonet--Iyama--Jasso
criterion give brick-finiteness. The converse is immediate because stable
modules are bricks.

In particular brick-infinitude implies infinitely many stable dimension
rays, and therefore infinitely many stable-module isomorphism classes.
This criterion is not a proof that every brick is stable.

## 2. Minimal E-finite counterexamples and the faithful branch

Both corner classes in items 2--3 are closed under quotients. E-finiteness
also descends to quotients: an infinite common-weight stable family in a
quotient inflates with the same ordinary Hom and submodules, contradicting
stable discreteness of the original algebra.

Zero input gives a product of two local algebras and is brick-finite.
Choose a least-dimensional E-finite brick-infinite counterexample in one
of these classes. All proper quotients are brick-finite, including any
one-vertex local quotient. Claim 143 gives the commutative centre-k cyclic
sum model; a nontrivial central reduction would preserve the bricks in a
proper quotient.

By Section 1 there are infinitely many stable mixed bricks. Claim 144's
full-rank and branch statements apply to stable objects without U. Apart
from its single dimension-(1,1) brick, all these stable bricks lie in
Fac H or Sub H^+. A nonfaithful generator gives a branch supported on a
proper quotient and therefore containing only finitely many bricks.

Thus at least one generator is faithful. The general conductor alternative
in note 133129, Section 2a, rules out faithfulness of both. Reverse the
orientation ordinarily if necessary so H is faithful. The upper branch
is finite, while the lower branch contains infinitely many stable bricks.
This extends the faithful-branch conclusion to quotient-minimal E-finite
brick-infinite algebras; it does not extend the full-rank assertion to all
their bricks.

## 3. Truncated-polynomial corners: only one small case remains

Write R=k[t]/t^r and B=k[y]/y^b. If r=1, C=B. Ordinary duality gives a
local one-point framing with regular input B. E-finiteness forces b<=3,
and Claim 137 gives brick-finiteness. Hence assume r>1.

The faithful old restriction W=C/R=rad B has dimension b-1, so b-1>=r.
The sum relation and the combined local action are

    ty=f(t)+g(y),       f in t^2R, g in y^2B,
    TY=f(T)+g(Y),       T(y)=g(y),

where Y is multiplication by y on W. The local inversion algebra forces
T to preserve and strictly lower the Y-adic flag. The flag calculation
in note 133129, Section 5, gives the following characteristic-free facts:

- g=0 would force T=0, contradicting faithfulness.
- If g has order two, T is regular nilpotent on W.
- If g has order at least three, T raises y-degree by at least two, and
  its degree-two coefficient is constant along the flag (zero if the
  order is greater than three).

### Order two

Regularity of T and faithfulness give b-1=r. Since R is self-injective,
R inside C splits and C_R=R^2. Its two-dimensional local closed fibre
is Frobenius, and lifting its functional gives the actual bimodule
isomorphism C=Hom_R(C,R), as in note 133129, Section 4.

The projective-source reflection of Claim 138, conjugated by ordinary
duality, is a self-reflection with dimensions

    (u,v) -> (2v-u,v).

It also preserves stability. Explicitly, start with the mixed weight
(v,-u); after ordinary duality and corner reordering the weight is (u,-v).
The rank-two kernel reflection gives (2v-u,-v), and ordinary duality back
gives (v,-(2v-u)). The source-generation and negative-old-weight hypotheses
are exactly those in Claim 138. The zero-source boundary is a single
ordinary simple.

Thus infinitely many stable lower-branch bricks, with u>v, would give
infinitely many stable upper-branch bricks, with 2v-u<v. Section 2 says
that upper branch is finite. This excludes order two.

### Order at least three

On any length-four interval of the Y-adic flag, the operator T is

    gamma Y^2+eta Y^3

for some scalars gamma,eta. Thus the two corner actions commute on that
interval. The combined inversion-algebra action on it is commutative.
If b>=5, this is an actual length-four input interval in Claim 147's
monic local-framing embedding. Its semisimple-source obstruction and
stability transport force E-infinitude, a contradiction. Hence b<=4.

Since g is nonzero of order at least three, b=4 and g has order three.
Then T on the three-dimensional W has rank one and square zero.
Faithfulness forces r=2. The underlying restrictions are

    C_R=R^2 direct-sum k,       C_B=B direct-sum k.

The layer matrix has rows

    (1,1), (1,0), (1,0), (0,1).

It is the Dynkin D_6 tree, so the corresponding corner multiplicity form
is positive definite. Claim 142 proves brick-finiteness without U or
E-finiteness. This final contradiction proves item 2.

The former four residual families need not be reconsidered: Claim 147
excludes their commutative length-four intervals uniformly. Their explicit
stable pencils in note 135318 remain valid alternative evidence.

## 4. Radical-square-zero corners

Apply Section 2 to a hypothetical counterexample with both local radicals
square zero. Choose its faithful generator H; its source radical still
squares to zero.

Sections 1--3 of note 142316 use only E-finiteness and that faithful-source
hypothesis. They force

    C=R[epsilon]/epsilon^2,
    B=k direct-sum R epsilon,
    R=k[t]/t^l,       1<=l<=3.

The input C_R is genuinely free of rank two with its explicit relative
Frobenius trace. The upper stable branch factors through the source-radical
quotient with regular input R and source k; Claim 137 makes this quotient
brick-finite. The same stable self-reflection calculation as in Section 3
sends every stable lower-branch brick into the upper branch, apart from
one corner-simple exception. Thus there are only finitely many stable
bricks. Section 1 gives brick-finiteness, a contradiction.

In fact this last argument proves brick-finiteness directly for any
E-finite commutative sum model with H faithful and radical-square-zero
source, even without quotient minimality. No assumption U is needed.

## 5. Finite restriction lists and stable strata

The proof of Claim 142 only needs finite additive lists of corner modules
covering the restrictions of the bricks under consideration. The corners
themselves need not be representation-finite. For multiplicities z in such
lists, put

    Q(z)=dim End_B(V)+dim End_R(N)-dim Hom_R(M tensor_B V,N).

In a fixed stratum the framing space F is affine and the change-of-basis
group is Aut_B(V) times Aut_R(N). A brick orbit has codimension 1-Q in F.
Thus Q<=1 whenever a brick occurs. If Q=1, it is an open orbit; irreducibility
of F makes the brick unique in that stratum.

Strict positivity of Q on nonzero real nonnegative multiplicities bounds
all integer vectors with Q<=1. Hence it gives finitely many bricks in the
listed strata. If the lists cover all stable bricks, Section 1 already
gives brick-finiteness of the whole algebra, without assuming that the
lists cover the restrictions of nonstable bricks.

There is also an E-finite replacement for the old U-stratum argument.
If a stratum contains a theta-stable object, its theta-stable locus is
nonempty open. This openness follows from the closed incidence conditions
for invariant subspaces of each possible dimension and the properness of
the associated Grassmannian projections. If Q<=0, all stable orbits have
positive codimension, so finitely many could not cover that open locus.
There would be infinitely many theta-stable modules of one dimension,
contradicting E-finiteness. Therefore Q=1 in every stable-containing stratum
of an E-finite algebra. This says nothing about arbitrary brick-containing
strata unless the separate U/brick-discreteness hypothesis is available.

## 6. Rational accumulation and the extended null-direction criterion

For a rank-two E-finite algebra, every nonzero rational weight is covered
by the actual silting fan. Near a point inside a full-dimensional cone
there are no other fan rays. Near a point on a one-summand ray, its
Bongartz and co-Bongartz completions give distinct cones sharing that ray.
In rank two their interiors must be on opposite sides, by the face-
intersection property. They therefore cover an angular neighborhood. Thus the actual fan is locally finite at every covered
nonzero rational point. Arbitrary subdivisions are not being substituted
for these completion cones.

Asai's semistable-category result says that a stable nonzero rational
weight lies on an actual one-summand ray and has exactly one stable-module
isomorphism class. A mixed stable module of dimension (u,v) has weight
on one of the rays +(v,-u) or -(v,-u). Therefore distinct stable dimension
rays cannot accumulate at a rational dimension ray: choose a subsequence
with one weight orientation and apply the preceding local finiteness.

Now suppose finite corner lists cover the stable bricks of a rank-two
triangular algebra, and let D(z)=(dim V,dim N). If

    D{z>=0 : z!=0, Q(z)=0}

lies in finitely many rational positive rays, E-finiteness implies
brick-finiteness. Otherwise Section 1 gives infinitely many stable dimension
rays; Section 5 gives unbounded multiplicities with Q=1. Normalize and pass
to a nonzero nonnegative null vector. Both components of its dimension
pair are positive, because a single nonzero corner block contributes a
strictly positive endomorphism form. The assumed null condition makes the
limit rational, contradicting the no-rational-accumulation result.

This extends the earlier rational-null mechanism to E-finiteness and
finite restriction lists. It does not make positivity necessary, realize
brick-empty strata, or exclude irrational accumulation in general.

## Canonical implications

Claims 145--146 are strengthened from U to E-finiteness. Claim 144's
one-faithful-branch conclusion extends to quotient-minimal E-finite
brick-infinite commutative sum models. Claim 142 gains the finite-list and
stable-stratum versions, and the stable-dimension-ray criterion is a
separate reusable fact. Full finite-size uniqueness and unrestricted
Demonet remain open. No computations or data files are involved.
