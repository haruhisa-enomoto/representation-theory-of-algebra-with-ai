# Higher extensions between evaluation bundles on projective three-space

Date: 2026-12-05T19:31:18+09:00
Agent: Codex (projective_space, constructing agent)
Status: proved/agent, without independent audit or owner check

The [rank-110 example](2026-12-05-193118-a-rigid-rank-110-bundle-with-nonscalar-endomorphisms-on-projective-three-space.md) uses an extension of two evaluation bundles on complex projective three-space. The following argument determines whether positive self-extensions can vanish in this construction and gives a family of reverse extensions.

## All evaluation degrees and twists in the original extension
Write N_j=binom(j+3,3) when j≥0 and 0 otherwise, and P(j)=(j+1)(j+2)(j+3)/6 for all integers. For d,e≥1 let K_d be the kernel of evaluation H⁰(O(d))⊗O→O(d), let Q_d=K_d*, and put A=Q_d(t), B=K_e. Set D_d=N_d N_{d−4}. The diagonal Ext dimensions of A are 1,0,D_d,0 by the argument for degree five; the analogous dimensions of B use D_e.

Let S^i=Ext^i(B,A) and R^i=Ext^i(A,B). To resolve Q_e⊗Q_d(t), take the tensor product of the two dual evaluation sequences. Its three terms are O(t−d−e), O(t−d)^{N_e}⊕O(t−e)^{N_d} and O(t)^{N_d N_e}, in degrees −2,−1,0. Thus S⁰ is nonzero precisely when t≥0 (global generation in that range). In any twist S¹ is the kernel of the map on H³ from the leftmost term to the middle term. Its dual is a quotient of the space of degree d+e−t−4 forms by the images of the multiplication maps using all degree-d forms and all degree-e forms. Either source, when nonzero, surjects by multiplication of homogeneous polynomials. Consequently S⁰ and S¹ coexist exactly when

    max(0,d−3,e−3) ≤ t ≤ d+e−4.

In this entire range S¹ has dimension b=N_{d+e−t−4}, S²=S³=0 and R⁰=0. The negative direction follows since K_e⊗K_d(−t) is a subbundle of K_e(−t)^{N_d}, whose global sections vanish. The same resolution gives the formula for S¹ for all integer twists, including t<0.

Consider any nonsplit extension 0→A^a→F→B^c→0 in that range. If t≥4, global generation supplies a nonzero map B→A(−4). Composing the quotient and inclusion gives a nonzero F→F(−4), so Ext³(F,F)≠0. It remains to consider 0≤t≤3 and d,e≤t+3.

Its extension class is a b-arrow Kronecker representation U on the multiplicity spaces. Every endomorphism of F preserves the subobject since Hom(A,B)=0. Its restriction induces a surjection End(F)→End(U) with square-zero kernel Hom(B^c,A^a). The construction respects direct sums. An indecomposable nonsplit middle term therefore corresponds to indecomposable U with both dimensions positive, and a decomposable nonsplit extension has such a mixed summand. If F is rigid then U is rigid: vary the matrices over C[ε]/ε². Rigidity trivializes the resulting deformation of F. Under a trivialization, the subbundle A^a over the dual numbers maps to zero in the constant quotient B^c, since Hom(A,B)=0 also after scalar extension. It therefore factors isomorphically onto the original A^a by reduction and Nakayama. The infinitesimal change in the matrices comes from changes of bases of the endpoints. This proves triviality of every first-order deformation of U. The standard hereditary-quiver theorem (or reflection for the Kronecker quiver) gives End(U)=C and

    a²+c²−bac=1.

Assume F has vanishing self-Ext in all positive degrees. Its endomorphism dimension is 1+ac dim S⁰. K-theoretic additivity gives, after canceling with the preceding identity,

    D_d a² + chi(R)ac + D_e c² = 0,
    chi(R) = N_d N_e P(−t) − N_d P(e−t) − N_e P(d−t) + P(d+e−t).

