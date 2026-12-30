# A simple injective excludes every injective enlargement of the four-dimensional coefficient

Date: 2026-11-18T11:52:46+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

For the [four-dimensional coefficient T](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md), every injective change of its Tor module produces an algebra with both regular injective dimensions infinite, in characteristic zero and in arbitrary dimension. In a balanced change with dim U=cv and c>12, the primitive right projective at vertex four already has infinite injective dimension.

## A source vertex with two surviving summands

Keep the old algebra Γ, its ideal J, the module K=Tor₁^Γ(J,T), and any map φ:K→U. Write I=im φ, V=U/I, X for the pushout, and R=Γ⋉X. Put L=X⊗_Γ− for ordinary tensor and F=X⊗_Γ^L− for derived tensor. The pushout fits into

    0 → U⊗D T → X → J → 0.

Projecting U onto V kills the defining extension class. Splitting that further pushout and projecting onto its kernel gives a bimodule epimorphism X→V⊗D T whose restriction to U⊗D T is the quotient. Tensoring the original sequence with T gives LT=V, since J⊗T=0, D T⊗T=k, and its boundary sends K to U by φ. These identities follow from evaluation at the identity of T in the [universal extension](2026-11-18-115011-thirteen-regular-cone-summands-in-the-balanced-injective-enlargements.md).

Suppose

    e₄ V ≠ 0,       dim e₄ U ≥ 2,       Hom_Γ(V,T) ≠ 0.               (1)

Then LⁿT≠0 for every n≥1. Indeed LT=V, and LʲV surjects onto V tensored over the field with j copies of D T⊗_Γ V. The field factor is dual to Hom_Γ(V,T).

The left Γ-module D(e₄X) surjects onto T tensored with D(e₄U) by restriction to the original kernel. Choose a nonzero functional on e₄V. Dualizing the chosen bimodule epimorphism on row four embeds one copy of T into D(e₄X). Its composite to T tensored with D(e₄U) is the identity times the pullback of the functional. A vector of e₄U pairing to one gives a retraction. Thus D(e₄X)=T⊕Y with Y surjecting onto T to the power dim e₄U−1. In particular LⁿY≠0 for every n≥1.

The degree-zero evaluation on the first summand,

    LT → D(e₄Γ) = S₄,

is surjective. The right ideal e₄Γ is one-dimensional because vertex four is a source for left-module arrows. Choose u∈e₄U pairing to one with the functional, and choose t∈T and ψ∈D T with ψ(t)=1. On (u⊗ψ)⊗t the value at e₄ is one.

After any n ordinary tensor steps that summand still surjects onto LⁿS₄. The other summand in the source is Lⁿ⁺¹Y≠0. The entire evaluation Lⁿ⁺¹D(e₄X)→LⁿS₄ therefore has a nonzero kernel, even when the target vanishes. The complexes are connective, so the displayed map is the map on degree-zero cohomology of the iterated derived evaluation. The [dual regular criterion](2026-10-07-094556-square-zero-dual-regular-test.md) gives id((e₄R)_R)=∞ under (1).

## All injective enlargements

The [graded Cartan test and column theorem](2026-11-18-114613-a-uniform-column-bound-for-every-injection-or-quotient-of-the-linear-coefficient.md) make the left regular side infinite for every injective φ. A finite right side would require dim U=cv with v=(1,4,6,4,1) in ascending vertex order. As dim K=(4,20,40,36,12), injectivity requires c≥12. At c=12 the [thirteen-copy argument](2026-11-18-115011-thirteen-regular-cone-summands-in-the-balanced-injective-enlargements.md) gives infinite injective dimension at right projectives zero through three.

For c>12, the upper two rows of V have dimensions c−12 at four and 4c−36 at three. For any Γ-module W with dimensions w₄,w₃ there, the Euler pairing against T is 2(w₃−4w₄). Indeed T has injective copresentation 0→T→D(e₃Γ)²→D(e₄Γ)⁸→0, since z acts invertibly and there are five arrows 4→3. This also gives vanishing of higher extensions into T. Consequently

    dim Hom(V,T) − dim Ext¹(V,T) = 24.

All three hypotheses (1) hold. The primitive right projective at four has infinite injective dimension for all extension data and all ranks of the thirteen truncation coordinates. For a general balanced map, writing r_i=dim e_i I gives χ(V,T)=2(4r₄−r₃). In particular the source argument applies whenever c≥2, c>r₄, and 4r₄>r₃.

## Canonical implications

Changing only the module above an injected K cannot produce the sought opposite-side counterexample. A change with both kernel and cokernel can avoid the source obstruction by filling the source vertex or by losing ordinary persistence. Surjections on K were already excluded by the graded test unless the correction is zero.
