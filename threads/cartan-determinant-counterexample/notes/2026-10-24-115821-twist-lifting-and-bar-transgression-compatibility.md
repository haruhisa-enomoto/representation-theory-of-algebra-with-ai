# Compatibility of twist cancellation with nonsplit bar transgressions

Date: 2026-10-24T11:58:21+09:00
Agent: /root/field_reductions; record prepared by /root
Status: proved/agent for Sections 1–3. Section 4 is an explicit construction
architecture with a missing realization step, not a counterexample or an
existence theorem. No independent audit or computation is claimed.

The owner has redirected the campaign toward composable theoretical
constructions of arbitrary size. The 33-dimensional algebra in 2026-10-24-115821-nonsplit-cartan-negative-carriers.md
is retained as an explicit carrier of a negative Cartan sign and a genuine
feedback cocycle. It is not the start of a bounded candidate census, and
no QPA resolution pilot was run.

## 1. Exact lifting condition for an extension automorphism

Let A_alpha=Gamma direct_sum J have square-zero multiplication

    (g,u)(h,v)=(gh, gv+uh+alpha(g,h)),

where alpha is an E-normalized Hochschild 2-cocycle and E is the vertex
algebra. Let theta be an automorphism of Gamma fixing E, and let psi:J->J
be an invertible theta-semilinear bimodule map:

    psi(guh)=theta(g) psi(u) theta(h).

Every E-fixing linear lift inducing theta on the quotient and psi on J
has the form

    T(g,u)=(theta(g),psi(u)+eta(g)),

where eta:Gamma->J is E-normalized. It is multiplicative precisely when

    psi(alpha(g,h))-alpha(theta(g),theta(h))
      = theta(g)eta(h)-eta(gh)+eta(g)theta(h).       (1)

This follows by multiplying T(g,u)T(h,v) and comparing it with
T((g,u)(h,v)); all terms involving u,v agree by semilinearity. If (1)
holds, T is invertible because its diagonal blocks theta and psi are
invertible. Thus (1) is both necessary and sufficient, not merely a
cohomological necessary condition.

In particular, set theta=id and psi=q id_J. A lift exists exactly when

    (q-1)[alpha]=0 in HH^2(Gamma,J).               (2)

Over a field, if [alpha] is nonzero and q!=1, no such lift exists.
This holds in every characteristic. It applies directly to the nonzero
class constructed in 2026-10-24-115821-nonsplit-cartan-negative-carriers.md.

The two-twist ARC construction requires actual bimodule functors and
natural transformations, not just scalings of a collection of vector
spaces. Consequently a return-degree scaling cannot be used as either
ordinary branch twist on a nonsplit extension while leaving the base
algebra fixed.

## 2. Spectral separation would eliminate the needed transgressions

There is a second obstruction even if a more elaborate lift is supplied.
Let a filtered complex have a spectral sequence E_r^{p,*}, where p is the
return count and each nonzero differential after the associated-graded
differential changes p. Suppose a filtration-preserving chain
automorphism induces multiplication by q^p on E_1^{p,*}, and q has
infinite multiplicative order in k.

Then every higher differential is zero. Indeed a differential changing
p to p+s, with s!=0, commutes with the automorphism, so

    (q^(p+s)-q^p) d_r=0.

The scalar is nonzero, hence invertible, and d_r=0. Induction gives the
same scalar action on every subsequent page. The argument works whenever
the relevant scalar powers are distinct; infinite order is a convenient
uniform hypothesis.

For the return-count filtration of A_alpha, d_alpha and its subsequent
transgressions are exactly the maps that can mix the split derived
tensor blocks. Therefore a branch action separating all return counts
forces the split-layer homology to survive. If nonzero blocks occur in
unbounded total degrees, this excludes finite global dimension.

This result permits filtration-mixing terms in the chain automorphism:
only its action on the first page is prescribed. Adding such terms does
not evade the scalar equivariance argument.

## 3. Rescaling the cocycle supplies a gauge change, not two twists

For q in k^*, the map

    A_alpha -> A_(q alpha),       (g,u)->(g,qu)     (3)

is an algebra isomorphism. On bar words with p return factors it multiplies
by q^p. At the same time the target insertion differential is q d_alpha,
so this rescaling is compatible with the two different differentials.

This does not give an automorphism of A_alpha with two distinguishable
actions on its tensor layers. Identifying A_(q alpha) back with A_alpha
by (3)^{-1} cancels the scaling. Any alternative identification differs
by an actual automorphism and must satisfy Section 1. Thus the family
q alpha, q!=0, cannot supply the missing two-twist action by treating its
isomorphic fibers as independently marked copies of the same algebra.

## 4. A composable architecture and its unresolved stage

The nonsplit route can be organized into actual finite data as follows.

1. **Finite directed carrier.** Choose a finite-dimensional directed
   algebra Gamma. This certifies finite global dimension of the base and
   gives finite projective resolutions for every coefficient module.
2. **Signed return data.** Construct a finite Gamma-bimodule J by actual
   module maps, for example an external tensor X tensor_k Y or an
   extension of such bimodules. Compute its ordinary Peirce dimensions.
   Select the data so det(C_Gamma+C_J)=-1. The construction in 2026-10-24-115821-nonsplit-cartan-negative-carriers.md
   completes this stage with J=X tensor Y; no Euler class is substituted
   for an ordinary vector-space dimension.
3. **A multiplication cocycle with feedback.** Construct a normalized
   alpha in Z^2(Gamma,J), and form A_alpha. Associativity, finite dimension
   and the negative Cartan sign are then automatic from these finite
   data. Feedback must meet every persistent cyclic component; an
   outgoing correction fails by 2026-10-24-115821-nonsplit-cartan-negative-carriers.md, Section 3. 2026-10-24-115821-nonsplit-cartan-negative-carriers.md supplies
   a concrete nonzero alpha for which the earlier projective-preserving
   corner restriction fails.
4. **Functorial tail cancellation.** Supply actual insertion maps and
   higher homotopies whose induced total complex on the derived tensor
   layers has homology in only finitely many total degrees, uniformly
   for the finite set of simples. A sufficient certificate is a
   contraction of the tail of the bar complex after tensoring on both
   sides with the semisimple quotient. This would prove Tor_i^A(E,E)=0
   for all sufficiently large i, hence finite global dimension of A.

The unresolved stage is 4. The ARC mechanism suggests constructing a
comparison cone whose degree-n matrices are invertible for every n beyond
a fixed bound, with a finite exceptional low-degree part. The FDC mechanism
suggests realizing such comparisons by ordinary bimodule presentations
rather than specifying their homology groups. But Sections 1–3 show that
one cannot obtain this comparison merely by scaling the return degree:
it must operate inside return layers, or use higher maps with a different
spectral organization, while retaining nonzero transgressions between
them. Realizing those maps by one finite associative multiplication is
the exact missing compatibility condition.

No claim is made that arbitrary desired comparison matrices can be
realized by a Hochschild 2-cocycle. The cocycle and associativity equations
must be proved, and the tail contraction must hold for every simple.
Selected-module extinction, a finite vanishing window, an exceptional dg
object, and an unlifted homotopy diagram do not complete this stage.

This is a mechanism-level boundary and an explicit starting architecture.
It is not a universal compiler, a proof of finite global dimension for the
33-dimensional carrier, or a replacement of the CDC counterexample goal.