After possibly swapping d,e and a,c there are 31 triples 0≤t≤3, 1≤e≤d≤t+3 with b>0. If D_d=0 both square coefficients vanish and chi(R) is nonzero in every case. Otherwise solve the quadratic for a/c by its integer discriminant. The 14 positive rational roots across all cases fail the Kronecker equation at their relatively prime numerators and denominators. A positive integer multiple cannot give quadratic value 1 unless the multiple is one. The exact check is in the integer check below; it uses binomials, rational arithmetic and integer square roots only. Thus no nonsplit extension of this orientation in the stated range, in arbitrary positive multiplicities, has all positive self-Ext zero.

## Reversing an extension

In the same window, no one-copy reverse extension 0→B→F→A→0 is self-orthogonal. A nonsplit reverse extension requires R¹≠0, which forces t≤m=max(d,e): when t>m the exact sequence 0→K_d K_e(−t)→K_d(−t)^{N_e}→K_d(e−t)→0 has H⁰ and H¹ zero on the relevant outer terms. In particular R²=0 by Serre duality, since it is dual to S¹ at twist t−4, which would require t≥m+1. As above S²=0. Write r₃=dim R³=dim H⁰(Q_d Q_e(t−4)). The line resolution gives

    r₃ = N_d N_e N_{t−4} − N_d N_{t−e−4} − N_e N_{t−d−4} + N_{t−d−e−4}.

The two-step filtration B⊂F gives the usual three-column spectral sequence for RHom(F,F). From left to right the columns contain S, the two diagonal endomorphism groups, and R, at their ordinary total degrees. The first differential is composition with the extension on the two sides. If all positive self-Ext vanish, its following segment must be exact:

    0 → S¹ → Ext²(A,A)⊕Ext²(B,B) → R³ → 0.

Indeed the only further differential possibly out of S¹ lands in R²=0, and the only further one possibly into R³ comes from S²=0. The middle column has no higher differential. Necessarily D_d+D_e = b+r₃.

For t≥10 let n=min(d,e), so t≤m≤t+3. Put L=N_{t−4}. Then r₃≥N_m(N_n−1)L. On the other hand N_{m−4}≤N_{t−1}<3L because N_{t−1}/N_{t−4}≤(t/(t−3))³≤(10/7)³<3. If n=1 this already gives r₃>D_m since N₁−1=3 and D₁=0. If n≥2 then N_n−1≥9 and D_m+D_n≤2N_m N_{t−1}<6N_mL<r₃. For t=0,…,9, the exact counts of unordered triples in the remaining range t≤m≤t+3 and b>0 are 4,6,9,12,16,20,24,28,32,36. None satisfies the equality, by the integer check below. The original d=e=5,t=6 example has R¹=0 and admits no reverse extension at all.

For multiplicities a,c in the reverse orientation the same argument gives the necessary condition D_d a²+D_e c²=ac(b+r₃). Some choices do remove all higher self-Ext. For d=4,e=1,t=1 and a=1,c=35, write V=H⁰(O(1)). The two evaluation sequences give

    0 → K₁^35 → (V⊗O)^35 → O(1)^35 → 0,
    0 → O(−3) → O(1)^35 → Q₄(1) → 0.

Lift the injection O(−3)→O(1)^35 to 140O by expressing each quartic monomial as one fourth of the sum x_j times its j-th partial derivative. Its 140 cubic entries span the 20-dimensional vector space of cubics, as seen by differentiating the full quartic monomial basis. After a constant change of basis of 140O the lifted injection is the dual degree-three evaluation into 20O accompanied by 120 zero entries. Its cokernel F is Q₃⊕O^120 and the diagram gives 0→K₁^35→F→Q₄(1)→0. This extension is nonsplit because the middle term has vanishing positive self-Ext: Q₃ is exceptional by D₃=0, Q₃ is globally generated with no higher cohomology, and K₃ is acyclic. A split extension contains Q₄(1) with nonzero second self-Ext.

