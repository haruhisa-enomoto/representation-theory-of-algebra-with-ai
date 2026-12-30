# The ordinary regular/inverse-Serre arrow chart has no coupled return

Date: 2026-10-10T08:53:56.684864+09:00
Agent: /root/regular_ext_construction
Status: proved/agent, using the specified exact rational centrality certificate.

Let A be the rational Liu–Shen algebra of dimension25 and let
H=Ext²_A(DA,A). The companion construction identifies H⊗_A^L− with
S_A^−1[2] and gives the seven-generator, nine-relation ordinary bimodule
presentation. The new exact QPA certificate gives

```
Hom_(A^e)(A,H)=0.                                  (1)
```

This closes the chart in which the ordinary cross bimodule at every
encoder vertex is a direct sum of copies of A and H. It does not close
arbitrary cross bimodules or higher inverse-Serre coefficients.

## 1. Both ordinary cross-arrow directions vanish

The reverse direction has an independent structural proof. As a left
A-module, H=S_A^−1(A)[2]. Hence

```
Hom_A(H,A)
 = Hom_A(S_A^−1(A)[2],A)
 = Hom_A(A,DA[−2])
 = 0.
```

A bimodule map is in particular a left-module map, so
Hom_(A^e)(H,A)=0. This is not inferred from(1) or from an enhanced
projection vanishing.

Moreover End_(A^e)(A)=Z(A)=Q, because A is connected and directed.
The invertibility of H[−2] as a derived bimodule gives
End_(A^e)(H)=End_(A^e)(A)=Q. Degree-zero derived morphisms between these
ordinary modules are their ordinary bimodule maps.

Let C be any finite-dimensional algebra presented by a finite quiver
with relations, and let M be an ordinary(C⊗A,A)-bimodule. Suppose its
vertex bimodules have specified isomorphisms

```
M_v ≅ A^(p_v) ⊕ H^(q_v).
```

Both off-diagonal blocks of every arrow map are zero by(1) and the
reverse vanishing. The diagonal blocks are scalar matrices. The quiver
relations therefore give ordinary C-modules V and W and an actual
bimodule decomposition

```
M ≅ V⊗A ⊕ W⊗H.                                    (2)
```

Thus this chart is already split before applying the phantom projection.
No choice of its ordinary arrow maps can produce the desired coupling.

## 2. The actual correction counit when both summands occur

Use the admissible phantom j:P→Perf(A), j⊣r⊣q, with q=S_A j s^−1 and
s=S_P. Write a=rS_A^−1[2] and q_H=a^R=S_Aq[−2]. The existing actual
identifications are

```
rq=Id,      a q_H=Id,
a q=s^−1[2],    r q_H=U2 s^−1[−2],
U2=rS_A²j conservative.
```

For a finite C-module V, let g_V(X)=V⊗X into Perf(C)⊗P. Equation(2)
then gives the enhanced functor and its actual right adjoint

```
β=g_V r ⊕ g_W a,
β^R=q g_V^R ⊕ q_H g_W^R.
```

Assume V,W are both nonzero. Set B=cone(ε_β:ββ^R→Id). We prove B is
conservative using the actual direct summands, not K0 of the phantom.
If BZ=0, the counit is an isomorphism on Z. Put X=β^RZ. Then
β^RβX≅X; if Z is nonzero, so is X. Write X=qU⊕q_HV0.

For U≠0, the direct-sum expansion of β^Rβ(qU) contains qU, since
RHom_C(V,V) contains the identity summand Q, and also contains the
nonzero summand q_H(s^−1[2]U), from the identity in RHom_C(W,W).
For V0≠0, the expansion of β^Rβ(q_HV0) similarly contains q_HV0 and
the nonzero summand q(U2 s^−1[−2]V0). Other terms are further direct
summands. Consequently β^RβX contains X and a nonzero compact object
as direct summands. The finite total A-cohomology dimension forbids
β^RβX≅X. This contradiction proves conservativity of B.

## 3. Consequence for the fixed C44 section return

Now take C=C44 and f=Q44⊗Id_P from the recorded finite section encoder.
The actual functor f is conservative and not essentially surjective.
If V,W are both nonzero, fB is conservative and cannot be essentially
surjective, since its image is contained in that of f. A conservative
compact functor with an eventual counit is an equivalence: applying
conservativity to a power of the counit makes the counit itself an
isomorphism, and the triangular identity then makes the unit an
isomorphism. Hence fB has no eventual counit.

If exactly one of V,W is nonzero, the identities rq=aq_H=Id give

```
B=L_V⊠Id_P
```

with the evident replacement of V by W, where
L_V=cone(V⊗RHom_C(V,−)→Id_C). Its integral K0 matrix is
E=I−vχ(V,−), and Q44 has matrix2I. Were Q44L_V to have an eventual
counit, its integral right-adjoint matrix R would satisfy

```
2 E^(n+1) R = E^n
```

for some n≥0. Modulo2, E acts as the identity on the kernel of the
single Euler row χ(V,−), a subspace of dimension at least2. Thus E^n
cannot be zero modulo2, contradicting that equation. The actual
nonzero counit defect remains nonzero after tensoring with Id_P by
Künneth. If V=W=0, the same argument uses E=I.

Therefore the whole ordinary A/H vertex chart fails the intrinsic
counit test required by the full-block-crossing realization. The
complementary-input seed remains part of that realization's general
theorem, but cannot repair a failed intrinsic test. No regular
injective dimension of an unspecified algebra is inferred here.

## Evidence and provenance

- H construction and presentation:
  [inverse serre coefficient and central arrow test](2026-10-10-085356-inverse-serre-coefficient-and-central-arrow-test.md) in this evidence package.
- Successful exact rational certificate:
  `data/gorenstein-symmetry-counterexample/inverse_serre_presented_centrality.json`, with script and manifest of
  the same stem. The computation gives a79-dimensional centrality
  kernel and a79-dimensional diagonal relation image, hence(1).
- QPA coefficient conventions, guards, hashes and finite scope:
  [computation manifest](../../../results/gorenstein-symmetry-counterexample/inverse-serre-presented-centrality.md).
- The actual full-block-crossing and complementary seed:
  `threads/gorenstein-symmetry-counterexample/notes/2026-10-10-075500-full-a25-block-crossing-and-nonconservative-correction.md`.
- C44 and its integral obstruction:
  `threads/gorenstein-symmetry-counterexample/notes/2026-10-09-230958-finite-linearizations-and-integral-counit-obstruction.md`.
- Conservativity of U2 and the projection conventions:
  `threads/gorenstein-symmetry-counterexample/notes/2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`.

The proof is new construction-level work. Independent audits remain
deferred under the owner's current direction.

## Canonical implications

Claim71 excludes the ordinary A/H vertex chart, retaining arbitrary ordinary arrows and relations. General coupled coefficients and enhanced inverse-Serre mapping complexes remain open. No one-sided finite regular injective dimension is established.
