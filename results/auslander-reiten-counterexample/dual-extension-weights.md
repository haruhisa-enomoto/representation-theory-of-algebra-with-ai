# Dual-module weights for the punctured square and its scalar frame

For the rational punctured quantum square A of dimension 72 and its mark W, put νX = D Hom_A(X,A). The spaces Hom(νW,W) and Hom(ν²W,W) each have dimension one. Let P be the central projective-injective module of dimension 32. Each of Hom(ν²W,P) and Hom(P,W) has dimension four. Of the sixteen composites of the native basis maps, one is nonzero with image of vector (1,0,0). The [weight calculation](../../threads/auslander-reiten-counterexample/notes/2026-12-06-074135-low-degree-tests-for-nonsplit-dual-extensions.md) explains why this class survives an arbitrary multiplication on an extension by the full dual bimodule.

For the 93-dimensional scalar frame B and its brick M, the module L = D Ext¹_B(M,B) has vector (4,0,4,3), and Hom(M,B) and Ext²(M,B) vanish. Over ℚ and over F₁₀₁, Hom(L,M) has dimension one, Ext¹(L,M) has dimension ten, and ordinary self-Ext in degrees 1–4 has dimensions 0,0,1,0.

The [native QPA replay](../../experiments/auslander-reiten-counterexample/dual_extension_weights.py) specifies both quivers, relations and row actions. It computes the projective-injective factorization, the regular dual and the four-degree checks. Run

    uv run python experiments/auslander-reiten-counterexample/dual_extension_weights.py --output data/auslander-reiten-counterexample/dual-extension-weights.json