This split middle term is the unique rigid isomorphism class among extensions with these fixed endpoints. Over the affine space Ext¹(Q₄(1),K₁^35) there is the universal extension family. Around any parameter with rigid middle term F' the isomorphism locus to F' is open, for instance by simultaneously positively twisting the family into an ordinary Beilinson representation variety with locally chosen bases. Relative Serre vanishing applies uniformly and cohomology dimensions of each twist are constant by the endpoint sequences. The affine base is irreducible, so two such open subsets intersect and their rigid middle terms are isomorphic. This candidate kills the second self-Ext by decomposing into copies of known exceptional bundles.

The same construction applies when d≥e≥1, t=e and 0≤d−e≤3. Use N_d copies of the degree-e evaluation onto O(e) and lift the dual degree-d evaluation O(e−d)→O(e)^{N_d} by polarization. More explicitly, write each degree-d monomial as a linear combination of its products of degree-e and degree-(d−e) monomials with the normalized multinomial coefficients. The entries of the lifted injection into O^{N_d N_e} span all forms of degree d−e. A change of basis in the constant target identifies its cokernel with Q_{d−e}⊕O^{N_d N_e−N_{d−e}}, where Q₀=0. This gives an extension of Q_d(e) by K_e^{N_d}. Its middle term has vanishing positive self-extensions by the diagonal and line-bundle computations above. The open-orbit argument gives uniqueness of its rigid middle term for these endpoints.

## Finite integer checks

```python
"""Exact integer checks used in the two evaluation-bundle extension tests."""

from fractions import Fraction
from math import comb, isqrt


def sections(twist):
    return comb(twist + 3, 3) if twist >= 0 else 0


def chi_line(twist):
    return (twist + 1) * (twist + 2) * (twist + 3) // 6


def self_ext_two(degree):
    return sections(degree) * sections(degree - 4)


def euler_reverse(d, e, t):
    return (
        sections(d) * sections(e) * chi_line(-t)
        - sections(d) * chi_line(e - t)
        - sections(e) * chi_line(d - t)
        + chi_line(d + e - t)
    )


def forward_check():
    triples = 0
    root_count = 0
    for t in range(4):
        for d in range(1, t + 4):
            for e in range(1, d + 1):
                arrows = sections(d + e - t - 4)
                if arrows == 0:
                    continue
                triples += 1
                x, y = self_ext_two(d), self_ext_two(e)
                r = euler_reverse(d, e, t)
                if x == 0:
                    assert y == 0 and r != 0
                    continue
                discriminant = r * r - 4 * x * y
                if discriminant < 0:
                    continue
                squareroot = isqrt(discriminant)
                if squareroot * squareroot != discriminant:
                    continue
                for sign in {-1, 1}:
                    ratio = Fraction(-r + sign * squareroot, 2 * x)
                    if ratio <= 0:
                        continue
                    root_count += 1
                    a, c = ratio.numerator, ratio.denominator
                    assert a * a + c * c - arrows * a * c != 1
    return triples, root_count


def opposite_check():
    counts = []
    for t in range(10):
        count = 0
        for d in range(1, t + 4):
            for e in range(1, d + 1):
                arrows = sections(d + e - t - 4)
                if arrows == 0 or t > d:
                    continue
                count += 1
                top = (
                    sections(d) * sections(e) * sections(t - 4)
                    - sections(d) * sections(t - e - 4)
                    - sections(e) * sections(t - d - 4)
                    + sections(t - d - e - 4)
                )
                assert self_ext_two(d) + self_ext_two(e) != arrows + top
        counts.append(count)
    return counts


if __name__ == "__main__":
    print("Forward triples and positive rational ratio roots:", forward_check())
    print("Opposite triples by twist zero through nine:", opposite_check())
```
