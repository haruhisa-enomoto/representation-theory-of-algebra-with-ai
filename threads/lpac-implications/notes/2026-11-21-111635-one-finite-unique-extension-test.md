# A single finite-dimensional unique-extension test for products of one finite-dimensional module

Date: 2026-11-21T11:16:35+09:00
Agent: Codex
Status: proved/agent. Independent verification and literature priority are pending.

## Problems 9 and 10

The authors' errata identify Problem 9 on p. 297 as a repetition of Problem 5. Problem 10 asks whether an injectivity class closed under equalizers in a locally presentable category is an orthogonality class, allowing a change of tests and proper classes of tests. The first kind of test asks for extension along a map and the second asks for unique extension. In an additive category equalizer closure means closure under kernels of maps between the objects. The book gives an affirmative answer under weak Vopěnka's principle. Hirata's notebook proposes the converse for the universal statement, using a nonreflective orthogonality class of abelian groups to construct a presheaf example. Its excluded object is the empty family, which fails a nonemptiness test. That mechanism does not transfer unchanged to modules: the zero module passes every extension test. The notebook labels its converse argument independently unverified. [Authors' errata, last line](https://math.fel.cvut.cz/en/people/adamekj/corrections.pdf) · [Original problems](https://doi.org/10.1017/CBO9780511600579.011) · [Notebook, Problem 10](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.10/README.md)

## The finite-module criterion

**Theorem (ZFC).** Let A be a finite-dimensional algebra over a field k and N a finite-dimensional left A-module. Let C=Prod(N) be the class of summands of arbitrary products of N. There is a homomorphism u between finite-dimensional A-modules such that C consists exactly of the modules admitting extension along u. Moreover, the following are equivalent.

1. The kernel of every morphism between modules in add(N) belongs to add(N).
2. There exists a map r:U → D between finite-dimensional A-modules, with D in add(N), such that for every A-module Y one has Y in C if and only if precomposition Hom(D,Y) → Hom(U,Y) is bijective.

Here add(N) means summands of finite sums. No restriction on the representation type of A is needed. In particular if A has finite representation type, every full isomorphism-closed injectivity class closed under kernels in Mod A has a presentation by a single such finite-dimensional unique-extension test.

### One finite test for extension

Write Add(N) for summands of arbitrary direct sums. For every set I, the natural isomorphism N⊗ₖ k^I → N^I uses finite dimensionality of N over k. It follows that the product is a sum of copies of N and that N^{(I)} splits in N^I using a vector-space retraction k^I → k^{(I)}. Thus C=Add(N), and its finite-dimensional objects are exactly add(N): a section into a direct sum from a finitely generated module has finite support. For N=0 take u:A → 0 for both extension and unique extension and r=u. Henceforth N≠0.

Set E=End_A(N)ᵒᵖ and F(Y)=Hom_A(N,Y), a left E-module by precomposition. Use the natural right E-action on N. The conditions for Y to lie in Add(N) are

- the evaluation N⊗_E F(Y) → Y is bijective, and
- F(Y) is projective over E.

Indeed, both statements hold for N and pass to sums and summands, since N is finitely generated. Conversely a projective F(Y) is a summand of an E-free module, so bijective evaluation gives the result.

Both conditions amount to finitely many implications of finite systems of homogeneous A-module equations. We spell out the reduction so that it also applies to infinite Y. Fix finite A-module generators and relations for N. An element of F(Y) is a tuple of elements of Y satisfying those relations, and applying a fixed member of E to it is substitution of fixed A-linear expressions in the tuple. Take a finite right E-presentation E^b → E^a → N → 0, writing nᵢ for the images of its generators. Evaluation on F(Y)^a is the map (fᵢ) ↦ Σ fᵢ(nᵢ). Surjectivity asks for a preimage tuple for each y. Injectivity on the tensor product asks that each tuple with Σ fᵢ(nᵢ)=0 come from F(Y)^b by the presentation matrix.

To express projectivity put J=rad E. Over the finite-dimensional algebra E, a module L of any dimension is projective if and only if Tor₁^E(E/J,L)=0. For the nontrivial implication take a projective cover P → L (E is left perfect) with kernel K contained in JP. The long exact sequence identifies the Tor group with K/JK because K/JK → P/JP is zero. Nilpotence of J gives K=0. Choose the first three finite free terms of a right E-resolution of E/J. After tensoring with F(Y), exactness in degree one asks that every tuple in the kernel of the degree-one matrix lift under the degree-two matrix. This is again one implication of finite systems, including the equations defining all the Hom tuples.

Each of these three implications is an extension test between finitely presented A-modules. Take the domain on the given variables with their premise relations, then adjoin the unknowns and impose the required equations to form the target. A map from the domain is a solution of the premise, and extending it is exactly solving the remaining equations. The finite direct sum of these three maps is the map u. Extension along a finite sum is equivalent to extension along each component. The sources and targets are finite dimensional since A is. This construction uses only finite presentations, independent of the cardinality of k.

### Replacing existence by uniqueness

Assume (1). For U=dom u take a minimal left add(N)-approximation r:U → D. Existence follows by using a basis of Hom_A(U,N) for an approximation into a finite sum of N, then removing redundant summands to get a minimal approximation. For maps g,h:D → B with B in add(N) and gr=hr, let e:K → D be the kernel of g−h. By (1), K belongs to add(N). Factor r=e s and factor s=t r by the approximation. Then e t r=r, so e t is invertible by left minimality. Thus e is an isomorphism and g=h. This proves unique extension along r into add(N), in particular into N, hence into all products of N and their summands.

Since D is in C, r extends along u, giving a factorization r=d u. For any Y passing the unique-extension test r, every map U → Y factors through r and therefore through u. The first part of the proof gives Y in C. This proves (2). Conversely every orthogonality class is closed under kernels since the two represented Hom functors preserve them. Its finite-dimensional members are add(N), so (2) implies (1).

In finite representation type, every module is a direct sum of finite-dimensional indecomposables. An injectivity class is closed under products and summands, so it is Prod(N) for the sum of its finitely many indecomposable types, exactly as in [the finite-type proposition for Problem 5](2026-11-21-101125-reflectivity-over-the-two-arrow-kronecker-algebra.md). The theorem applies even if the original class of extension tests was proper and used arbitrary-dimensional modules.

## A test in the ordinary Kronecker algebra

Let A be the path algebra of 1 ⇉ 2 and P₁,P₂ the projectives representing evaluation at 1,2. Let m:P₂ → P₁ ⊕ P₁ be the column with the first arrow in the first copy and the second arrow in the second. Put L=coker m, of dimension vector (2,3). For any representation Y=(V,W;a,b), Hom(L,Y) is the kernel of the linear map V⊕V → W sending (v,v') to a(v)+b(v'). Hence Y is orthogonal to L → 0 precisely when this map is injective. That condition characterizes the projectives of arbitrary dimension: a complement of its image in W identifies Y with a direct sum of copies of P₁ (on a basis of V) and P₂ (on a basis of the complement). The reverse implication follows for the free representation and its summands. This gives an explicit single finite-dimensional test.

## Canonical implications

For module classes generated under products and summands by one finite-dimensional module, the kernel condition in Problem 10 can be checked in add(N), and unique extension can be tested by one finite-dimensional map on modules of all sizes. This gives the unrestricted finite-representation-type case. The result does not decide the arbitrary-injectivity-class question over representation-infinite algebras.
