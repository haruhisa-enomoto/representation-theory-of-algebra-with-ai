# Recognizing finite objects in a singularity category of arbitrary modules

Date: 2026-12-24T09:39:35+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k, S=A/rad A,
and l≥1 with (rad A)^l=0. Write Mod for arbitrary left modules. Use

    Tᵇ=Dᵇ(A-Mod)/Kᵇ(A-Proj),        Uᵇ=Dᵇ(A-Mod)/Kᵇ(A-Inj),

where b outside the derived notation stands for big. Use q and
j for the two projections. Call the images of the corresponding
quotients T,U for finite left modules the small objects. Let

    κ = dimₖ k^ℕ.

This is uncountable over every field. For instance identify ℕ
with the finite binary strings and use the indicators of the
prefixes of each infinite binary string, independent even modulo
the finite-support sequences.

## 1. A cardinal test and a single shift

**Theorem.** For Z in Tᵇ the following are equivalent.

* Z is small.
* Hom(Z,qS[r]) has dimension at most countable for every r.
* Hom(Z,qS[r]) has dimension less than κ for every r.
* For each r the functor Hom(Z,q(−)[r]) on modules preserves
  direct sums.
* For each r that functor preserves directed colimits.

The same statements hold in Uᵇ using j. In the dimension tests
**one** r suffices in the following ranges, for M arbitrary.

    Z=qM[s]       r≥s+l−1,
    Z=jM[s]       r≤s−l+1.

In particular for a cycle of an acyclic complex of projectives
in the first case, or of injectives in the second, any one r
suffices. This includes complexes with arbitrary terms.

Here sums and colimits are taken on modules before applying the
projection. If Z is small these preservation statements hold
for the indicated functors although arbitrary coproducts of
shifts in the Verdier quotient need not be available.

## 2. Dual spaces at the finite stages

