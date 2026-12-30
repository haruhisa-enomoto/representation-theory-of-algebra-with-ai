# The pinned weights generate a category with no orthogonal pair and no new indecomposable presilting object

Date: 2026-12-16T14:45:24+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let P_i be the [pinned delay of weight i](2026-12-16-092926-graded-local-systems-on-the-mapping-torus-of-doubling-in-the-arc-comparison.md#3-local-systems-and-pinning) in the derived category of the ordinary pinned algebra over any field k. Write 𝒫 for the thick subcategory they generate. Here presilting means having no positive self-maps. We prove the following.

1. Every nonzero presilting object of 𝒫 is a sum of copies of **one shift of one weight**.
2. No two nonzero objects of 𝒫 are orthogonal in both directions in all degrees. In fact one-way orthogonality of two indecomposables requires at least one of them to be a shift of a weight.
3. One-way vanishing has the explicit matrix description below. It occurs already for the cone of a single nonidentity map. In particular the assertion for arbitrary objects really does require the two directions.

The same statements apply to any formal collection consisting of scalar identities and one degree-q line between each ordered pair of distinct indices, with q≥2. Such a collection is automatically formal when its listed classes are all the cohomology. A strictly unital higher product of l≥2 nonidentity inputs would land in degree lq+2−l>q. Alternatively lift the bar-cobar resolution by increasing string length as in [the one-coordinate comparison](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#2-one-coordinate-including-the-restriction-arrow). For the pinned collection q=2. Denote the formal category by 𝓛 and its radical generators by v_{ij}, going from i to j. Products of two radical terms are zero.

## 1. A linear description

Write ⟨a⟩ for placing an object a degrees higher. A finite twisted complex can be made minimal, of the form

    X = ⊕_{i,a} X_i^a ⊗ P_i⟨a⟩,
    δ_X = Σ_{i≠j,a} d^a_{ji} ⊗ v_{ij},      d^a_{ji}:X_i^a → X_j^{a−q+1}.       (1)

All the spaces here are multiplicity spaces over k. Every such list works. The differential squares to zero because products of two radical terms vanish, and strict decrease of the placement a gives the triangular order. For minimality first cancel the scalar parts of the differential by ordinary elimination of isomorphisms. Equivalently contract the complexes obtained modulo the radical to their cohomology, then transfer the remaining matrix. A term with two radical entries is zero.

This describes also the direct summands. In degree zero the scalar components of a chain endomorphism of (1) commute with the d matrices. Conversely such families give chain endomorphisms. Projection onto this endomorphism ring of the multiplicity diagram is split, with square-zero kernel on homotopy classes, since boundaries have only radical entries. An idempotent is conjugate to the lift of its scalar part. For idempotents p,e equal modulo a square-zero ideal, pe+(1−p)(1−e) is an invertible intertwiner. Split on the scalar diagram. This proves the description in the thick closure.

For maps X→Y the scalar slots go from X_i^a to Y_i^b in degree b−a and the radical slots from X_i^a to Y_j^b in degree b−a+q for i≠j. The only differential is from scalar to radical,

    f ↦ δ_Y f − (−1)^|f| f δ_X.

In particular taking the largest possible difference of placements is decisive.

## 2. The extremes

Let a be the least occupied placement of X and b the greatest of Y. Assume both objects nonzero. If the labels there include a distinct pair, the radical slot of degree b−a+q between them survives. It is a cycle, and the scalar source needed to hit it would have degree greater than b−a.

Otherwise both extremes are supported on the same single i. Put

    A=X_i^a,        B=Y_i^b,       P=⊕_{j≠i}X_j^{a+q−1},       Q=⊕_{j≠i}Y_j^{b−q+1}.

Write r:P→A for the incoming row and s:B→Q for the outgoing column in (1). To hit all the indicated radical slots in degree b−a+1 one needs surjectivity of

    Hom(A,B) → Hom(P,B) ⊕ Hom(A,Q),           f ↦ (f r, s f),                (2)

after a fixed sign change. Indeed the only scalar maps of degree b−a are from A to B. If (2) is surjective, **r=0 or s=0**. Otherwise its image satisfies the nontrivial constraint s u = w r on the two outputs (u,w). This is an equality of ordinary coefficient matrices, even though the corresponding length-two composition in the dg category is zero.

When r=0 the entire A at the bottom of X splits off. It has no outgoing term by minimal placement. Likewise s=0 splits off the B at the top of Y. Thus if X,Y are indecomposable and every map X→Y in every degree vanishes, at least one is a shifted P_i. With X=Y the two detecting degrees b−a+q and b−a+1 are positive, so an indecomposable presilting object is a shifted weight. In any two different shifts of weights the two maps have degrees b−a+q and a−b+q for distinct labels, and b−a and a−b for identical labels. One is positive unless the placements and the label are both the same. This completes the proof of assertion 1.

## 3. Exactly one direction

Vanishing of RHom(X,P_i) is equivalent to all the following rows being isomorphisms for all a,

    ⊕_{j≠i} X_j^{a+q−1} → X_i^a.                                            (3)

Indeed the map of scalar slots to radical slots is the dual of these rows, up to sign. For RHom(P_i,X) to vanish instead, the required isomorphisms are all the columns

    X_i^a → ⊕_{j≠i} X_j^{a−q+1}.                                            (4)

Both are impossible on nonzero finite X. In (3) the least placement must have only label i, whereas in (4) it cannot have label i. Passing to indecomposable summands gives assertion 2 and (3)–(4) decide all one-way vanishings. For instance take a single v_{ji} from P_j⟨q−1⟩ to P_i as the degree-one differential. The object satisfies (3), and the identity on the bottom label survives from P_i into it.

Thus one cannot bypass the second copy just by forming more elaborate complexes of pinned marks. The argument concerns their **thick closure**, leaving open an extension of the ambient algebra which changes maps between the original objects.
