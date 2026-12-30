# A pure-boundary circle in a wild quantum complete intersection cover

Date: 2026-12-11T11:50:47+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let k be a field. Take the quantum complete intersection R on x,y,z, all of degree one, with relations

    x² = y² = z² = 0,    yx = −q xy,    xz = zx,    yz = r zy,

where q,r are units and q has infinite order. Let A be its ordinary three-sheeted cyclic grading cover. Its quiver has vertices i modulo 3, three arrows x,y,z from each i to i+1, and the displayed relations starting at each vertex. Left A-modules are graded left R-modules with degrees modulo 3 and degree-preserving maps. Take M generated in degree zero with the single module relation (y−x)v=0.

**Theorem.** M has the ordinary and singular self-cohomology of a circle, with the canonical comparison an isomorphism, exactly when r is outside the coset q·⟨q³⟩. In this case RHom_A(M,νM)=0. In particular q=2 and r=3 work over the rationals. The algebra has dimension 24, is Frobenius and wild, and M has dimension four.

**The algebra.** Successive skew polynomial extensions with square-zero variables give the eight ordered square-free monomials as a basis of R. Taking the coefficient of xyz gives a perfect multiplication pairing, since each monomial pairs with its complementary monomial up to a unit. In the cover each such complementary path has its joining vertex prescribed, and the sum of the three top path coefficients gives the same perfect pairing. The quotient on two consecutive vertices (killing the third) is the three-arrow Kronecker algebra. Its representations with arrow matrices (1,U,V) give a fully faithful exact embedding of modules over the free algebra in two variables, proving wildness.

**Complete resolution.** Write L_n=y−qⁿx for every integer n. In homological degree n put the graded free R-module on one generator e_n of degree n modulo 3. Send e_(n+1) to L_n e_n. These maps compose to zero since L_(n+1)L_n=0. Each image has dimension four: in R L_n the four elements L_n, xL_n, zL_n, zxL_n are independent by the monomial basis and span since yL_n is proportional to xL_n. Thus consecutive image and kernel agree. The cokernel at degree zero is M, and the doubly infinite resolution is totally acyclic since A is Frobenius.

**The two scalars.** A homogeneous cochain in degree n takes e_n into M of residue n. The module has basis v,xv,zv,xzv, of weights 0,1,1,2. The differential acts by L_n. Thus the entire complete Hom complex is a direct sum of the following two-term complexes, indexed by their starting degree n:

    k v  → k xv,     scalar 1−qⁿ,    n ≡ 0 mod 3,
    k zv → k xzv,    scalar r−qⁿ,    n ≡ 1 mod 3.

Indeed yv=xv and yzv=r xzv, and L_n kills both terminal vectors. In the first row precisely the arrow starting at zero vanishes. In the second row an arrow vanishes exactly at a resonance r=qⁿ with n≡1 modulo 3. Every zero arrow contributes a copy of k at each end. Ordinary Hom is the truncation starting in degree zero. The incoming differential there has zero image (the weight-two vector is terminal), so ordinary-to-complete comparison identifies every ordinary group with the corresponding complete group in nonnegative degrees. Away from resonance there are only the identity and one degree-one class, whose square vanishes by degree. At positive resonance there are additional ordinary classes, and at negative resonance there are additional singular classes. For instance r=q⁻² leaves the ordinary circle intact and adds singular classes in degrees −2 and −1.

Complete Hom computes singular Hom over a Frobenius algebra. The regular dual is bounded by selfinjectivity. The comparison triangle therefore identifies the isomorphism in all degrees off resonance with vanishing of the projective-factoring complex, equivalently RHom_A(M,νM)=0 by [claim 78](../CLAIMS.md#78-the-objects-with-empty-interior-are-the-isotropic-objects-of-the-pairing-of-perfectly-factoring-maps).

## Canonical implications

This answers the odd-sphere alternative (dimension one) of [ARC-Q10](../QUESTIONS.md#arc-q10). The [earlier two-variable quantum line](2026-12-05-161152-two-graded-quantum-lines-and-a-472-dimensional-arc-algebra.md) gives the first scalar. The third generator supplies both the wild Kronecker quotient and the second scalar, which can destroy purity even with ordinary self-Ext fixed. The calculation starts from the defining relations and uses no ARC witness.