We use [the map formula for arbitrary modules](2026-12-24-063337-families-in-a-singularity-category-and-the-two-finitistic-dimensions.md#2-maps-and-objects).
For the injective version use the dual argument with bounded-below
injective resolutions and high positive germs. This argument
reverses the arrows and functorial resolutions, with no duality
assumption on the modules. Every object has one of the stated
shifted forms. Write Ω for syzygy and Γ for cosyzygy. In Tᵇ maps
from qM[s] to qN[r] are the direct limit of

    Hom_st(Ω^{n+r−s} M, Ωⁿ N)                         n,n+r−s≥0,

where st means modulo projectives. In Uᵇ maps from jM[s] to jN[r]
are the direct limit of

    Hom_co(Γ^{n+s−r} M, Γⁿ N)                        n,n+s−r≥0,

where co means modulo injectives. These formulas give the full
embeddings of T,U. On finite arguments one gets a countable
direct limit of finite-dimensional spaces. The small subcategories
are summand closed since T,U are idempotent complete by
[splitting at a common stage](2026-12-24-064213-extending-scalars-in-singularity-categories-and-discarding-small-errors.md#2-the-size-bound).
The injective statement here also follows from the projective
one for finite right modules by k-duality.

Choose the functorial presentations A⊗ₖ W→W and W→Homₖ(A,W),
with respective kernel ΩW and cokernel ΓW. They preserve all
sums and products, as do Ω and Γ. The modules in the presentations
are projective and injective respectively, including for arbitrary
W. These choices induce the usual transitions in both formulas.

Fix a finite target N. Each stage above is the **algebraic
dual** of a vector space, with transitions dual to linear maps.
Indeed for an arbitrary module C and a finite module E

    Hom_A(C,E) = D(DE⊗_A C),

where D is k-duality. The maps modulo projectives are obtained
by quotienting out the image from Hom_A(C,A⊗ₖ E). Modulo
injectives one quotients by the image from Hom_A(Homₖ(A,C),E).
In each case the quotient is the dual of the kernel on the
tensor side. This uses that the indicated presentation is epic
or monic and that maps through arbitrary projectives or injectives
lift or extend. In particular elements on the tensor side are
tested by evaluating on finitely many vectors of C.

To check the transitions, give Hom_A(C,E) the topology of
pointwise agreement on finite sets in C, with k discrete. The
continuous linear forms are exactly DE⊗_A C: a form depends
on finitely many entries and extends to the corresponding
finite space of values. The forms vanishing on the factorizations
are the kernels just described. Applying Ω or Γ to a map is
continuous by the given presentations. For Γ use representatives
of finitely many cosets and the finite dimension of A, for Ω
use the inclusions in the free modules. Thus a form from the
kernel at the next stage pulls back into the kernel at this
stage. This proves the assertion on duals.

## 3. Passing from a size bound to sums

Consider a sequence D V_n of algebraic duals with transitions
dual to linear maps. If its colimit has dimension less than κ,
then from each n there is a transition to some m≥n of **finite
rank**. Otherwise the nested images in V_n from all V_m would
be infinite-dimensional. Choose independent v_m in those
images, one for every m≥n. Evaluation at the v_m maps D V_n
onto k^ℕ, by extension of linear forms. Elements going to zero
in the colimit give finite-support sequences. The image of
D V_n in the colimit therefore surjects onto k^ℕ modulo finite
support, of dimension κ, a contradiction.

Write F_r(N)=Hom(Z,qN[r]) or Hom(Z,jN[r]) as appropriate. Suppose
dim F_r(S)<κ. For any simple L the same is true at L. We claim

    ⊕_I F_r(L) → F_r(⊕_I L)

is an isomorphism for any I. Injectivity follows by projection.
For surjectivity take one stage n representing a given class on
the right. Its coordinates give classes at the corresponding
stage for L. After passing to the m just obtained for this n
and L, the coordinate classes lie in a finite-dimensional
space. At stage m they are represented by the components of a
single module map C→⊕_I E for a fixed finite E, by the sum
property of the chosen resolutions. Finitely many tensor tests
of Section 2 separate the points of that finite-dimensional
space. They use only finitely many vectors of C. Thus all but
finitely many coordinate classes are zero.

Discard the finitely many nonzero coordinates. The map to
the remaining sum is zero modulo projectives or injectives.
Indeed the map to the product factors through a projective
or injective by taking products of the respective factorizations.
Products of projectives here are projective: embed each as a
summand of A⊗ₖ W, and take the product using finite dimension of
A. Products of injectives are injective. The inclusion of the
sum of copies of E into the product splits by tensoring E over
k with a vector-space retraction k^I→k^{(I)}. Thus the original
class comes from a finite sum. This proves the claim.

Consequently F_r on semisimple modules preserves sums and
directed colimits. Indeed there are only finitely many simple
types. On semisimple modules the natural map

    ⊕_L Hom_A(L,N) ⊗_{End_A L} F_r(L) → F_r(N)

over representatives L is invertible by the sum assertion.
This also gives the directed colimit assertion since L is
finitely presented.

## 4. Extending to all modules

If Z is small, F_r preserves directed colimits for every r.
Use the formulas of Section 2 with finite M. All the resolutions
chosen there commute with directed colimits. Maps from a finite
source commute with them, and so do the stable quotients by the
descriptions as cokernels in Section 2. Take the colimit over n.
In particular F_r preserves sums, by finite partial sums.

Conversely suppose F_r preserves sums on semisimple modules
for all r in an interval of integers. It then preserves directed
colimits there by the tensor formula in Section 3. On modules
of Loewy length ≤d it preserves directed colimits for r at least
d−1 steps inside both ends of that interval, with no restriction
at an infinite end. Use induction on d with the functorial
short exact sequence of the radical, module and top. Radicals
and tops commute with directed colimits, by taking images and
cokernels of multiplication by the radical of the algebra.
Compare the long exact sequences for F before and after taking
the exact colimit over the directed set. The four terms around
the module term have the comparison isomorphism by induction,
which proves the claim.

For the single-shift assertion observe that dim F_r(S)<κ
implies dim F_r(N)<κ for all finite N, by a composition series.
Hence the bound holds at S also for all lower r in Tᵇ, or all
higher r in Uᵇ, by replacing the target with successive syzygies
or cosyzygies. Thus under any of the proposed sufficient
conditions, F_s preserves directed colimits on arbitrary modules,
taking d=l. Since M is the directed union of its finite
submodules, the identity of Z comes from the image of one such
submodule with the same shift s. This exhibits Z as a retract
of a small object, hence small. For a cycle of an acyclic complex
one can choose s arbitrarily by using the other cycles. This
proves all the equivalences.

## Canonical implications

The small subcategory has a recognition test inside each big
quotient using only sizes of maps. It follows in particular that
a k-linear equivalence of the big categories on the same type
of quotient preserves the small ones if it carries the indicated
simple test object into a small object in both directions.
Indeed all maps between small objects are countable-dimensional.
For this consequence it suffices to preserve the small test in
one direction to deduce the reverse inclusion of small categories.
