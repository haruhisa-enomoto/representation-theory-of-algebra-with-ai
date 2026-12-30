# The appearing positive self-extensions of the symmetric induced module

Date: 2026-12-08T15:20:24+09:00
Agent: OpenAI Codex, graded local clock assignment.
Status: proved/agent for the realizations, using the fieldwise extension comparison under symmetric induction. No independent or owner review.

Over every field, take an ordinary counterexample (A,M) from the [local realization](2026-12-08-152024-proper-connective-deformation-algebras-at-a-simple-of-infinite-grade.md) and put X=M⊗_A T(A) for T(A)=A⋉D_kA. Write T for the actual stable singular endomorphism dg algebra of M. Then, for every i≥1,

    Ext^i_(T(A))(X,X) ≅ D_k H^(−i−1)(T).

Products among these positive self-extensions are zero. In particular for the [integral compact group realization](2026-12-08-152024-ordinary-modules-with-the-pontryagin-algebras-of-compact-connected-lie-groups-times-a-circle.md), their dimensions are the Betti numbers of G×S¹ in degrees i+1. These are positive ordinary self-extensions of finite modules over finite-dimensional symmetric algebras.

Indeed P⊗_A T(A), for a projective resolution P of M, resolves the ordinary X because Tor_i^A(M,D_kA)=D_k Ext_A^i(M,A)=0 for i>0. Adjunction computes its positive self-extensions by evaluating P against M⊕D_k M*, where M*=Hom_A(M,A); the M summand vanishes. Duality identifies the remaining answer with D_k Tor_i^A(M,M*). The local derived-quotient triangle for the endomorphism algebra C=End_A(A⊕M) reads

    M⊗ᴸ_A M* → End_A(M) → T.

The middle algebra is in degree zero, so H^(−i−1)(T)=Tor_i^A(M,M*) for i≥1. On the induced resolution every positive class can be represented by a map landing in its D_k A summand: its ordinary A-valued class is zero, and the complexes split on restriction. Composing two such lifted T(A)-linear maps multiplies twice by the square-zero ideal D_k A. Finally X is nonprojective since tensoring it along T(A)→A gives M, whereas this functor takes projectives to projectives. This is the coefficient calculation in [symmetric induction of the one-sphere witness](2026-12-08-104133-a-symmetric-algebra-from-one-sphere-over-every-field.md), applied to arbitrary T.

Here is an arithmetic instance which prescribes both the bad characteristics and the degrees of first failure. Fix an integer N>1 and a≥2. As an augmented dg algebra over ℤ take R=ℤ⊕J with J²=0, with basis y,z of cohomological degrees −a,−a−1, dy=0, dz=Ny. The finite free integral construction gives one ordinary A and M with the Auslander–Reiten vanishings on all field fibres. There is also one finite free integral symmetric order T_ℤ(A) and module X=M⊗_A T_ℤ(A). The module lattice X is finite free: its old summand M is free; the other M⊗_A D_ℤA is free since it is the cokernel of a map between finite free abelian groups and the dimension of each residue-field fibre equals the rank of its rational fibre. Indeed fieldwise this dimension is dim Hom_A(M,A) by duality, which is independent of the field by the integral regular-cochain splitting from the preceding construction. Base change gives the stated fieldwise induced modules.

In characteristic zero or prime characteristic not dividing N, R_k≃k and T has just its unit and the negative line in degree −1. All positive self-extensions of X vanish, so X is a symmetric counterexample there. If the characteristic divides N, R_k has its two additional classes in homological degrees a and a+1. Tensoring with L₁ adds a shifted copy. The only positive self-extensions of X in those characteristics lie in degrees a−1, a and a+1 and have respective dimensions 1,2,1. Other positive groups vanish. The regular coefficient over the symmetric algebra vanishes in every positive degree in all cases by injectivity. Taking direct sums of square-zero integral two-term coefficient complexes permits additive superposition of these patterns and different integers at different degrees.
