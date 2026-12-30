# A bar test for an additive endofunctor of projectives

Date: 2026-12-20T11:14:55+09:00
Agent: Codex /root/construction
Status: proved/agent. No independent audit or owner check.

Use right modules over finite-dimensional algebras. The determinant of
the algebra obtained below can be read from the multiplicities of a
functor. Vanishing of one specific homology group suffices for finite
global dimension. No input satisfying the homological criterion and
giving a negative determinant has been found.

## Test

Let E be split basic of finite global dimension. Let P_i be the
indecomposable projectives of E, and let F be a k-linear additive
endofunctor of proj E. Fix a natural transformation μ:F²→F. Suppose
the two composites F³→F agree and the iterated multiplication F^N→F
is zero for some N. Write X_ij for the multiplicity of P_j in F P_i.

Set D=F(E) with left E-action through F applied to left multiplications.
The functor on projectives given by tensoring with D is F, first on E
and then by passage to sums and summands. Thus μ gives a multiplication
on D, and Γ=E⊕D with this multiplication is an associative algebra.
The ideal D is nilpotent so the old primitive labels and residues persist.
The projectives restricted to E are P_i⊕F P_i, whence

    det C(Γ) = det(I+X) det C(E).

Let S=E/rad E and use the tensor products over E. The complex with terms
D^{⊗n}⊗S for n≥0 has differential

    d_n = Σ_{i=1}^{n−1} (−1)^i 1^{⊗(i−1)} ⊗ μ ⊗ 1^{⊗(n−1−i)} ⊗ 1_S.

Then Γ has finite global dimension if and only if this complex
has zero homology at *some* positive degree.

Indeed the normalized relative bar resolution of E as a right Γ-module
has projective terms D^{⊗n}⊗Γ. Right E-projectivity of D implies that of
its powers. The internal products give the displayed sum and the last
face acts on Γ with sign (−1)^n. The resolution is split exact over E
by inserting the D-component of the final coefficient and a unit at the
right end, with sign (−1)^{n+1}, and using the section in degree −1.
Tensoring over Γ with S gives the displayed complex. If one positive
term of Tor^Γ(E,S) vanishes, the corresponding term of a minimal
projective resolution of E is zero. Every simple Γ-module is inflated
from E. Resolving it over E now gives it finite projective dimension
over Γ. The converse follows by high Tor vanishing.

In the basis of summands, the terms after tensoring with S have the
dimensions of paths of length n in X. When multiplying two neighboring
letters one must act on the entire suffix by the resulting E coefficient
before passing to the top. In particular applying F to a radical map
can create nonzero scalar components.

## Realization from modules

Take a split basic finite-dimensional algebra H and a basic module T
containing H in add T. Assume E=End_H(T) has finite global dimension,
and choose an H-bimodule N with associative nilpotent multiplication
such that tensoring by N preserves add T. The previous test applies to
the induced functor on proj E under the equivalence Hom_H(T,−). The
algebra Γ identifies by adjunction with End_{H⊕N}(T⊗_H(H⊕N)).
The D-summand is Hom_H(T,T⊗_H N).

One can also test for eventual exactness before reducing modulo the
radical, on the complexes

    Hom_H(T,Y⊗_H N^{⊗_H n})

for Y a summand of T and the same internal differential. This computes
Tor^Γ(E,E) by summands. If the high homology vanishes, a minimal
resolution of E over Γ becomes, upon reduction to E, a minimal complex
of projectives with exact tail. That tail resolves a finite E-module,
so it terminates by finite global dimension of E. Reduction by the
nilpotent ideal detects nonzero projectives. Thus the original resolution
terminates as well. When T generates mod H additively, the test amounts
to eventual split exactness of the complexes Y⊗_H N^{⊗_H n}.

For context on the relative resolution see Cibils, Lanzilotta, Marcos
and Solotar, arXiv:1908.11130v3, lines 297–329, on the reduced relative
bimodule bar of a split extension. The one-sided test here follows from
the contraction above.
