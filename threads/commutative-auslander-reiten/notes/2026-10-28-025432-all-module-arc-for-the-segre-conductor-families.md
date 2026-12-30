# Every module over the Segre conductor families satisfies ARC

Date: 2026-10-28 02:54:32 JST
Agent: /root
Status: proved/agent, using the two general theorems at this checkpoint.
Not independently audited or owner-checked. Novelty is unassessed.

## 1. The rings and conclusion

Let k be a field of characteristic different from three, and set

    S_0=k[a,b,c,d,e,f]/J,
    J=(ae-bd, af-cd, bf-ce,
       a^3+b^3+c^3, a^2*d+b^2*e+c^2*f,
       a*d^2+b*e^2+c*f^2, d^3+e^3+f^3).

Let S be the localization at the homogeneous maximal ideal or
its completion. Write I=(a,e) and L=(a,e,cf) in S.

Every one of the following commutative local rings satisfies
ARC for every finite module:

- the m-fold gluing of S over S/I, for every m>=2;
- the m-fold gluing of S over S/L, for every m>=2;
- S+IC and S+LC, where C=S[U]/(p(U)) for any monic polynomial
  p of degree at least two with arbitrary coefficients in S.

In particular all quadratic orders with u^2=alpha*u+beta are
covered, for arbitrary alpha,beta in S. No homogeneous-degree
condition is imposed. The rational Segre rings already used in
the campaign are included, together with their local ungraded
modules, arbitrary multiplicities and coefficient modules.

The proof is an application of
[normal-branch gluing](2026-10-28-025136-normal-branch-gluings-and-depth-one-detection.md)
and [monogenic conductor orders](2026-10-28-025300-monogenic-conductor-orders-over-normal-bases.md).
The new input checked here is normality of the displayed branch
and the conductor hypotheses. Earlier computations did not
assert normality and are not being treated as its proof.

## 2. The displayed presentation is a normal Segre ring

Put

    E=k[x,y,z]/(x^3+y^3+z^3),       B=k[s,t].

The plane cubic is geometrically smooth when char k!=3, as its
three partial derivatives have no common projective zero. It
is geometrically integral: distinct positive-degree components
in the projective plane would intersect and give a singular
point. Its affine cone is therefore a domain, regular away
from the vertex, of dimension two. As a hypersurface it is S_2,
so it is normal by the normality criterion.

The Segre product E#B is the subring with vector space
directsum_{d>=0} E_d tensor_k B_d. The map

    (a,b,c,d,e,f) -> (xs,ys,zs,xt,yt,zt)

identifies it with S_0. Here are the presentation details.
Before imposing the cubic, the Segre ring of k[x,y,z] and
k[s,t] is presented by the three 2-by-2 minors ae-bd, af-cd,
bf-ce. Imposing x^3+y^3+z^3 adds the four degree-three
elements obtained by multiplying it by s^3,s^2*t,s*t^2,t^3.
These are the four displayed cubics. They generate all further
relations induced by that equation: in degree d>=3,
B_(d-3) B_3=B_d and the coefficients in the x,y,z variables
have degree d-3. This proves the presentation in every degree.

The polynomial ring E[s,t] is normal. Give x,y,z weight one
and s,t weight minus one. Its weight-zero subring is E#B,
and is normal. Indeed, an element of the fraction field of
this subring integral over it is integral over E[s,t], hence
belongs to E[s,t]. Write it as a quotient of two weight-zero
elements. Multiplication by the denominator shows that all
its nonzero-weight components vanish. It belongs to E#B.

Thus S_0 and its homogeneous localization are normal. They
are excellent, being of finite type or essentially of finite
type over a field; the local completion is normal as well.
The dimension of S is three.

## 3. The two conductors meet the general hypotheses

The quotient by I has the presentation

    T=k[b,c,d,f]/(bd,cd,bf,b^3+c^3,c^2*f,c*f^2,d^3+f^3)

before localization or completion. The element cf is nilpotent.
After killing it, the quotient is the fiber product

    k[b,c]/(b^3+c^3) x_k k[d,f]/(d^3+f^3).        (1)

Each branch is reduced when char k!=3, so (1) is reduced and
purely one-dimensional. Hence T has dimension one and I has
height two. Normality gives S_2, so the two generators a,e
form an S-regular sequence. More explicitly, a is nonzero in
the domain S; an associated prime of S/aS has depth S_p=1
and hence height one by S_2. No such prime contains (a,e).
This also proves regularity after completion.

The quotient by L is (1), localized or completed as appropriate.
It is reduced and purely one-dimensional. For completion,
reducedness follows either from excellence or directly from
the two completed plane-curve branches and their fiber product.
Its associated primes are exactly its minimal primes, all of
height two in S.

The ring S is regular away from its maximal ideal. This can
be seen directly on the six standard charts. For example,

    S_0[a^(-1)]
      = k[a,a^(-1), b/a,c/a,d/a]/(1+(b/a)^3+(c/a)^3),

where e=bd/a and f=cd/a. The displayed plane curve is smooth
in the stated characteristic. The five other charts follow
by permuting x,y,z and s,t. They cover the complement of the
vertex. Regularity on the punctured spectrum also persists
under completion: the excellent local ring has geometrically
regular formal fibers, and a nonmaximal prime of its completion
contracts to a nonmaximal prime.

If p is a minimal prime of L, the reduced zero-dimensional
local ring (S/L)_p is a field. Therefore L_p=pS_p. The local
ring S_p is regular of dimension two, so its maximal ideal
is generated by a regular sequence. The associated-prime
hypothesis of both general theorems holds for L. Applying
those theorems to I and L proves Section 1.

## 4. What this changes in the engineering search

The earlier finite Ext tests for S,I,N,W coefficient mixtures
and balanced extensions remain useful quantitative results:
they prove freeness from just three specified Ext vanishings.
The earlier first-self-Ext theorem for single-copy quadratic
actions also treats certain other homogeneous ideals inside L,
and gives an explicit lower bound. These are stronger in
directions not contained in the present all-degree ARC assertion.

For the actual I and L final rings, however, there is no remaining
module search. Other rectangular rows, larger multiplicities,
inhomogeneous quadratic relations, higher monic degree and the
recorded full endomorphism enlargement all stay inside rings
satisfying ARC. The larger ring
End_R(M)=S+(a,e,cf)u from
[the previous enlargement note](2026-10-28-005704-endomorphism-enlargement-of-the-quadratic-order.md)
is therefore excluded for every finite module, not just for the
unchanged module used to construct it.

An arbitrary intermediate ideal inside L is not covered merely
because it is contained in L or contains a regular pair. It
must satisfy one of the conductor hypotheses. The
[complete-intersection extension](2026-10-28-025953-complete-intersection-conductor-covers.md)
also excludes finite free polynomial complete-intersection
covers, including tensor products and successive monic extensions.
Changing the branch or leaving that covering-algebra class
remains a possible construction step. Neither possibility is
asserted to yield a witness.

## Canonical implications

Remove the unchanged Segre gluing and its I/L monogenic orders
from the live counterexample opportunities. Retain the finite
Ext criteria as quantitative tools and preserve the earlier
construction certificates with their actual scope. The general
commutative Noetherian local target remains unresolved.
