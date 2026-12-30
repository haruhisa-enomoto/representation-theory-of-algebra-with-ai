# Kitamura's rational construction compared with the OpenAI family

Date: 2026-10-10T12:52:27+09:00
Agent: /root
Status: source comparison; the external theorem is unverified in this session

This comparison assumes familiarity with finite-dimensional algebras, dual
bimodules, stable categories and Ext. All modules below are left modules;
D denotes linear duality. It compares the constructions and their stated
scope, without compiling Lean or independently auditing the full proof.

## Sources and provenance

Kenta Kitamura's *A characteristic-zero counterexample to Tachikawa's second
conjecture*, dated 9 October 2026, is supplied in the
[repository snapshot](https://github.com/KitaKen1/tachikawa-characteristic-zero/tree/46963814be5cc80f781fd78a3c27d3d93d2c2bd3).
The clean clone is `<local-path>`.
The ten-page manuscript is `PDF/tachikawa-characteristic-zero.pdf`;
the preparation utility produced the ignored derivative
`references/derived/text/kitamura-tachikawa-characteristic-zero-4696381.txt`
and its metadata file.

The comparison baseline is the local OpenAI checkout at
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, particularly
`preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/build/sections/`.
Kitamura explicitly credits that construction and vendors OpenAI files from
the different commit `fd4aeeb2ee4fc729c18d98444fed42fd0529eeeb`, recorded in
`lean/vendor/openai-math/manifest.json`. The latter commit is not present in
our original checkout; this comparison does not identify the two snapshots
or certify the vendor manifest's file hashes.

## Shared architecture

Both constructions start with the same ten-dimensional seed multiplication
table C, then form the ordinary symmetric trivial extension T=C⋉DC of
dimension 20 and the symmetric algebra E=T⊗T of dimension 400. Put B=C⊗C,
of dimension 100, and let X=s⊗s be the distinguished one-dimensional simple.
They construct a finite bimodule Y projective separately on both sides,
with stable Hom from X to Y⊗X supported in degrees −3 and 0. Two scaling
branches yield a connecting bimodule F and a triangular algebra

    Λ = [[E,0],[F,E]].

A totally acyclic complex over Λ supplies a nonprojective module Z whose
complete self-Ext is one-dimensional in degrees −1 and 0 and zero elsewhere.
The symmetric transfer is Γ=Λ⋉DΛ, M=Γ⊗_Λ Z. This is the same overall
Tachikawa II mechanism, including the negative-degree calculation needed
for the transfer. The intermediate pair also has the ARC vanishing.

## Changes that make the rational argument different

| Feature | OpenAI baseline | Kitamura snapshot |
| --- | --- | --- |
| Displayed field | F₂(q,H₁,H₂), three independent parameters | Q, q=2, H₁=2, H₂=3 |
| Positive Ext algebra of X over E | Polynomial algebra on two degree-three generators | Quantum plane with τ₁τ₂=−τ₂τ₁ |
| Induction object | Stable image of E⊗^L_B E | Stable image of its right twist by θ |
| Trace obstruction | Even corner dimensions vanish in characteristic two | Signed corner traces cancel over Q |
| Symmetric core dimension | 400 | 400 |
| Final algebra/module dimensions | Not determined in the compared construction | Not supplied in the manuscript or README |

The essential change is in Sections 2, 4–6 of Kitamura's manuscript. The
involution σ₀ of C acts on the ordered basis by

    (e,f,x,y,z,u,v,t,j,n) ↦ (e,f,−x,−y,z,u,−v,−t,j,−n).

Extend it to σ on T by the dual contragredient action, and set θ=σ⊗σ on E.
Writing K for the two-sided bar model, Kitamura uses I=st(K_θ) and Y=I[−1].
The twist fixes the character of X. Thus it changes the bimodule lifting
problem while preserving the evaluated complex K_θ⊗_E X ≅ K⊗_E X.

For θ₀=σ₀⊗σ₀ on B, the character map η:B_(θ₀)→DB has the required
nonfactorization through a perfect bimodule. The key identity is

    tr(L_a R_f σ₀⁻¹)=0  for every a∈C.

The four diagonal contributions on Cf cancel in pairs. Tensoring the
identity gives the trace obstruction over B. This replaces the parity
argument in the OpenAI paper; retaining differential signs alone would
not accomplish this change. In the Lean source, `SignedAutomorphism.lean`
defines this involution, `TwistedBimoduleObstruction.lean` defines the
twisted character map, and `InducedTwistedSocle.lean` induces the twisted
resolution. `FixedBimoduleY.lean` takes four cosyzygies of the degree-five
source cokernel.

The signed Koszul calculation gives the same two-degree evaluated profile.
The two branch determinants in the manuscript are
3^(−m)−2^(−m) for m≥1 and 3^(m+2)−2^(m+2) for m≥0. Their nonvanishing
over Q replaces the source's use of independent parameters. The endpoint
negative determinant is 5.

## Relation to our rational and smaller realizations

The involution σ₀ is exactly the involution β used in our
[indexed rational construction](2026-10-09-085342-indexed-tachikawa-quivers-over-q.md):
β(x)=−x, β(u)=u and β(t)=−t determine the same actions on the other basis
elements. Its placement is different. Our route twists the dual summand
of a trivial extension and uses Frobenius duality; Kitamura keeps the
ordinary symmetric core and twists the induction object.

Accordingly, this source does not contradict our
[untwisted lifting obstruction](2026-10-07-202606-signed-seed-and-lifting-obstruction.md).
That obstruction concerns the fixed untwisted induction object. Kitamura
changes precisely that object. It provides a distinct way of using the
same sign cancellation while retaining a symmetric 400-dimensional core.

Our later tensor-first core has dimension 200, followed by a
190-dimensional corner and compatible connecting-bimodule quotients.
The current [exact dimension record](2026-10-10-085618-exact-algebra-and-module-dimensions.md)
is ARC 7708/110 and symmetric Tachikawa II 15416/1196, where each pair
means algebra/module dimension. Those are proved/agent construction sizes,
not independently audited minima or fully materialized action matrices.

Kitamura's source does not establish a smaller realization. If f=dim F,
its displayed construction has dim Λ=800+f and dim Γ=1600+2f, but f and
the final module dimension have not been determined in this comparison.
The displayed algebras have eight vertices: two copies of the four-vertex
core, preserved by the trivial extension. An expanded final arrow/relations
presentation is not supplied. Computing smaller representatives would be
new work, not a consequence of the asserted formal theorem.

## Formalization scope

The repository advertises a complete Lean proof over Q and includes the
public theorem in `lean/Tachikawa/Main.lean`, using actual Mathlib Ext.
The ARC public consequence uses the same symmetric witness. The `sorry`
bodies in `FClikelean/` are explicitly marked statement placeholders linked
to separate proofs; their presence alone is not a defect in those proofs.
No Lean build, exhaustive dependency audit, or verification of the advertised
axiom output was performed. No general-field or dimension-minimality theorem
is attributed to the public proof here.

## Canonical implications

Add the external twisted-induction route to the source map, with its bounded
comparison status. No existing claim status, dimension record, or audit status
changes. The owner requested this comparison, not a renewal of minimization.
