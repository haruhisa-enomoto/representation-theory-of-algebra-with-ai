# Positive Tor is regular for the folded pushforward

Date: 2026-12-26T18:43:40+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use the [ramified folded construction](2026-12-26-172400-ramification-in-deformations-of-two-marks.md)
over an algebraically closed field. More generally the proof applies
with any finite list of disjoint pairs a_i,b_i as there and pushforward
along a map of degree d>1 fixing the marks. Use the same quotient B,
lifted functor Φ and crossed extension data. Write e for the entire
auxiliary idempotent, E=eAe, V=(1−e)Ae, W=eA(1−e), so V is right
E-projective, W left E-projective, and the kernel of the product
V⊗_E W→(1−e)A(1−e) is U. For any finite left A-module Y write

    C = B ⊗ᴸ_A Y,       Z_n = H^{−n} C,       M = Z₀,
    Q(Y) = [Ae ⊗_E eY → Y],          N = H^{−1} Q(Y),

placing Y in degree zero. In particular M is the cokernel of the
action in Q(Y). The old part of the first term is V⊗_E eY. The two
cohomology groups of Q(Y) are inflated from B.

**Proposition.** Fix one mark X_i. If Ext_A^n(Y,X_i)=0 in all
sufficiently high degrees, then

* every Z_n for n≥1 is regular on restriction to the Kronecker
  algebra H,
* Tor₁^B(U,M)=0 and the natural sequence

      Z₂ → U ⊗_B M → N → Z₁ → 0

  is exact with no preprojective summand in the image
  of its first map on restriction to H.

Here regular includes zero. No assertion of a uniform threshold
on the given Ext vanishing is needed.

## The comparison

For a projective A-module P, the kernel and cokernel in Q(P) are
naturally U⊗_B(B⊗_A P) and B⊗_A P. This follows from the defining
products on the old and auxiliary projective columns. The kernel
map acts by W on P and uses U inside V⊗_E W. Apply this calculation
to an A-projective resolution. Both rows defining Q are exact
functors by the right projectivity of Ae, and the B-tensor row
is a complex of projective B-modules. Thus column truncation gives
a triangle in the derived category of A

    Φ C[1] → Q(Y) → C → Φ C[2],                   Φ=U ⊗ᴸ_B −.    (1)

In particular Z_n identifies with H^{−n+2}(Φ C) for n≥3, and
the displayed four-term sequence follows. Its middle map is
given by the action just described on projectives, hence on all
modules by naturality and right exactness of U⊗_B M(−).

We may restrict (1) to H using any lift of the two arrows with
the old vertex idempotents, and then take the old component.
More precisely the functor is Y↦(1−e)Y with these two arrows.
The restriction of Φ C is F applied to the restriction of C,
where F denotes derived pushforward on the Kronecker category.
This uses U=P_f⊗_H B as H–B bimodule and P_f⊗ᴸ_H B concentrated
in degree zero. Every power F^j has amplitude [−1,0] on modules,
since it is pushforward along the iterate and its kernel is again
an ordinary bimodule with H hereditary. Hence F^j applied to the
cone of the last map in (1), namely Q(Y)[1], has cohomology only
from −3 through −1. Iterating on this restriction gives, for l≥2,

    Z_{l+2j} |_H ≅ H^{−l}(F^j(C|_H)).                             (2)

This iteration uses no B-linear lift of the connecting morphism.

## The growing multiplicities

For an H-module L let p(L),m(L) count its indecomposable
preprojective and preinjective summands with multiplicities.
In the projective-line realization these are respectively O(a)
with a≥−1 and O(a)[1] with a≤−2. The other summands are torsion
sheaves. Thus p(L)−m(L)=dim L₁−dim L₀. Put P=O(−1), the
one-dimensional projective at vertex 1.

By the heredity of H, the cohomology in (2) can be computed from
just Z_l and Z_{l−1}, split as a complex. To justify this also for
the unbounded input, truncate to those two cohomology degrees using
the stated amplitude. On an unshifted line bundle O(a) with a≥−1
the rank of its j-fold pushforward is d^j. All degrees in its
splitting are ≥−1 by vanishing of first cohomology, and the total
number of global sections stays a+1. Thus it consists of d^j+O(1)
copies of P and a bounded remainder. For O(a)[1] with a≤−2 the
degrees of the pushed bundle are ≤−1 by vanishing of global sections,
and the dimension of first cohomology stays fixed. Here the copies
of P occur in cohomology degree −1, with bounded remainder in degree
zero. Torsion sheaves stay bounded. For fixed l≥2 the result is
therefore a sum of

    d^j (p(Z_l)+m(Z_{l−1})) + O(1)                               (3)

copies of P and an H-module of bounded dimension, uniformly in j.

The same conclusion holds over B, inflating P. Indeed the crossing
ideal T in B=H⋉T is a sum of finitely many regular simples on the
left. Its action has zero projection to all the copies of P because
there are no maps from regulars to preprojectives. It thus has image
of bounded dimension. On the indicated direct sum of copies of P,
the common kernel of a basis of T has bounded codimension. Choose a
complement inside that sum. The kernel splits off over B since the
other summand, that complement together with the bounded H-remainder,
is stable under the crossing action.

## Vanishing in high degrees

There is a first-quadrant hyper-Ext spectral sequence

    E₂^{u,n}=Ext_B^u(Z_n,X_i)  ⇒  Ext_A^{u+n}(Y,X_i).

The abutment follows by derived adjunction. Only columns 0 through 3
occur. Indeed the [four-term resolution](2026-12-26-172400-a-periodic-resolution-of-the-two-marks.md)
also applies after dualizing the mark and reversing the two vertices
and the two lists of slopes. This is the opposite presentation with
the same crossing relations. Applying Hom to the dual of P gives
one-dimensional groups in degrees 0 and 2 only. Equivalently

    dim Ext_B^u(P,X_i) = 1 for u=0,2, and 0 otherwise.

Write a_n for the number of split copies in (3) at n=l+2j.
We can use just l=2,3 to fix this notation for n≥2, with bounds
uniform in n. The columns 0 and 2 in row n both have dimension
a_n+O(1), while 1 and 3 are bounded. The differential from (0,n)
to (2,n−1) must have bounded kernel and cokernel for all large n.
Indeed the only further possible loss in its source is to column
3, and none is possible in its target. The limiting terms vanish
by assumption. Hence a_n−a_{n−1}=O(1), so a_n grows at most
linearly. Formula (3), equally valid with any fixed l≥2 since it
determines the total dimension up to a bounded error, forces

    p(Z_l)=m(Z_{l−1})=0          (l≥2).

In particular every Z_l with l≥2 is regular. By (1) and the
amplitude of Φ there is a short exact sequence

    0 → Tor₁^B(U,M) → Z₃ → U⊗_B Z₁ → 0.

The last term has no preprojective summands since Z₃ is regular.
Preprojective summands of Z₁ would give nonzero preprojective
summands there by pushforward. This proves regularity of Z₁.
The last term is now regular too. The kernel is a sum of copies of
P on restriction by the line bundle calculation. It has rank zero
by additivity, so vanishes. The last assertion about the image of Z₂ follows because
no quotient of a regular module has a preprojective summand.
