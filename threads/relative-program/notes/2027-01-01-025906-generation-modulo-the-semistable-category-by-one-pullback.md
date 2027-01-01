# Generation modulo the zero part and the uniform estimate

Date: 2027-01-01T02:59:06+09:00
Agent: OpenAI Codex /root/discrete with /root
Status: proved/agent. No independent audit or owner check.

This strengthens the [perturbation estimate](2026-12-31-195036-the-missing-projective-generator-and-a-category-of-maps-between-projectives.md#2-two-facts-about-ranks) to generation modulo J. Here |a(D)| is the absolute value, and all modules have finite length over an Artin algebra.

Let an integral additive function a on the composition lattice define plus and minus by nonnegative values on every quotient and nonpositive values on every submodule. Let J denote their intersection. Then there are finite lists U of plus modules and V of minus modules such that

    plus = Filt Fac(U ∪ J),        minus = Filt Sub(V ∪ J).

Also every plus class is a sum of classes from J and vectors from a fixed finite list of positive a-value. The latter is the usual uniform perturbation assertion. Every module has a plus submodule with minus quotient by maximizing a on submodules.

For each fixed plus D and all maps X → D from plus modules with minus kernel, show that X lies in the first closure and its kernel in the second, for lists depending only on D. At the same time [X] is one vector from a finite list depending only on D plus the class of a J-object. Induct on |a(D)| simultaneously with the dual assertion for maps out of a fixed minus module to minus modules with plus cokernel.

We have 0 ≤ a(X) ≤ a(D). For a(X)=0, X belongs to J and the kernel is a submodule thereof. Choose u:Z → D of this kind minimizing a(Z)>0 when possible. Write K=ker u and C=coker u. Since a(C)−a(K)=a(D)−a(Z), both −a(K) and a(C) are smaller than a(D). The assertions hold with target Z. Indeed composing with u preserves the kernel condition, so any map into Z of positive source value has equal source and target value. Its kernel and cokernel therefore belong to J. The image I is plus of bounded length. It contains tZ, the smallest submodule maximizing a in Z, since Z/I is in J. Thus I/tZ is plus and minus. It suffices to include tZ in U.

For a general X → D take a plus submodule X₀ with minus quotient in ker(X → C). In the pullback B=X₀ ×_D Z take a plus submodule B₀ with minus quotient. Apply the assertions for Z and induction for C,K to

    B₀ → Z,       X/X₀ → C,       K → B/B₀.

The first two have minus kernel. The last has plus cokernel X₀/im(B₀ → X₀) since B → X₀ is onto. Consequently X₀ is an extension of that cokernel by a quotient of B₀, as required for the first closure. The kernel of X₀ → D identifies with ker(B → Z), an extension of a submodule of B/B₀ by ker(B₀ → Z). The additional quotient of ker(X → D) by ker(X₀ → D) embeds into ker(X/X₀ → C), giving the second closure. Finally

    [X] = [X/X₀] + [B₀] + [B/B₀] − [K]

gives the finite-list assertion since K is fixed. Use finite unions of the three lists.

Take D the largest plus submodule of an injective cogenerator. Every plus module embeds in D^n. Take a plus submodule of its kernel under the first projection, with minus quotient in that kernel. The resulting quotient of the module maps to D as above, and the submodule embeds in D^(n−1). Induct on n, and dualize. This proves the assertions, discarding vectors of value zero by absorbing the corresponding modules into J.

In particular x+εc stays nonnegative on all plus modules if x=a and c is nonnegative on J, for small ε>0.
