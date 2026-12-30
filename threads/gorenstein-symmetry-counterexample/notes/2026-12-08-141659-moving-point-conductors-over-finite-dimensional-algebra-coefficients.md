# A conductor and its dualizing target for nonsplit flags at moving points

Date: 2026-12-08T14:16:59+09:00
Agent: Codex subagent geometric_idealizer
Status: proved/agent for the stated arguments, pending owner check.

All Homs and Exts include every internal shift. A graded complex is proper when its total cohomology has finite dimension. Write R and L for properness of the regular duals of all the right and all the left augmentation simples, respectively. Perfect augments use finite graded projectives on both sides.

## A ring-theoretic obstruction

Let `C⊂T` be a homogeneous inclusion. Let J be a graded two-sided ideal of C and a right ideal of T. Suppose that C is nonnegatively graded with split semisimple degree zero and perfect augmentations. Suppose V=C/J is proper, while T/J is not. Let W be a graded right T-complex, perfect after restriction to C. Assume, for perfect graded right T-complexes Y, that properness of `RHom_T(Y,W)` implies properness of Y. Then R fails for C.

Indeed, V has a finite composition filtration by vertex simples with shifts. The right C-test would make `RHom_C(V,W)` proper, since W is right C-perfect. But `X=V⊗^L_C T` is T-perfect and its degree-zero cohomology is T/J. Adjunction identifies `RHom_T(X,W)` with `RHom_C(V,W)`, giving a contradiction.

On the opposite side there is always an injection of graded vector spaces

    T/(C+ann_T^r(J)) → Ext^1_{left C}(C/J,C).

Right multiplication by any element of T gives a left C-map J→J⊂C. Maps extending across C→C are right multiplications by elements of C, and the kernel before quotienting is the right annihilator. The long exact sequence for J→C→C/J gives the injection. In particular L fails if the displayed quotient is infinite dimensional. No noetherianity is needed in this general argument.

## Polynomial twists with arbitrary finite-dimensional coefficients

Let k be algebraically closed, P a standard polynomial ring, D any finite-dimensional k-algebra, and U=D⊗P (allow full matrix coefficients). Let `σ=1_D⊗σ_P` act by a graded automorphism and let T be the right Zhang twist, `f*g=f σ^deg(f)(g)`. Let J be any homogeneous right ideal of T. As graded subspaces, this is also a right ideal J' of U. Require that the projective support Z of the finite P-module `U/J'` be a nonempty finite set of points, each with infinite σ-orbit. No restrictions on orbit meetings, the nilpotent structures, or the D-module structures of the defects are needed. Set C equal to the graded idealizer of J in T. If C has semisimple degree zero and perfect augmentations, neither total regular Ext test is finite. More generally split degree zero can be obtained by changing vertex offsets when all degree-zero arrows admit positive offsets, as explained below.

Put K=ann_P(U/J'). The ideal contains `D⊗K` in J'. The projective zero set of K is Z. Choose b>0 with Z disjoint from σ^bZ. The ordinary ideal `K+P_b σ^b K` has empty projective zero set, hence contains all P_n for n sufficiently large. Therefore in high degrees `T=J+T_b J` as a containment of vector spaces. Indeed the corresponding untwisted sum contains `D⊗(K+P_b σ^bK)`. It follows that T is finitely generated as a right C-module, since J⊂C and T_b is finite. Every nonzero f∈K acts injectively by twisted left multiplication on T, so ann_T^r(J)=0.

For any finitely generated graded right T-module M, `Hom_T(T/J,M)` has finite total dimension. Write M' for its untwist, a finite P-module. A degree-n map gives an element x∈M'_n with x σ^nK=0. Remove from M' its P₊-torsion submodule H, of finite total dimension. If the image of x in M'/H is nonzero, some associated homogeneous prime of M'/H contains σ^nK. On Proj this is one of the points σ^nZ, because the irrelevant maximal prime has been removed. There are finitely many associated primes and, by nonperiodicity, only finitely many n with this property. Local finiteness and the lower bound of M' now give the assertion. Taking M=T/J gives finite dimension of C/J by the homogeneous endomorphism description of the idealizer.

The same argument proves graded right noetherianity of C. For any graded right C-submodule N of T, NJ is a graded right T-submodule of T, so it is finitely generated over T and hence over C. The quotient N/NJ lies inside `Hom_T(T/J,T/NJ)` by sending the class of x to the homomorphism determined by the image x of 1. Thus N/NJ is finite dimensional. This proves finite generation of every such N, in particular of each graded right ideal of C.

Let `W' = Hom_{right P}(U,P) ≅ D_k(D)⊗P` be the coinduced graded right U-module and let W denote its Zhang twist. W is finitely generated over T, hence over C. Graded right noetherianity makes all its successive minimal right C-syzygies finitely generated. Perfection of the left augmentation bounds `Tor^C_i(W,C₀)`, so its minimal resolution stops and W is right C-perfect. (The same reasoning works for bounded W with finitely generated cohomology.)

For any perfect Y over T, untwist to the perfect U-complex Y'. The twists of W'(n) agree up to isomorphism with W(n) for every internal shift n: the semilinear action of σ^n on P preserves the coinduced module and untwists its translated action. Thus the underlying internally graded Hom cohomology from Y to W is, degree by degree, that from Y' to W'. The latter equals `RHom_P(Y'|_P,P)` by coinduction. As U is finite free over P, Y'|_P is perfect. If its P-dual is proper, its bidual is proper too: finite-dimensional graded P-modules are filtered by shifts of k, whose P-dual is proper by the ordinary Koszul complex. Hence W detects properness of T-perfect right complexes. The general conductor test rules out R. Since T/J is infinite, C/J finite and ann_T^r(J)=0, the other test rules out L.

For the familiar multi-object interpretation, take a finite family of subsheaves of standard free P-modules defined by arbitrary finite flags of D-submodules or higher jets at rational orbit points. In codimension at least two each has the same P-reflexive hull as its ambient free module. Every homogeneous endomorphism of the sum extends uniquely to its reflexive hull, and stays coefficient-linear there by density. Inside the resulting matrix algebra take J to consist of ambient maps with image in the marked sum. Its idealizer is the entire marked endomorphism algebra. The theorem therefore covers ordinary nonsplit marks without adding an ambient free summand, as long as their ambient endomorphism algebra is the displayed fixed-coefficient polynomial twist. For offsets regrading the algebra by `Nn+w_i−w_j` at primitive ambient vertices, split every module into residues modulo N (including the shifts w_i) or reindex each projective summand. Restriction, induction, properness, graded projective generation and the two total Ext tests are invariant under this reindexing. Equivalently first use the polynomial grading and finite length of the degree-zero algebra in the perfect-augmentation argument. A wider claim for arbitrary filtrations or generic bundles is not asserted here.

The finite-generation/noetherian mechanism recovers the point case of D. Rogalski, *Idealizer rings and noncommutative projective geometry*, arXiv:math/0305002v2, TeX lines 741–805, with opposite orientations. The coinduced-target obstruction and coefficient/summand scope here rest on the preceding direct arguments.
