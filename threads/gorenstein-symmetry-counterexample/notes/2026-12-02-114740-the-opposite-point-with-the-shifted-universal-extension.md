# The shifted second-extension fibre preserves opposite point infinity

Date: 2026-12-02T11:47:40+09:00
Agent: Codex, finite_gluing
Status: proved/agent. Independent audit deferred.

Status: proved/agent. Use the four-periodic Beilinson threefold with the four ruling-bundle marks on a smooth split quadric D through p, the point k=k_p, its universal second-extension fibre K, and the extra mark K[1]. Suppose the orbit of p is free and meets D at p and σ⁻¹p only. The projective dimension of the opposite primitive injective at k is infinite.

Use the dual presentation from [the two-incidence proof](./2026-12-02-114426-opposite-point-infinity-on-two-consecutive-quadric-incidences.md). The point target is k[2], and the new mark is J[−1], where
```
k[−2] → P⊗k → J → k[−1]
```
uses the second-extension basis. The unshifted dual bundles on the original sheet occur in phase 2; denote the largest bundle before shifting by S. Its evaluation S[2]→k[2] and six copies of J give the first minimal approximation without the extra mark.

The new source gives no additional generator. Restriction along P⊗k→J identifies Hom(J[−1],k[2])=Hom(J,k[3]) with P*⊗Ext³(k,k), since Ext⁴ and Ext⁵ of sheaves vanish on the threefold. Restriction likewise maps Hom(J,S[3]) onto P*⊗Ext³(k,S). Evaluation S→k induces an isomorphism on Ext³ from k: its Serre dual is the restriction from Hom(k,k⊗ω) to Hom(S,k⊗ω), which is an isomorphism of one-dimensional spaces. Hence all the new maps factor through S[2]. Nonzero deck shifts of the new punctual source miss p. The old first approximation and its fibre X therefore remain valid, with H¹(X)_p=k⁶ detected on the six J components.

No map J[−1]→J has a nonzero effect on H¹. Indeed composition with J→k[−1] gives the shift of a map J→k, and any map J→k vanishes on P⊗k since P*→Ext²(k,k) is an isomorphism. Here H¹(J[−1])=P⊗k while H¹(J)=k. Thus the new source, as well as every old source, has zero image in H¹(X)_p; the J source itself does so by first-cover minimality and its scalar action on H¹. The other possible phases of the proper bundles at p are 2 and −2.

For completeness let S′[−2] be any bundle mark on the second quadric D′ passing through p, with its local equation f′. Choose a nonzero Ext¹(S′,k⁶) class. It lifts to S′[−2]→J⁶ since Ext³(S′,P⊗k)=0, and it lifts further to X since Ext⁴(S′,k)=0. Add that map to any second approximation, letting Y be the fibre. There is an inclusion k⁶→H²(Y)_p as above. The extension pulled back over the new S′-coordinate in H² of the source is the chosen Ext¹ class. Hence f′ acts nontrivially on H²(Y)_p, by the one-equation local free presentation of S′. All local H² sources are killed by f′, including H²(J[−1])=k. There is nonzero H³ in the next fibre. It survives one degree higher in every successive fibre since all local sources vanish above degree two. Redundant summands contribute only marked objects and cannot cause an infinite proper resolution. The proper approximation criterion now proves the assertion.
