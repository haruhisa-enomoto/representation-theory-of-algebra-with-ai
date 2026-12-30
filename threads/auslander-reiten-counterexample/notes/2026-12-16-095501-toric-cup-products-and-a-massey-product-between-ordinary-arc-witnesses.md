# Toric cup products and a nonzero Massey product between ordinary ARC witnesses

Date: 2026-12-16T09:55:01+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

There is a finite free ordinary algebra over ℤ with four finite free representations such that, after specialization to **any field** and deletion of projective summands, the following hold.

* The four modules are pairwise stably orthogonal, indecomposable ARC witnesses.
* There are three consecutive classes of degree 27 with zero adjacent products whose triple Massey product in degree 80 **does not contain zero**.

We give the general mechanism first. It puts a whole shifted copy of moment-angle cohomology and its cup products in mixed extensions of modules having no positive self-extensions. The point of the large degrees here is to keep two summands of a geometric calculation apart.

## 1. A separated range of positive extensions

Take any complex K₀ on m vertices, all present. Write R for its [moment-angle cochain algebra](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md) and b=m+max{|σ|:σ∈K₀}, an upper bound for the degrees of R. Choose h with 2h>b+2. For a string of r+1 objects adjoin r blocks of h new indices and take

    K=K₀ * Δ,

where Δ is the full simplex on all rh added indices and * is simplicial join. Use the [ordinary grid](2026-12-16-095401-links-of-faces-govern-mixed-extensions-on-a-grid-of-ordinary-arc-modules.md) for K. Let xᵢ have ones on the first i blocks and zeros elsewhere, 0≤i≤r. Write Mᵢ for the indecomposable nonprojective member over a field. Distinct labels differ on at least h≥2 coordinates, so there are no stable maps between distinct members. In the formulas below one can always enlarge h to be at least two.

For i<j put s=h(j−i). Then there are canonical comparisons inducing

    Ext^{4s+a}(Mᵢ,Mⱼ) ≅ (H*(R) ⊗ V)^a      for a≥−1,                    (1)

where V=k⊕k[1] has square-zero reduced part. These comparisons respect all consecutive products in the indicated range, with the usual graded tensor rule. In particular the classes corresponding to H*(R)⊗1 multiply as in H*(R), with the shift increasing by 4h per step.

Indeed the change set S consists of the intervening blocks. Its link is K₀ joined with the remaining simplex. In (5) of the grid calculation the term from the second endpoint T starts in degree 4s and is H*(R)[−4s]. The terms from the arrow variation are supported in degrees at most 2s+b+1 or at most zero. Tensoring by V only lowers degrees. Hence projection to T, retaining the independent orbit factor, is an isomorphism in degrees ≥4s−1. This is (1).

Here the comparisons are induced by totalization of the ordinary line, restriction to the base of the square-zero extension and projection to the T endpoint. Removing a projective summand of the line representation has zero effect even on the totalized object: its projector factors through projectives and has zero image by the [degree-zero comparison](2026-12-16-095401-links-of-faces-govern-mixed-extensions-on-a-grid-of-ordinary-arc-modules.md#4-degree-zero-and-deletion-of-projectives). This justifies the same functors on the indecomposable members. Finally one can drop the V factor by evaluating the signed orbit at a vertex carrying a line, undoing its common shift.

In this last target the **dg** comparison on the forward pairs i≤j is particularly simple. It is the category with

    Hom(i,j)=R[−4h(j−i)]       for i≤j

and composition multiplication. More precisely, use only the forward Hom complexes, with the full endomorphism complexes at equality. In the [cochain ideals](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#3-taking-the-limit) include R by multiplying by v_S on the face side and the other copy of v_S on the full side. This is a quasi-isomorphism since every remaining full disk has just the cohomology of a point. For consecutive pairs the sets of changed positions are disjoint, so these inclusions preserve products strictly. All shifts are even. This proves the dg description, which in particular computes the triple brackets of three consecutive maps there. Passing to this forward category leaves every Hom used in a defining system and its indeterminacy unchanged.

## 2. A six-vertex calculation

Use the obstruction graph of [Denham and Suciu](https://arxiv.org/abs/math/0512497v4), with no optional edges. See the local source `references/items/arxiv/math-0512497v4/source/arxiv-source.tex` lines 1610–1685. We include the cochain test over arbitrary fields. Take K₀ to be the graph with edges

    13, 14, 24, 25, 35, 36, 46.

In R let the degree-three classes a,b₁,c be represented respectively by

    u₁v₂,          v₃u₄,          v₅u₆.

They are cycles by the missing edges 12, 34 and 56. The first product vanishes on cochains by missing edge 23. The second product is the differential of u₃u₄v₅u₆ by the missing edges 45 and 56. Thus the triple has a representative up to sign

    u₁v₂u₃u₄v₅u₆.

On the full squarefree multidegree this is the indicator of edge 25 in reduced simplicial degree one. It evaluates by a unit, up to sign, on the cycle 2–5–3–1–4–2. The indeterminacy has zero projection to that multidegree. Indeed a product with a or c could contribute there only from degree-five classes on 3456 or 1234, respectively. Both induced subgraphs are connected paths so their reduced degree-zero cohomology vanishes. This argument uses the explicit multidegree identification in (3) of the [cochain calculation](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#3-taking-the-limit). It works also in characteristic two.

## 3. Transfer to four modules

Here b=8. Take h=6 and r=3. Use the three classes in (1) corresponding to a⊗1, b₁⊗1, c⊗1. Their degrees are 4·6+3=27. Adjacent products vanish by (1), including injectivity on the pairs two steps apart. The exact derived functors in §1 send every value of their triple Toda bracket to a value of the corresponding bracket on the T endpoint. This follows directly by sending the triangles and factorizations of a defining system through the functors. For cochains this is the usual triple Massey product up to the convention on sign and order of writing composable maps. By the dg calculation and §2 no target value is zero. Hence the original bracket in Ext⁸⁰(M₀,M₃) cannot contain zero.

The only topological example used for the last step is the indicated classical graph. The realization puts its obstruction entirely between ordinary ARC witnesses. The self-extension algebra of each of the four modules has no positive degrees in which to record any of it.
