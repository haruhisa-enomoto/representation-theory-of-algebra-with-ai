# Finite weakly simple-minded systems: mixed trivial-extension boundary

Constructing author: `/root/paper_candidates`, 2026-09-28.
Status: new elementary obstructions proved/agent; target unresolved.
Not independently audited or owner-checked. No computation is a dependency.

## Recorded target and exact conventions

The pre-existing ninth-campaign inventory
`../../2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`,
zero-based entry 102, records Zhen Zhang's arXiv:2509.24184v2.
Its local source is
`references/items/arxiv/2509.24184v2/source/sms_s_over_Brauer_graph_algebras-8.tex`.
The formal conjecture at lines 2252–2254 says that every finite weakly
simple-minded system for a self-injective algebra is simple-minded.

Definitions at 226–248 require stable endomorphism ring exactly k, zero
stable Hom between distinct selected objects, and

    for each nonzero X in stmod A, Hom_st(S,X) != 0 for some selected S.

Generation means finite extension closure F(S)=stmod A, not thick closure.
The modules are finite-dimensional. The standing sentence at line 152
specifies a finite-dimensional k-algebra. This pass did not locate an
explicit algebraically-closed-field convention in the target's TeX;
an earlier handoff's stronger wording should not be substituted for that
sentence. We work over an algebraically closed field for the family
argument below. The later note 2606.21881v1 does explicitly assume an
algebraically closed field in its abstract.

No matching closure was found in the compact settled registry or the HI
claim catalog. The separately active stable-simple-rank target concerns
stable-equivalence invariance of the number of simples and is distinct.
Root owns current literature screening. The older sixth-campaign handoff
`../../2026-09-27-sixth-campaign/silting/handoff.md:35–123` supplies the
previous source screen and route boundaries; this pass does not recheck
those proofs. In particular, local-group, finite regular-only tube, and
unbounded relative-radical-tower routes were not restarted.

## 1. Inflation into a trivial extension

Let B be a finite-dimensional k-algebra, A=T(B)=B⊕DB its trivial
extension, and I=DB its square-zero ideal. Regard finite B-modules as
A-modules by inflation along A→B. Then, for all inflated X,Y,

    Hom_st,A(X,Y) = Hom_A(X,Y) = Hom_B(X,Y).

Here and below either one fixed handedness can be used throughout. For
right modules, any A-linear map X→A has image annihilated on the right
by I. The right annihilator of I in A equals I: an element (b,f)
annihilates I precisely when b acts trivially on DB, and the latter
B-module is faithful. Thus X→A has image in I. Every A-linear A→Y
kills I. Every composite through a finite free module is consequently
zero, as is every composite through a projective summand of a free
module. This proves the displayed equality. In particular a nonzero
inflated module is nonzero in the stable category.

Suppose a finite orthogonal system S consists entirely of inflated
modules and is weakly simple-minded for A. Testing inflated simple
B-modules shows that for every simple L, some S_j surjects onto L.
Take a simple submodule L⊂S_i. The composite S_j→L→S_i is nonzero.
Orthogonality implies j=i, and End_B(S_i)=k implies this nonzero
endomorphism is an isomorphism. Its image lies in L, so S_i=L is
simple. Hence all S_i are simple, and the earlier quotient test implies
that every simple B-module occurs. These are exactly the simple
A-modules. Their ordinary composition-series filtrations give
F(S)=stmod A. Therefore the all-inflated construction cannot refute the
conjecture.

## 2. Exact test for mixed collections on inflated modules

A=T(B) is symmetric. In stmod A its Serre functor is Ω=Σ⁻¹.
Consequently, for arbitrary stable objects U,X,

    Hom_st,A(ΣU,X) ≅ D Hom_st,A(X,U).

Indeed Serre duality gives
Hom(ΣU,X)≅D Hom(X,ΩΣU)=D Hom(X,U).

Now take a finite proposed collection

    S = {D_1,...,D_r, ΣU_1,...,ΣU_s},

where all D_i,U_j are inflated B-modules. Suppose this collection is
orthogonal. Its two unshifted parts are ordinary B-semibricks. Its
cross-orthogonality includes Hom_B(D_i,U_j)=0, and the other direction
requires Ext_A^1(D_i,U_j)=0. In particular, vanishing of an ordinary
Hom group alone is not sufficient to construct the collection.

For every inflated X, the condition Hom_st,A(S,X)=0 is exactly

    Hom_B(D_i,X)=0 for every i,
    Hom_B(X,U_j)=0 for every j.

Thus a mixed weakly simple-minded system must have zero finite-module
intersection D^perp ∩ perp U in mod B. This criterion concerns only the
inflated test objects; its satisfaction would not yet prove detection
of every A-module.

## 3. A family obstruction that also applies to mixed collections

Assume k algebraically closed. Suppose one selected unshifted object
D_a lies at a point t0 of an irreducible algebraic family X_t of
B-modules of a fixed dimension vector, with X_t0=D_a. Assume there is
a nonempty open subset on which Hom_B(D_a,X_t)=0.

At t0, orthogonality gives Hom_B(D_i,X_t0)=0 for i≠a and
Hom_B(X_t0,U_j)=0 for every j. Dimensions of these ordinary Hom spaces
are upper semicontinuous: after choosing matrices for the fixed module
and the family, Hom is the kernel of a matrix whose entries are regular
functions of t, so the condition of zero kernel is open. Each of the
finitely many vanishings therefore holds on an open neighbourhood of
t0. Their intersection with the assumed nonempty open subset is
nonempty, since the parameter space is irreducible. Choose a k-point t
there. The nonzero inflated X_t satisfies all tests in section 2, so
S is not weakly simple-minded.

There is a dual obstruction when one U_a lies in an irreducible family
X_t through U_a for which Hom_B(X_t,U_a)=0 on a nonempty open subset.
At its base point use Hom_B(D_i,U_a)=0 and Hom_B(U_a,U_j)=0 for j≠a,
then apply the same argument. No claim is made that every nonrigid
brick admits either kind of family.

This explains the failure of the new mixed regular-family attempt:
adding finitely many shifted objects does not remove a perpendicular
module when a selected member admits the stated generic Hom-vanishing
deformation. It is stronger than merely observing that infinitely many
tube parameters exist, but it is still an obstruction, not a resolution.

## Remaining boundary

The route would now require a finite mixed orthogonal collection of
modules with no such deformation obstruction, a proof that it detects
all finite A-modules (including noninflated modules), and a separate
failure of finite extension generation. None is constructed here.
Conversely, the lemmas do not prove that every finite orthogonal
detector has terminating relative radical towers. No finite computation
or conjecture-resolution claim is attached to this note.
