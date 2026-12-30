# Extensions onto one simple and the length of the kernel

Date: 2026-11-28T15:30:21+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional complex algebra and (t,f) a torsion pair in finite modules. Fix an ordinary simple module S in t. Consider short exact sequences

    0 → K → M → S → 0,       K ∈ f, M ∈ t.

A finite P in t detects the sequence if some epimorphism P→S lifts to M. Since S is simple, this amounts to a lift with nonzero composite. The epimorphism P→S may depend on the sequence.

**Theorem.** A is E-finite precisely when, for every t, S and integer b, one P detects all these sequences with length K≤b. It is brick-finite precisely when, for every t and S, one P detects all these sequences with arbitrary K. Both characterizations still hold if only sequences with t-relative simple middle term are tested. Here a t-relative simple is a nonzero object of t all of whose proper submodules are in f. It is a brick, and every nonzero map from t to it is onto.

In the failure of either test one can choose a sequence of pairwise nonisomorphic t-relative simples Mₙ with epimorphisms to the *same* S such that for every fixed P in t, Hom(P,Mₙ)=0 for all sufficiently large n. Thus the connecting maps Hom(P,S)→Ext¹(P,Kₙ) are eventually injective. In the E-infinite case the Mₙ can have the same dimension vector and be stable for a single integral weight.

## Bounded and unbounded kernels

Under E-finiteness, for each length bound there is one torsion module surjecting onto all torsion modules of that bounded length. Indeed each admits a filtration by bounded bricks in t, there are finitely many such bricks, and the torsion class they generate is functorially finite. Use a sufficiently large finite sum of copies of a generator. Applying this at length b+1 proves the bounded test. [The bounded generator and fixed-end test](2026-11-28-151241-finite-torsion-modules-that-split-extension-classes-by-pullback.md).

Conversely take an infinite family of pairwise nonisomorphic stable modules of one vector at an integral weight θ in E-infinite type. In the weak numerical torsion class t all quotients have nonnegative weight. The stable modules belong to t and every proper nonzero submodule belongs to f, since each of its nonzero submodules has strictly negative weight. Some ordinary simple S occurs as a quotient of infinitely many distinct members. For any P∈t its nonzero maps to those members are epic. If there are r targets, the combined image in their sum has weight zero: it is a torsion quotient of P inside a semistable module of weight zero. It is a subobject in the semistable category and projects onto each of r distinct simple objects. Hence it is the whole sum. If d is their common length then r≤length(P)/d. The kernels of the marked quotients all have length d−1. [Mousavand–Paquette, Theorem A, v2 TeX lines 138–143](https://arxiv.org/abs/2609.31417v2).

If A is brick-finite, t is functorially finite, so t=Fac G for a finite G. Whenever M→S is epic, some map G→M has nonzero composite, giving the unrestricted assertion.

If A is brick-infinite there is a torsion class which is not functorially finite. Starting at zero, take successive strictly larger functorially finite torsion classes below it by the upward mutation theorem. Write t for the union of this strict sequence t₁⊊t₂⊊⋯. Its union is a torsion class by finite length and extension closure. Every module of t has a filtration by t-relative simples: remove a smallest nonzero torsion submodule and continue on the quotient. For each j there must therefore be a t-relative simple outside tⱼ. Choose these successively so that the class used for each new exclusion already contains all the previously chosen modules. Passing to a subsequence fixes an ordinary simple quotient S. Any P∈t belongs to some tⱼ. A nonzero map from P to a later chosen Mₙ would be onto and put Mₙ in that tⱼ, a contradiction. This proves the unrestricted test, including the stronger vanishing. [Démonet–Iyama–Jasso, upward mutation, v6 content.tex lines 505–529, and the brick and torsion class equivalences](https://arxiv.org/abs/1503.00285v6).

In particular the failure at a single S has a large-module realization. For any nonprincipal ultrafilter on the positive integers the ultraproduct of the Mₙ belongs to the torsion core t-perpendicular intersected with the left perpendicular of f in Mod A. Indeed each finite P in t is finitely presented, so the eventual Hom vanishing passes to the ultraproduct. The left perpendicular of f is definable and contains t. The ultraproduct is nonzero, and the markings give an epimorphism to the corresponding ultrapower of S. In the bounded case it is finite-dimensional over the ultrapower field, so has finite endolength as an A-module. This last conclusion uses the length bound. [The definability and endofiniteness criteria for torsion cores](../../large-torsion-fibers/LEDGER.md#current-theory-map).

## When a single map works on every class

There is a different, elementary universal property over any field. If one asks for a fixed map P→S from t splitting *every* extension of S by an object of f, with arbitrary middle, this is possible exactly when the indecomposable projective cover Q→S belongs to t. Indeed in that case the cover works. Otherwise its torsion radical tQ is proper, is contained in rad Q by the simple top, and equals the torsion radical of rad Q. The sequence

    0 → rad Q/tQ → Q/tQ → S → 0

has kernel and middle in f. No nonzero map to S from t lifts to its middle. Every extension by a finite K in f is a pushout of this sequence: any map rad Q→K factors through rad Q/tQ, and projectivity gives the usual pushout presentation. More generally, varying the maps P→S is already necessary for some brick-finite algebras even if only torsion middles are tested.

For the last assertion take the fork with arrows 0→1 and 0→2 and the weak torsion class at weights (1,−1,−1). The two thin arrow modules are distinct stable torsion modules with quotient S₀. Their kernels are the two sink simples. If the *same* nonzero map from P in t lifted to both arrow modules, its combined image would be the full sum by stability as above. Its two composites to S₀ instead agree, so its image lies in the proper fiber product. The example is Dynkin A₃.

The bounded and unrestricted tests use the same ordinary simple as target and allow precisely the same variation of its epimorphism. The open implication is whether failure of the unrestricted test for some torsion pair must already occur with bounded kernels, possibly at a different pair.
