# The two-simple generator is not self-opposite when q differs from one

> Status update (2026-09-09): the [relative Ext proof](2026-09-09-022227-mixed-markov-generators-have-infinite-self-injective-dimensions.md)
> now proves both self-injective dimensions infinite and both little
> finitistic dimensions three for this entire family. The self-oppositeness
> argument below remains valid; its previously unresolved GSC status is closed.

Date: 2026-09-09T00:24:38+09:00
Agent: /root/gsc_n2; anti-map and Nakayama obstruction independently checked
by /root/gsc_n2/tau_orbit_transport_audit and /root
Status: proved/agent; final dimension bound proved/literature; independently audited by /root.

Work over any field k, with q,λ∈k×, and use finite right modules and
traversal-order paths. Let Λ=Λ(q) be the established 36-dimensional skew
Markov algebra, let U_λ have a=λ,A=1 and dimension vector (1,1,0), and put

```text
M=Λ⊕U_λ⊕S₁⊕S₂,       Γ=End_Λ(M).
```

For q≠1, Γ is not isomorphic to Γ^op as a k-algebra. For q=1, it is.
This settles the proposed self-opposite explanation; it does not decide
Gorenstein symmetry for Γ when q≠1. The existing one-complement theorem
does not cover M. If Γ were to violate Gorenstein symmetry, its finite
self-injective dimension would have to be at least four.

## 1. An actual anti-involution of Λ(q)

The quiver has a,A:1→2, b,B:2→3, c,C:3→1, with relations

```text
ab=q⁻¹AbCaB,       AB=q aBcAb,
bc=BcAbC,         BC=bCaBc,
ca=CaBcA,         CA=cAbCa,
abC=bcA=caB=ABc=BCa=CAb=0.
```

Define σ on vertices by (1 3), and on arrows by

```text
σ(a)=b, σ(b)=a, σ(c)=c,
σ(A)=B, σ(B)=A, σ(C)=C,
σ(xy)=σ(y)σ(x).
```

This fixes the first two binomial relations and interchanges the third
with the fifth and the fourth with the sixth. The six cubic zeros map,
in the displayed order, to

```text
Cab, Bca, Abc, cAB, bCA, aBC.
```

These are the mixed gf cubics already proved zero in the canonical path
basis argument. Thus σ descends to Λ, and σ²=1 proves that it is an
anti-involution for every q≠0. No q↦q⁻¹ change is needed.

For a right module X, define F(X)=D_σX by

```text
(φ·r)(x)=φ(x σ(r)).
```

This is an exact contravariant equivalence of right Λ-modules. It sends
S₁ to S₃, fixes S₂, and sends U_λ to the module W_λ of dimension vector
(0,1,1), with b=λ,B=1. Since Λ is self-injective, F(Λ)≅Λ. Therefore

```text
Γ^op ≅ End_Λ(Λ⊕W_λ⊕S₂⊕S₃).
```

This is transport to a different generator, not a self-duality of M.

## 2. The vertex permutation is forced when q≠1

The audited Frobenius form gives the following Nakayama automorphism,
with the convention ℓ(xy)=ℓ(yν(x)):

```text
ν(a)=a, ν(A)=qA,
ν(b)=b, ν(B)=q⁻¹B,
ν(c)=c, ν(C)=C.
```

The outer class of ν is intrinsic. In particular, for an anti-automorphism
θ the Frobenius form ℓ∘θ has Nakayama automorphism
θ⁻¹ν⁻¹θ. Nakayama automorphisms of two Frobenius forms differ by an inner
automorphism, so θ conjugates the outer class of ν to its inverse.

On each arrow space e_i(J/J²)e_j, an inner automorphism acts by a common
nonzero scalar: modulo J its defining unit is diagonal in the split
semisimple algebra k³. Thus being scalar on a whole arrow space is a
property of the outer Nakayama class, unaffected by inverting that class.

When q≠1, ν is non-scalar on the a/A and b/B arrow spaces, and scalar on
the c/C arrow space. The latter is the unique scalar arrow space. An
anti-automorphism with vertex permutation π must therefore take its edge
3→1 to itself with reversed order:

```text
π(1)=3,       π(3)=1,       π(2)=2.
```

Hence every anti-automorphism of Λ(q) induces (1 3). This argument permits
arbitrary invertible mixing of parallel arrows and arbitrary higher-radical
corrections. It is not restricted to monomial arrow maps.

For the same reason every automorphism of Λ(q), q≠1, fixes all three
vertices: it must preserve the unique scalar edge with its orientation.
An allowed automorphism cannot compensate for σ's vertex permutation.
The same scalar/non-scalar obstruction excludes the reflection (1 2)
even for an anti-isomorphism Λ(q)→Λ(q⁻¹).

