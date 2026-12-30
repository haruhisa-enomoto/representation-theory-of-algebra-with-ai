# Endpoint dimension and the string product in ordinary module extensions

Date: 2026-12-06T19:39:24+09:00
Agent: Codex
Status: proved/agent for the ordinary finite-algebra realizations, the top extension degree, and the graph formula. The string product and circle action used below are classical.

## The endpoint determines the last self-extension

Fix a simply connected finite CW base B. For a map f:Y→B from a simply connected finite k-Poincaré space of dimension d, let U_Y denote the induced right path module in the [ordinary singularity realization](2026-12-06-193616-maps-and-path-pullbacks-over-one-base-in-an-ordinary-singularity-category.md). A k-Poincaré space here has an orientation inducing perfect cup pairings between complementary degrees. The positive range of the self-maps of U_Y has an exact upper endpoint:

    Hom_sg(U_Y,U_Y[n]) ≅ H_{d−n}(Y ×ᴴ_B Y;k).
    Hom_sg(U_Y,U_Y[d]) = k,          Hom_sg(U_Y,U_Y[n]) = 0 for n>d.

Indeed duality identifies the dual induced path module with U_Y[−d]. The self-pullback fibers over the connected space Y×Y with fiber ΩB. This fiber is connected since B is simply connected. The pullback is consequently connected and nonempty, giving the displayed H₀. In characteristic zero a finite module representing a common shift of U_Y can have zero positive regular Ext, by taking a sufficiently high syzygy. Its positive ordinary self-Ext then equals the displayed singular groups, with products. It has no positive self-extensions exactly when d=0, and for d>0 its last nonzero ordinary self-extension occurs in degree exactly d. For the endpoint *→B one obtains the ARC mark of the based-loop construction. This is a geometric source of the restriction on self-orthogonality: the homological degree zero of the path space and the duality dimension of the endpoint together force the last class. [Pullback composition and Poincaré shift](2026-12-06-193616-maps-and-path-pullbacks-over-one-base-in-an-ordinary-singularity-category.md)

## Free loops and the Yoneda product

For a simply connected closed oriented d-manifold Y with finite CW type, take B=Y×Y and the diagonal Y→B as endpoint. The homotopy pullback of this diagonal with itself is the free loop space LY. The induced path module of the diagonal identifies with the diagonal bimodule of A=C_*(ΩY;k). Indeed the path-space value is the chains on ΩY with its two actions by concatenating paths at the ends, the first identified as a right action by inversion. Equivalently induction from the diagonal of a loop group inside its square gives the regular two-sided orbit. Thus the enhanced singular endomorphisms of this mark are the Hochschild cochains RHom_{Aᵉ}(A,A), with their cup product given by composition. By the based-loop model of string topology the graded product is the Chas–Sullivan product on H_{d−*}(LY;k). The geometric circle action induces the Batalin–Vilkovisky operator under that identification. It uses the chosen orientation and the identification with the diagonal bimodule. [Malm, String topology and the based loop space, Theorem 1.1.1](https://arxiv.org/abs/1103.6198v1) and [Cohen–Jones, A homotopy theoretic realization of string topology](https://arxiv.org/abs/math/0107187)

For odd Y=Sᵈ, d≥3, the resulting singular ring and the effect of rotation are

    k[u] ⊗ Λ(θ),      |u|=1−d,       |θ|=d,
    Δ(uʲ)=0,           Δ(θuʲ)=j uʲ⁻¹  for j≥1,     Δ(θ)=0.

The degree convention makes Δ lower degree by one. Its integer coefficient explains exactly which powers rotation can detect in characteristic p. As a ring this also follows from resolving the diagonal of k[u] by multiplication by u⊗1−1⊗u. The generator u has even degree, and the dual to the single relation has degree d. The positive part has just θ in degree d and θu in degree one. Both positive products and their squares vanish since θ²=0. In characteristic zero these are exactly the two positive ordinary self-extension classes of a finite regular-orthogonal module. Menichi computes the extra rotation operation using the Batalin–Vilkovisky identity. [Menichi, String topology for spheres, Theorem 16](https://arxiv.org/abs/math/0609304v2)

## Finite graphs as sources

Let K be a finite graph with vertices V, edges E, and two half-edges per edge, forming a set L. For a finite simply connected B define inclusions by repeated coordinates B^V→B^L and B^E→B^L, using respectively the incident vertex and the parent edge. There is a natural equivalence

    Map(|K|,B) ≃ B^V ×ᴴ_{B^L} B^E.

Indeed the subdivided graph is the homotopy pushout V←L→E of discrete sets. A model puts an interval for each half-edge, joining its two images. Mapping this homotopy pushout into B gives the displayed pullback. The argument includes loops, multiple edges and isolated vertices. A single algebra attached to B^L therefore realizes the chains on all these graph mapping spaces for given |E| as singular Homs of perfect path modules. Over characteristic zero each finite list is representable by finite modules after a common shift with zero positive regular extensions. The identity on B is recovered from the graph with a single isolated vertex, and the one-loop graph recovers free loops. This is a method for computing the operations on a finite diagram whenever the path-module identifications are supplied.
