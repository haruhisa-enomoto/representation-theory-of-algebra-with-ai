# A set-sized torsion fiber whose core fails pure-semisimplicity

Date: 2026-12-31T18:24:55+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. The proposed converse to Claim 2(3) is refuted. No independent audit or owner check.

Work with left modules over a finite-dimensional k-algebra A. For a torsion pair (t,f) in mod A, write D_A(t) for the modules X satisfying
Hom_A(t,X)=0=Hom_A(X,f). The fiber Fib_A(t) consists of all torsion classes in Mod A restricting to t.

**Theorem.** Tensoring A with any finite-dimensional local k-algebra B with B/rad B=k preserves the full restriction map from large to finite torsion classes up to order isomorphism. For B=k[x,y]/(x,y)² this operation makes every nonzero core fail pure-semisimplicity. In particular a set-sized fiber can have a core containing a module that is not pure-injective.

## Preservation of both torsion lattices

Put Λ=A⊗ₖB and J=rad B. Write R for restriction to A and i for inflation along Λ→A. For a torsion class T over A let T′ consist of the Λ-modules X with RX∈T. The same definition works throughout for finite or arbitrary modules. Exactness of R and preservation of sums show that T′ is a torsion class. Its restriction along i is T.

Conversely take a torsion class S over Λ. The class T of all Y with iY∈S is a torsion class over A. For every X the quotient X/JX is inflated, and every layer JʳX/Jʳ⁺¹X is a quotient of a finite sum of copies of X/JX. Indeed multiplication by representatives of a k-basis of Jʳ/Jʳ⁺¹ gives the maps. They are A-linear and both sides are inflated. The finite filtration and closure under quotients now give

    X∈S  ⇔  R(X/JX)∈T  ⇔  RX∈T.

This proves the two order isomorphisms. They commute with passage to finite parts, giving Fib_Λ(t′)≅Fib_A(t).

The corresponding torsion-free class is f′={X:RX∈f} on finite modules. In fact the torsion radical of RX is preserved by the B-action by functoriality, so its torsion sequence is a Λ-module sequence. Moreover

    D_Λ(t′) = {X : RX∈D_A(t)}.

One inclusion uses the adjunctions for Λ⊗_A T with T∈t and Hom_A(Λ,F) with F∈f. On restriction these two finite modules are sums of copies of T and F respectively, so they belong to t′ and f′. The other inclusion follows by forgetting the B-action.

## A module with unsolvable simultaneous equations

Take B=k[x,y]/(x,y)² and any 0≠M∈D_A(t). Let W=M[z] be the direct sum of copies of M indexed by the nonnegative integers, with z the forward shift. On X=W⊕W set

    x(u,v)=(0,u),       y(u,v)=(0,zu).

These operators commute with A and all their products vanish. Since D_A(t) is closed under direct sums, X belongs to D_Λ(t′).

Fix 0≠m∈M as a constant polynomial. The Λ-linear equations for unknown elements v_i∈X

    x v_i = (0,m) + y v_{i+1}       (i≥0)

are finitely solvable by backwards substitution. A simultaneous solution would give a first coordinate u₀∈M[z] of v₀ with coefficient m in every degree, which is impossible.

For completeness the diagonal X→X^ℕ/X^(ℕ) is pure. A solution in the quotient of finitely many equations with constants on the diagonal gives a solution in X at any coordinate outside finitely many exceptions. Solutions of successively longer initial segments of the displayed system give a simultaneous solution in that quotient, by reading each unknown across the sequence of solutions. A retraction would solve the system in X. Thus X is not pure-injective. The argument also works for pure-injectivity relative to the core, since the product and the quotient by the direct sum belong to the core by definability.

## The set-sized example

Let k be algebraically closed, A=k(1⇉2) and t the finite preinjective class. By Claim 6 the core is nonzero and pure-semisimple, and the fiber is a power set of cardinal 2^|k| with one extra top. The algebra

    Λ = k(1⇉2) ⊗ₖ k[x,y]/(x,y)²

has dimension twelve. The finite torsion class t′ is defined exactly by having preinjective restriction to the Kronecker algebra. Its fiber has the same order and its core fails pure-semisimplicity. This refutes the converse. The implication from pure-semisimplicity to a set-sized fiber remains Claim 2(3).

## Canonical implications

The set-sized fiber question has a negative answer. Even the order type of the entire restriction map permits different answers to pure-semisimplicity at corresponding nonzero cores.