As a direct presentation check, an anti-map with vertex permutation (1 2)
and nonzero arrow scalings would make the ab relation require
the product of the capital-arrow scalars to be q, while the bc relation
requires that product to be 1. A global exchange of lowercase and
uppercase arrows gives the same contradiction. The Nakayama argument
explains why more general arrow formulas cannot repair it.

## 3. The endomorphism algebra itself is not self-opposite

Here reconstruction of the original Λ corner can be proved directly;
no general assertion about arbitrary generator-cogenerator corners is used.

Write the six pairwise nonisomorphic indecomposable summands of M as

```text
P₁, P₂, P₃, U_λ, S₁, S₂.
```

The three projective corners satisfy dim_k End_Λ(P_i)=4, by the normal
path basis: e_i, the two length-three g-paths and the socle length-six
path are its four elements starting and ending at i. Each remaining
corner has dimension one; in particular End(U_λ)=k since both its
nonzero arrow maps connect one-dimensional spaces.

An anti-automorphism of the basic finite-dimensional algebra Γ permutes
the isomorphism classes of its primitive corners. After conjugating a
complete system of primitive idempotents, it therefore preserves the set
of the three dimension-four corners and their sum e. It restricts to an
anti-automorphism of

```text
eΓe = End_Λ(Λ) ≅ Λ.
```

The isomorphism uses ordinary composition: endomorphisms of the regular
right module are left multiplications. Let π be the induced permutation
of P₁,P₂,P₃. Section 2 forces π=(1 3) when q≠1.

For every finite right module X we have

```text
dim Hom_Λ(P_i,X) = dim X_i = dim Hom_Λ(X,P_i).
```

The first equality is evaluation at e_i. For the second, weak symmetry
gives νP_i≅P_i, and projective Nakayama duality gives
D Hom(P_i,X)≅Hom(X,νP_i).

Among the remaining dimension-one corners, U_λ is uniquely characterized
by having total incidence dimension two with the three projective
corners; each S_i has total incidence dimension one. Reversal of Hom
does not change this total, so the purported anti-automorphism must fix
the U_λ corner. Its incidence vector with P₁,P₂,P₃ is

```text
(1,1,0)
```

on both sides. Consequently π must preserve {1,2}, contradicting
π=(1 3). Thus Γ is not isomorphic to Γ^op for q≠1.

When q=1, define instead the reflection ρ on vertices by (1 2), fixing
a,A and exchanging b↔c and B↔C. Reversing products preserves the
relations because every coefficient is one; the cubic check again uses
the mixed gf zeros. Its associated duality preserves U_λ, interchanges
S₁,S₂ and preserves add(Λ). Hence F_ρ(M)≅M and Γ≅Γ^op.

## 4. The exact remaining boundary

For q≠1 the foregoing argument excludes a self-opposite ring explanation.
It does not imply that Γ violates Gorenstein symmetry. For example, the
same corner argument also applies after omitting one or both simple
summands, whereas those endomorphism algebras already satisfy Gorenstein
symmetry by the preceding two-Gorenstein and one-complement results.

There is also a useful lower threshold on any possible failure in this
generator-cogenerator family. The source is Chen–Koenig,
*Ortho-symmetric modules, Gorenstein algebras and derived equivalences*,
arXiv:1506.03337v1, local source
`references/items/arxiv/1506.03337v1/source/arxiv-source.tex`:

- Lines 1182–1188 give self-injective dimensions as 2 plus the relevant
  M-(co)resolution dimensions when n=0.
- Lines 1231–1239 state Lemma `new-characterisations`; its part (3) says
  that these relative dimensions are at most one simultaneously.
- Lines 1257–1261 prove this using completion of a partial tilting module
  of projective dimension at most one with the full number of summands.
- Line 1266 explicitly confirms applicability at n=0.

Therefore, for the present nontrivial M, if either self-injective
dimension of Γ is at most three, both are finite and equal. The bound
includes the first unresolved unrestricted GSC dimension two and also
dimension three. Any counterexample in this family would have one finite
self-injective dimension at least four and the other infinite.

No assertion of finite resolution, infinite resolution, or GSC failure for
Γ is made. No new relative walk or algebra computation was run.

## Canonical implications

Claim 91 proves that the candidate escapes the self-opposite class when
q differs from one and records the lower threshold on a possible finite
self-injective dimension in a counterexample. The candidate remains
unresolved; the absence of a self-duality is not evidence of GSC failure.
